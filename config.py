from urllib3 import disable_warnings as d;import configparser as p,random;d();C=p.ConfigParser();C.read('config.ini');UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36';TO=15;V=0;MIN_DELAY=C.getint('SETTINGS','min_delay',fallback=1);MAX_DELAY=C.getint('SETTINGS','max_delay',fallback=3)
def parse():
 u=[l.strip()for l in open('urls.txt')if l.strip()];random.shuffle(u)
 return u,[(C[s]['u'],C[s]['p'])for s in C.sections()if s.startswith('U')]