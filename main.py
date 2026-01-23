import network as n
import parser as p
import auth as au
import api as ap
import models as md
import io_manager as io
import config as c
import filter as f
import db as d
import json
import time
import random
import ui as u
import csv
import datetime
import threading
import concurrent.futures as cf
import os
import network_health as nh
import web_server as w
import requests
import sys
import hashlib
from shared_state import st

def h_ss(u, un):
    """Handle scrape success."""
    d.Q("UPDATE t SET status='active', failure_count=0, retest_count=0, username=? WHERE url=?", (un, u))

def h_sf(u, ac=None):
    """Handle scrape failure."""
    r = d.Q("SELECT status, failure_count, retest_count, alts_tried FROM t WHERE url=?", (u,))
    if not r: return
    st, fc, rc, at = r[0]
    at = json.loads(at) if at else []
    
    if st == 'active':
        # Even in active, if we have tried all (ac provided), record them
        if ac:
             for user in ac:
                if user not in at:
                    at.append(user)
        
        nfc = fc + 1
        if nfc >= 5:
            d.Q("UPDATE t SET status='purgatory', failure_count=5, alts_tried=? WHERE url=?", (json.dumps(at), u))
        else:
            d.Q("UPDATE t SET failure_count=?, alts_tried=? WHERE url=?", (nfc, json.dumps(at), u))
    elif st == 'purgatory':
        nrc = rc + 1
        # If ac (all_creds) is provided, we check if all are in at (alts_tried)
        exhausted = False
        if ac:
            # Assume ac is list of usernames
            for user in ac:
                if user not in at:
                    at.append(user)
            exhausted = True # Since we tried ALL in one session as per spec 3b
        
        if nrc >= 5 and exhausted:
            d.Q("UPDATE t SET status='pruned', retest_count=?, alts_tried=? WHERE url=?", (nrc, json.dumps(at), u))
        else:
            d.Q("UPDATE t SET retest_count=?, alts_tried=? WHERE url=?", (nrc, json.dumps(at), u))

def p_dd(b, mc, u, fp, pv, ex):
    """
    Handles deduplication logic.
    """
    # 1. Exact Fingerprint Match
    ex_rec = d.Q("SELECT unique_id, mirrors, verified FROM b WHERE fingerprint=?", (fp,))
    if ex_rec:
        uid, mr, ver = ex_rec[0]
        if ver: return uid # Don't touch verified records
        
        if u not in str(mr):
            nmr = f"{mr},{u}"
            d.Q("UPDATE b SET mirrors=?, last_seen_at=CURRENT_TIMESTAMP WHERE unique_id=?", (nmr, uid))
        return uid

    # 2. Fuzzy Name Match
    ex_b = d.Q("SELECT bonus_name, unique_id, mirrors, verified FROM b WHERE merchant_name=?", (mc,))
    ex_ns = [row[0] for row in ex_b if row[0]]
    
    fz_nm = f.i_fd(b.get('name'), ex_ns)
    
    if fz_nm:
        m_rec = next((row for row in ex_b if row[0] == fz_nm), None)
        if m_rec:
            uid, mr, ver = m_rec[1], m_rec[2], m_rec[3]
            if ver: return uid
            
            if u not in str(mr):
                nmr = f"{mr},{u}"
                d.Q("UPDATE b SET mirrors=?, last_seen_at=CURRENT_TIMESTAMP WHERE unique_id=?", (nmr, uid))
            return uid

    # 3. Raw JSON Normalization & Check
    raw_json = json.dumps(b)
    raw_hash = hashlib.md5(raw_json.encode('utf-8')).hexdigest()
    
    # Store raw data separately
    d.Q("INSERT OR IGNORE INTO raw_data(hash, json_data) VALUES(?,?)", (raw_hash, raw_json))
    
    # Check if this hash exists in b
    dup_raw = d.Q("SELECT unique_id, mirrors, verified FROM b WHERE raw_json_hash=?", (raw_hash,))
    if dup_raw:
        uid, mr, ver = dup_raw[0]
        if u not in str(mr):
            nmr = f"{mr},{u}"
            d.Q("UPDATE b SET mirrors=?, last_seen_at=CURRENT_TIMESTAMP WHERE unique_id=?", (nmr, uid))
        return uid

    # 4. No Match - Insert New
    uid = f"{u}|{b.get('id')}"
    
    # Extract config fields
    conf = md.extract_config(b)
    conf_vals = [conf.get(f"conf_{k}") for k in md.CONF_KEYS]
    
    # Dynamic Column Construction
    # Core: unique_id, external_id, url, amount, perceived_value, raw_json_hash, expiration_date, fingerprint, mirrors, last_seen_at, merchant_name, bonus_name
    core_cols = "unique_id,external_id,url,amount,perceived_value,raw_json_hash,expiration_date,fingerprint,mirrors,last_seen_at,merchant_name,bonus_name"
    all_cols = core_cols + "," + ",".join([f"conf_{k}" for k in md.CONF_KEYS])
    
    placeholders = ",".join(["?"] * (12 + len(conf_vals)))
    
    # Values: Core + Conf
    vals = (uid, b.get('id'), u, f.s_fl(b.get('amount',0)), pv, raw_hash, ex.isoformat() if ex else None, fp, u, datetime.datetime.now().isoformat(), mc, b.get('name')) + tuple(conf_vals)
    
    d.Q(f"REPLACE INTO b({all_cols}) VALUES({placeholders})", vals)
    return None

