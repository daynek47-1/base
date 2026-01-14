import network as n,parser as p,auth as a,api,models as m,io_manager as io,config as c,filter as f,db,json,time,random,ui,csv,datetime,threading,concurrent.futures,os,network_health as nh,web_server,requests,shutil,sys
from shared_state import state

def process_bonus_deduplication(bonus, merchant_name, site_url, fp, pv, ex):
    """
    Handles deduplication logic including exact fingerprint match and fuzzy name matching.
    Returns existing uid if merged, None if new.
    """
    # 1. Exact Fingerprint Match
    existing = db.Q("SELECT uid, mirrors FROM b WHERE fp=?", (fp,))
    if existing:
        uid, mirrors = existing[0]
        if site_url not in str(mirrors):
            new_mirrors = f"{mirrors},{site_url}"
            db.Q("UPDATE b SET mirrors=?, sl=CURRENT_TIMESTAMP WHERE uid=?", (new_mirrors, uid))
        return uid

    # 2. Fuzzy Name Match (scoped to merchant)
    # Fetch all existing bonus names for this merchant to compare against
    # We select name, uid, mirrors. 
    # Note: This query might be heavy if a merchant has thousands of bonuses. 
    # Optimization: Select only active/recent bonuses if needed.
    existing_bonuses = db.Q("SELECT name, uid, mirrors FROM b WHERE mname=?", (merchant_name,))
    existing_names = [row[0] for row in existing_bonuses if row[0]]
    
    fuzzy_match_name = f.is_fuzzy_duplicate(bonus.get('name'), existing_names)
    
    if fuzzy_match_name:
        # Find the record for this name
        # In case of duplicates (shouldn't happen with unique constraint, but safe to filter)
        match_record = next((row for row in existing_bonuses if row[0] == fuzzy_match_name), None)
        if match_record:
            uid, mirrors = match_record[1], match_record[2]
            if site_url not in str(mirrors):
                new_mirrors = f"{mirrors},{site_url}"
                db.Q("UPDATE b SET mirrors=?, sl=CURRENT_TIMESTAMP WHERE uid=?", (new_mirrors, uid))
            return uid

    # 3. No Match - Insert New
    uid = f"{site_url}|{bonus.get('id')}"
    db.Q("REPLACE INTO b(uid,eid,u,v,pv,raw,exp,fp,mirrors,sl,mname,name)VALUES(?,?,?,?,?,?,?,?,?,CURRENT_TIMESTAMP,?,?)",
         (uid, bonus.get('id'), site_url, bonus.get('amount',0), pv, json.dumps(bonus), ex.isoformat() if ex else None, fp, site_url, merchant_name, bonus.get('name')))
    return None

def worker(tasks, worker_id, stats, locks, N, ip_score, save_raw):
 s=n.S();tmp_path=f'data/tmp_{worker_id}.csv';io.CSV_INIT(m.H,tmp_path)
 for u,l,pw in tasks:
  if state.is_stopped: break
  state.wait_for_resume()
  with locks['idx']:stats['idx']+=1;curr_idx=stats['idx']
  t_start=time.perf_counter();time.sleep(random.uniform(c.MIN_DELAY,c.MAX_DELAY))
  try:
   t=n.G(s,u);mid,mn=p.get_merchant_details(t);ep=api.get_api_url(u);db.Q("INSERT OR IGNORE INTO t(u,m)VALUES(?,?)",(u,mn))
   cached=io.L(l,u);ud=None
   if cached:
    try:
     ts=datetime.datetime.fromisoformat(cached['ts']).replace(tzinfo=datetime.timezone.utc)
     if (datetime.datetime.now(datetime.timezone.utc)-ts).total_seconds()<21600:
      s.cookies.update(cached['ck']);ud=cached['data']
    except:pass
   if not ud:
    ud=a.login(s,ep,l,pw,mid);io.S(l,u,s.cookies,ud)
   try:
    r=api.fetch_data(s,ep,mid,ud.get('token'),ud.get('id'))
   except: # Session might be stale despite TTL
    ud=a.login(s,ep,l,pw,mid);io.S(l,u,s.cookies,ud)
    r=api.fetch_data(s,ep,mid,ud.get('token'),ud.get('id'))
   
   if save_raw:
    try:
     os.makedirs('data/raw_responses', exist_ok=True)
     ts_slug = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
     u_slug = u.replace('https://','').replace('/','_')
     with open(f'data/raw_responses/{ts_slug}_{u_slug}.json', 'w', encoding='utf-8') as f_raw:
      json.dump(r, f_raw, indent=2)
    except: pass

   B=r.get('data',{}).get('bonus',[])+r.get('data',{}).get('promotions',[])
   site_b=len(B);is_exp=False
   for b in B:
    k=m.norm(b);pv=f.calc(k);ex=f.extract_expiry(str(k.get('name',''))+str(k.get('claimcondition','')));fp=f.gen_fp(k)
    if ex and (ex-datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=10)))).total_seconds()<172800:is_exp=True
    
    # Refactored Deduplication Logic
    process_bonus_deduplication(k, mn, u, fp, pv, ex)
    
    io.CSV_APPEND(m.H,m.row(k,u,mn,pv,1),tmp_path)
   with locks['stats']:stats['tot']+=site_b;stats['suc']+=1;curr_tot=stats['tot'];curr_suc=stats['suc']
   el=time.perf_counter()-t_start;ui.update({'index':curr_idx,'successes':curr_suc,'failures':stats['fail'],'total_bonuses':curr_tot,'site_url':u,'status_message':'✅','site_bonuses_gt_zero':site_b,'N':N,'elapsed':el,'is_expiring':is_exp,'ip_score':ip_score})
  except Exception as e:
   with locks['stats']:stats['fail']+=1;curr_fail=stats['fail']
   el=time.perf_counter()-t_start;es=str(e)
   # Map to the requested ERROR_DEFINITIONS logic
   if isinstance(e, requests.exceptions.HTTPError):
    ec=e.response.status_code; es=f"HTTP {ec}"
   elif "get_merchant_details" in es or "Missing MERCHANT" in es: ec=201
   elif "Captcha" in es or "bot" in es.lower(): ec=202
   elif "Failed to resolve" in es or "gaierror" in es: ec=102
   elif "ReadTimeout" in es or "Timeout" in es: ec=104
   elif "ConnectionRefused" in es: ec=101
   elif "ConnectionError" in es: ec=103
   elif "403" in es or "Cloudflare" in es: ec=403
   elif "login" in es.lower(): ec=304
   elif "NoneType" in es: ec=302
   else: ec=301
   
   # Snapshotting for Debugging (Parsing/Logic Errors)
   if ec in [201, 202, 302, 303]:
    try:
     os.makedirs('data/debug', exist_ok=True)
     ts_slug = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
     u_slug = u.replace('https://','').replace('/','_')
     with open(f'data/debug/E{ec}_{ts_slug}_{u_slug}.html', 'w', encoding='utf-8') as f_debug:
      f_debug.write(t if 't' in locals() else "No HTML captured")
    except: pass
    
   # DB Logging
   io.ERR(f"E{ec}", u, es)
   
   ui.update({'index':curr_idx,'successes':stats['suc'],'failures':curr_fail,'total_bonuses':stats['tot'],'site_url':u,'status_message':f'E{ec}','site_bonuses_gt_zero':0,'N':N,'elapsed':el,'ip_score':ip_score,'error_details':es})

