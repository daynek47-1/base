import re,bisect,collections,datetime,config as c,threading,network_health as nh,requests,http.client,error_definitions as ed;from rich.console import Console
console=Console(highlight=False);DURS=collections.deque(maxlen=10);UI_LOCK=threading.Lock();VERBOSITY="min"
SYMBOL_MAP=[
 (0.0,"🟥"),(10.0,"🔴"),(20.0,"❤️"),
 (25.0,"🟧"),(35.0,"🟠"),(45.0,"🧡"),
 (50.0,"🟨"),(60.0,"🟡"),(70.0,"💛"),
 (75.0,"🟩"),(85.0,"🟢"),(95.0,"💚"),
 (100.0,"👑")
]
def get_rate_symbol(rate):
 idx=bisect.bisect_right(SYMBOL_MAP,(rate,"zzzz"))-1
 return SYMBOL_MAP[max(0,idx)][1]
def get_color(p):
 if p<50:r,g=255,int(255*(p/50))
 else:g,r=255,int(255*((100-p)/50))
 return f"#{r:02x}{g:02x}00"
def update(d):
 idx,suc,tot,url,msg,N=d['index'],d['successes'],d['total_bonuses'],d['site_url'].replace('https://','').replace('www.',''),d['status_message'],d.get('N',0)
 elapsed=d.get('elapsed',0);DURS.append(elapsed);avg_dur=sum(DURS)/len(DURS)if DURS else 0
 avg_delay=(c.MIN_DELAY+c.MAX_DELAY)/2;rem=N-idx
 est_sec=rem*(avg_dur+avg_delay);rem_td=datetime.timedelta(seconds=int(est_sec))
 fin_time=(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=10)))+rem_td).strftime("%H:%M")
 hrs,r=divmod(int(est_sec),3600);mins=r//60;dur_str=f"{hrs}h{mins}m"if hrs>0 else f"{mins}m"
 sr=(suc/idx*100)if idx>0 else 0
 s_sr=get_rate_symbol(sr);site_b=int(d.get("site_bonuses_gt_zero",0));c_var=get_color(sr)
 v_msg = ""
 if msg.startswith("✅"):txt,icon,sc="DONE","✅","green"
 else:
  m=re.search(r"E(\d+)",msg)
  if m:
   code=int(m.group(1))
   ei=ed.get_error_info(code)
   if VERBOSITY == "min":
    txt=f"E{code}"; icon,sc="⛔","red"
   elif VERBOSITY == "med":
    txt=f"E{code}: {ei['brief']}"; icon,sc="⛔","red"
   else: # max
    txt=f"E{code}: {ei['brief']}"; icon,sc="⛔","red"
    v_msg = f"\n  [dim italic]└─ {ei['verbose']}[/]"
    if d.get('error_details'):
     v_msg += f"\n  [dim]└─ Raw: {d.get('error_details')}[/]"
  else:
   txt="FAIL"; icon,sc="⛔","red"
 etc_str=f"[dim]{fin_time}/{dur_str}[/]"
 exp_ico="⏳" if d.get('is_expiring') else ""
 h_score = d.get('ip_score', 0); h_txt, h_col = nh.get_health_status(h_score)
 try: requests.post('http://localhost:8000/update', json=d, timeout=0.1)
 except: pass
 with UI_LOCK:
  console.print(f"[{h_col}]{h_txt}[/] {idx:03d} {s_sr} [bright_cyan]{site_b:03d}[/]/[dodger_blue1]{tot:03d}[/] [{c_var}]{int(sr):03d}%[/] {s_sr} [{sc}]{txt}[/] {icon} {etc_str} 🌐 [bright_white]{url}[/]{v_msg}")