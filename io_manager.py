import db,csv,pickle as p;L=lambda u,l:(r:=db.Q("SELECT ck FROM s WHERE uid=? AND u=?",(u,l)))and p.loads(r[0][0])
S=lambda u,l,c:db.Q("REPLACE INTO s(uid,u,ck)VALUES(?,?,?)",(u,l,p.dumps(c)))
CSV=lambda h:(f:=open('bonuses.csv','w',newline=''),csv.DictWriter(f,h),f)
ERR=lambda l,s,m:db.Q("INSERT INTO l(lvl,src,msg)VALUES(?,?,?)",(l,s,m))