import network as n,os,pickle as pk
def login(s,u,l,p,m):
 f=f'st/{l}.p'
 if os.path.exists(f):
  d,c=pk.load(open(f,'rb'))
  s.cookies.update(c);return d
 r=n.P(s,u,{"module":"/users/login","mobile":l,"password":p,"merchantId":m,"domainId":"0","accessId":"","accessToken":"","walletIsAdmin":""})
 if'data'in r:os.makedirs('st',exist_ok=1);pk.dump((r['data'],s.cookies),open(f,'wb'))
 return r.get('data',{})
