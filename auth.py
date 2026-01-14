import network as n
def login(s,u,l,p,m):
 r=n.P(s,u,{"module":"/users/login","mobile":l,"password":p,"merchantId":m,"domainId":"0","accessId":"","accessToken":"","walletIsAdmin":""})
 return r.get('data',{})
