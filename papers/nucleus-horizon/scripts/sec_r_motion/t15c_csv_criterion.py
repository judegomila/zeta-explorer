"""Criterion of Csordas, Smith and Varga for the pair of zeros 9, 10: dx^2 g_K < 4/5 is required for lambda_K.
g_K = sum over the other zeros (both signs) of (x_K - x_j)^-2 + (x_{K+1} - x_j)^-2, x = 2 gamma. Result: 1.27, 1.30, 1.31
with 60, 200, 400 zeros: not met.   Usage: python t15c_csv_criterion.py   (mpmath; about 1 minute)"""
import mpmath as mp
g=[float(mp.zetazero(n).imag) for n in range(1,401)]
x=[2*v for v in g]
K=8
for N in (60,200,400):
    xs=[-v for v in x[:N]]+x[:N]
    s=sum((x[K]-v)**-2+(x[K+1]-v)**-2 for v in xs if v not in (x[K],x[K+1]))
    dx2=(x[K+1]-x[K])**2
    print(N, 'g_K', s, 'dx^2 g_K', dx2*s)
