import requests as r
import config as c
import cloudscraper
import re
import base64
import json

def s():
    sess = cloudscraper.create_scraper()
    sess.headers.update({'User-Agent': c.UA})
    return sess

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