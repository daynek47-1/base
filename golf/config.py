from urllib3 import disable_warnings as d;import configparser as p,random as r,os
d();C=p.ConfigParser();C.read('in/config.ini')
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
TO=15;V=0;MD=C.getint('SETTINGS','min_delay',fallback=1);XD=C.getint('SETTINGS','max_delay',fallback=3);IK=C.get('SETTINGS','abuseipdb_key',fallback=None)
P=lambda:(l:=[x.strip()for x in open('in/proxies.txt')]if os.path.exists('in/proxies.txt')else[])
def parse(f=0):
 import filter;u=[l.strip()for l in open('in/urls.txt')if l.strip()];(r.shuffle(u)if f or r.random()<.1 else u.sort(key=lambda x:filter.get_url_priority().get(x,0),reverse=1));return u,[(C[s]['u'],C[s]['p'])for s in C.sections()if s[0]=='U']
