import requests
from bs4 import BeautifulSoup
import os
import re

def fetch_new_urls(seed_url):
    print(f"Crawling {seed_url}...")
    try:
        r = requests.get(seed_url, timeout=15)
        soup = BeautifulSoup(r.text, 'html.parser')
        links = soup.find_all('a', href=True)
        
        found = set()
        for link in links:
            url = link['href']
            # Simple heuristic: ignore social, common tech, and relative links
            if any(x in url for x in ['facebook', 'twitter', 'instagram', 'google', 'apple', 'microsoft']):
                continue
            if url.startswith('http') and len(url) > 15:
                found.add(url.strip())
        return found
    except Exception as e:
        print(f"Discovery error: {e}")
        return set()

def run_discovery(seed_urls):
    # Load existing URLs
    existing = set()
    if os.path.exists('in/urls.txt'):
        with open('in/urls.txt', 'r') as f:
            existing.update([l.strip() for l in f if l.strip()])
            
    discovered = set()
    for seed in seed_urls:
        discovered.update(fetch_new_urls(seed))
        
    new_urls = discovered - existing
    
    if new_urls:
        os.makedirs('data', exist_ok=True)
        with open('data/staging_urls.txt', 'a') as f:
            for url in new_urls:
                f.write(f"{url}\n")
        print(f"Found {len(new_urls)} new URLs. Saved to data/staging_urls.txt")
    else:
        print("No new URLs found.")

if __name__ == "__main__":
    import sys
    if "-h" in sys.argv or "--help" in sys.argv:
        print("Usage: python discover.py")
        print("\nCrawls seed URLs to find new sites and saves them to data/staging_urls.txt.")
        sys.exit(0)
    seeds = [
        "https://www.casino.org/", # Placeholder
        "https://www.askgamblers.com/" # Placeholder
    ]
    run_discovery(seeds)
