"""Exact Bernstein/permutation-type lower sums; integer arithmetic, no random sampling."""
from math import factorial, comb
from fractions import Fraction as F
from collections import defaultdict
import sys

def cycle_bounds(M):
    fac=factorial(M); den=fac*(1<<M)
    # H[a]=sum_B binom(M,B)*(B-a)_+, no 2^M normalization yet.
    H=[sum(comb(M,b)*(b-a) for b in range(a+1,M+1)) for a in range(M+1)]
    C,P,N=defaultdict(int),defaultdict(int),defaultdict(int)
    def rec(rem,last,mult,k,d,poly):
        if rem==0:
            sz=fac//d
            assert sz*d==fac
            signed=sum(p*h for p,h in zip(poly,H))
            C[k]+=sz; P[k]+=sz*max(signed,0); N[k]+=sz*max(-signed,0)
            if k>1 and k%2:assert signed==0
            if k==4:assert signed<=0
            return
        # all partitions of remaining mass with parts >= last, including repeated parts
        for m in range(last,rem+1):
            r=rem-m
            if 0<r<m:continue
            j=mult+1 if m==last else 1
            a=poly.copy()+[0]*m
            for z,p in enumerate(poly):a[z+m]-=p
            rec(r,m,j,k+1,d*m*j,a)
    rec(M,1,0,0,1,[1])
    assert sum(C.values())==fac
    assert sum(P.values())-sum(N.values())==den-fac
    assert P[1]*2==den and N[1]==0
    sp=sum(P[k]-N[k] for k in range(2,M+1,2))
    assert 2*(sp+fac)==den
    return {k:F(P[k],den) for k in range(2,M+1,2)}, {k:F(N[k],den) for k in range(2,M+1,2)}

if __name__=='__main__':
    prev={}
    for M in map(int,sys.argv[1:] or (16,24,32,40,48)):
        P,N=cycle_bounds(M)
        assert all(P[k]>=x for k,x in prev.items() if k<=M)
        print("M",M,"k2+",float(P[2]),"k4-",float(N[4]),"k6+",float(P.get(6,0)),
              "sum k>=6 even positive",float(sum(P[k] for k in P if k>=6)),flush=True)
        prev=P
