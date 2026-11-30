import time, sys
from rlib import *
for name, X in FUNCS.items():
    t=time.time(); v = X(acb(arb('3.1'), arb('0.7'))); dt=time.time()-t
    print(name, s40(v), 'time', dt)
    print('  real on axis:', s40(X(acb(7.3))), ' even:', s40(X(acb(-7.3))))
    t=time.time()
    for k in range(50): X(acb(50+k, 0.1))
    print('  per eval', (time.time()-t)/50)
print('G1 zero check', s40(Xi(acb(G1))), 'G2', s40(Xi(acb(G2))))
print(s40(Xdisp(acb(GS, BD))), s40(Xdh(acb(arb('85.699348485377592'), arb('0.308517182456637')))))
