import requests
import time
import os
import json

HEALTH_CACHE = 'data/ip_health.json'

def check_ip_health(api_key):
    # Check cache (1 hour TTL)
    if os.path.exists(HEALTH_CACHE):
        with open(HEALTH_CACHE, 'r') as f:
            cache = json.load(f)
            if time.time() - cache['ts'] < 3600:
                return cache['score'], cache['ip']

    if not api_key or api_key == 'YOUR_KEY_HERE':
        return 0, "Unknown"

    try:
        # Using AbuseIPDB as primary source
        url = 'https://api.abuseipdb.com/api/v2/check'
        headers = {'Accept': 'application/json', 'Key': api_key}
        params = {'maxAgeInDays': '90'}
        
        r = requests.get(url, headers=headers, params=params, timeout=10)
        data = r.json()
        score = data['data']['abuseConfidenceScore']
        ip = data['data']['ipAddress']
        
        # Save cache
        with open(HEALTH_CACHE, 'w') as f:
            json.dump({'ts': time.time(), 'score': score, 'ip': ip}, f)
            
        return score, ip
    except Exception:
        return -1, "Error"

def get_health_status(score):
    if score == -1: return "⚪", "white"
    if score == 0: return "🟢", "bright_green"
    if score < 25: return "🟡", "yellow"
    if score < 75: return "🟠", "orange3"
    return "🔴", "bright_red"
