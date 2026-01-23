from urllib3 import disable_warnings as dw
import configparser as cp
import random
import filter as f
import db as d
import os

dw()
C = cp.ConfigParser()
C.read('in/config.ini')

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
TO = 15
V = 0
MIN_DELAY = C.getfloat('SETTINGS', 'min_delay', fallback=1.0)
MAX_DELAY = C.getfloat('SETTINGS', 'max_delay', fallback=3.0)
IP_KEY = C.get('SETTINGS', 'abuseipdb_key', fallback=None)

def g_px():
    p_path = 'in/proxies.txt'
    if os.path.exists(p_path):
        return [l.strip() for l in open(p_path) if l.strip()]
    return []

def p(fs=False):
    """
    Parses URLs and Credentials.
    fs: force_shuffle
    """
    all_us = [l.strip() for l in open('in/urls.txt') if l.strip()]
    
    # Filter for active URLs only
    try:
        non_active = [r[0] for r in d.Q("SELECT url FROM t WHERE status IN ('purgatory', 'pruned')")]
        us = [u for u in all_us if u not in non_active]
    except:
        us = all_us
    
    if fs or random.random() < 0.1:
        # Shuffle Mode (Exploration)
        random.shuffle(us)
    else:
        # Priority Mode
        prio = f.g_up()
        us.sort(key=lambda x: prio.get(x, 0), reverse=True)
    
    creds = [(C[s]['u'], C[s]['p']) for s in C.sections() if s.startswith('U')]
    return us, creds
