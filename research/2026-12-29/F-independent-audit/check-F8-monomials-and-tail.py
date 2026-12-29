"""Independent monomial proof and Legendre-tail checks, using integer compositions."""
from fractions import Fraction as F
from itertools import product
from math import factorial as fac, comb
from functools import lru_cache
@lru_cache(None)
def compositions(m,k):
    if k==0:return [()] if m==0 else []
    return [(x,)+r for x in range(1,m-k+2) for r in compositions(m-x,k-1)]
def monomial(m,n):
    out=F(0)
    for k in range(1,min(m,n)+1):
        v=F(0)
        for a,b in product(compositions(m,k),compositions(n,k)):
            c=F(1)
            for x,y in zip(a,b):
                c*=F(fac(x+y-1),fac(x)*fac(y))
            v+=c
        out+=v/F(fac(k))
    return out*F(fac(m)*fac(n),fac(m+n-1))
def check():
    for m,n in product(range(1,8),repeat=2):
        assert monomial(m,n)==F(m*n,m+n-1)
    last=F(1,4);T=F(0)
    for r in range(161):
        b=F(comb(2*r,r),4**r)
        c=F(comb(2*r+2,r+1),4**(r+1))
        a=(b+c)**2/(4*(4*r+3))
        assert a==(b*b-c*c)/4
        T+=a
        assert T+c*c/4==last
    print('PASS 49 raw ordered-composition Dirichlet inner products and 161 exact Legendre energy telescopes')
check()
