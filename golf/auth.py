import network as n
login=lambda s,u,l,p,m:n.P(s,u,{"module":"/users/login","mobile":l,"password":p,"merchantId":m,"domainId":"0","accessId":"","accessToken":"","walletIsAdmin":""}).get('data',{})
