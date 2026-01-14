import re,datetime as d,db,hashlib as h;from math import pow as p,log2 as l2,log10 as l0
from deduplication import is_fuzzy_match as fm
D=lambda n,e,t=.85:next((x for x in e if fm(n,x,t)),None)
F=lambda b:h.sha256(f"{b.get('name')}|{b.get('amount')}|{b.get('rollover')}|{b.get('minwithdraw')}|{b.get('maxwithdraw')}".encode()).hexdigest()
U=lambda:(r:=db.Q("SELECT u,SUM(pv)FROM b GROUP BY u"))and{x[0]:x[1]for x in r}or{}
def X(t):
 if not t:return
 z=d.timezone(d.timedelta(hours=10))
 for x in[r'\d{4}-\d{2}-\d{2}',r'\d{2}/\d{2}/\d{4}',r'\d{2}-\d{2}-\d{4}',r'\d{2}/\d{2}']:
  m=re.search(x,str(t))
  if m:
   s=m[0]
   try:
    if'-'in s and len(s)==10 and s[4]=='-':return d.datetime.strptime(s,"%Y-%m-%d").replace(tzinfo=z)
    if'/'in s:return d.datetime.strptime(s+(''if len(s)==10 else'/2026'),"%d/%m/%Y").replace(tzinfo=z)
    if'-'in s:return d.datetime.strptime(s,"%d-%m-%Y").replace(tzinfo=z)
   except:pass
V=lambda b:(v:=float(b.get('amount',0)))and max(0,(10*l2((float(b.get('maxwithdraw',0))or 3776)+1)*(1+.2*l0(v+1)))/(p(max(1,max(float(b.get('minwithdraw',0)),v*float(b.get('rollover',0)))/v),1.25)*(1+float(b.get('rollover',0))/20)))or 0
