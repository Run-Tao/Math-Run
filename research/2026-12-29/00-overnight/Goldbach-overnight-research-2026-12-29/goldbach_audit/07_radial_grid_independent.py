"""Independent integer check extending radial envelope to theta 577/1000.
No numerical zeta data or floating comparisons used."""
from fractions import Fraction as F
from math import ceil
q=4096
K=2**19
bins=range(q//2,q)
def D(s):
    return min(3*(1-s)/(2-s),3*(1-s)/(3*s-1),15*(1-s)/(3+5*s))
Ds={j:ceil(K*D(F(j,q))) for j in bins}
assert all(F(Ds[j],K)>=D(F(j,q)) for j in bins)
for A,B in ((1,2),(577,1000)):
    den=2*K*B*q
    best=-10**100
    for j in bins:
        dj=Ds[j]
        base=(j+2-q)*2*K*B
        for k in bins:
            d=dj+Ds[k]
            n=base+k*2*K*B+A*q*min(2*d-K,d)
            if n>best:
                best=n
                pair=(j,k)
    f=F(best,den)
    assert f<F(5,6)
    print('theta',F(A,B),'upper bound',f,'strict gap',F(5,6)-f,'pair',pair)

