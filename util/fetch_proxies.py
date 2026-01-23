import requests
import configparser
import sys
import os

# --- Configuration ---
CONFIG_FILE = 'in/config.ini'
PROXY_FILE = 'in/proxies.txt'

def fetch_brightdata_proxies(zone, token):
    """
    Fetches proxies from BrightData API.
    """
    url = f"https://api.brightdata.com/zone/ips?zone={zone}"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    print(f"[*] Fetching proxies for zone '{zone}'...")
    try:
        resp = requests.get(url, headers=headers, timeout=30)
        resp.raise_for_status()
        
        data = resp.json()
        # BrightData usually returns a list of objects or IPs.
        # Format might vary, assuming list of IPs or list of dicts with 'ip' key.
        
        ips = []
        if isinstance(data, list):
            for item in data:
                if isinstance(item, str):
                    ips.append(item)
                elif isinstance(item, dict) and 'ip' in item:
                    ips.append(item['ip'])
        elif isinstance(data, dict) and 'ips' in data:
             for item in data['ips']:
                if isinstance(item, str):
                    ips.append(item)
                elif isinstance(item, dict) and 'ip' in item:
                    ips.append(item['ip'])
                    
        return ips
        
    except Exception as e:
        print(f"[!] API Request Failed: {e}")
        return []

def update_proxy_file(ips, port, username, password):
    """
    Updates in/proxies.txt with formatted proxy strings.
    Format: http://user:pass@ip:port
    """
    if not ips:
        print("[!] No IPs to write.")
        return

    print(f"[*] Found {len(ips)} IPs. Updating {PROXY_FILE}...")
    
    formatted_proxies = []
    for ip in ips:
        # Construct proxy string
        # If username/password/port are needed, they should be applied here.
        # BrightData often uses a consistent port/user/pass per zone.
        p_str = f"http://{username}:{password}@{ip}:{port}"
        formatted_proxies.append(p_str)
        
    # Append or Overwrite? Let's overwrite to keep it fresh, or append unique.
    # Reading existing
    existing = set()
    if os.path.exists(PROXY_FILE):
        with open(PROXY_FILE, 'r') as f:
            existing = {l.strip() for l in f if l.strip()}
            
    new_count = 0
    with open(PROXY_FILE, 'a') as f:
        for p in formatted_proxies:
            if p not in existing:
                f.write(p + "\n")
                new_count += 1
                
    print(f"[*] Added {new_count} new proxies.")

def main():
    # Load Config
    config = configparser.ConfigParser()
    config.read(CONFIG_FILE)
    
    if 'BRIGHTDATA' not in config:
        print("[!] Error: [BRIGHTDATA] section missing in config.ini")
        print("Please add the following to in/config.ini:")
        print("[BRIGHTDATA]")
        print("zone_name = ...")
        print("api_token = ...")
        print("proxy_port = ...")
        print("proxy_user = ...")
        print("proxy_pass = ...")
        return

    bd = config['BRIGHTDATA']
    zone = bd.get('zone_name')
    token = bd.get('api_token')
    port = bd.get('proxy_port', '22225') # Default BD port
    user = bd.get('proxy_user')
    password = bd.get('proxy_pass')
    
    if not all([zone, token, user, password]):
        print("[!] Error: Missing BrightData config values.")
        return

    ips = fetch_brightdata_proxies(zone, token)
    if ips:
        update_proxy_file(ips, port, user, password)
    else:
        print("[*] No IPs returned or error occurred.")

if __name__ == "__main__":
    main()
