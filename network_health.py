import requests
import time
import db as d
from datetime import datetime, timedelta

def c_ih(k, ip):
    """Actual AbuseIPDB check with caching."""
    if not k: return 0, "No Key"
    
    # 1. Check cache
    res = d.Q("SELECT score, ts FROM ip_cache WHERE ip=?", (ip,))
    if res:
        score, ts = res[0]
        # 1-hour TTL
        if datetime.fromisoformat(ts) + timedelta(hours=1) > datetime.utcnow():
            return score, "Cached"

    # 2. Call API
    try:
        url = 'https://api.abuseipdb.com/api/v2/check'
        params = {'ipAddress': ip, 'maxAgeInDays': '90'}
        headers = {'Accept': 'application/json', 'Key': k}
        
        resp = requests.get(url, headers=headers, params=params, timeout=10)
        if resp.status_code == 200:
            score = resp.json()['data']['abuseConfidenceScore']
            # Update cache
            d.Q("REPLACE INTO ip_cache (ip, score, ts) VALUES (?, ?, CURRENT_TIMESTAMP)", (ip, score))
            return score, "Live"
        # Fail open on Rate Limit to preserve proxies
        if resp.status_code == 429:
            return 0, "Rate Limit"
        return 100, f"HTTP {resp.status_code}"
    except Exception as e:
        # Fail open on connection errors to prevent mass burning
        return 0, str(e)

def i_pb(k, ip):
    """Is proxy burned? (Score > 50)"""
    if not k: return False
    score, _ = c_ih(k, ip)
    return score > 50

def g_hs(s):
    if s >= 90: return "HEALTHY", "green"
    if s >= 50: return "WARN", "yellow"
    return "CRITICAL", "red"