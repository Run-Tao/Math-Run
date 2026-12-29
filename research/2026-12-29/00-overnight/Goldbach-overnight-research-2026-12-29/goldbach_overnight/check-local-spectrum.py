"""Exact rational checks of valuation probabilities and reflected Walsh spectra."""
from fractions import Fraction
from itertools import product, combinations
from collections import Counter
from math import prod
from pathlib import Path
import json
def vp(n,p,M):
    if n==0:return M
    k=0
    while k<M and n%p==0:k+=1;n//=p
    return k
def omega(p,v,i,j):
    scale=lambda t:Fraction(p-1,p**(t+1))
    if i<j and i==v:return scale(j)
    if j<i and j==v:return scale(i)
    if i==j and i<v:return scale(i)
    if i==j and i==v:return Fraction(p-2,p**(v+1))
    return Fraction()
stats=dict(valuation_pairs=0,walsh_examples=0,odd_spectral_cases=0)
for p in (2,3,5,7):
    M=4;Q=p**M
    for N in range(1,min(Q,42)):
        v=vp(N,p,M)
        C=Counter((vp(n,p,M),vp((N-n)%Q,p,M)) for n in range(Q))
        for i,j in product(range(M),repeat=2):
            assert Fraction(C[i,j],Q)==omega(p,v,i,j),(p,N,i,j)
            stats['valuation_pairs']+=1
for ps in ((2,3,5),(3,5,7),(3,5,7,11)):
    W=prod(ps)
    # Use unnormalized basis Y_p=p*1_{p|n}−1 with variance p−1.
    for N in range(2,42,2):
        for seed in range(3):
            f=lambda bits: (sum((j+2)*b for j,b in enumerate(bits))+seed)**2-3*sum(bits)+7*prod(bits)
            data=[f(tuple(int(n%p==0) for p in ps)) for n in range(W)]
            avg=Fraction(sum(data),W)
            E=Fraction(sum(data[n]*data[(N-n)%W] for n in range(W)),W)
            var=Fraction(sum(x*x for x in data),W)-avg*avg
            pred=Fraction()
            for k in range(len(ps)+1):
                for S in combinations(ps,k):
                    norm=prod(p-1 for p in S)
                    coeff=Fraction(sum(data[n]*prod(p*int(n%p==0)-1 for p in S) for n in range(W)),W*norm)
                    lam=prod(Fraction(1) if N%p==0 else Fraction(-1,p-1) for p in S)
                    pred+=coeff*coeff*norm*lam
            assert pred==E
            stats['walsh_examples']+=1
            if 2 not in ps:
                assert E>=avg*avg-var/2
                stats['odd_spectral_cases']+=1
print(json.dumps(stats,indent=2))
Path(__file__).with_name("local-spectrum-certificate.json").write_text(json.dumps(stats,indent=2)+"\n")
