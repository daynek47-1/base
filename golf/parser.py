e=lambda t,v:t.split(f'var {v} = ')[1].split(';')[0].strip('" ')if f'var {v} = 'in t else(_ for _ in()).throw(ValueError(f"Missing {v}"))
M=lambda t:(e(t,'MERCHANTID'),e(t,'MERCHANTNAME'))
