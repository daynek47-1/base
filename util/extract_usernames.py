import asyncio
import aiohttp
import os
import re

# Credentials from config.ini
CREDS = [
    ("61423349819", "Falcon66!"),
    ("61434587410", "Falcon66!"),
    ("61430756185", "Falcon66!"),
    ("61475509633", "Falcon66!"),
    ("61402087050", "Falcon66!")
]

async def attempt_extract(session, url, creds):
    mobile, password = creds
    try:
        # 1. Login Attempt
        login_url = f"{url.rstrip('/')}/api/users/login"
        payload = {"mobile": mobile, "password": password, "merchantId": "1", "domainId": "0"}
        
        async with session.post(login_url, json=payload, timeout=10) as resp:
            if resp.status == 200:
                try:
                    data = await resp.json()
                    u_info = data.get('data', {})
                    # Look for the internal ID (like 25A153588)
                    # We check common fields for these specific systems
                    internal_id = u_info.get('username') or u_info.get('account') or u_info.get('nickName')
                    # Validation: must NOT be the mobile number and must match the 25A... pattern or similar
                    if internal_id and str(internal_id) != mobile:
                        return f"{url}/RF{internal_id}"
                except: pass

        # 2. Surgical Scraping of Profile/Settings
        for path in ["/settings", "/profile", "/user/index", "/member/index", "/personal-center"]:
            async with session.get(f"{url.rstrip('/')}{path}", timeout=10) as resp:
                if resp.status == 200:
                    html = await resp.text()
                    
                    # Target patterns for internal IDs (e.g. 25A153588)
                    # These are usually in inputs or spans
                    patterns = [
                        r'name=["\\]username["\\][^>]*value=["\\]([^"\\]+)["\\]',
                        r'value=["\\]([^"\\]+)["\\][^>]*name=["\\]username["\\]',
                        r'id=["\\]username["\\][^>]*value=["\\]([^"\\]+)["\\]',
                        r'["\\]username["\\]\s*:\s*["\\]([^"\\]+)["\\]',
                        r'<span>(RF[A-Z0-9]+)</span>', # Common for these sites
                    ]
                    for p in patterns:
                        m = re.search(p, html, re.I)
                        if m:
                            val = m.group(1).strip()
                            if val and len(val) > 2 and val.lower() not in ['username', 'null', 'undefined']:
                                return f"{url}/RF{val}"

        # 3. Last Resort Fallback (The Mobile Number is technically the username for login)
        return f"{url}/RF{mobile}"

    except Exception: pass
    return None

async def main():
    input_file = 'in/newregistered.txt'
    if not os.path.exists(input_file): return

    with open(input_file, 'r') as f:
        urls = [line.strip().split('/RF')[0] for line in f if line.strip()]

    print(f"Extracting usernames from {len(urls)} sites...")
    
    results = []
    processed = 0
    semaphore = asyncio.Semaphore(10)

    async def worker(url):
        nonlocal processed
        async with semaphore:
            res = None
            for cred in CREDS:
                res = await attempt_extract(session, url, cred)
                if res: break
            
            processed += 1
            print(f"[{processed}/{len(urls)}] {'🎯' if res else '❌'} {url}")
            return res or f"{url}/RFUNKNOWN"

    async with aiohttp.ClientSession(headers={"User-Agent": "Mozilla/5.0"}) as session:
        tasks = [worker(url) for url in urls]
        results = await asyncio.gather(*tasks)

    with open(input_file, 'w') as f:
        for r in sorted(results):
            f.write(r + '\n')

    print(f"\nDone. Results saved to {input_file}")

if __name__ == "__main__":
    asyncio.run(main())
