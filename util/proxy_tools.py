import requests
import configparser
import sys
import os
import random
import string
import argparse

# --- Configuration ---
CONFIG_FILE = 'in/config.ini'
PROXY_FILE = 'in/proxies.txt'

def generate_session_id(length=8):
    """Generates a random alphanumeric session ID."""
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))

def fetch_brightdata_proxies(config_path=CONFIG_FILE):
    """Fetches proxies from BrightData API."""
    config = configparser.ConfigParser()
    config.read(config_path)
    
    if 'BRIGHTDATA' not in config:
        print("[!] Error: [BRIGHTDATA] section missing in config.ini")
        return []

    bd = config['BRIGHTDATA']
    zone = bd.get('zone_name')
    token = bd.get('api_token')
    
    if not zone or not token:
        print("[!] Error: Missing zone_name or api_token in config.")
        return []

    url = f"https://api.brightdata.com/zone/ips?zone={zone}"
    headers = {"Authorization": f"Bearer {token}"}
    
    print(f"[*] Fetching proxies for zone '{zone}'...")
    try:
        resp = requests.get(url, headers=headers, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        
        ips = []
        if isinstance(data, list):
            for item in data:
                if isinstance(item, str): ips.append(item)
                elif isinstance(item, dict) and 'ip' in item: ips.append(item['ip'])
        elif isinstance(data, dict) and 'ips' in data:
             for item in data['ips']:
                if isinstance(item, str): ips.append(item)
                elif isinstance(item, dict) and 'ip' in item: ips.append(item['ip'])
        return ips
    except Exception as e:
        print(f"[!] API Request Failed: {e}")
        return []

def update_proxy_file(ips, append=True):
    """Updates the proxy file with IP-based proxies (requires auth details in config)."""
    config = configparser.ConfigParser()
    config.read(CONFIG_FILE)
    if 'BRIGHTDATA' not in config: return

    bd = config['BRIGHTDATA']
    port = bd.get('proxy_port', '22225')
    user = bd.get('proxy_user')
    password = bd.get('proxy_pass')

    if not all([user, password]):
        print("[!] Error: Missing proxy_user or proxy_pass in config.")
        return

    existing = set()
    if os.path.exists(PROXY_FILE):
        with open(PROXY_FILE, 'r') as f:
            existing = {l.strip() for l in f if l.strip()}

    new_proxies = []
    for ip in ips:
        p_str = f"http://{user}:{password}@{ip}:{port}"
        if p_str not in existing:
            new_proxies.append(p_str)

    if new_proxies:
        mode = 'a' if append else 'w'
        with open(PROXY_FILE, mode) as f:
            for p in new_proxies:
                f.write(p + "\n")
        print(f"[*] Added {len(new_proxies)} proxies to {PROXY_FILE}.")
    else:
        print("[*] No new proxies to add.")

def generate_session_proxies(count=5, append=True):
    """Generates session-based proxies."""
    # Hardcoded defaults or fallback if config missing, based on previous scripts
    # Ideally should read from config if flexible
    base_user = "brd-customer-hl_e083bc40-zone-freemium"
    password = "6yl7zilb92lm"
    host = "brd.superproxy.io"
    port = "33335"

    existing = set()
    if os.path.exists(PROXY_FILE):
        with open(PROXY_FILE, 'r') as f:
            existing = {l.strip() for l in f if l.strip()}

    print(f"[*] Generating {count} new session-based proxies...")
    new_proxies = []
    for _ in range(count):
        session_id = generate_session_id()
        user_with_session = f"{base_user}-session-{session_id}"
        p_str = f"http://{user_with_session}:{password}@{host}:{port}"
        
        if p_str not in existing:
            new_proxies.append(p_str)

    if new_proxies:
        mode = 'a' if append else 'w'
        with open(PROXY_FILE, mode) as f:
            for p in new_proxies:
                f.write(p + "\n")
        print(f"[*] Added {len(new_proxies)} proxies.")
    else:
        print("[*] No new proxies generated (duplicates?).")

def check_balance(config_path=CONFIG_FILE):
    """Checks BrightData account balance."""
    config = configparser.ConfigParser()
    config.read(config_path)
    
    if 'BRIGHTDATA' not in config:
        print("[!] Error: [BRIGHTDATA] section missing in config.ini")
        return

    bd = config['BRIGHTDATA']
    token = bd.get('api_token')
    
    if not token:
        print("[!] Error: Missing api_token in config.")
        return

    url = "https://api.brightdata.com/customer/balance"
    headers = {"Authorization": f"Bearer {token}"}
    
    print("[*] Checking Account Balance...")
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        # Handle various response formats if needed, but usually it's direct JSON
        print(f"[*] Balance Status: {data}")
    except Exception as e:
        print(f"[!] API Request Failed: {e}")

def fix_and_clean():
    """Cleans up the proxy file, removing empty lines and duplicates."""
    if not os.path.exists(PROXY_FILE):
        print(f"[!] {PROXY_FILE} does not exist.")
        return

    with open(PROXY_FILE, 'r') as f:
        raw_content = f.read()
    
    # Heuristic cleanup: split by 'http' to handle concatenation errors
    parts = raw_content.split('http')
    cleaned_proxies = []
    seen = set()
    
    for p in parts:
        if not p.strip(): continue
        # Reconstruct
        p_str = "http" + p.strip()
        
        # Basic Validation
        if "://" in p_str and "@" in p_str:
             if p_str not in seen:
                cleaned_proxies.append(p_str)
                seen.add(p_str)

    with open(PROXY_FILE, 'w') as f:
        for p in cleaned_proxies:
            f.write(p + "\n")
            
    print(f"[*] Cleanup complete. {len(cleaned_proxies)} unique proxies remain.")
    return len(cleaned_proxies)

def main():
    parser = argparse.ArgumentParser(description="Proxy Management Tool")
    subparsers = parser.add_subparsers(dest="command")

    # Fetch Command
    parser_fetch = subparsers.add_parser("fetch", help="Fetch IPs from BrightData API")
    
    # Generate Command
    parser_gen = subparsers.add_parser("generate", help="Generate session-based proxies")
    parser_gen.add_argument("-n", "--count", type=int, default=5, help="Number of proxies to generate")

    # Fix Command
    parser_fix = subparsers.add_parser("fix", help="Clean and fix proxy file format")
    
    # Expand Command (Fix + Generate to Target)
    parser_expand = subparsers.add_parser("expand", help="Fix file and expand to target count")
    parser_expand.add_argument("-t", "--target", type=int, default=50, help="Target total proxies")

    # Check Balance Command
    parser_status = subparsers.add_parser("status", help="Check BrightData account balance")

    args = parser.parse_args()

    if args.command == "fetch":
        ips = fetch_brightdata_proxies()
        if ips: update_proxy_file(ips)
    
    elif args.command == "generate":
        generate_session_proxies(args.count)
        
    elif args.command == "fix":
        fix_and_clean()
        
    elif args.command == "expand":
        current = fix_and_clean()
        needed = args.target - current
        if needed > 0:
            generate_session_proxies(needed)
        else:
            print(f"[*] Target {args.target} already met (Current: {current}).")
    
    elif args.command == "status":
        check_balance()
    
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
