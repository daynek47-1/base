H="url,mname,id,name,transactiontype,bonusfixed,amount,minwithdraw,maxwithdraw,rollover,balance,claimconfig,claimcondition,bonus,bonusrandom,reset,mintopup,maxtopup,referlink,perceived_value,is_new".split(',')
nm=lambda b:{k.lower():v for k,v in b.items()}
rw=lambda b,u,m,p,n:{**{k:b.get(k,b.get(k.upper(),''))for k in H[:-2]},'url':u,'mname':m,'perceived_value':p,'is_new':n}
