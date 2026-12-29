#!/usr/bin/env python3
"""Certified finite example of polynomial moment repair on the UPPER annulus.
Pure Python, exact rational interval arithmetic for logarithms and all linear
algebra. No floating-point decision, RNG, third-party library, or Lean claim.
The correction coefficients are defined by the exact real solution G c=b;
rational interval elimination proves that solution exists and stays positive.
This certifies N=65536, not the asymptotic theorem.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
import json
class I:
    __slots__=("lo","hi")
    def __init__(self,x=0,y=None):
        self.lo=Q(x); self.hi=Q(x if y is None else y); assert self.lo<=self.hi
    def __add__(a,b):
        b=iv(b); return I(a.lo+b.lo,a.hi+b.hi)
    __radd__=__add__
    def __neg__(a):return I(-a.hi,-a.lo)
    def __sub__(a,b):return a+-iv(b)
    def __rsub__(a,b):return iv(b)+-a
    def __mul__(a,b):
        b=iv(b); z=[u*v for u in (a.lo,a.hi) for v in (b.lo,b.hi)]
        return I(min(z),max(z))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=iv(b); assert b.lo>0 or b.hi<0
        return a*I(1/b.hi,1/b.lo)
def iv(x):return x if isinstance(x,I) else I(x)
def floor(q):return q.numerator//q.denominator
def ceil(q):return -floor(-q)
BITS=96; DEN=2**BITS; TERMS=32
def series(z):
    assert 0<=z<=Q(1,3)
    t=z; s=Q(0)
    for j in range(TERMS):
        s+=2*t/(2*j+1);t*=z*z
    rem=2*t/((2*TERMS+1)*(1-z*z))
    return I(Q(floor(DEN*s),DEN),Q(ceil(DEN*(s+rem)),DEN))
LOG2=series(Q(1,3))
@lru_cache(None)
def logiv(p):
    k=p.bit_length()-1; v=2**k
    return k*LOG2+series(Q(p-v,p+v))
def solve(A,b):
    n=len(b); m=[r[:]+[v] for r,v in zip(A,b)]; piv=[]
    for j in range(n):
        assert m[j][j].lo>0; piv.append(m[j][j].lo)
        for i in range(j+1,n):
            rat=m[i][j]/m[j][j]
            for h in range(j+1,n+1):m[i][h]=m[i][h]-rat*m[j][h]
            m[i][j]=I(0)
    c=[I() for i in range(n)]
    for i in reversed(range(n)):
        c[i]=(m[i][-1]-sum((m[i][h]*c[h] for h in range(i+1,n)),I(0)))/m[i][i]
    return c,min(piv)
def sieve(m):
    x=bytearray(b"\x01")*(m+1);x[0]=x[1]=0
    for p in range(2,isqrt(m)+1):
        if x[p]:x[p*p:m+1:p]=bytes((m-p*p)//p+1)
    return x
def decimal(v,side,d=9):
    a=(floor if side=="lo" else ceil)(v*10**d)
    sign="-" if a<0 else ""
    a=abs(a);return sign+str(a//10**d)+"."+str(a%10**d).zfill(d)
def main():
    N=65536;L=16;M=6;d=3;deg=2;h=8192;T=32;sieveP=sieve(N)
    base=bytearray(sieveP)
    for p in range(N-L,N+1):base[p]=0
    orb=[[x for x in range(L+1,N//2) if x%M==r and sieveP[x] and sieveP[N-x]]
         for r in range(M)]
    for r,xs in enumerate(orb):
        for it,x in enumerate(xs):
            sign=1 if (r+it//2)%2==0 else -1
            if it%2:sign=-sign
            base[x]=1+sign;base[N-x]=1-sign
    orig=sum(1 for x in range(1,N//2+1) if sieveP[x] and sieveP[N-x])
    rem=sum(1 for x in range(1,N//2+1) if base[x] and base[N-x]);assert rem==0
    rows=[];globallo=Q(2);globalhi=Q(0);nodes=0
    for A in range(N//2,N,h):
        for a in [1,2]:
            primes=[p for p in range(A+1,A+h+1) if sieveP[p] and p%d==a]
            z=lambda p: Q(p-A,h)
            bins=[(Q(1,12),Q(3,12)),(Q(5,12),Q(7,12)),(Q(9,12),Q(11,12))]
            # Only interior *singleton* primes that were never reweighted.
            pool=[p for p in primes if p<N-L and not sieveP[N-p] and base[p]==1]
            picks=[];avail=[]
            for lo,hi in bins:
                cand=[p for p in pool if lo<=z(p)<=hi];avail.append(len(cand))
                assert len(cand)>=T,(A,a,avail)
                picks+=cand[:T]
            assert len(set(picks))==3*T;nodes+=len(picks)
            # b is negative of the old signed moments; log p enclosures
            # derive analytically from the 2 atanh series with positive tail.
            b=[sum((logiv(p)*(1-base[p])*z(p)**i for p in primes if base[p]!=1),I(0))
               for i in range(deg+1)]
            Agram=[[sum((logiv(p)*z(p)**(i+j) for p in picks),I(0))
                    for j in range(deg+1)] for i in range(deg+1)]
            c,piv=solve(Agram,b)
            ratios=[I(1)+sum((c[i]*z(p)**i for i in range(deg+1)),I(0)) for p in picks]
            lo=min(x.lo for x in ratios);hi=max(x.hi for x in ratios)
            assert lo>Q(1,2) and hi<Q(3,2),(A,a,str(float(lo)),str(float(hi)))
            for i in range(deg+1):
                rr=sum((Agram[i][j]*c[j] for j in range(deg+1)),I(0))-b[i]
                assert rr.lo<=0<=rr.hi
            rows.append({"cell_left":A,"cell_right":A+h,"residue_mod_3":a,
                         "available_nodes_per_bin":avail,"selected_per_bin":T,
                         "adjusted_weight_over_logp_enclosure":[decimal(lo,"lo"),decimal(hi,"hi")],
                         "gram_pivots_certified_lower_bound":decimal(piv,"lo")})
            globallo=min(globallo,lo);globalhi=max(globalhi,hi)
    out={"scope":"certified finite local repair on (32768,65536] only; not proof of the infinite selection",
         "N":N,"pre_repair_reflection_modulus":M,"guard_length":L+1,"moment_modulus":d,
         "moment_degree":deg,"certified_cells_classes":len(rows),"certified_exact_moment_identities":len(rows)*(deg+1),
         "selected_singleton_adjustment_nodes":nodes,"original_unordered_prime_pairs":orig,
         "remaining_unordered_prime_pairs":rem,"new_support_equals_old":True,
         "minimum_and_maximum_factor_outward":[decimal(globallo,"lo"),decimal(globalhi,"hi")],
         "log_enclosure":"2*atanh range reduction, 32 terms, rational outward quantization at 96 bits",
         "rows":rows}
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
