# Reproduces the owner's primon-gas "pressure" P(sigma, N) exactly as coded in
#   zeta-explorer-publisher/src/pages/SupercriticalPage.jsx:16-34   (t = 0, N = 46 primes <= 199)
#   zeta-explorer-publisher/src/math/supercritical.js:129-140        (complex s = sigma + i t, first numPrimes primes)
# and compares with the continued log zeta(sigma)/N and the N -> infinity asymptotics.
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)); _DATA = _os.path.join(_HERE, '..', '..', 'data')
def _P(p, _m=[('data/', 's16_fluid'), ('', 's16_fluid')]):  # maps the working-folder paths of the original run to the repository layout
    if p.endswith('.py'): return _os.path.join(_HERE, p)
    for pre, sub in _m:
        if p.startswith(pre):
            q = _os.path.join(_DATA, sub, p[len(pre):]); _os.makedirs(_os.path.dirname(q), exist_ok=True); return q
    return p
import mpmath as mp, json
mp.mp.dps = 30
def primes(n):
    out=[]; k=2
    while len(out)<n:
        if all(k%q for q in out if q*q<=k): out.append(k)
        k+=1
    return out
PR = primes(1300)
def logZN(sig, N, t=0.0):
    s = mp.mpc(sig, t)
    return sum(-mp.log(abs(1-mp.mpf(p)**(-s))) for p in PR[:N])
def P(sig,N,t=0.0): return logZN(sig,N,t)/N
def thermo(sig,N):
    # page formulas, exact derivatives instead of the page's h=1e-3 stencil
    L = [mp.log(p) for p in PR[:N]]
    x = [mp.e**(-sig*l) for l in L]
    lz = sum(-mp.log(1-xi) for xi in x)
    d1 = sum(-l*xi/(1-xi) for l,xi in zip(L,x))          # (log Z)'
    d2 = sum(l*l*xi/(1-xi)**2 for l,xi in zip(L,x))      # (log Z)''
    return dict(F=-lz/sig, S=lz-sig*d1, Cv=sig*sig*d2, P=lz/N, U=-d1)
sigs = [3,2.5,2,1.75,1.5,1.25,1.1,1.05,1.01,1.0,0.99,0.95,0.9,0.8,0.75,0.7,0.6,0.5]
Ns = [5,12,15,20,46,50]
rows=[]
print("TABLE 1  P(sigma,N) = (1/N) sum_{first N primes} -log(1-p^-sigma), t=0")
print("sigma  " + "  ".join(f"N={n:<7d}" for n in Ns) + "  log zeta(sigma)/46   log|zeta(sigma)|/46 (continued)")
for s in sigs:
    v=[P(s,n) for n in Ns]
    ex = mp.log(mp.zeta(s))/46 if s>1 else None
    cont = mp.log(abs(mp.zeta(s)))/46 if s!=1 else None
    rows.append(dict(sigma=s, P={n:float(x) for n,x in zip(Ns,v)}, logzeta_over_46=(float(ex) if ex is not None else None), logabszeta_cont_over_46=(float(cont) if cont is not None else None)))
    print(f"{s:<5} " + "  ".join(f"{float(x):9.5f}" for x in v) + "   " + (f"{float(ex):9.5f}" if ex is not None else "  diverges") + "   " + (f"{float(cont):9.5f}" if cont is not None else "   pole"))
print()
print("TABLE 2  page panel quantities at N=46 (primes<=199), exact derivatives")
print("sigma   logZ_N      F=-logZ/sigma   S=logZ-sigma*dlogZ   Cv=sigma^2 d2logZ   P=logZ/46   N*P/log zeta")
t2=[]
for s in sigs:
    d=thermo(s,46); lz=d['P']*46
    ratio = lz/mp.log(mp.zeta(s)) if s>1 else None
    t2.append(dict(sigma=s, logZ=float(lz), F=float(d['F']), S=float(d['S']), Cv=float(d['Cv']), P=float(d['P'])))
    print(f"{s:<5} {float(lz):10.5f} {float(d['F']):12.5f} {float(d['S']):14.5f} {float(d['Cv']):16.5f} {float(d['P']):12.5f}   " + (f"{float(ratio):.5f}" if ratio is not None else "-"))
print()
print("TABLE 3  cutoff dependence at fixed sigma: P(sigma,N) and N*P, N = 46, 168 (p<=997), 1229 (p<=9973)")
t3=[]
for s in [2,1.5,1.1,1.0,0.9,0.75,0.5]:
    line=[]
    for n in [46,168,1229]:
        lz=logZN(s,n); pN=PR[n-1]
        asym = (mp.mpf(pN)**(-s))/(1-s) if s<1 else None   # P ~ p_N^-sigma/(1-sigma)
        line.append((n,pN,float(lz),float(lz/n), float(asym) if asym is not None else None))
    t3.append(dict(sigma=s,rows=line))
    print(s, "  ".join(f"N={n}: logZ={lz:.4f} P={p:.5f}" + (f" [p_N^-s/(1-s)={a:.5f}]" if a is not None else "") for n,pN,lz,p,a in line))
print()
print("TABLE 4  viz default: N=12, t=14.13 (supercritical.js path, |1-p^-s|)")
t4=[]
for s in [3,2,1.5,1.0,0.75,0.5,0.25,0.1,0.0,-0.5,-1.0]:
    a=P(s,12,14.13); b=P(s,12,0.0) if s!=0 else mp.inf
    t4.append(dict(sigma=s,P_t1413=float(a),P_t0=(float(b) if s!=0 else None)))
    print(f"{s:<5} P(t=14.13)={float(a):9.5f}   P(t=0)={'inf' if s==0 else f'{float(b):9.5f}'}")
print()
# small sigma law: P ~ log(1/sigma) - mean(log log p)
N=46; m=sum(mp.log(mp.log(p)) for p in PR[:N])/N
for s in [0.1,0.01,0.001]:
    print("sigma->0+", s, float(P(s,N)), "vs log(1/sigma)-<loglog p> =", float(mp.log(1/mp.mpf(s))-m))
# sigma=1: Mertens
print("N*P at sigma=1, N=46:", float(logZN(1,46)), " Mertens gamma+loglog(199)=", float(mp.euler+mp.log(mp.log(199))))
json.dump(dict(table1=rows,table2=t2,table4=t4), open(_P("pressure_table.json"),"w"), indent=1)
