from mpmath import mp, mpf, pi, log, euler, zeta, pslq, catalan, nstr
mp.dps = 38
FP0 = mpf('0.7623821881354535304736048091272960605901'); c0 = mpf('2.0090598868613088079643734343191623')
b1 = [pi*FP0, mpf(1), log(2*pi), log(2), euler, zeta(-1, derivative=1), pi, pi**2, zeta(3)]
print('FP0 basis [pi*FP,1,log2pi,log2,gamma,zeta\'(-1),pi,pi^2,zeta3]:', pslq(b1, maxcoeff=10**4, maxsteps=10**5))
b2 = [c0, mpf(1), pi, pi**2, log(2), log(pi), euler, zeta(3), catalan]
print('int Xi^2 basis [c0,1,pi,pi^2,log2,logpi,gamma,zeta3,G]:', pslq(b2, maxcoeff=10**4, maxsteps=10**5))
