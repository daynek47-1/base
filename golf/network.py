import requests as r,config as c,cloudscraper as C,re,base64 as b,json as j
S=lambda:(s:=C.create_scraper(),s.headers.update({'User-Agent':c.UA}),s)[2]
R=lambda s,h:None if'<title>Redirecting'not in h or'parklogic'not in h else((m:=re.search(r'"(ey[A-Za-z0-9+/=]{50,})"',h))and(p:=j.loads(b.b64decode(m[1])),p['parameters'].update({'adBlockingDetected':0,'timezoneBrowser':'Australia/Sydney','webdriver':0,'gpu':None}),x:=s.post('https://router.parklogic.com/',data=j.dumps(p),timeout=c.TO),x.text if x.text[:4]=='http'else None)[-1])
G=lambda s,u:(x:=s.get(u,timeout=c.TO),x.raise_for_status(),(r:=R(s,x.text))and(y:=s.get(r,timeout=c.TO),y.raise_for_status(),y.text)[2]or x.text)[2]
P=lambda s,u,d:(x:=s.post(u,data=d,timeout=c.TO),x.raise_for_status(),x.json())[2]
