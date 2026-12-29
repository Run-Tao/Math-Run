"""Rigorous integer/rational upper bound for ONE arithmetic local compression.
No eigensolver or floating estimates are used in the certified inequalities.
Known finite Goldbach data are enumerated, not inferred from this script.
"""
from math import isqrt
from fractions import Fraction as F
from bisect import bisect_right
from functools import lru_cache
import numpy as np
import json
from pathlib import Path

N=1_000_000
M=2000
D=10**12
dsmall=10**6
Aupper=36 # explicit bound justified below
here=Path(__file__).resolve().parent

def ceildiv(a,b): return -(-a//b)

def sqrt_interval(num,den):
    assert num>=0
    q=isqrt((D*D*num)//den)
    return q,q+1

@lru_cache(None)
def log_ratio_interval(n,d):
    assert d<=n<=2*d
    a=F(n-d,n+d)
    p=F(0)
    for j in range(12):
        p+=2*a**(2*j+1)/(2*j+1)
    tail=2*a**25/(25*(1-a*a))
    lo=(D*p.numerator)//p.denominator
    hi=ceildiv(D*(p+tail).numerator,(p+tail).denominator)
    return lo,hi

@lru_cache(None)
def log_int_interval(n):
    k=n.bit_length()-1
    lo,hi=log_ratio_interval(n,1<<k)
    sl,sh=log_ratio_interval(2,1)
    return lo+k*sl,hi+k*sh

# Prime sieve; record base prime of every prime power.
prime=np.ones(N+1,dtype=bool);prime[:2]=False
for p in range(2,isqrt(N)+1):
    if prime[p]:prime[p*p::p]=False
ps=np.flatnonzero(prime)
base=np.zeros(N+1,np.int32)
for p0 in ps:
    p=int(p0);n=p
    while n<=N:
        base[n]=p;n*=p

# Interval enclosure for C2 by product over primes <=P and sum-of-tails.
P=10000
Slo=Shi=D
for p0 in ps[(ps>2)&(ps<=P)]:
    q=(int(p0)-1)**2
    Slo=Slo*(q-1)//q
    Shi=ceildiv(Shi*(q-1),q)
Slo=Slo*(P-2)//(P-1)
Slo*=2;Shi*=2
for p0 in ps[ps>2]:
    p=int(p0)
    if p>N:break
    if N%p==0:
        Slo=Slo*(p-1)//(p-2)
        Shi=ceildiv(Shi*(p-1),p-2)

# ν/S strictly positive atom-mass bounds (the atoms' actual sign is negative).
ns=np.arange((N+2)//3,2*N//3+1)
ns=ns[(base[ns]>0)&(base[N-ns]>0)&(np.gcd(ns,N)==1)]
ns=ns.tolist()
strict_power_atoms=sum(not (prime[n] and prime[N-n]) for n in ns)
assert strict_power_atoms==0  # in this finite coprime central example
lo_atoms=[0];hi_atoms=[0]
for n in ns:
    a,b=log_int_interval(int(base[n])),log_int_interval(int(base[N-n]))
    s=sqrt_interval(n*(N-n),N*N)
    lo_atoms.append(lo_atoms[-1]+s[0]*a[0]*b[0]//(D*N*Shi))
    hi_atoms.append(hi_atoms[-1]+ceildiv(s[1]*a[1]*b[1],D*N*Slo))

# Enclose continuous primitive at all grid edges and midpoints.
# x_j=(2M+j)/(6M), j=0,...,2M; midpoint numerator (4M+2j+1)/(12M).
# |f''|=1/[4(u(1-u))^(3/2)]<3 throughout [1/3,2/3].
# Midpoint error per halfcell <= 1/(8*(6M)^3).
Plo=[0];Phi=[0]
quad_error=ceildiv(D,8*(6*M)**3)
for j in range(2*M):
    m=4*M+2*j+1;den=12*M
    ql,qh=sqrt_interval(m*(den-m),den*den)
    Plo.append(Plo[-1]+ql//(6*M)-quad_error)
    Phi.append(Phi[-1]+ceildiv(qh,6*M)+quad_error)

# Atomic inclusive/exclusive prefix bounds at grid points.
alo_le=[];ahi_le=[];alo_lt=[];ahi_lt=[]
for j in range(2*M+1):
    hi=bisect_right(ns,N*(2*M+j)//(6*M))
    lo=bisect_right(ns,(N*(2*M+j)-1)//(6*M))
    alo_le.append(lo_atoms[hi]);ahi_le.append(hi_atoms[hi])
    alo_lt.append(lo_atoms[lo]);ahi_lt.append(hi_atoms[lo])

# Interval kernel bound at midpoints: no floating-point used.
Plo=np.array(Plo,dtype=np.int64);Phi=np.array(Phi,dtype=np.int64)
alo_le=np.array(alo_le,dtype=np.int64);ahi_le=np.array(ahi_le,dtype=np.int64)
alo_lt=np.array(alo_lt,dtype=np.int64);ahi_lt=np.array(ahi_lt,dtype=np.int64)
lhs=2*M-(2*np.arange(M,dtype=np.int64)+1)
assert np.max(ahi_le)<D and np.max(Phi)<D
ss=0
for i in range(M):
    j=2*i+1
    lower=Plo[j]-Phi[lhs]-ahi_le[j]+alo_lt[lhs]
    upper=Phi[j]-Plo[lhs]-alo_le[j]+ahi_lt[lhs]
    q=np.where(j>=lhs,np.maximum(np.abs(lower),np.abs(upper)),0)
    q=(q+(D//dsmall)-1)//(D//dsmall)
    # Every squared row sum safely in signed int64; final sum uses Python int.
    assert int(np.max(q))**2*M<2**63
    ss+=int(np.sum(q*q))
step_HS_upper=F(Aupper*(isqrt(ss)+1),3*M*dsmall)

# Closed-cell variation upper bounds, boundary atoms included on both sides.
tv=[int(Phi[2*i+2]-Plo[2*i]+ahi_le[2*i+2]-alo_lt[2*i]) for i in range(M)]
tv_ss=sum(x*x for x in tv)
# h=1/(3M), L=1/3. Frobenius remainder via cumulative changes:
# 2*A sqrt(h L sum eta_i^2) + (39/8)A*h*L*sum eta_i.
rem1=F(2*Aupper*(isqrt(tv_ss//(9*M))+1),D)
rem2=F(39*Aupper*sum(tv),8*9*M*D)
total=step_HS_upper+rem1+rem2
# Amax <= 2*pi*27*w(1/3), w<= e^(-2+2*1.1/13)+1/24 < .162+1/24.
# e^1.83>1/.162 via Taylor lower bound, pi<22/7.
assert sum(F(183,100)**k/F(__import__('math').factorial(k)) for k in range(10)) > F(1000,162)
assert F(2*22*27,7)*(F(162,1000)+F(1,24)) < Aupper
# log N>13 since e<2.72 and 2.72^13 < N; log3<1.1 via Taylor lower.
assert F(272,100)**13 < N
assert sum(F(11,10)**k/F(__import__('math').factorial(k)) for k in range(9)) > 3
assert 24**4 < F(N,3)
# c0 > 2*3.14*(1/2.72^2)*1.41/64 > .0186.
threshold=F(186,10000)
assert F(2*314*141*100**2, 100**2*272**2*64)>threshold
assert total<threshold
r={'N':N,'M':M,'S_lower_scaled':Slo,'S_upper_scaled':Shi,'scale':D,
   'pair_nodes':len(ns),'strict_power_atoms':strict_power_atoms,'step_HS_upper':str(step_HS_upper),'remainder_upper':str(rem1+rem2),
   'total_HS_upper_exact':str(total),'c0_lower_exact':str(threshold),
   'total_HS_upper_display':float(total),'passed':True}
(here/'certify-one-local-norm.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r,indent=2))
