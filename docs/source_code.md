# Source Bundle

## TOC
- [api.py](#apipy)
- [auth.py](#authpy)
- [config.py](#configpy)
- [db.py](#dbpy)
- [filter.py](#filterpy)
- [io_manager.py](#io_managerpy)
- [main.py](#mainpy)
- [models.py](#modelspy)
- [network.py](#networkpy)
- [parser.py](#parserpy)

---

## api.py
```python
import network as n;get_api_url=lambda u:f"{u.rstrip('/')}/api/v1/index.php";fetch_data=lambda s,u,m,t,a:n.P(s,u,{"module":"/users/syncData","merchantId":m,"accessToken":t,"accessId":a})

```

## auth.py
```python
import network as n,os,pickle as pk
def login(s,u,l,p,m):
 f=f'st/{l}.p'
 if os.path.exists(f):
  d,c=pk.load(open(f,'rb'))
  s.cookies.update(c);return d
 r=n.P(s,u,{"module":"/users/login","mobile":l,"password":p,"merchantId":m})
 if'data'in r:os.makedirs('st',exist_ok=1);pk.dump((r['data'],s.cookies),open(f,'wb'))
 return r.get('data',{})

```

## config.py
```python
from urllib3 import disable_warnings as d;import configparser as p;d();C=p.ConfigParser();C.read('config.ini');UA='5.0';TO=15;V=0;parse=lambda:([l.strip()for l in open('urls.txt')if l.strip()],[(C[s]['u'],C[s]['p'])for s in C.sections()if s.startswith('U')])

```

## db.py
```python
import sqlite3 as s;C=lambda:s.connect('base.db')
def I():
 with C()as c:c.executescript("CREATE TABLE IF NOT EXISTS t(u TEXT PRIMARY KEY,m,p,g,a INT DEFAULT 1,ts DATETIME);CREATE TABLE IF NOT EXISTS b(uid TEXT PRIMARY KEY,eid,u,v REAL,pv REAL,w REAL,c REAL,t,raw,h,s1 DATETIME DEFAULT CURRENT_TIMESTAMP,sl DATETIME);CREATE TABLE IF NOT EXISTS s(uid,u,ck BLOB,ua,ip,ok INT DEFAULT 1,PRIMARY KEY(uid,u));CREATE TABLE IF NOT EXISTS m(rid,ts DATETIME DEFAULT CURRENT_TIMESTAMP,dur REAL,cnt INT,new INT,spv REAL,err INT);CREATE TABLE IF NOT EXISTS l(id INTEGER PRIMARY KEY,ts DATETIME DEFAULT CURRENT_TIMESTAMP,lvl,src,msg)")
Q=lambda q,a=():(x:=C(),c:=x.cursor(),c.execute(q,a),x.commit(),c.fetchall())[4]
```

## filter.py
```python
from math import pow,log2,log10;calc=lambda b:((v:=float(b.get('amount',0))),max(0,(10*log2((float(b.get('maxwithdraw',0))if float(b.get('maxwithdraw',0))>0 else 3776)+1)*(1+.2*log10(v+1)))/(pow(max(1,max(float(b.get('minwithdraw',0)),v*float(b.get('rollover',0)))/v),1.25)*(1+float(b.get('rollover',0))/20))))[1]if float(b.get('amount',0))>0 else 0

```

## io_manager.py
```python
import db,csv,pickle as p;L=lambda u,l:(r:=db.Q("SELECT ck FROM s WHERE uid=? AND u=?",(u,l)))and p.loads(r[0][0])
S=lambda u,l,c:db.Q("REPLACE INTO s(uid,u,ck)VALUES(?,?,?)",(u,l,p.dumps(c)))
CSV=lambda h:(f:=open('bonuses.csv','w',newline=''),csv.DictWriter(f,h),f)
ERR=lambda l,s,m:db.Q("INSERT INTO l(lvl,src,msg)VALUES(?,?,?)",(l,s,m))
```

## main.py
```python
import network as n,parser as p,auth as a,api,models as m,io_manager as io,config as c,filter as f,db,json;from tqdm import tqdm
if __name__=="__main__":
 db.I()
 try:
  us,ax=c.parse();s=n.S()
  for l,pw in ax:
   for u in tqdm(us,desc=l):
    try:
     t=n.G(s,u);mid,mn=p.get_merchant_details(t);ep=api.get_api_url(u);db.Q("INSERT OR IGNORE INTO t(u,m)VALUES(?,?)",(u,mn))
     if(ck:=io.L(l,u)):s.cookies.update(ck)
     ud=a.login(s,ep,l,pw,mid);r=api.fetch_data(s,ep,mid,ud.get('token'),ud.get('id'))
     io.S(l,u,s.cookies);B=r.get('data',{}).get('bonus',[])+r.get('data',{}).get('promotions',[])
     for b in B:k=m.norm(b);db.Q("REPLACE INTO b(uid,eid,u,v,pv,raw,sl)VALUES(?,?,?,?,?,?,CURRENT_TIMESTAMP)",(f"{u}|{b.get('id')}",b.get('id'),u,k.get('amount',0),f.calc(k),json.dumps(b)))
    except Exception as e:io.ERR("ERR","101"if"Conn"in str(e)else"301",f"{u}:{e}")
 except Exception as e:io.ERR("FATAL","500",str(e))

```

## models.py
```python
H="url,mname,id,name,transactiontype,bonusfixed,amount,minwithdraw,maxwithdraw,rollover,balance,claimconfig,claimcondition,bonus,bonusrandom,reset,mintopup,maxtopup,referlink,perceived_value,is_new".split(',');norm=lambda b:{k.lower():v for k,v in b.items()};row=lambda b,u,m,p,n:{**{k:b.get(k,b.get(k.upper(),''))for k in H[:-2]},'url':u,'mname':m,'perceived_value':p,'is_new':n}
```

## network.py
```python
import requests as r,config as c;S=lambda:(s:=r.Session(),s.headers.update({'User-Agent':c.UA}),s)[2];G=lambda s,u:s.get(u,verify=c.V,timeout=c.TO).text;P=lambda s,u,d:s.post(u,json=d,verify=c.V).json()

```

## parser.py
```python
e=lambda t,v:t.split(f'var {v} = ')[1].split(';')[0].strip('" ');get_merchant_details=lambda t:(e(t,'MERCHANTID'),e(t,'MERCHANTNAME'))

```

