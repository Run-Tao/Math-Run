"""Finite checks of D6's exact convolution, minor-mode Parseval, and Euler factors.
No finite run tests the asymptotic singular-series or exceptional-set estimate."""
import cmath, json, math
from fractions import Fraction
def sieve(U):
    sp=list(range(U+1))
    for k in range(2,math.isqrt(U)+1):
        if sp[k]==k:
            for j in range(k*k,U+1,k):
                if sp[j]==j: sp[j]=k
    primes=[v for v in range(2,U+1) if sp[v]==v]
    return sp,primes
def seq(U,Y):
    sp,ps=sieve(U); A=[0.]*(U+1);B=[0.]*(U+1)
    for p in ps:
        j=p
        while j<=U: A[j]=math.log(p);j*=p
    for n in range(4,U+1):
        r=sp[n];s=n//r
        if Y<r<s and sp[s]==s:B[n]=math.log(r)
    return A,B,ps
def dft(xs,sgn):
    q=len(xs);return [sum(x*cmath.exp(2j*math.pi*sgn*k*h/q) for k,x in enumerate(xs)) for h in range(q)]
U=64;Y=3;D=256;A,B,ps=seq(U,Y)
AA=A+[0.]*(D-len(A));BB=B+[0.]*(D-len(B))
S,T=dft(AA,+1),dft(BB,+1)
coeff=[z/D for z in dft([x*y for x,y in zip(S,T)],-1)]
maxConv=0;direct={}
for n in range(2,U+1):
    conv=sum(A[n-m]*B[m] for m in range(n+1));direct[n]=conv
    fact=sum(math.log(r)*A[n-r*s] for r in ps for s in ps if Y<r<s and r*s<=n)
    assert abs(fact-conv)<1e-10
    maxConv=max(maxConv,abs(coeff[n]-conv))
assert maxConv<1e-9
minor=[i for i in range(D) if all(min((i/D-a/q)%1,(a/q-i/D)%1)>1/32
       for q in range(1,5) for a in range(q) if math.gcd(a,q)==1)]
P=[S[i]*T[i] if i in minor else 0j for i in range(D)]
c=[x/D for x in dft(P,-1)]
S1=sum(abs(x)**2 for x in c);S2=sum(abs(x)**2 for x in P)/D
bound=max(abs(S[i])**2 for i in minor)*sum(abs(v)**2 for v in BB)
assert abs(S1-S2)<=1e-10*(1+S2) and S1<=bound+1e-9
# Euler factor for additive local series versus true prime obstruction.
checks=0
for n in range(12,100,2):
    for p in ps:
        cq=p-1 if n%p==0 else -1
        f=1+Fraction(cq,(p-1)**2);nu=1 if n%p==0 else 2
        assert f==Fraction(p*(p-nu),(p-1)**2);checks+=1
print(json.dumps({"cutoff":Y,"maxInput":U,"DFTlength":D,"exactPairChecks":U-1,
 "maxDFTAbsoluteError":maxConv,"minorModes":len(minor),"minorCoefficientL2":S1,
 "minorFrequencyL2":S2,"BesselUpper":bound,"localEulerChecks":checks,
 "populationEstimate":None},indent=2))