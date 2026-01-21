import re
import datetime
import db as d
import hashlib
from math import pow, log2, log10
from deduplication import i_fm
from urllib.parse import urlparse

def s_fl(v, default=0.0):
    """Safe float conversion."""
    if isinstance(v, (int, float)): return float(v)
    if isinstance(v, str):
        try: return float(v)
        except: return default
    if isinstance(v, dict):
        # Try to extract a value if it's a dict like {'value': 100} or similar
        return s_fl(v.get('value', v.get('amount', default)), default)
    return default

def i_fd(nm, ex_nms, th=0.80):
    """
    Checks if new_name is a fuzzy duplicate of any name in existing_names.
    Returns the matching existing name if found, else None.
    """
    for n in ex_nms:
        if i_fm(nm, n, th):
            return n
    return None

def g_fp(b):
    s = f"{b.get('name')}|{b.get('amount')}|{b.get('rollover')}|{b.get('minwithdraw')}|{b.get('maxwithdraw')}"
    return hashlib.sha256(s.encode()).hexdigest()

def g_up():
    try:
        # Join t (URLs) with b (Bonuses) to get PV per active URL
        res = d.Q("""
            SELECT t.url, IFNULL(SUM(b.perceived_value), 0) 
            FROM t 
            LEFT JOIN b ON t.url = b.url 
            WHERE t.status = 'active' 
            GROUP BY t.url
        """)
        
        # Calculate domain scores and individual scores
        domain_scores = {}
        url_scores = {}
        for url, pv in res:
            url_scores[url] = s_fl(pv)
            try:
                domain = urlparse(url).netloc
                if domain:
                    domain_scores[domain] = domain_scores.get(domain, 0.0) + s_fl(pv)
            except: pass
            
        # Final priority = individual PV + domain PV
        final_prio = {}
        for url, pv in url_scores.items():
            try:
                domain = urlparse(url).netloc
                final_prio[url] = pv + domain_scores.get(domain, 0.0)
            except:
                final_prio[url] = pv
                
        return final_prio
    except Exception as e:
        print(f"Priority calculation error: {e}")
        return {}

def e_ex(txt):
    if not txt: return None
    txt = str(txt)
    # YYYY-MM-DD or DD/MM/YYYY or DD/MM
    patterns = [r'\d{4}-\d{2}-\d{2}', r'\d{2}/\d{2}/\d{4}', r'\d{2}-\d{2}-\d{4}', r'\d{2}/\d{2}']
    for p in patterns:
        m = re.search(p, txt)
        if m:
            s = m.group()
            try:
                if '-' in s and len(s) == 10:
                    return datetime.datetime.strptime(s, "%Y-%m-%d").replace(tzinfo=datetime.timezone(datetime.timedelta(hours=10)))
                if '/' in s:
                    if len(s) == 10:
                        return datetime.datetime.strptime(s, "%d/%m/%Y").replace(tzinfo=datetime.timezone(datetime.timedelta(hours=10)))
                    if len(s) == 5:
                        return datetime.datetime.strptime(s + "/2026", "%d/%m/%Y").replace(tzinfo=datetime.timezone(datetime.timedelta(hours=10)))
                if '-' in s and len(s) == 10:
                    return datetime.datetime.strptime(s, "%d-%m-%Y").replace(tzinfo=datetime.timezone(datetime.timedelta(hours=10)))
            except: pass
    return None

def c_pv(b):
    am = s_fl(b.get('amount', 0))
    if am <= 0: return 0
    
    mw = s_fl(b.get('maxwithdraw', 0))
    if mw <= 0: mw = 3776
    
    mi = s_fl(b.get('minwithdraw', 0))
    ro = s_fl(b.get('rollover', 0))
    
    # Formula: (10 * log2(mw + 1) * (1 + 0.2 * log10(am + 1))) / (pow(max(1, max(mi, am * ro) / am), 1.25) * (1 + ro / 20))
    
    term1 = 10 * log2(mw + 1)
    term2 = 1 + 0.2 * log10(am + 1)
    numerator = term1 * term2
    
    denom_base = max(1, max(mi, am * ro) / am)
    denom1 = pow(denom_base, 1.25)
    denom2 = 1 + ro / 20
    denominator = denom1 * denom2
    
    return max(0, numerator / denominator)