import network as n
import config as c
import sys

def test_proxy():
    pxs = c.g_px()
    if not pxs:
        print("Error: No proxies found in in/proxies.txt")
        return

    px = pxs[0]
    print(f"Testing Proxy: {px}")
    
    # Initialize session with proxy
    s = n.create_session(px)
    
    try:
        # Use a reliable IP echo service
        url = "https://api.ipify.org?format=json"
        print(f"Fetching IP via {url}...")
        
        # Using n.get_html (which handles redirects and uses the session)
        # Note: n.get_html returns text, not json, but we can print it
        res_text = n.get_html(s, url)
        print(f"Response (masked IP): {res_text}")
        
        if any(char.isdigit() for char in res_text):
            print("\nSUCCESS: Proxy connection established.")
        else:
            print("\nFAILURE: Unexpected response format.")
            
    except Exception as e:
        print(f"\nERROR: Connection failed: {e}")

if __name__ == "__main__":
    test_proxy()
