import difflib as d,re
C=lambda n:' '.join(re.sub(r'<[^>]+>','',n or'').split()).lower()
N=lambda s:re.findall(r'\d+',s)
R=lambda s:re.findall(r'\b(i{1,3}|iv|v|vi{1,3}|ix|x)\b',s)
S=lambda a,b:d.SequenceMatcher(None,C(a),C(b)).ratio()
M=lambda a,b,t=.85:(c:=C(a),e:=C(b),c and e and d.SequenceMatcher(None,c,e).ratio()>=t and not(N(c)!=N(e)and N(c)and N(e))and not(R(c)!=R(e)and R(c)and R(e)))[-1]if a and b else not a and not b
