#!/usr/bin/env python3
"""Independent finite checks of the corrected endpoint, Euler-margin trend, and five-point obstruction.
No numerical result is used as a proof of an asymptotic claim or Goldbach."""
import math, json
from fractions import Fraction

def sieve(n):
    spf=list(range(n+1))
    for p in range(2,math.isqrt(n)+1):
        if spf[p]==p:
            for x in range(p*p,n+1,p):
                if spf[x]==x: spf[x]=p
    return spf
def factor_small(n,spf):
    f={}
    while n>1:
        p=spf[n];f[p]=f.get(p,0)+1;n//=p
    return f
def divisors(f):
    d=[1]
    for p,e in f.items():d=[x*p**j for x in d for j in range(e+1)]
    return sorted(d)
spf=sieve(300)
facts=[{}]+[factor_small(n,spf) for n in range(1,301)]
mu=[0]+[(0 if max(f.values(),default=0)>1 else (-1)**len(f)) for f in facts[1:]]
lam=[0]+[(math.log(next(iter(f))) if len(f)==1 else 0.) for f in facts[1:]]
ds=[[]]+[divisors(f) for f in facts[1:]]
def endpoint(N,a):
    # strict comparisons use exact rational arithmetic, not floating endpoints.
    num,den=a.numerator,a.denominator
    orig=math.fsum(lam[n]*mu[N-n]**2*mu[d]*(-math.log(d))
                   for n in range(1,N) for d in ds[N-n] if den*d>num)
    repaired=[];expanded=[]
    for k in range(1,N):
        if k*num >= (N-1)*den:continue
        for n in range(1,N):
            m=N-n
            if m%k:continue
            v=mu[k]*lam[n]*mu[m]*math.log(k/m)
            expanded.append(v)
            if m*den>k*num: repaired.append(v)
    return (orig,math.fsum(repaired),math.fsum(expanded))
checks=0;changed=0;err=0
for N in range(4,301,2):
    for a in (Fraction(3,2),Fraction(2),Fraction(3),Fraction(max(2,math.isqrt(N)))):
        x,y,z=endpoint(N,a);checks+=1
        err=max(err,abs(x-y));changed+=abs(x-z)>1e-9
assert err<1e-9
ex=endpoint(6,Fraction(2));assert abs(ex[2]-ex[0]-math.log(2)**2)<1e-12

# Approximate infinite products by a finite explicit prime truncation.
lim=2_000_000;sp=sieve(lim);pr=[p for p in range(2,lim+1) if sp[p]==p]
logC2=math.fsum(math.log1p(-1/(p-1)**2) for p in pr if p>2)
prim=[]
for x in (10,100,1000,10000):
    L=math.fsum(math.log(p) for p in pr if p<=x)
    S=2*math.exp(logC2+math.fsum(math.log1p(1/(p-2)) for p in pr if 2<p<=x))
    D=-math.expm1(math.fsum(math.log1p(-1/(p*(p-1))) for p in pr if p>x))
    prim.append({"x":x,"prime_cutoff":lim,"value":L*S*D})
# The following finite integer sample is independent of Goldbach. Deterministic trial division.
def isprime(n):
    if n<2:return False
    if n%2==0:return n==2
    return all(n%d for d in range(3,math.isqrt(n)+1,2))
def ge_pow(p,N,f):return p**f.denominator>=N**f.numerator
def weight(f,N,k,s):
    f=sorted(f)
    if any(not ge_pow(p,N,k) for p in f) or math.prod(f)%2==0:return 0
    a=sum(not ge_pow(p,N,s) for p in f)
    b=int(len(f)>=2 and f[0]*f[1]**2<N)
    return 2-a-2*(a==0)*b-(a==1)*b+max(a-2,0)
def W(f,N):
    return weight(f,N,Fraction(100,1149),Fraction(1,3))+weight(f,N,Fraction(50,309),Fraction(183,766))
N=2**40;K=2**20;p=[5407,7151,14281];m=[549755897729,549755872331,549755906377]
q=[m[i]//p[i] for i in range(3)];m0=549755813911;m123=math.prod(p)
assert all(p[i]*q[i]==m[i] for i in range(3))
assert all(isprime(v) for v in p+q+[m0])
assert all(math.gcd(v,N)==1 for v in p+q+[m0])
assert all(v<K for v in p) and all(v>K for v in q+[m0])
assert all(p[i]*p[j]>K for i in range(3) for j in range(i))
weights=[W([p[i],q[i]],N) for i in range(3)]+[W([m0],N),W(p,N)]
defect=sum(weights[:3])-2*weights[3]-weights[4]
assert defect==2 and weights==[3,3,4,4,0]
result={"endpoint_checks":checks,"wrong_unrestricted_changes":changed,"max_repaired_abs_error":err,
        "N6_alpha2":dict(zip(("original","repaired","wrong"),ex)),
        "primorial_truncated_examples":prim,"euler_constant_exp":math.exp(0.5772156649015329),
        "five_point_example":{"N":N,"K":K,"p":p,"q":q,"m1_m2_m3_m0_m123":m+[m0,m123],"weights":weights,"defect":defect},
        "scope":"Floating checks (exact rational inequalities and integer factors). No theorem proved by finite samples; no Lean run."}
print(json.dumps(result,indent=2,ensure_ascii=False))
