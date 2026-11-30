# check of the smooth-part routine at a = 0 against vacuum/VACUUM.md: FP Z-bar(-1) = -0.054970580441587032968634719030879258
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('../data/', 's12_balance')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import re as _re
src = open(_P('constants.py')).read()
i0 = src.index("def theta_p"); i1 = src.index("out = {}")
hdr = src[:src.index("def xi_reg")]
exec(hdr + src[i0:i1])
a = mpf(0); sig = mpf(1)/2; d = {}
blk = src[src.index("    EH = a*a/4"):src.index("    for nm in 'AB':\n        d[f'Res_total")]
exec("\n".join(l[4:] for l in blk.splitlines()))
print('Sm_zeta(a=0) =', nstr(d['Sm_zeta'], 34), ' diff from VACUUM.md:', nstr(d['Sm_zeta'] - mpf('-0.054970580441587032968634719030879258'), 5), 'check', nstr(d['check_d2_plus_EHur'], 5))
