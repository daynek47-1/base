import requests
from bs4 import BeautifulSoup
import os
import sys

import re

def e_ou(text):
    """Extract and normalize obfuscated URLs."""
    found = set()
    # 1. Standard URLs
    std = re.findall(r'https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(?:/[^\s<>"\']*)?', text)
    found.update(std)
    
    # 2. Bracketed obfuscation: site[.]com or site[.]co[.]uk
    # We use a non-greedy approach for the prefix and look for dots in brackets
    brk_pattern = r'([a-zA-Z0-9.-]+)(?:\[\.\][a-zA-Z0-9.-]+)+'
    for match in re.finditer(brk_pattern, text):
        full_match = match.group(0)
        # Check if it actually contains brackets
        if '[' in full_match:
            normalized = full_match.replace('[', '').replace(']', '')
            # Optional: handle trailing path if not captured by the regex
            # For simplicity, we just take the cleaned string
            found.add(normalized)

    # 3. Space obfuscation: site . com
    spc_pattern = r'([a-zA-Z0-9.-]+(?:\s+\.\s+[a-zA-Z0-9.-]+)+)(?:\s*/\s*([^\s<>"\']*))?'
    for match in re.finditer(spc_pattern, text):
        domain_parts = match.group(1)
        path = match.group(2)
        normalized_domain = domain_parts.replace(' ', '')
        if path:
            normalized_path = path.replace(' ', '')
            found.add(f"{normalized_domain}/{normalized_path}")
        else:
            found.add(normalized_domain)
        
    return list(found)

def f_nu(s_u):
    """Fetch new URLs from a source URL, including obfuscated ones."""
    print(f"Crawling {s_u}...")
    try:
        # Use a real user agent to avoid basic bot detection
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        r = requests.get(s_u, timeout=15, headers=headers)
        r.raise_for_status()
        
        # 1. Extract obfuscated URLs from the raw text
        found_urls = set(e_ou(r.text))
        
        # 2. Extract standard URLs from hrefs
        soup = BeautifulSoup(r.text, 'html.parser')
        for a in soup.find_all('a', href=True):
            href = a['href']
            if href.startswith('http'):
                found_urls.add(href.strip())
            elif href.startswith('//'):
                found_urls.add(f"https:{href}")
        
        results = []
        blacklist = ['facebook.com', 'twitter.com', 'instagram.com', 'google.com', 'apple.com', 'microsoft.com', 'youtube.com', 'linkedin.com']
        
        for u in found_urls:
            # Basic noise filtering
            if any(b in u.lower() for b in blacklist):
                continue
            if len(u) < 12:
                continue
                
            # Metadata classification (simple for now)
            # Candidates are likely Level 1 list pages
            # Mirrors are likely the final destination
            is_candidate = any(kw in u.lower() for kw in ['best', 'review', 'top-', 'list', 'bonus', 'casino'])
            
            results.append({
                "url": u,
                "type": "candidate" if is_candidate else "mirror",
                "source": s_u
            })
            
        return results
    except Exception as e:
        print(f"Error crawling {s_u}: {e}")
        return []

def r_d(s_us):
    """Recursive discovery: Seed (L0) -> Candidate (L1) -> Mirror (L2)."""
    visited = set()
    found_links = [] # List of dicts: {url, source, timestamp}
    
    # Load existing URLs to avoid duplicates
    existing = set()
    if os.path.exists('in/urls.txt'):
        with open('in/urls.txt', 'r') as f:
            existing.update([l.strip() for l in f if l.strip()])
    if os.path.exists('data/staging_urls.txt'):
         with open('data/staging_urls.txt', 'r') as f:
            existing.update([l.strip() for l in f if l.strip()])

    # Level 1: Crawl Seeds
    candidates = []
    for seed in s_us:
        if seed in visited: continue
        visited.add(seed)
        new_items = f_nu(seed)
        for item in new_items:
            if item['url'] not in existing and item['url'] not in visited:
                candidates.append(item)
    
    # Level 2: Crawl Candidates
    mirrors = []
    for cand in candidates:
        if cand['url'] in visited: continue
        # Only crawl candidates that look like list pages
        if cand['type'] == 'candidate':
            visited.add(cand['url'])
            new_items = f_nu(cand['url'])
            for item in new_items:
                if item['url'] not in existing:
                    mirrors.append(item)
        else:
            # If it's already a mirror, just collect it
            mirrors.append(cand)

    # Deduplicate and save
    final_urls = {m['url'] for m in mirrors} - existing
    
    if final_urls:
        os.makedirs('data', exist_ok=True)
        with open('data/staging_urls.txt', 'a') as f:
            for u in final_urls:
                f.write(f"{u}\n")
        print(f"Discovered {len(final_urls)} new mirror candidates.")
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
