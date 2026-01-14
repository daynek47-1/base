import re
import datetime
import db as d
import hashlib
from math import pow, log2, log10
from deduplication import i_fm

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
        res = d.Q("SELECT u, SUM(pv) FROM b GROUP BY u")
        return {r[0]: r[1] for r in res}
    except: return {}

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
    am = float(b.get('amount', 0))
    if am <= 0: return 0
    
    mw = float(b.get('maxwithdraw', 0))
    if mw <= 0: mw = 3776
    
    mi = float(b.get('minwithdraw', 0))
    ro = float(b.get('rollover', 0))
    
    # Formula: (10 * log2(mw + 1) * (1 + 0.2 * log10(am + 1))) / (pow(max(1, max(mi, am * ro) / am), 1.25) * (1 + ro / 20))
    
    term1 = 10 * log2(mw + 1)
    term2 = 1 + 0.2 * log10(am + 1)
    numerator = term1 * term2
    
    denom_base = max(1, max(mi, am * ro) / am)
    denom1 = pow(denom_base, 1.25)
    denom2 = 1 + ro / 20
    denominator = denom1 * denom2
    
    return max(0, numerator / denominator)