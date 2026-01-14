import db,csv,pickle as p
L=lambda u,l:(r:=db.Q("SELECT ck,data,ts FROM s WHERE uid=? AND u=?",(u,l)))and{'ck':p.loads(r[0][0]),'data':p.loads(r[0][1]),'ts':r[0][2]}
S=lambda u,l,c,d:db.Q("REPLACE INTO s(uid,u,ck,data,ts)VALUES(?,?,?,?,CURRENT_TIMESTAMP)",(u,l,p.dumps(c),p.dumps(d)))
I=lambda h,f='data/bonuses.csv':csv.DictWriter(open(f,'w',newline=''),h).writeheader()
A=lambda h,r,f='data/bonuses.csv':csv.DictWriter(open(f,'a',newline=''),h).writerow(r)
E=lambda l,s,m:db.Q("INSERT INTO l(lvl,src,msg)VALUES(?,?,?)",(l,s,m))
