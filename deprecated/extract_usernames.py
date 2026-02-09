import asyncio
import aiohttp
import os
import re
from urllib.parse import urlparse

# Credentials from config.ini
CREDS = [
    ("61423349819", "Falcon66!"),
    ("61434587410", "Falcon66!"),
    ("61430756185", "Falcon66!"),
    ("61475509633", "Falcon66!"),
    ("61402087050", "Falcon66!")
]

async def attempt_extract(session, url, creds):
    # This is a generalized attempt. Real sites have different login paths.
    # We try common patterns.
    mobile, password = creds
    domain = urlparse(url).netloc
    
    # 1. Attempt to get a session/cookie first
    try:
        async with session.get(url, timeout=15) as resp:
            await resp.text()
            
        # 2. Try common login API endpoint (based on auth.py pattern)
        login_url = f"{url.rstrip('/')}/api/users/login" # Common pattern in this project
        payload = {
            "mobile": mobile,
            "password": password,
            "merchantId": "1", # Dummy or needs to be scraped
            "domainId": "0"
        }
        
        async with session.post(login_url, json=payload, timeout=15) as resp:
            # If login success, cookies are usually set in the session
            pass

        # 3. Visit settings/profile to find username
        # Try a few common paths
        for path in ["/settings", "/profile", "/user/index", "/member/index"]:
            target = f"{url.rstrip('/')}{path}"
            async with session.get(target, timeout=15) as resp:
                if resp.status == 200:
                    text = await resp.text()
                    # Look for username patterns (e.g., "Username: XXX", or in JSON)
                    # Often it's in a span or input
                    patterns = [
                        r'<span>(RF[A-Z0-9]+)</span>',
                        r'RF[A-Z0-9]{5,}', # Generic RF code
                        r'name="username" value="([^"]+)"',
                        r'["\']username["\']\s*:\s*["\']([^"\']+)["\']'
                    ]
                    for pattern in patterns:
                        match = re.search(pattern, text, re.IGNORECASE)
                        if match:
                            user = match.group(1) if match.groups() else match.group(0)
                            return f"{url}/RF{user.replace('RF', '')}"
                            
    except Exception:
        pass
    
    return None

async def main():
    with open('in/newregistered.txt', 'r') as f:
        urls = [line.strip() for line in f if line.strip()]

    print(f"Attempting extraction on {len(urls)} sites...")
    
    results = []
    semaphore = asyncio.Semaphore(10)

    async def worker(url):
        async with semaphore:
            # Try credentials until one works or all fail
            for cred in CREDS:
                res = await attempt_extract(session, url, cred)
                if res:
                    return res
            return f"{url}/RFUNKNOWN"

    async with aiohttp.ClientSession(headers={"User-Agent": "Mozilla/5.0"}) as session:
        tasks = [worker(url) for url in urls]
        results = await asyncio.gather(*tasks)

    with open('in/newregistered.txt', 'w') as f:
        for r in sorted(results):
            f.write(r + '\n')

    print("Extraction complete. Results saved to in/newregistered.txt")

if __name__ == "__main__":
    asyncio.run(main())
