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
from shared_state import st

def h_ss(u, un):
    """Handle scrape success."""
    d.Q("UPDATE t SET status='active', failure_count=0, retest_count=0, username=? WHERE u=?", (un, u))

def h_sf(u, ac=None):
    """Handle scrape failure."""
    r = d.Q("SELECT status, failure_count, retest_count, alts_tried FROM t WHERE u=?", (u,))
    if not r: return
    st, fc, rc, at = r[0]
    at = json.loads(at) if at else []
    
    if st == 'active':
        nfc = fc + 1
        if nfc >= 5:
            d.Q("UPDATE t SET status='purgatory', failure_count=5 WHERE u=?", (u,))
        else:
            d.Q("UPDATE t SET failure_count=? WHERE u=?", (nfc, u))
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
            d.Q("UPDATE t SET status='pruned', retest_count=?, alts_tried=? WHERE u=?", (nrc, json.dumps(at), u))
        else:
            d.Q("UPDATE t SET retest_count=?, alts_tried=? WHERE u=?", (nrc, json.dumps(at), u))

def p_dd(b, mc, u, fp, pv, ex):
    """
    Handles deduplication logic.
    """
    # 1. Exact Fingerprint Match
    ex_rec = d.Q("SELECT uid, mirrors, verified FROM b WHERE fp=?", (fp,))
    if ex_rec:
        uid, mr, ver = ex_rec[0]
        if ver: return uid # Don't touch verified records
        
        if u not in str(mr):
            nmr = f"{mr},{u}"
            d.Q("UPDATE b SET mirrors=?, sl=CURRENT_TIMESTAMP WHERE uid=?", (nmr, uid))
        return uid

    # 2. Fuzzy Name Match
    ex_b = d.Q("SELECT name, uid, mirrors, verified FROM b WHERE mname=?", (mc,))
    ex_ns = [row[0] for row in ex_b if row[0]]
    
    fz_nm = f.i_fd(b.get('name'), ex_ns)
    
    if fz_nm:
        m_rec = next((row for row in ex_b if row[0] == fz_nm), None)
        if m_rec:
            uid, mr, ver = m_rec[1], m_rec[2], m_rec[3]
            if ver: return uid
            
            if u not in str(mr):
                nmr = f"{mr},{u}"
                d.Q("UPDATE b SET mirrors=?, sl=CURRENT_TIMESTAMP WHERE uid=?", (nmr, uid))
            return uid

    # 3. No Match - Insert New
    uid = f"{u}|{b.get('id')}"
    d.Q("REPLACE INTO b(uid,eid,u,v,pv,raw,exp,fp,mirrors,sl,mname,name)VALUES(?,?,?,?,?,?,?,?,?,CURRENT_TIMESTAMP,?,?)",
         (uid, b.get('id'), u, b.get('amount',0), pv, json.dumps(b), ex.isoformat() if ex else None, fp, u, mc, b.get('name')))
    return None

