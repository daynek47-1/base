import network as n

def login(session, url, mobile, password, merchant_id):
    """Performs login and returns user data."""
    payload = {
        "module": "/users/login",
        "mobile": mobile,
        "password": password,
        "merchantId": merchant_id,
        "domainId": "0",
        "accessId": "",
        "accessToken": "",
        "walletIsAdmin": ""
    }
    response_data = n.post_json(session, url, payload)
    return response_data.get('data', {})
