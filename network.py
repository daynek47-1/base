import requests
import config as config_module
import cloudscraper
import re
import base64
import json
import db as database
from datetime import datetime, timedelta
from urllib.parse import urlparse, urljoin
import aiohttp
import asyncio

import network_health as nh

class AsyncNetworkManager:
    """
    Manages asynchronous network sessions for high-volume API requests.
    Designed to work alongside the synchronous cloudscraper bypass.
    """
    def __init__(self):
        # High concurrency limit for Termux/Mobile environments
        self.connector = aiohttp.TCPConnector(limit=100, ssl=False)
        self.client = None

    async def __aenter__(self):
        self.client = aiohttp.ClientSession(connector=self.connector)
        return self

    async def __aexit__(self, exc_type, exc, tb):
        if self.client:
            await self.client.close()

    async def post_json(self, url, data, cookies=None, proxy=None):
        """
        Asynchronous POST request returning JSON.
        Inherits cookies from the synchronous cloudscraper session.
        """
        headers = {'User-Agent': config_module.USER_AGENT}
        try:
            # Note: proxy in aiohttp expects a string URL
            async with self.client.post(
                url, 
                json=data, 
                cookies=cookies, 
                headers=headers, 
                proxy=proxy, 
                timeout=config_module.TIMEOUT
            ) as response:
                return await response.json()
        except Exception as e:
            # Log specific async errors if needed
            raise e

def create_session(proxy=None):
    """Creates a cloudscraper session, optionally with a proxy."""
    session = cloudscraper.create_scraper()
    session.headers.update({'User-Agent': config_module.USER_AGENT})
    if proxy:
        proxy_str = proxy if '://' in proxy else f"http://{proxy}"
        session.proxies = {'http': proxy_str, 'https': proxy_str}
    return session

    async def __aenter__(self):
        self.client = aiohttp.ClientSession(connector=self.connector)
        return self

    async def __aexit__(self, exc_type, exc, tb):
        if self.client:
            await self.client.close()

    async def post_json(self, url, data, cookies=None, proxy=None):
        """
        Asynchronous POST request returning JSON.
        Inherits cookies from the synchronous cloudscraper session.
        """
        headers = {'User-Agent': config_module.USER_AGENT}
        try:
            # Note: proxy in aiohttp expects a string URL
            async with self.client.post(
                url, 
                json=data, 
                cookies=cookies, 
                headers=headers, 
                proxy=proxy, 
                timeout=config_module.TIMEOUT
            ) as response:
                return await response.json()
        except Exception as e:
            # Log specific async errors if needed
            raise e

def create_session(proxy=None):
    """Creates a cloudscraper session, optionally with a proxy."""
    session = cloudscraper.create_scraper()
    session.headers.update({'User-Agent': config_module.USER_AGENT})
    if proxy:
        proxy_str = proxy if '://' in proxy else f"http://{proxy}"
        session.proxies = {'http': proxy_str, 'https': proxy_str}
    return session

def get_next_healthy_proxy(api_key):
    """Get next healthy proxy from DB, verifying via AbuseIPDB."""
    while True:
        # Logic: Status 'active' OR ('cooling' AND time elapsed > burn_count * 12h)
        query = """
            SELECT proxy, burn_count FROM proxy_health 
            WHERE status = 'active' 
            OR (status = 'cooling' AND datetime(last_burn_ts, '+' || (burn_count * 12) || ' hours') < CURRENT_TIMESTAMP)
            ORDER BY burn_count ASC, RANDOM()
            LIMIT 1
        """
        results = database.Q(query)
        if not results:
            return None
        
        proxy_ip = results[0][0]
        
        # Verify IP Health
        parsed = urlparse(proxy_ip if '://' in proxy_ip else f"http://{proxy_ip}")
        clean_ip = parsed.hostname or proxy_ip.split(':')[0]
        
        if nh.i_pb(api_key, clean_ip):
            # Burned! Mark it and loop
            mark_proxy_burned(proxy_ip)
            continue
        
        # Healthy! Reset status to active if it was cooling
        database.Q("UPDATE proxy_health SET status='active' WHERE proxy=?", (proxy_ip,))
        return proxy_ip

def mark_proxy_burned(proxy_ip):
    """Mark proxy as burned/cooling in the database."""
    if not proxy_ip:
        return
    res = database.Q("SELECT burn_count FROM proxy_health WHERE proxy=?", (proxy_ip,))
    if not res:
        # Not in DB, insert first
        database.Q("INSERT INTO proxy_health (proxy, burn_count, last_burn_ts, status) VALUES (?, 1, CURRENT_TIMESTAMP, 'cooling')", (proxy_ip,))
        return
    
    burn_count = res[0][0] + 1
    status = 'cooling'
    if burn_count >= 10: 
        status = 'blacklisted'
    
    database.Q("UPDATE proxy_health SET burn_count=?, last_burn_ts=CURRENT_TIMESTAMP, status=? WHERE proxy=?", (burn_count, status, proxy_ip))

def _handle_parklogic_redirect(session, html):
    """Handle parklogic.com JS redirect pages."""
    if '<title>Redirecting...</title>' not in html or 'router.parklogic.com' not in html:
        return None
    match = re.search(r'"(ey[A-Za-z0-9+/=]{50,})"', html)
    if not match:
        return None
    try:
        payload = json.loads(base64.b64decode(match.group(1)))
        payload['parameters']['adBlockingDetected'] = False
        payload['parameters']['timezoneBrowser'] = 'Australia/Sydney'
        payload['parameters']['webdriver'] = False
        payload['parameters']['gpu'] = None
        
        response = session.post('https://router.parklogic.com/', data=json.dumps(payload), timeout=config_module.TIMEOUT)
        if response.text.startswith('http'):
            return response.text.strip()
    except:
        pass
    return None

def _handle_js_redirect(html, base_url):
    """Detects and returns URLs from common JavaScript redirect patterns."""
    patterns = [
        r'window\.location\.href\s*=\s*["\']([^"\']+)["\']',
        r'window\.location\s*=\s*["\']([^"\']+)["\']',
        r'location\.href\s*=\s*["\']([^"\']+)["\']',
        r'location\.replace(["\']([^"\']+)["\'])'
    ]
    for pattern in patterns:
        match = re.search(pattern, html)
        if match:
            return urljoin(base_url, match.group(1))
    return None

def get_html(session, url):
    """Fetches HTML from a URL, handling various redirect types."""
    response = session.get(url, timeout=config_module.TIMEOUT)
    response.raise_for_status()
    html = response.text
    
    # Check for ParkLogic redirect
    redir_url = _handle_parklogic_redirect(session, html)
    if redir_url:
        response = session.get(redir_url, timeout=config_module.TIMEOUT)
        response.raise_for_status()
        return response.text
        
    # Check for JS redirect
    js_redir_url = _handle_js_redirect(html, url)
    if js_redir_url:
        response = session.get(js_redir_url, timeout=config_module.TIMEOUT)
        response.raise_for_status()
        return response.text

    return html

def post_json(session, url, data):
    """Performs a synchronous POST request and returns JSON data."""
    response = session.post(url, data=data, timeout=config_module.TIMEOUT)
    response.raise_for_status()
    return response.json()