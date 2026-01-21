import db as d,csv,pickle as p,datetime as dt
L=lambda u,l:(r:=d.Q("SELECT cookies,session_data,last_used_at FROM s WHERE username=? AND url=?",(u,l)))and{'ck':p.loads(r[0][0]),'data':p.loads(r[0][1]),'ts':r[0][2]}
S=lambda u,l,c,da:d.Q("REPLACE INTO s(username,url,cookies,session_data,last_used_at)VALUES(?,?,?,?,CURRENT_TIMESTAMP)",(u,l,p.dumps(c),p.dumps(da)))

def ci(h, p='data/bonuses.csv'):
    with open(p, 'w', newline='') as f:
        csv.DictWriter(f, h).writeheader()

def ca(h, r, p='data/bonuses.csv'):
    with open(p, 'a', newline='') as f:
        csv.DictWriter(f, h).writerow(r)

def err(lvl,src,msg):
 import sys
 import ui as u
 if u.VB == "max":
     print(f"[{lvl}] {src}: {msg}", file=sys.stderr)
 d.Q("INSERT INTO l(level,source,message)VALUES(?,?,?)",(lvl,src,msg))
