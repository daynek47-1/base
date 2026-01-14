import requests as r,time as t,os,json as j
H='data/ip_health.json'
def C(k):
 if os.path.exists(H)and(c:=j.load(open(H)))and t.time()-c['ts']<3600:return c['score'],c['ip']
 if not k or k=='YOUR_KEY_HERE':return 0,"Unknown"
 try:x=r.get('https://api.abuseipdb.com/api/v2/check',headers={'Accept':'application/json','Key':k},params={'maxAgeInDays':'90'},timeout=10).json();s,i=x['data']['abuseConfidenceScore'],x['data']['ipAddress'];j.dump({'ts':t.time(),'score':s,'ip':i},open(H,'w'));return s,i
 except:return-1,"Error"
S=lambda s:("⚪","white")if s<0 else("🟢","bright_green")if s==0 else("🟡","yellow")if s<25 else("🟠","orange3")if s<75 else("🔴","bright_red")
