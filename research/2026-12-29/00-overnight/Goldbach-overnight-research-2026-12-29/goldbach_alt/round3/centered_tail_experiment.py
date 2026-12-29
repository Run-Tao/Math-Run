#!/usr/bin/env python3
"""Reproduce centered truncated Mangoldt and double-tail block accounting.
Numerical arithmetic checks and signs, not claims about individual finite asymptotics.
"""
import json,math,random
import numpy as np
from crt_block_experiment import mobius,singular

def corr(a,b,X,mask=None):
    t=a[2:X-1]*b[2:X-1][::-1]
    if mask is not None:t=t[mask]
    return float(np.sum(t))

def weights(X,mu,prime):
    lam=np.zeros(X+1);rad=np.ones(X+1,dtype=np.int64)
    for p0 in np.flatnonzero(prime[:X+1]):
        p=int(p0); rad[p::p]*=p
        k=p
        while k<=X:lam[k]=math.log(p);k*=p
    return lam,rad

def mangoldt_test(X,B,mu,prime,lam,rad):
    P=np.zeros(X+1)
    for d0 in np.flatnonzero(mu[1:B+1])+1:
        d=int(d0);P[d::d]-=int(mu[d])*math.log(d)
    L=lam-P
    assert not np.any(P[np.flatnonzero(prime[:X+1] & (np.arange(X+1)>B))])
    both_composite=~prime[2:X-1]&~prime[2:X-1][::-1]
    R=corr(lam,lam,X);PP=corr(P,P,X);PL=corr(P,L,X);PLa=corr(P,lam,X);LL=corr(L,L,X)
    PC=corr(P,P,X,both_composite)
    assert abs(R-(PP+2*PL+LL))<1e-6*max(1,R)
    assert abs(PLa-(PP+PL))<1e-6*max(1,R)
    # Radical-tail exact form at c=0, tested without factoring r: enumerate d <=X/B.
    rng=random.Random(X+B)
    sample=sorted(set([2,X//3,X//2,X-2]+rng.sample(range(2,X-1),min(1000,X-3))))
    for n in sample:
        r=int(rad[n]);ks=(r-1)//B
        rhs=-int(mu[r])*sum(int(mu[k])*math.log(r/k) for k in range(1,ks+1) if r%k==0)
        assert abs(rhs-L[n])<1e-8*max(1,abs(rhs),abs(L[n]))
    scale=singular(X,prime)*X
    return dict(N=X,B=B,prime_power_correlation=R,small_small=PP,small_full=PLa,cross=PL,
                double_tail=LL,composite_composite_small_small=PC,
                normalized_small_small=PP/scale,normalized_small_full=PLa/scale,
                actual_lambda_normalized=R/scale,double_tail_normalized=LL/scale,
                prime_endpoints_small_small=PP-PC,radical_tail_identity_checks=len(sample))

def centered_test(X,B,mu,prime):
    cs=[0.,.01,.125,.25,.5]; scale=singular(X,prime)*X/math.log(X)**2
    out=[]
    for c in cs:
        U=np.zeros(X+1)
        for d0 in np.flatnonzero(mu[1:B+1])+1:
            d=int(d0); nu=-math.log(d)/math.log(X) if c==0 else math.expm1(-c*math.log(d)/math.log(X))/c
            U[d::d]+=int(mu[d])*nu
        out.append({"c":c,"normalized_centered_small_small":corr(U,U,X)/scale})
    return out

def main():
    Xs=[1024,10000,65536,262144,1000000];mu,prime=mobius(max(Xs))
    results=[]
    for X in Xs:
        lam,rad=weights(X,mu,prime)
        B=int(X**.505); Bsmall=math.isqrt(X)
        results.append({"N":X,"slightly_beyond_sqrt":mangoldt_test(X,B,mu,prime,lam,rad),
                        "sqrt_diagnostic":mangoldt_test(X,Bsmall,mu,prime,lam,rad),
                        "centered_soft_weights":centered_test(X,B,mu,prime)})
    print(json.dumps(results,indent=2))
if __name__=="__main__":main()

