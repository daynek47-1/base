import network as n
def ln(s,u,l,p,m):
 r=n.p(s,u,{"module":"/users/login","mobile":l,"password":p,"merchantId":m,"domainId":"0","accessId":"","accessToken":"","walletIsAdmin":""})
 return r.get('data',{})