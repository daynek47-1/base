import re,datetime,db,hashlib;from math import pow,log2,log10
from deduplication import is_fuzzy_match

def is_fuzzy_duplicate(new_name, existing_names, threshold=0.85):
    """
    Checks if new_name is a fuzzy duplicate of any name in existing_names.
    Returns the matching existing name if found, else None.
    """
    for name in existing_names:
        if is_fuzzy_match(new_name, name, threshold):
            return name
    return None

def gen_fp(b):
 s=f"{b.get('name')}|{b.get('amount')}|{b.get('rollover')}|{b.get('minwithdraw')}|{b.get('maxwithdraw')}"
 return hashlib.sha256(s.encode()).hexdigest()
def get_url_priority():
 try:
  res=db.Q("SELECT u, SUM(pv) FROM b GROUP BY u")
  return {r[0]: r[1] for r in res}
 except: return {}
def extract_expiry(text):
 if not text:return None
 text=str(text)
 # YYYY-MM-DD or DD/MM/YYYY or DD/MM
 p=[r'\d{4}-\d{2}-\d{2}',r'\d{2}/\d{2}/\d{4}',r'\d{2}-\d{2}-\d{4}',r'\d{2}/\d{2}']
 for pat in p:
  m=re.search(pat,text)
  if m:
   s=m.group()
   try:
    if '-' in s and len(s)==10:return datetime.datetime.strptime(s,"%Y-%m-%d").replace(tzinfo=datetime.timezone(datetime.timedelta(hours=10)))
    if '/' in s:
     if len(s)==10:return datetime.datetime.strptime(s,"%d/%m/%Y").replace(tzinfo=datetime.timezone(datetime.timedelta(hours=10)))
     if len(s)==5:return datetime.datetime.strptime(s+"/2026","%d/%m/%Y").replace(tzinfo=datetime.timezone(datetime.timedelta(hours=10)))
    if '-' in s and len(s)==10:return datetime.datetime.strptime(s,"%d-%m-%Y").replace(tzinfo=datetime.timezone(datetime.timedelta(hours=10)))
   except:pass
 return None
calc=lambda b:((v:=float(b.get('amount',0))),max(0,(10*log2((float(b.get('maxwithdraw',0))if float(b.get('maxwithdraw',0))>0 else 3776)+1)*(1+.2*log10(v+1)))/(pow(max(1,max(float(b.get('minwithdraw',0)),v*float(b.get('rollover',0)))/v),1.25)*(1+float(b.get('rollover',0))/20))))[1]if float(b.get('amount',0))>0 else 0
