"""Exact rational certificate, not a statistical fit or any assumed zeta data.
Uses Ingham (1.2), Huxley (1.3), Guth--Maynard Theorem 1.2 per arXiv:2405.20552.
Beta bins, upward-rounded density bins, both endpoints of affine theta interval.
"""
from fractions import Fraction as F
from math import ceil
q=1024
K=65536
bins=list(range(q//2,q))
def density(s):
    return min(3*(1-s)/(2-s), 3*(1-s)/(3*s-1), 15*(1-s)/(3+5*s))
D={j:ceil(K*density(F(j,q))) for j in bins}
def bound(A,B):
    den=2*K*B*q
    best=-10**100
    for j in bins:
        for k in bins:
            d=D[j]+D[k]
            n=(j+k+2-q)*2*K*B+A*q*min(2*d-K,d)
            if n>best:
                best=n
                pair=(j,k)
    high=F(best,den)
    assert high<F(5,6)
    print("theta",F(A,B),"exponent upper bound",high,float(high),"maximizing upper-bin",pair,
          "strict threshold gap",F(5,6)-high)
    return high
if __name__=="__main__":
    assert all(F(D[i],K)>=density(F(i,q)) for i in bins)
    print("Scheme q,K,ordered pair count",q,K,len(bins)**2)
    h=max(bound(1,2), bound(4,7))
    print("largest bound on whole theta interval",h,float(h))
