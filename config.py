import urllib3
import configparser
import random
import filter as filter_module
import db as database
import os

# Suppress insecure request warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Initialize Config Parser
config_reader = configparser.ConfigParser()
config_reader.read('in/config.ini')

# Global Constants
USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
TIMEOUT = 15
MIN_DELAY = config_reader.getfloat('SETTINGS', 'min_delay', fallback=1.0)
MAX_DELAY = config_reader.getfloat('SETTINGS', 'max_delay', fallback=3.0)

# Security & API Keys
IP_KEY = config_reader.get('SETTINGS', 'abuseipdb_key', fallback=None)
UI_USER = config_reader.get('SETTINGS', 'ui_user', fallback='admin')
UI_PASS = config_reader.get('SETTINGS', 'ui_pass', fallback='password')

# Algorithm Defaults
DEFAULT_MAX_WITHDRAW = config_reader.getfloat('SETTINGS', 'default_max_withdraw', fallback=3776.0)

# Filter Settings (Migrated from filter.py)
FILTER_MIN_AMOUNT = config_reader.getfloat('FILTERS', 'min_amount', fallback=1.0)
FILTER_MAX_WITHDRAW_RATIO = config_reader.getfloat('FILTERS', 'max_withdraw_ratio', fallback=30.0)
FILTER_MAX_ROLLOVER_MULTIPLIER = config_reader.getfloat('FILTERS', 'max_rollover_multiplier', fallback=30.0)
FILTER_MIN_MAX_WITHDRAW = config_reader.getfloat('FILTERS', 'min_max_withdraw', fallback=1.0)
FILTER_MAX_MAX_WITHDRAW = config_reader.getfloat('FILTERS', 'max_max_withdraw', fallback=15.0)

def get_proxies():
    """Reads proxy list from proxies.txt."""
    proxy_path = 'in/proxies.txt'
    if os.path.exists(proxy_path):
        with open(proxy_path, 'r', encoding='utf-8') as proxy_file:
            return [line.strip() for line in proxy_file if line.strip()]
    return []

def parse_targets_and_credentials(force_shuffle=False):
    """
    Parses URLs from urls.txt and Credentials from config.ini.
    Returns: (list_of_urls, list_of_credential_tuples)
    """
    all_urls = []
    if os.path.exists('in/urls.txt'):
        with open('in/urls.txt', 'r', encoding='utf-8') as url_file:
            all_urls = [line.strip() for line in url_file if line.strip()]
    
    # Filter for active URLs only (exclude Purgatory/Pruned)
    try:
        non_active_urls = [row[0] for row in database.Q("SELECT url FROM t WHERE status IN ('purgatory', 'pruned')")]
        active_urls = [u for u in all_urls if u not in non_active_urls]
    except:
        active_urls = all_urls
    
    # Sorting / Shuffling Logic
    if force_shuffle or random.random() < 0.1:
        # Exploration mode
        random.shuffle(active_urls)
    else:
        # Exploitation mode (Priority by PV)
        priorities = filter_module.get_url_priorities()
        active_urls.sort(key=lambda x: priorities.get(x, 0), reverse=True)
    
    # Extract credentials from [U1], [U2], etc. sections
    credentials = []
    for section in config_reader.sections():
        if section.startswith('U') and section[1:].isdigit():
            user = config_reader.get(section, 'u', fallback=None)
            password = config_reader.get(section, 'p', fallback=None)
            if user and password:
                credentials.append((user, password))
    
    return active_urls, credentials

# Compatibility Aliases
UA = USER_AGENT
TO = TIMEOUT
g_px = get_proxies
p = parse_targets_and_credentials
C = config_reader