def wrk(tks, wid, sts, lx, N, ips, sr, pxs, ax, nw):
    try:
        # pxs is now ignored, we fetch live from engine
        if not pxs:
            p_ip = None
        else:
            p_ip = n.g_nhp(c.IP_KEY)
            if not p_ip:
                with lx['idx']:
                    sts['idx'] += 1
                    c_idx = sts['idx']
                u.up({
                    'index': c_idx,
                    'wid': str(wid),
                    'nw': str(nw),
                    'successes': sts['suc'],
                    'failures': sts['fail'],
                    'total_bonuses': sts['tot'],
                    'site_url': 'PROXY_ERROR',
                    'status_message': 'E102',
                    'N': N,
                    'ip_score': ips
                })
                io.err("FATAL", "ProxyEngine", "Proxy pool exhausted. Worker stopping.")
                return

        s = n.s(p_ip)
        tmp = f'data/tmp_{wid}.csv'
        io.ci(md.H, tmp)

        for url, l, pw in tks:
            if st.ist: break
            st.wfr()
            
            # Periodically re-check proxy health or if it was marked burned by another thread
            # Skip if using localhost (p_ip is None)
            if p_ip:
                res_st = d.Q("SELECT status FROM proxy_health WHERE proxy=?", (p_ip,))
                if not res_st or res_st[0][0] != 'active':
                    p_ip = n.g_nhp(c.IP_KEY)
                    if not p_ip:
                        return
                    s = n.s(p_ip)

            # (Index increment moved to end of processing for sequential UI)
            
            t_start = time.perf_counter()
            time.sleep(random.uniform(c.MIN_DELAY, c.MAX_DELAY))
            
            try:
                # Check current status
                r_st = d.Q("SELECT status FROM t WHERE url=?", (url,))
                curr_st = r_st[0][0] if r_st else 'active'

                t = n.g(s, url)
                mid, mn = p.g_md(t, s, url)
                ep = ap.g_au(url)
                d.Q("INSERT OR IGNORE INTO t(url,merchant_name)VALUES(?,?)", (url, mn))
                
                cached = io.L(l, url)
                ud = None
                if cached:
                    try:
                        ts = datetime.datetime.fromisoformat(cached['ts']).replace(tzinfo=datetime.timezone.utc)
                        if (datetime.datetime.now(datetime.timezone.utc) - ts).total_seconds() < 21600:
                            s.cookies.update(cached['ck'])
                            ud = cached['data']
                    except: pass
                
                if not ud:
                    try:
                        ud = au.ln(s, ep, l, pw, mid)
                    except Exception as e:
                        # Immediate failover for ALL statuses
                        login_success = False
                        for alt_l, alt_p in ax:
                            if alt_l == l: continue
                            try:
                                ud = au.ln(s, ep, alt_l, alt_p, mid)
                                if ud:
                                    l = alt_l
                                    pw = alt_p  # Update password for retry if needed
                                    login_success = True
                                    break
                            except: pass
                        
                        if not login_success:
                            raise e
                
                try:
                    r = ap.f_d(s, ep, mid, ud.get('token'), ud.get('id'))
                except Exception as e:
                    # If data fetch fails, maybe retry login once with current user
                    ud = au.ln(s, ep, l, pw, mid)
                    io.S(l, url, s.cookies, ud)
                    r = ap.f_d(s, ep, mid, ud.get('token'), ud.get('id'))

                h_ss(url, l)

                if sr:
                    try:
                        os.makedirs('data/raw_responses', exist_ok=True)
                        ts_slug = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
                        u_slug = url.replace('https://','').replace('/','_')
                        with open(f'data/raw_responses/{ts_slug}_{u_slug}.json', 'w', encoding='utf-8') as f_raw:
                            json.dump(r, f_raw, indent=2)
                    except: pass

                B_raw = r.get('data',{})
                B = []
                for bk in ['bonus', 'promotions']:
                    bv = B_raw.get(bk, [])
                    if isinstance(bv, list):
                        B += bv
                    elif isinstance(bv, dict):
                        B.append(bv)
                
                # Filter for amount > 0
                B_filtered = []
                for b in B:
                    k = md.nm(b)
                    # Check multiple potential value keys
                    val = f.s_fl(k.get('amount', 0))
                    if val <= 0:
                        val = f.s_fl(k.get('bonusfixed', 0))
                    
                    if val > 0:
                        B_filtered.append(b)
                B = B_filtered
                
                sb = len(B)
                sb_new = 0
                is_exp = False
                
                for b in B:
                    k = md.nm(b)
                    pv = f.c_pv(k)
                    ex = f.e_ex(str(k.get('name','')) + str(k.get('claimcondition','')))
                    fp = f.g_fp(k)
                    
                    if ex and (ex - datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=10)))).total_seconds() < 172800:
                        is_exp = True
                    
                    uid_res = p_dd(k, mn, url, fp, pv, ex)
                    if uid_res is None:
                        sb_new += 1
                    
                    io.ca(md.H, md.rw(k, url, mn, pv, 1), tmp)

                with lx['stats']:
                    sts['tot'] += sb
                    sts['new'] += sb_new
                    sts['suc'] += 1
                    c_tot = sts['tot']
                    c_new = sts['new']
                    c_suc = sts['suc']
                
                el = time.perf_counter() - t_start
                
                # Get next index for sequential UI output
                with lx['idx']:
                    sts['idx'] += 1
                    c_idx = sts['idx']

                u.up({
                    'index': c_idx,
                    'wid': str(wid),
                    'nw': str(nw), # Number of workers
                    'successes': c_suc,
                    'failures': sts['fail'],
                    'total_bonuses': c_tot,
                    'total_new_bonuses': c_new,
                    'site_url': url,
                    'status_message': '✅',
                    'site_bonuses_gt_zero': sb,
                    'site_new_bonuses': sb_new,
                    'N': N,
                    'elapsed': el,
                    'is_expiring': is_exp,
                    'ip_score': ips
                })

            except Exception as e:
                with lx['stats']:
                    sts['fail'] += 1
                    c_fail = sts['fail']
                
                el = time.perf_counter() - t_start
                es = str(e)
                
                if isinstance(e, requests.exceptions.HTTPError):
                    ec = e.response.status_code
                    es = f"HTTP {ec}"
                elif "g_md" in es or "Missing MERCHANT" in es: ec = 201
                elif "Captcha" in es or "bot" in es.lower(): ec = 202
                elif "Failed to resolve" in es or "gaierror" in es: ec = 102
                elif "ReadTimeout" in es or "Timeout" in es: ec = 104
                elif "ConnectionRefused" in es: ec = 101
                elif "ConnectionError" in es: ec = 103
                elif "403" in es or "Cloudflare" in es: ec = 403
                elif "login" in es.lower(): ec = 304
                elif "NoneType" in es: ec = 302
                else: ec = 301
                
                if ec in [101, 102, 103, 104, 403]:
                    n.m_pb(p_ip)
                
                if ec in [201, 202, 302, 303]:
                    try:
                        os.makedirs('data/debug', exist_ok=True)
                        ts_slug = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
                        u_slug = url.replace('https://','').replace('/','_')
                        with open(f'data/debug/E{ec}_{ts_slug}_{u_slug}.html', 'w', encoding='utf-8') as f_debug:
                            f_debug.write(t if 't' in locals() else "No HTML captured")
                    except: pass
                
                io.err(f"E{ec}", url, es)
                h_sf(url, [u for u, p in ax])
                
                # Get next index for sequential UI output (Error case)
                with lx['idx']:
                    sts['idx'] += 1
                    c_idx = sts['idx']

                u.up({
                    'index': c_idx,
                    'successes': sts['suc'],
                    'failures': c_fail,
                    'total_bonuses': sts['tot'],
                    'site_url': url,
                    'status_message': f'E{ec}',
                    'site_bonuses_gt_zero': 0,
                    'N': N,
                    'elapsed': el,
                    'ip_score': ips,
                    'error_details': es
                })
    except Exception as e:
        print(f"WORKER FATAL: {e}")
        traceback.print_exc()

