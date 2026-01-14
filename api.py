import network as n

def g_au(u):
    return f"{u.rstrip('/')}/api/v1/index.php"

def f_d(s, u, m, t, a):
    return n.p(s, u, {
        "module": "/users/syncData",
        "merchantId": m,
        "accessToken": t,
        "accessId": a,
        "domainId": "0",
        "walletIsAdmin": ""
    })