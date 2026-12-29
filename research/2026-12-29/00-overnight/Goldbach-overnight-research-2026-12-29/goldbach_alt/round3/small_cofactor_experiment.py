#!/usr/bin/env python3
"""Finite checks of the small-cofactor negative-positive budget."""
import math,json
import numpy as np
from crt_block_experiment import mobius,singular

def run(X,epslist,cs,prime):
    B=int(X**.505); bound=max(B,X/B); ps=np.flatnonzero(prime[:X+1]);scale=singular(X,prime)*X/math.log(X)**2
    A=int(X**max(epslist));small_primes=ps[ps<=A]; phi=np.arange(A+1,dtype=np.float64)
    lam=np.zeros(A+1)
    for p in small_primes:
        phi[p::p]*=1-1/p
        v=int(p)
        while v<=A:lam[v]=math.log(p);v*=p
    ds={}
    for c in cs:
        if c==0: wa=lam/math.log(X)
        else:
            wa=np.ones(A+1)/c
            for p in small_primes:wa[p::p]*=-math.expm1(-c*math.log(p)/math.log(X))
        vals=np.zeros(A+1)
        cnt=np.zeros(A+1,dtype=np.int64)
        for a in range(2,A+1):
            pvec=ps[(ps>bound)&(ps<=(X-2)/a)]
            q=X-a*pvec
            mask=(q>B)&prime[q]
            pvec=pvec[mask];q=q[mask]
            cnt[a]=len(q)
            if c==0:
                vals[a]=wa[a]*np.log(q).sum()/math.log(X)
            else:
                vals[a]=wa[a]*np.sum(np.exp(-c*np.log(pvec)/math.log(X))*(-np.expm1(-c*np.log(q)/math.log(X)))/c)
        ds[str(c)]=[]
        for e in epslist:
            Y=int(X**e);t=float(vals[2:Y+1].sum());mass=float(np.sum(wa[2:Y+1]/phi[2:Y+1]))
            ds[str(c)].append(dict(epsilon=e,cofactor_limit=Y,pair_candidates=int(cnt[2:Y+1].sum()),
                normalized_negative_positive=t/scale,per_epsilon=t/scale/e,
                harmonic_cofactor_weight=mass,harmonic_per_epsilon=mass/e))
    return dict(N=X,B=B,large_prime_lower=bound,results=ds)

if __name__=="__main__":
    Xs=[10000,65536,262144,1000000];mu,p=mobius(max(Xs))
    print(json.dumps([run(X,[.05,.10,.15,.20,.25],[0,.125,.5],p) for X in Xs],indent=2))