import traceback

def run_scraper():
    print("Initializing Database...")
    d.I()
    print("Database Initialized.")
    io.ci(md.H)
    print("Starting Web Server...")
    threading.Thread(target=w.start_server, daemon=True).start()
    print("Web Server Started.")
    
    sr = "--raw" in sys.argv or "-r" in sys.argv
    sm = "--shuffle" in sys.argv or "-s" in sys.argv
    
    try:
        print("Parsing Config...")
        us, ax = c.p(fs=sm)
        print(f"Loaded {len(us)} URLs and {len(ax)} credentials.")
        
        # Helper to select best credential for a URL
        def get_task_for_url(u, creds):
            # Check DB for preferred username
            row = d.Q("SELECT username FROM t WHERE url=?", (u,))
            saved_user = row[0][0] if row else None
            
            # Match with config credentials
            if saved_user:
                for user, pwd in creds:
                    if user == saved_user:
                        return (u, user, pwd)
            
            # Default to first credential
            return (u, creds[0][0], creds[0][1])

        # Generate tasks: 1 per URL
        tks = [get_task_for_url(url, ax) for url in us]
        
        # Retest Scheduler Logic
        try:
            r_res = d.Q("SELECT COUNT(*) FROM m")
            r_cnt = r_res[0][0] + 1 if r_res else 1
            if r_cnt % 5 == 0:
                p_us = [r[0] for r in d.Q("SELECT url FROM t WHERE status='purgatory'")]
                if p_us:
                    print(f"Adding {len(p_us)} purgatory sites for retest cycle {r_cnt}...")
                    tks += [get_task_for_url(url, ax) for url in p_us]
            
            if r_cnt % 125 == 0:
                pr_us = [r[0] for r in d.Q("SELECT url FROM t WHERE status='pruned'")]
                if pr_us:
                    print(f"Adding {len(pr_us)} pruned sites for retest cycle {r_cnt}...")
                    tks += [get_task_for_url(url, ax) for url in pr_us]
        except Exception as e:
            print(f"Scheduler error: {e}")

        N = len(tks)
        print(f"Total tasks to perform: {N}")
        if N == 0:
            print("No tasks to perform.")
            return

        sts = {'idx': 0, 'suc': 0, 'fail': 0, 'tot': 0, 'new': 0}
        lx = {'idx': threading.Lock(), 'stats': threading.Lock()}
        
        print("Checking IP Health...")
        ips, _ = nh.c_ih(c.IP_KEY, '127.0.0.1')
        print(f"IP Health Checked: {ips}")
        px = c.g_px()
        
        # Sync proxies to DB
        if px:
            print(f"Syncing {len(px)} proxies to DB...")
            for p_str in px:
                d.Q("INSERT OR IGNORE INTO proxy_health (proxy, status) VALUES (?, 'active')", (p_str,))

        nw = (len(px) + 1) if px else 1
        nw = max(1, min(nw, N))
        print(f"Starting {nw} workers...")
        
        cks = [tks[i::nw] for i in range(nw)]
        
        with cf.ThreadPoolExecutor(max_workers=nw) as ex:
            # Worker 0: Local (pxs=None), Worker 1+: Proxy (pxs=px)
            fts = [ex.submit(wrk, cks[i], i, sts, lx, N, ips, sr, px if i > 0 else None, ax, nw) for i in range(nw)]
            # Wait and check for exceptions
            for future in cf.as_completed(fts):
                try:
                    future.result()
                except Exception as exc:
                    print(f"Worker generated an exception: {exc}")
            
        print("All workers finished. Updating run metrics...")
        # Update run metrics
        d.Q("INSERT INTO m(timestamp, total_scraped, new_bonuses, errors) VALUES(CURRENT_TIMESTAMP, ?, ?, ?)", 
             (sts['tot'], sts['suc'], sts['fail']))
            
    except Exception as e:
        print(f"FATAL ERROR: {e}")
        traceback.print_exc()
        io.err("FATAL", "500", str(e))
    finally:
        print("Cleaning up and merging data...")
        if not os.path.exists('data/bonuses.csv'):
            io.ci(md.H)
            
        # Dynamic check for any tmp files in data/
        tmp_files = [f for f in os.listdir('data') if f.startswith('tmp_') and f.endswith('.csv')]
        for tmp_f in tmp_files:
            tmp = os.path.join('data', tmp_f)
            try:
                if os.path.exists(tmp):
                    with open(tmp, 'r', encoding='utf-8') as f_in:
                        reader = csv.DictReader(f_in)
                        for row in reader:
                            io.ca(md.H, row)
                    os.remove(tmp)
            except Exception as ex:
                print(f"Error merging {tmp}: {ex}")
        print("Data merge complete.")

if __name__ == "__main__":
    if "-h" in sys.argv or "--help" in sys.argv or "--manual" in sys.argv or "help" in sys.argv:
        try:
            from util.help import show_help
            show_help(verbose=("--manual" in sys.argv or "--man" in sys.argv))
        except ImportError:
            # Fallback if help module is missing
            print("Usage: python main.py [OPTIONS]")
            print("Options: -v [min|med|max], -r (raw), -s (shuffle)")
        sys.exit(0)

    u.VB = "min"
    if "-v" in sys.argv:
        idx = sys.argv.index("-v")
        if idx + 1 < len(sys.argv) and sys.argv[idx + 1] in ["min", "med", "max"]:
            u.VB = sys.argv[idx + 1]
        else:
            u.VB = "med"
    elif "--verbose" in sys.argv:
        idx = sys.argv.index("--verbose")
        if idx + 1 < len(sys.argv) and sys.argv[idx + 1] in ["min", "med", "max"]:
            u.VB = sys.argv[idx + 1]
        else:
            u.VB = "med"

    run_scraper()