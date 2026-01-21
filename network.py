import requests as r
import config as c
import cloudscraper
import re
import base64
import json
import db as d
from datetime import datetime, timedelta

import network_health as nh

def s(px=None):
    sess = cloudscraper.create_scraper()
    sess.headers.update({'User-Agent': c.UA})
    if px:
        p_str = px if '://' in px else f"http://{px}"
        sess.proxies = {'http': p_str, 'https': p_str}
    return sess

def g_nhp(ak):
    """Get next healthy proxy from DB, verifying via AbuseIPDB."""
    while True:
        # Logic: Status 'active' OR ('cooling' AND time elapsed > burn_count * 12h)
        query = """
            SELECT proxy, burn_count FROM proxy_health 
            WHERE status = 'active' 
            OR (status = 'cooling' AND datetime(last_burn_ts, '+' || (burn_count * 12) || ' hours') < CURRENT_TIMESTAMP)
            ORDER BY burn_count ASC, last_burn_ts ASC
            LIMIT 1
        """
        res = d.Q(query)
        if not res:
            return None
        
        p_ip = res[0][0]
        # Verify IP Health
        # We need just the IP part if proxy is ip:port or a full URL
        from urllib.parse import urlparse
        parsed = urlparse(p_ip if '://' in p_ip else f"http://{p_ip}")
        clean_ip = parsed.hostname or p_ip.split(':')[0]
        
        if nh.i_pb(ak, clean_ip):
            # Burned! Mark it and loop
            m_pb(p_ip)
            continue
        
        # Healthy! Reset status to active if it was cooling
        d.Q("UPDATE proxy_health SET status='active' WHERE proxy=?", (p_ip,))
        return p_ip

def m_pb(p_ip):
    """Mark proxy burned."""
    res = d.Q("SELECT burn_count FROM proxy_health WHERE proxy=?", (p_ip,))
    if not res:
        # Not in DB, insert first
        d.Q("INSERT INTO proxy_health (proxy, burn_count, last_burn_ts, status) VALUES (?, 1, CURRENT_TIMESTAMP, 'cooling')", (p_ip,))
        return
    
    bc = res[0][0] + 1
    st = 'cooling'
    if bc >= 10: st = 'blacklisted'
    
    d.Q("UPDATE proxy_health SET burn_count=?, last_burn_ts=CURRENT_TIMESTAMP, status=? WHERE proxy=?", (bc, st, p_ip))

def _r_pl(sess, html):
    """Handle parklogic.com JS redirect pages"""
    if '<title>Redirecting...</title>' not in html or 'router.parklogic.com' not in html:
        return None
    m = re.search(r'"(ey[A-Za-z0-9+/=]{50,})"', html)
    if not m:
        return None
    try:
        pl = json.loads(base64.b64decode(m.group(1)))
        pl['parameters']['adBlockingDetected'] = False
        pl['parameters']['timezoneBrowser'] = 'Australia/Sydney'
        pl['parameters']['webdriver'] = False
        pl['parameters']['gpu'] = None
        
        resp = sess.post('https://router.parklogic.com/', data=json.dumps(pl), timeout=c.TO)
        if resp.text.startswith('http'):
            return resp.text.strip()
    except:
        pass
    return None

def g(sess, u):
    res = sess.get(u, timeout=c.TO)
    res.raise_for_status()
    html = res.text
    redir = _r_pl(sess, html)
    if redir:
        res = sess.get(redir, timeout=c.TO)
        res.raise_for_status()
        return res.text
    return html

def p(sess, u, d):
    res = sess.post(u, data=d, timeout=c.TO)
    res.raise_for_status()
    return res.json()