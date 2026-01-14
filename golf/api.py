import network as n
U=lambda u:f"{u.rstrip('/')}/api/v1/index.php"
F=lambda s,u,m,t,a:n.P(s,u,{"module":"/users/syncData","merchantId":m,"accessToken":t,"accessId":a,"domainId":"0","walletIsAdmin":""})