def wrk(tks, wid, sts, lx, N, ips, sr, pxs, ax, nw):
    # pxs is now ignored, we fetch live from engine
    p_ip = n.g_nhp(c.IP_KEY)
    if not p_ip:
        io.err("FATAL", "ProxyEngine", "Proxy pool exhausted. Pausing system.")
        st.p()
        return

    s = n.s(p_ip)
    tmp = f'data/tmp_{wid}.csv'
    io.ci(md.H, tmp)

    for url, l, pw in tks:
        if st.ist: break
        st.wfr()
        
        # Periodically re-check proxy health or if it was marked burned by another thread
        # For simplicity, we stick with one proxy per worker life for now
        # but we verify it's still active
        res_st = d.Q("SELECT status FROM proxy_health WHERE proxy=?", (p_ip,))
        if not res_st or res_st[0][0] != 'active':
            p_ip = n.g_nhp(c.IP_KEY)
            if not p_ip:
                st.p()
                return
            s = n.s(p_ip)

        with lx['idx']:
            sts['idx'] += 1
            c_idx = sts['idx']
        
        t_start = time.perf_counter()
        time.sleep(random.uniform(c.MIN_DELAY, c.MAX_DELAY))
        
        try:
            # Check current status
            r_st = d.Q("SELECT status FROM t WHERE u=?", (url,))
            curr_st = r_st[0][0] if r_st else 'active'

            t = n.g(s, url)
            mid, mn = p.g_md(t)
            ep = ap.g_au(url)
            d.Q("INSERT OR IGNORE INTO t(u,m)VALUES(?,?)", (url, mn))
            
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
                    if curr_st in ['purgatory', 'pruned']:
                        for alt_l, alt_p in ax:
                            if alt_l == l: continue
                            try:
                                ud = au.ln(s, ep, alt_l, alt_p, mid)
                                if ud:
                                    l = alt_l
                                    break
                            except: pass
                    if not ud: raise e
            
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

            B = r.get('data',{}).get('bonus',[]) + r.get('data',{}).get('promotions',[])
            sb = len(B)
            is_exp = False
            
            for b in B:
                k = md.nm(b)
                pv = f.c_pv(k)
                ex = f.e_ex(str(k.get('name','')) + str(k.get('claimcondition','')))
                fp = f.g_fp(k)
                
                if ex and (ex - datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=10)))).total_seconds() < 172800:
                    is_exp = True
                
                p_dd(k, mn, url, fp, pv, ex)
                
                io.ca(md.H, md.rw(k, url, mn, pv, 1), tmp)

            with lx['stats']:
                sts['tot'] += sb
                sts['suc'] += 1
                c_tot = sts['tot']
                c_suc = sts['suc']
            
            el = time.perf_counter() - t_start
            u.up({
                'index': c_idx,
                'wid': str(wid),
                'nw': str(nw), # Number of workers
                'successes': c_suc,
                'failures': sts['fail'],
                'total_bonuses': c_tot,
                'site_url': url,
                'status_message': '✅',
                'site_bonuses_gt_zero': sb,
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
                if ec == 403:
                    n.m_pb(p_ip)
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

if __name__ == "__main__":
    if "-h" in sys.argv or "--help" in sys.argv:
        print("Usage: python main.py [OPTIONS]")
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

    def run_scraper(app_instance=None):
        if app_instance:
            u.TUI_APP = app_instance
            
        d.I()
        io.ci(md.H)
        threading.Thread(target=w.start_server, daemon=True).start()
        
        sr = "--raw" in sys.argv or "-r" in sys.argv
        sm = "--shuffle" in sys.argv or "-s" in sys.argv
        
        try:
            us, ax = c.p(fs=sm)
            tks = [(url, l, pw) for l, pw in ax for url in us]
            
            # Retest Scheduler Logic
            try:
                r_cnt = d.Q("SELECT COUNT(*) FROM m")[0][0] + 1
                if r_cnt % 5 == 0:
                    p_us = [r[0] for r in d.Q("SELECT u FROM t WHERE status='purgatory'")]
                    if p_us:
                        print(f"Adding {len(p_us)} purgatory sites for retest cycle {r_cnt}...")
                        tks += [(url, l, pw) for l, pw in ax for url in p_us]
                
                if r_cnt % 125 == 0:
                    pr_us = [r[0] for r in d.Q("SELECT u FROM t WHERE status='pruned'")]
                    if pr_us:
                        print(f"Adding {len(pr_us)} pruned sites for retest cycle {r_cnt}...")
                        tks += [(url, l, pw) for l, pw in ax for url in pr_us]
            except Exception as e:
                print(f"Scheduler error: {e}")

            N = len(tks)
            if N == 0:
                print("No tasks to perform.")
                if app_instance: app_instance.exit()
                return

            sts = {'idx': 0, 'suc': 0, 'fail': 0, 'tot': 0}
            lx = {'idx': threading.Lock(), 'stats': threading.Lock()}
            
            ips, _ = nh.c_ih(c.IP_KEY, '127.0.0.1')
            px = c.g_px()
            nw = 2 if px else 1
            nw = min(nw, N)
            
            cks = [tks[i::nw] for i in range(nw)]
            
            with cf.ThreadPoolExecutor(max_workers=nw) as ex:
                fts = [ex.submit(wrk, cks[i], i, sts, lx, N, ips, sr, px, ax, nw) for i in range(nw)]
                cf.wait(fts)
                
            # Update run metrics
            d.Q("INSERT INTO m(ts, cnt, new, err) VALUES(CURRENT_TIMESTAMP, ?, ?, ?)", 
                 (sts['tot'], sts['suc'], sts['fail']))
                
            for i in range(nw):
                tmp = f'data/tmp_{i}.csv'
                if os.path.exists(tmp):
                    with open(tmp, 'r') as f_in:
                        reader = csv.DictReader(f_in)
                        for row in reader:
                            io.ca(md.H, row)
                    os.remove(tmp)
            
            if app_instance: app_instance.exit()
                    
        except Exception as e:
            io.err("FATAL", "500", str(e))
            if app_instance: app_instance.exit()

    if "--no-tui" in sys.argv:
        run_scraper(None)
    else:
        from tui import ConductorApp
        app = ConductorApp()
        # We need to run scraper in a thread, with a small delay for UI setup
        def delayed_start():
            time.sleep(1)
            run_scraper(app)
            
        threading.Thread(target=delayed_start, daemon=True).start()
        app.run()