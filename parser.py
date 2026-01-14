def e(t, v):
    try:
        return t.split(f'var {v} = ')[1].split(';')[0].strip('" ')
    except IndexError:
        raise ValueError(f"Missing {v}")

def g_md(t):
    return e(t, 'MERCHANTID'), e(t, 'MERCHANTNAME')