# Revision checks for the nuclear statistics (referee physics findings 3, 4, 7, 9).
import numpy as np, json, csv, sys
from scipy import stats, optimize, special
rng = np.random.default_rng(20261124)
rows=[]
with open(sys.argv[1]) as f:
    for line in f:
        if line.startswith('#') or line.startswith('E_eV'): continue
        p=line.strip().split(',')
        rows.append((float(p[0]),int(p[1]),float(p[3]),float(p[4]),float(p[7])))
rows=np.array(rows)
def rmean(E):
    s=np.diff(np.sort(E)); r=np.minimum(s[:-1],s[1:])/np.maximum(s[:-1],s[1:]); return r.mean(), len(r), r.std(ddof=1)/np.sqrt(len(r))
out={}
s0=rows[(rows[:,1]==0)&(rows[:,0]>0)]
p1=rows[(rows[:,1]==1)&(rows[:,0]>0)]
for hi in (1000.,2500.,10000.):
    E=s0[s0[:,0]<=hi,0]; out[f'N_l0_0-{int(hi)}']=len(E); out[f'r_0-{int(hi)}']=rmean(E)
w=s0[s0[:,0]<=2500.]
strong=w[w[:,4]>=0.20e-3]
out['N_weak_lt_0.2meV']=int((w[:,4]<0.20e-3).sum()); out['N_strong']=len(strong); out['r_strong']=rmean(strong[:,0])
out['N_p_0-2500']=int((p1[:,0]<=2500).sum())
out['mean_spacing_0-1000']= float((w[w[:,0]<=1000,0].max()-w[:,0].min())/( (w[:,0]<=1000).sum()-1))
# data-side sensitivity
def rem(E,f,n=2000):
    v=[rmean(E[rng.random(len(E))>f])[0] for _ in range(n)]; return float(np.mean(v)),float(np.std(v))
out['data_remove20pct_random']=rem(w[:,0],0.2)
pE=p1[p1[:,0]<=2500,0]
for frac in (0.03,0.05,0.10):
    k=int(round(frac*len(w))); v=[rmean(np.concatenate([w[:,0],rng.choice(pE,k,replace=False)]))[0] for _ in range(2000)]
    out[f'data_admix_{frac}_l1']=(float(np.mean(v)),float(np.std(v)),k)
# ensembles
def spec(beta,n=500):
    if beta==1:
        A=rng.normal(size=(n,n)); H=(A+A.T)/2
    else:
        A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); H=(A+A.conj().T)/2
    return np.linalg.eigvalsh(H)
res={}
M=600
for beta in (1,2):
    full=[];miss=[];admix=[];nm=[]
    for _ in range(M):
        e=spec(beta); c=len(e)//2
        seg=e[c-57:c+57]
        full.append(rmean(seg)[0])
        keep=seg[rng.random(114)>0.2]; miss.append(rmean(keep)[0]); nm.append(len(keep))
        k=6; extra=rng.uniform(seg.min(),seg.max(),k); admix.append(rmean(np.concatenate([seg,extra]))[0])
    res[beta]=dict(full=(np.mean(full),np.std(full)),miss20=(np.mean(miss),np.std(miss),np.mean(nm)),admix5pct=(np.mean(admix),np.std(admix)))
pv=[]
for _ in range(4000):
    e=np.cumsum(rng.exponential(size=114)); pv.append(rmean(e)[0])
res['poisson']=(np.mean(pv),np.std(pv))
out['ensembles_N114']={str(k):v for k,v in res.items()}
# widths: ML nu with bootstrap, parametric-bootstrap KS
def nu_ml(x):
    x=x/x.mean(); L=np.log(x).mean()
    f=lambda nu: np.log(nu/2)-special.digamma(nu/2)+L   # gamma shape k=nu/2, mean 1
    return optimize.brentq(f,0.05,50)
for hi in (2500.,10000.):
    g=s0[s0[:,0]<=hi,4]; x=g/g.mean()
    nu=nu_ml(x); bs=[nu_ml(rng.choice(x,len(x))) for _ in range(2000)]
    D=stats.kstest(x,lambda t: stats.chi2.cdf(t,1)).statistic
    Dn=[]
    for _ in range(4000):
        y=rng.chisquare(1,len(x)); y/=y.mean(); Dn.append(stats.kstest(y,lambda t: stats.chi2.cdf(t,1)).statistic)
    out[f'widths_0-{int(hi)}']=dict(nu=nu,nu_boot_sd=float(np.std(bs)),KS_D=float(D),p_parametric=float((np.array(Dn)>=D).mean()),relvar=float(x.var()))
print(json.dumps(out,indent=1,default=float))
