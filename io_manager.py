import db as d,csv,pickle as p,datetime as dt
L=lambda u,l:(r:=d.Q("SELECT ck,data,ts FROM s WHERE uid=? AND u=?",(u,l)))and{'ck':p.loads(r[0][0]),'data':p.loads(r[0][1]),'ts':r[0][2]}
S=lambda u,l,c,da:d.Q("REPLACE INTO s(uid,u,ck,data,ts)VALUES(?,?,?,?,CURRENT_TIMESTAMP)",(u,l,p.dumps(c),p.dumps(da)))
ci=lambda h,p='data/bonuses.csv':csv.DictWriter(open(p,'w',newline=''),h).writeheader()
ca=lambda h,r,p='data/bonuses.csv':csv.DictWriter(open(p,'a',newline=''),h).writerow(r)
def err(lvl,src,msg):
 d.Q("INSERT INTO l(lvl,src,msg)VALUES(?,?,?)",(lvl,src,msg))
