import json

H="url,merchant_name,external_id,bonus_name,transactiontype,bonusfixed,amount,minwithdraw,maxwithdraw,rollover,balance,claimconfig,claimcondition,bonus,bonusrandom,reset,mintopup,maxtopup,referlink,perceived_value,is_new".split(',')

CONF_KEYS = [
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

# Update Headers for CSV exports to include conf_ fields
H_EXT = H + [f"conf_{k}" for k in CONF_KEYS]

nm=lambda b:{k.lower():v for k,v in b.items()}

def extract_config(b):
    """
    Extracts flattened config fields from a bonus object.
    """
    cc = b.get('claimconfig')
    if isinstance(cc, str):
        try: cc = json.loads(cc)
        except: cc = {}
    elif not isinstance(cc, dict):
        cc = {}
        
    res = {}
    for k in CONF_KEYS:
        val = cc.get(k)
        if isinstance(val, (list, dict)):
            val = json.dumps(val)
        res[f"conf_{k}"] = str(val) if val is not None else None
    return res

# Updated rw to map internal scraper keys to verbose CSV headers
def rw(b, u, m, p, n):
    # Base dict from scraped data (b)
    base = {k: b.get(k, b.get(k.upper(), '')) for k in H}
    
    # Overwrites
    base['url'] = u
    base['merchant_name'] = m
    base['perceived_value'] = p
    base['is_new'] = n
    
    # Map old keys if missing
    if not base.get('external_id'): base['external_id'] = b.get('id', '')
    if not base.get('bonus_name'): base['bonus_name'] = b.get('name', '')
    
    return base
