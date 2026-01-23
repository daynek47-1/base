import re
import urllib.parse

def e(t, v):
    # 1. Try simple split (Legacy)
    try:
        return t.split(f'var {v} = ')[1].split(';')[0].strip('" ')
    except IndexError:
        pass
    
    # 2. Try regex for var/const/let
    # var MERCHANTID = "..."
    pattern = r'(?:var|const|let)\s+' + v + r'\s*=\s*["\']([^"\"]+)["\"]'
    m = re.search(pattern, t)
    if m: return m.group(1)
    
    raise ValueError(f"Missing {v}")

def g_md(t, s=None, u=None):
    # Try HTML first
    try:
        mid = e(t, 'MERCHANTID')
        mn = e(t, 'MERCHANTNAME')
        return mid, mn
    except ValueError:
        pass
        
    if s and u:
        # Fallback: Scan JS files
        # Look for entry-index, index, or app
        scripts = re.findall(r'<script[^>]+src=["\"]([^"\"]+)["\"]', t)
        candidates = [sc for sc in scripts if 'entry-index' in sc or 'index' in sc or 'app' in sc]
        
        for sc in candidates:
            full_url = urllib.parse.urljoin(u, sc)
            try:
                r = s.get(full_url, timeout=10)
                if r.status_code != 200: continue
                js_t = r.text
                
                # Try standard caps
                try:
                    mid = e(js_t, 'MERCHANTID')
                    mn = e(js_t, 'MERCHANTNAME')
                    return mid, mn
                except ValueError:
                    pass

                # Try camelCase object properties (common in Vue/React bundles)
                # merchantId:"1001"
                m_id = re.search(r'merchantId\s*:\s*["\"]([^"\"]+)["\"]', js_t)
                m_nm = re.search(r'merchantName\s*:\s*["\"]([^"\"]+)["\"]', js_t)
                
                if m_id:
                    return m_id.group(1), (m_nm.group(1) if m_nm else "Unknown")
                    
            except:
                continue
                    
    raise ValueError("Missing MERCHANT")
