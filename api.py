import network as n

def get_api_endpoint(base_url):
    """Constructs the standard PHP API endpoint for a given base URL."""
    return f"{base_url.rstrip('/')}/api/v1/index.php"

def fetch_sync_data(session, endpoint_url, merchant_id, access_token, access_id):
    """Fetches synchronized bonus/promotion data from the site API."""
    payload = {
        "module": "/users/syncData",
        "merchantId": merchant_id,
        "accessToken": access_token,
        "accessId": access_id,
        "domainId": "0",
        "walletIsAdmin": ""
    }
    return n.post_json(session, endpoint_url, payload)
