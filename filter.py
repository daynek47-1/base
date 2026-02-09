import re
import datetime
import db as d
import hashlib
from math import pow, log2, log10
from deduplication import is_fuzzy_match
from urllib.parse import urlparse

def safe_float(value, default=0.0):
    """Safely converts a value to float, handling strings and nested dicts."""
    if isinstance(value, (int, float)): 
        return float(value)
    if isinstance(value, str):
        try: 
            return float(value)
        except: 
            return default
    if isinstance(value, dict):
        # Try common keys if value is a dictionary
        return safe_float(value.get('value', value.get('amount', default)), default)
    return default

def is_fuzzy_duplicate(name, existing_names, threshold=0.80):
    """
    Checks if 'name' is a fuzzy duplicate of any entry in 'existing_names'.
    Returns the matching existing name if found, else None.
    """
    for existing_name in existing_names:
        if is_fuzzy_match(name, existing_name, threshold):
            return existing_name
    return None

def generate_fingerprint(bonus_dict):
    """Generates a SHA256 hash based on core bonus parameters to identify identical offers."""
    # Salted string components
    components = [
        str(bonus_dict.get('name')),
        str(bonus_dict.get('amount')),
        str(bonus_dict.get('rollover')),
        str(bonus_dict.get('minwithdraw')),
        str(bonus_dict.get('maxwithdraw'))
    ]
    raw_string = "|".join(components)
    return hashlib.sha256(raw_string.encode()).hexdigest()

def get_url_priorities():
    """
    Calculates scraping priority for all active URLs.
    Priority is based on the total Perceived Value (PV) of known bonuses 
    on the site and its domain mirrors.
    """
    try:
        # Aggregate PV per URL from the bonuses table
        results = d.Q("""
            SELECT t.url, IFNULL(SUM(b.perceived_value), 0) 
            FROM t 
            LEFT JOIN b ON t.url = b.url 
            WHERE t.status = 'active' 
            GROUP BY t.url
        """)
        
        domain_scores = {}
        url_scores = {}
        for url, total_pv in results:
            pv_float = safe_float(total_pv)
            url_scores[url] = pv_float
            try:
                domain = urlparse(url).netloc
                if domain:
                    domain_scores[domain] = domain_scores.get(domain, 0.0) + pv_float
            except: 
                pass
            
        # Final Priority Score = Site's specific PV + Total PV of its parent domain
        priorities = {}
        for url, pv_float in url_scores.items():
            try:
                domain = urlparse(url).netloc
                priorities[url] = pv_float + domain_scores.get(domain, 0.0)
            except:
                priorities[url] = pv_float
                
        return priorities
    except Exception as e:
        print(f"Error calculating priorities: {e}")
        return {}

def extract_expiration(text):
    """Extracts a datetime object from a string containing various date formats."""
    if not text: 
        return None
    text_str = str(text)
    # Patterns: YYYY-MM-DD, DD/MM/YYYY, DD-MM-YYYY, DD/MM
    patterns = [r'\d{4}-\d{2}-\d{2}', r'\d{2}/\d{2}/\d{4}', r'\d{2}-\d{2}-\d{4}', r'\d{2}/\d{2}']
    for pattern in patterns:
        match = re.search(pattern, text_str)
        if match:
            date_str = match.group()
            try:
                # Default to AEST (UTC+10) for project consistency
                tz = datetime.timezone(datetime.timedelta(hours=10))
                
                if '-' in date_str and len(date_str) == 10:
                    if date_str.startswith('20'): # YYYY-MM-DD
                        return datetime.datetime.strptime(date_str, "%Y-%m-%d").replace(tzinfo=tz)
                    else: # DD-MM-YYYY
                        return datetime.datetime.strptime(date_str, "%d-%m-%Y").replace(tzinfo=tz)
                
                if '/' in date_str:
                    if len(date_str) == 10: # DD/MM/YYYY
                        return datetime.datetime.strptime(date_str, "%d/%m/%Y").replace(tzinfo=tz)
                    if len(date_str) == 5: # DD/MM (Append current year)
                        return datetime.datetime.strptime(date_str + "/2026", "%d/%m/%Y").replace(tzinfo=tz)
            except: 
                pass
    return None

