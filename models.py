import json

# Base headers for bonus discovery
BONUS_HEADERS = "url,merchant_name,external_id,bonus_name,transactiontype,bonusfixed,amount,minwithdraw,maxwithdraw,rollover,balance,claimconfig,claimcondition,bonus,bonusrandom,reset,mintopup,maxtopup,referlink,perceived_value,ratio,is_new".split(',')

# Keys within the 'claimconfig' JSON field that we want to flatten into dedicated columns
CONFIGURATION_KEYS = [
    'startDate', 'max_round', 'claimTime', 'mobileAppOnly', 'registerBeforeDate', 
    'mustJoinTelegramChannel', 'maxCount', 'registerDate', 'withdrawLessThan', 
    'ignoreTrxAmount', 'walletId', 'reset', 'initialFreeTurnover', 'changeGameld', 
    'changeGameId', 'onlyCheckIsDeposited', 'maxWithdrawTimeDeposit', 'minCount', 
    'fixRT', 'showIfAmount', 'maxWithdrawTimeAmount', 'claimGroup', 'rollover', 
    'displayDescriptionOnly', 'customBonus', 'hidewhenNA', 'offUsernames', 
    'initialFreeAmount', 'initial_free_limit', 'lastWeekTotalDepositPercent', 
    'max_withdraw', 'creditLessThan', 'resetHour', 'displayAngpaoText', 
    'deposit_free_limit', 'min_withdraw'
]

# Extended headers for CSV exports including flattened configuration fields
EXTENDED_BONUS_HEADERS = BONUS_HEADERS + [f"conf_{key}" for key in CONFIGURATION_KEYS]

def normalize_keys(bonus_dict):
    """Lowercases all keys in a dictionary for case-insensitive access."""
    return {key.lower(): value for key, value in bonus_dict.items()}

def extract_config_fields(bonus_dict):
    """
    Extracts and flattens nested JSON config fields from 'claimconfig' 
    into a flat dictionary prefixed with 'conf_'.
    """
    try:
        claim_config = bonus_dict.get('claimconfig')
        if isinstance(claim_config, str):
            try: 
                claim_config = json.loads(claim_config)
            except json.JSONDecodeError: 
                claim_config = {}
        elif not isinstance(claim_config, dict):
            claim_config = {}
        
        flattened_config = {}
        for key in CONFIGURATION_KEYS:
            value = claim_config.get(key)
            if isinstance(value, (list, dict)):
                try:
                    value = json.dumps(value)
                except:
                    value = str(value)
            flattened_config[f"conf_{key}"] = str(value) if value is not None else None
        return flattened_config
    except Exception as e:
        print(f"Error flattening config: {e}")
        return {f"conf_{k}": None for k in CONFIGURATION_KEYS}

def map_bonus_to_row(bonus_data, site_url, merchant_name, pv_score, is_new):
    """
    Maps a raw bonus dictionary from the scraper to the standardized CSV/DB header format.
    """
    # Create base dictionary mapping available keys to headers
    row = {header: bonus_data.get(header, bonus_data.get(header.upper(), '')) for header in BONUS_HEADERS}
    
    # Overwrite/Set specific fields
    row['url'] = site_url
    row['merchant_name'] = merchant_name
    row['perceived_value'] = pv_score
    row['is_new'] = is_new
    
    # Handle common alias mappings
    if not row.get('external_id'): 
        row['external_id'] = bonus_data.get('id', '')
    if not row.get('bonus_name'): 
        row['bonus_name'] = bonus_data.get('name', '')

    # Ratio calculation
    try:
        amt = float(str(row.get('amount', 0) or 0).replace(',', ''))
        mw = float(str(row.get('minwithdraw', 0) or 0).replace(',', ''))
        row['ratio'] = mw / amt if amt > 0 else 0
    except:
        row['ratio'] = 0
    
    return row

# Compatibility aliases
H = BONUS_HEADERS
H_EXT = EXTENDED_BONUS_HEADERS
nm = normalize_keys
rw = map_bonus_to_row