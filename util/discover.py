import requests
from bs4 import BeautifulSoup
import os
import sys

def f_nu(s_u):
    print(f"Crawling {s_u}...")
    try:
        r = requests.get(s_u, timeout=15)
        soup = BeautifulSoup(r.text, 'html.parser')
        ls = soup.find_all('a', href=True)
        
        fd = set()
        for l in ls:
            u = l['href']
            if any(x in u for x in ['facebook', 'twitter', 'instagram', 'google', 'apple', 'microsoft']):
                continue
            if u.startswith('http') and len(u) > 15:
                fd.add(u.strip())
        return fd
    except Exception as e:
        print(f"Error: {e}")
        return set()

def r_d(s_us):
    ex = set()
    if os.path.exists('in/urls.txt'):
        with open('in/urls.txt', 'r') as f:
            ex.update([l.strip() for l in f if l.strip()])
            
    dsc = set()
    for s in s_us:
        dsc.update(f_nu(s))
        
    nu = dsc - ex
    
    if nu:
        os.makedirs('data', exist_ok=True)
        with open('data/staging_urls.txt', 'a') as f:
            for u in nu:
                f.write(f"{u}\n")
        print(f"Found {len(nu)} new URLs.")
    else:
        print("No new URLs found.")

if __name__ == "__main__":
    if "-h" in sys.argv or "--help" in sys.argv:
        print("Usage: python discover.py")
        sys.exit(0)
    seeds = [
        "https://www.casino.org/",
        "https://www.askgamblers.com/"
    ]
    r_d(seeds)