def calculate_perceived_value(bonus_dict):
    """
    Calculates the 'Beatability' score using V14 of the PV Algorithm.
    Balances rewards (amount, max withdraw) against penalties (min withdraw, rollover).
    """
    amount = safe_float(bonus_dict.get('amount', 0))
    if amount <= 0: 
        return 0
    
    max_withdraw = safe_float(bonus_dict.get('maxwithdraw', 0))
    # Default high limit if not specified (Standard Freemium Tier)
    if max_withdraw <= 0: 
        import config
        max_withdraw = config.DEFAULT_MAX_WITHDRAW
    
    min_withdraw = safe_float(bonus_dict.get('minwithdraw', 0))
    rollover = safe_float(bonus_dict.get('rollover', 0))
    
    # Core Formula Components
    reward_scaling = 10 * log2(max_withdraw + 1)
    bonus_magnitude = 1 + 0.2 * log10(amount + 1)
    numerator = reward_scaling * bonus_magnitude
    
    # Withdrawal Difficulty Penalty
    difficulty_ratio = max(1, max(min_withdraw, amount * rollover) / amount)
    difficulty_penalty = pow(difficulty_ratio, 1.25)
    rollover_penalty = 1 + rollover / 20
    denominator = difficulty_penalty * rollover_penalty
    
    perceived_value = numerator / denominator
    return max(0.0, perceived_value)

import config

def should_filter_bonus(bonus_dict):
    """
    Implements business rules for filtering bonuses from output.
    Rules are now configurable via config.py (FILTERS section).
    """
    try:
        name = str(bonus_dict.get('name', bonus_dict.get('bonus_name', ''))).lower()
        condition = str(bonus_dict.get('claimcondition', '')).lower()
        
        if any(k in name or k in condition for k in ['telegram', 'download', 'app']):
            return True

        amount = safe_float(bonus_dict.get('amount', bonus_dict.get('bonusfixed', 0)))
        if amount < config.FILTER_MIN_AMOUNT:
            return True
            
        min_withdraw = safe_float(bonus_dict.get('minwithdraw', 0))
        ratio = min_withdraw / amount if amount > 0 else 0
        if ratio > config.FILTER_MAX_WITHDRAW_RATIO:
            return True
            
        rollover = safe_float(bonus_dict.get('rollover', 0))
        if rollover > config.FILTER_MAX_ROLLOVER_MULTIPLIER * amount:
            return True
            
        max_withdraw = safe_float(bonus_dict.get('maxwithdraw', 0))
        if config.FILTER_MIN_MAX_WITHDRAW <= max_withdraw <= config.FILTER_MAX_MAX_WITHDRAW:
            return True
            
    except Exception as e:
        print(f"Error in filter logic: {e}")
        return True # Default to safe (filter out) on error
        
    return False

def is_high_value(bonus_dict):
    """
    Identifies 'High Value' bonuses:
    - Best bonuses/commissions/loss rebates/rollover $1+
    - Downline first deposit / share bonuses
    - Max withdraw 50+
    """
    amount = safe_float(bonus_dict.get('amount', bonus_dict.get('bonusfixed', 0)))
    if amount < 1:
        return False

    max_withdraw = safe_float(bonus_dict.get('maxwithdraw', 0))
    if max_withdraw < 50:
        return False

    name = str(bonus_dict.get('name', bonus_dict.get('bonus_name', ''))).lower()
    condition = str(bonus_dict.get('claimcondition', '')).lower()
    
    keywords = [
        'commission', 'rebate', 'loss', 'rollover', 
        'downline', 'first deposit', 'share'
    ]
    
    # Also include high PV bonuses regardless of keywords if amount is good
    if any(k in name or k in condition for k in keywords):
        return True
        
    pv = calculate_perceived_value(bonus_dict)
    if pv > 10: # Threshold for 'best' bonuses
        return True

    return False

# Compatibility Aliases
s_fl = safe_float
i_fd = is_fuzzy_duplicate
g_fp = generate_fingerprint
g_up = get_url_priorities
e_ex = extract_expiration
c_pv = calculate_perceived_value
s_fb = should_filter_bonus
i_hv = is_high_value
