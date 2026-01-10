import network as n,parser as p,auth as a,api,models as m,io_manager as io,config as c,filter as f,db,json,time,random,ui,csv
if __name__=="__main__":
 db.I()
 try:
  us,ax=c.parse();s=n.S();idx=suc=fail=tot=0
  with open('bonuses.csv','w',newline='',encoding='utf-8')as f_csv:csv.DictWriter(f_csv,m.H).writeheader()
  for l,pw in ax:
   for u in us:
    idx+=1;time.sleep(random.uniform(c.MIN_DELAY,c.MAX_DELAY))
    try:
     t=n.G(s,u);mid,mn=p.get_merchant_details(t);ep=api.get_api_url(u);db.Q("INSERT OR IGNORE INTO t(u,m)VALUES(?,?)",(u,mn))
     if(ck:=io.L(l,u)):s.cookies.update(ck)
     ud=a.login(s,ep,l,pw,mid);r=api.fetch_data(s,ep,mid,ud.get('token'),ud.get('id'))
     io.S(l,u,s.cookies);B=r.get('data',{}).get('bonus',[])+r.get('data',{}).get('promotions',[])
     site_b=len(B);tot+=site_b;suc+=1
     for b in B:
      k=m.norm(b);pv=f.calc(k);db.Q("REPLACE INTO b(uid,eid,u,v,pv,raw,sl)VALUES(?,?,?,?,?,?,CURRENT_TIMESTAMP)",(f"{u}|{b.get('id')}",b.get('id'),u,k.get('amount',0),pv,json.dumps(b)))
      with open('bonuses.csv','a',newline='',encoding='utf-8')as f_csv:csv.DictWriter(f_csv,m.H).writerow(m.row(k,u,mn,pv,1))
     ui.update({'index':idx,'successes':suc,'failures':fail,'total_bonuses':tot,'site_url':u,'status_message':'✅','site_bonuses_gt_zero':site_b})
    except ValueError as ve:
     fail+=1;io.ERR("ERR","BLOCKED",f"{u}:{ve}");ui.update({'index':idx,'successes':suc,'failures':fail,'total_bonuses':tot,'site_url':u,'status_message':'⛔ BLK','site_bonuses_gt_zero':0})
    except Exception as e:
     fail+=1;err_code="101"if"Conn"in str(e)else"301"
     io.ERR("ERR",err_code,f"{u}:{e}")
     ui.update({'index':idx,'successes':suc,'failures':fail,'total_bonuses':tot,'site_url':u,'status_message':f'E{err_code}','site_bonuses_gt_zero':0})
 except Exception as e:io.ERR("FATAL","500",str(e))
