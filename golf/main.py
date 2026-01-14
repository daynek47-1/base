import network as n,parser as p,auth as a,api,models as m,io_manager as io,config as c,filter as f,db,json as j,time,random as r,ui,csv,datetime as d,threading as t,concurrent.futures as cf,os,network_health as nh,web_server as ws,requests as rq,sys
def D(b,M,u,F,P,E):
 if(x:=db.Q("SELECT uid,mirrors FROM b WHERE fp=?",(F,))):U,R=x[0];db.Q("UPDATE b SET mirrors=?,sl=CURRENT_TIMESTAMP WHERE uid=?",(R+','+u,U))if u not in str(R)else 0;return U
 if(y:=db.Q("SELECT name,uid,mirrors FROM b WHERE mname=?",(M,)))and(z:=f.D(b.get('name'),[r[0]for r in y if r[0]])):w=next((r for r in y if r[0]==z),None);w and db.Q("UPDATE b SET mirrors=?,sl=CURRENT_TIMESTAMP WHERE uid=?",(w[2]+','+u,w[1]))if u not in str(w[2])else 0;return w[1]if w else None
 U=f"{u}|{b.get('id')}";db.Q("REPLACE INTO b(uid,eid,u,v,pv,raw,exp,fp,mirrors,sl,mname,name)VALUES(?,?,?,?,?,?,?,?,?,CURRENT_TIMESTAMP,?,?)",(U,b.get('id'),u,b.get('amount',0),P,j.dumps(b),E.isoformat()if E else None,F,u,M,b.get('name')))
def W(T,I,S,L,N,H,R):
 s=n.S();io.I(m.H,f'data/tmp_{I}.csv');z=d.timezone(d.timedelta(hours=10))
 for u,l,w in T:
  with L['i']:S['i']+=1;X=S['i']
  t0=time.perf_counter();time.sleep(r.uniform(c.MD,c.XD))
  try:
   h=n.G(s,u);M,N_=p.M(h);E=api.U(u);db.Q("INSERT OR IGNORE INTO t(u,m)VALUES(?,?)",(u,N_));C=io.L(l,u);U=None
   if C:
    try:ts=d.datetime.fromisoformat(C['ts']).replace(tzinfo=d.timezone.utc);(d.datetime.now(d.timezone.utc)-ts).total_seconds()<21600 and(s.cookies.update(C['ck']),U:=C['data'])
    except:pass
   U or(U:=a.login(s,E,l,w,M),io.S(l,u,s.cookies,U))
   try:Q=api.F(s,E,M,U.get('token'),U.get('id'))
   except:U=a.login(s,E,l,w,M);io.S(l,u,s.cookies,U);Q=api.F(s,E,M,U.get('token'),U.get('id'))
   R and(os.makedirs('data/raw_responses',exist_ok=1),open(f"data/raw_responses/{d.datetime.now().strftime('%Y%m%d_%H%M%S')}_{u.replace('https://','').replace('/','_')}.json",'w').write(j.dumps(Q,indent=2)))
   B=Q.get('data',{}).get('bonus',[])+Q.get('data',{}).get('promotions',[]);Z=len(B);Y=0
   for b in B:k=m.N(b);P=f.V(k);x=f.X(str(k.get('name',''))+str(k.get('claimcondition','')));F=f.F(k);x and(x-d.datetime.now(z)).total_seconds()<172800 and(Y:=1);D(k,N_,u,F,P,x);io.A(m.H,m.R(k,u,N_,P,1),f'data/tmp_{I}.csv')
   with L['s']:S['t']+=Z;S['s']+=1
   ui.U({'index':X,'successes':S['s'],'failures':S['f'],'total_bonuses':S['t'],'site_url':u,'status_message':'✅','site_bonuses_gt_zero':Z,'N':N,'elapsed':time.perf_counter()-t0,'is_expiring':Y,'ip_score':H})
  except Exception as e:
   with L['s']:S['f']+=1
   es=str(e);ec=e.response.status_code if isinstance(e,rq.exceptions.HTTPError)else 201 if"MERCHANT"in es else 202 if"Captcha"in es else 102 if"gaierror"in es else 104 if"Timeout"in es else 101 if"Refused"in es else 103 if"Connection"in es else 403 if"403"in es else 304 if"login"in es.lower()else 302 if"None"in es else 301
   ec in[201,202,302]and(os.makedirs('data/debug',exist_ok=1),open(f"data/debug/E{ec}_{d.datetime.now().strftime('%Y%m%d_%H%M%S')}_{u.replace('https://','').replace('/','_')}.html",'w').write(h if'h'in dir()else""))
   io.E(f"E{ec}",u,es);ui.U({'index':X,'successes':S['s'],'failures':S['f'],'total_bonuses':S['t'],'site_url':u,'status_message':f'E{ec}','site_bonuses_gt_zero':0,'N':N,'elapsed':time.perf_counter()-t0,'ip_score':H,'error_details':es})
if __name__=="__main__":
 "-h"in sys.argv and(print("Usage: python main.py [-v min|med|max] [-r] [-s]"),sys.exit(0))
 ui.V="med"if"-v"in sys.argv and(i:=sys.argv.index("-v"))+1<len(sys.argv)and sys.argv[i+1]in["min","med","max"]and(ui.V:=sys.argv[i+1])else"min"
 db.I();io.I(m.H);t.Thread(target=ws.start_server,daemon=1).start();R="-r"in sys.argv;F="-s"in sys.argv
 try:
  U,A=c.parse(F);T=[(u,l,p)for l,p in A for u in U];N=len(T);S={'i':0,'s':0,'f':0,'t':0};L={'i':t.Lock(),'s':t.Lock()};H,_=nh.C(c.IK);P=c.P();W_=min(10 if P else 1,N);K=[T[i::W_]for i in range(W_)]
  with cf.ThreadPoolExecutor(max_workers=W_)as x:[x.submit(W,K[i],i,S,L,N,H,R)for i in range(W_)];cf.wait(x._threads)
  for i in range(W_):(f:=f'data/tmp_{i}.csv')and os.path.exists(f)and[io.A(m.H,r)for r in csv.DictReader(open(f))]and os.remove(f)
 except Exception as e:io.E("FATAL","500",str(e))
