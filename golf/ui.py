import re,bisect as b,collections as c,datetime as d,threading as t,requests as r,config,network_health as n,error_definitions as e;from rich.console import Console
O=Console(highlight=0);D=c.deque(maxlen=10);L=t.Lock();V="min"
M=[(0,"🟥"),(10,"🔴"),(20,"❤️"),(25,"🟧"),(35,"🟠"),(45,"🧡"),(50,"🟨"),(60,"🟡"),(70,"💛"),(75,"🟩"),(85,"🟢"),(95,"💚"),(100,"👑")]
Y=lambda r:M[max(0,b.bisect_right(M,(r,"z"))-1)][1]
C=lambda p:f"#{255:02x}{int(255*p/50):02x}00"if p<50 else f"#{int(255*(100-p)/50):02x}{255:02x}00"
def U(x):
 i,s,T,u,m,N=x['index'],x['successes'],x['total_bonuses'],x['site_url'].replace('https://','').replace('www.',''),x['status_message'],x.get('N',0);D.append(x.get('elapsed',0));a=sum(D)/len(D)if D else 0;R=N-i;E=R*(a+(config.MD+config.XD)/2);z=d.timezone(d.timedelta(hours=10));f=(d.datetime.now(z)+d.timedelta(seconds=int(E))).strftime("%H:%M");h,r=divmod(int(E),3600);S=s/i*100 if i else 0;y=Y(S);B=int(x.get("site_bonuses_gt_zero",0));v=""
 if"✅"in m:t,I,c="DONE","✅","green"
 else:
  w=re.search(r"E(\d+)",m)
  if w:q=int(w[1]);g=e.G(q);t,I,c=f"E{q}","⛔","red";v=f"\n  [dim]└─ {g[1]}[/]"if V=="max"else""
  else:t,I,c="FAIL","⛔","red"
 try:r.post('http://localhost:8000/update',json=x,timeout=.1)
 except:pass
 with L:O.print(f"[{n.S(x.get('ip_score',0))[1]}]{n.S(x.get('ip_score',0))[0]}[/] {i:03d} {y} [bright_cyan]{B:03d}[/]/[dodger_blue1]{T:03d}[/] [{C(S)}]{int(S):03d}%[/] {y} [{c}]{t}[/] {I} [dim]{f}/{h}h{r//60}m[/] 🌐 [bright_white]{u}[/]{v}")
