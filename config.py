from urllib3 import disable_warnings as d;import configparser as p,random;d();C=p.ConfigParser();C.read('in/config.ini');UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36';TO=15;V=0;MIN_DELAY=C.getint('SETTINGS','min_delay',fallback=1);MAX_DELAY=C.getint('SETTINGS','max_delay',fallback=3);IP_KEY=C.get('SETTINGS','abuseipdb_key',fallback=None)
import filter as f, os
def get_proxies():
 p_path = 'in/proxies.txt'
 if os.path.exists(p_path):
  return [l.strip() for l in open(p_path) if l.strip()]
 return []
def parse(force_shuffle=False):
 u=[l.strip()for l in open('in/urls.txt')if l.strip()]
 if force_shuffle or random.random() < 0.1: # Shuffle Mode (Exploration)
  random.shuffle(u)
 else:
  prio = f.get_url_priority()
  u.sort(key=lambda x: prio.get(x, 0), reverse=True)
 return u,[(C[s]['u'],C[s]['p'])for s in C.sections()if s.startswith('U')]