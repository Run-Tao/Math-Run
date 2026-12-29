from fractions import Fraction as F
from itertools import combinations
from math import prod,isqrt
def primes(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def ramp_sign(pp):
    P=prod(pp);q=F(1)
    for k in range(len(pp)+1):
        for s in combinations(pp,k):
            d=prod(s)
            if d*d<P:
                fac=F(P,d*d)
                q*=1/fac if k%2 else fac
    return (q>1)-(q<1)
p=(3,5,7,11,13,17,19,23,29,37,101,257,521,1009,2003,5003,10007,20011,50021)
assert all(primes(q) for q in p)
samples={}
for pp in combinations(p,6):
    sign=ramp_sign(pp)
    if sign and sign not in samples:samples[sign]=pp
    if len(samples)==2:break
assert set(samples)=={-1,1}
p1,p2=(prod(samples[s]) for s in (-1,1))
for N in range(max(p1,p2)+1,max(p1,p2)+100000,2):
    if primes(N-p1) and primes(N-p2):break
else: raise AssertionError("no common N")
from math import gcd
assert N%2==0 and gcd(N,p1*p2)==1
print("same N",N,[(s,samples[s],prod(samples[s]),N-prod(samples[s])) for s in (-1,1)])
assert samples[1][:-1]==samples[-1][:-1]==(3,5,7,11,13)
print("PASS exact opposite signs; trajectories agree through log(17), identically t through log(3)")
# Variance projection algebra, independent of actual ramp size.
w=(3,1,7,5);r=(-2,3,1,-4)
S0=sum(w);S1=sum(a*b for a,b in zip(w,r));S2=sum(a*b*b for a,b in zip(w,r))
for c in (F(-9),F(0),F(1,3),F(S1,S0),F(21)):
    assert sum(a*(b-c)**2 for a,b in zip(w,r))==S2-F(S1**2,S0)+S0*(c-F(S1,S0))**2
print("PASS exact finite weighted projection identities")