if __name__=="__main__":
 if "-h" in sys.argv or "--help" in sys.argv:
  print("Usage: python main.py [OPTIONS]")
  print("\nOptions:")
  print("  -v, --verbose [LEVEL]  Set verbosity level: min, med, max (default: min).")
  print("                         If flag is used without level, defaults to med.")
  print("  -r, --raw              Save full raw API responses to data/raw_responses/.")
  print("  -s, --shuffle          Force random execution order (overrides priority).")
  print("  -h, --help             Show this help message and exit.")
  print("\nUtilities:")
  print("  search.py              Global bonus search engine.")
  print("  discover.py            URL discovery crawler (finds NEW sites).")
  sys.exit(0)

 ui.VERBOSITY = "min"
 if "-v" in sys.argv:
  idx = sys.argv.index("-v")
  if idx + 1 < len(sys.argv) and sys.argv[idx + 1] in ["min", "med", "max"]:
   ui.VERBOSITY = sys.argv[idx + 1]
  else:
   ui.VERBOSITY = "med"
 elif "--verbose" in sys.argv:
  idx = sys.argv.index("--verbose")
  if idx + 1 < len(sys.argv) and sys.argv[idx + 1] in ["min", "med", "max"]:
   ui.VERBOSITY = sys.argv[idx + 1]
  else:
   ui.VERBOSITY = "med"
 db.I();io.CSV_INIT(m.H)
 threading.Thread(target=web_server.start_server, daemon=True).start()
 save_raw = "--raw" in sys.argv or "-r" in sys.argv
 shuffle_mode = "--shuffle" in sys.argv or "-s" in sys.argv
 try:
  us,ax=c.parse(force_shuffle=shuffle_mode);all_tasks=[(u,l,pw)for l,pw in ax for u in us];N=len(all_tasks)
  stats={'idx':0,'suc':0,'fail':0,'tot':0};locks={'idx':threading.Lock(),'stats':threading.Lock()}
  ip_score, _ = nh.check_ip_health(c.IP_KEY)
  proxies = c.get_proxies()
  num_workers = 10 if proxies else 1
  num_workers = min(num_workers, N)
  chunks=[all_tasks[i::num_workers]for i in range(num_workers)]
  with concurrent.futures.ThreadPoolExecutor(max_workers=num_workers)as executor:
   futures=[executor.submit(worker,chunks[i],i,stats,locks,N,ip_score,save_raw)for i in range(num_workers)]
   concurrent.futures.wait(futures)
  # Merge
  for i in range(num_workers):
   tmp=f'data/tmp_{i}.csv'
   if os.path.exists(tmp):
    with open(tmp,'r')as f_in:
     reader=csv.DictReader(f_in)
     for row in reader:io.CSV_APPEND(m.H,row)
    os.remove(tmp)
 except Exception as e:io.ERR("FATAL","500",str(e))