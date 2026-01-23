import random
import string
import os

PROXY_FILE = 'in/proxies.txt'

def generate_session_id():
    """Generates a random 8-character session ID."""
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))

def main():
    # Base BrightData credentials from the valid proxy found in DB
    # http://brd-customer-hl_e083bc40-zone-freemium:6yl7zilb92lm@brd.superproxy.io:33335
    
    base_user = "brd-customer-hl_e083bc40-zone-freemium"
    password = "6yl7zilb92lm"
    host = "brd.superproxy.io"
    port = "33335"
    
    # Read existing proxies to avoid duplicates (though random sessions are likely unique)
    existing = set()
    if os.path.exists(PROXY_FILE):
        with open(PROXY_FILE, 'r') as f:
            existing = {l.strip() for l in f if l.strip()}

    print(f"[*] Generating 5 new session-based proxies...")
    
    new_proxies = []
    for _ in range(5):
        session_id = generate_session_id()
        # Construct proxy with session ID
        # Format: user-session-ID:pass@host:port
        # Note: BrightData syntax is typically user-session-ID
        
        user_with_session = f"{base_user}-session-{session_id}"
        p_str = f"http://{user_with_session}:{password}@{host}:{port}"
        
        if p_str not in existing:
            new_proxies.append(p_str)

    if not new_proxies:
        print("[*] No new proxies generated (duplicates?).")
        return

    with open(PROXY_FILE, 'a') as f:
        for p in new_proxies:
            f.write(p + "\n")
            
    print(f"[*] Successfully added {len(new_proxies)} proxies to {PROXY_FILE}.")
    print("Example added:")
    print(new_proxies[0])

if __name__ == "__main__":
    main()
