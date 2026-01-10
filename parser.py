def e(t,v):
 try:return t.split(f'var {v} = ')[1].split(';')[0].strip('" ')
 except IndexError:raise ValueError(f"Missing {v}")
get_merchant_details=lambda t:(e(t,'MERCHANTID'),e(t,'MERCHANTNAME'))
