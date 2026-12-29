"""Finite reproducible geometric diagnostics on genuine primes.
Float logarithmic weights, not interval-certified; exact combinatorial identities checked separately."""
from math import isqrt,log
import json
def spf_sieve(n):
    spf=list(range(n+1))
    for p in range(2,isqrt(n)+1):
        if spf[p]==p:
            for j in range(p*p,n+1,p):
                if spf[j]==j:spf[j]=p
    return spf
def check(N):
    spf=spf_sieve(N)
    P=[p for p in range(2,N) if spf[p]==p]
    theta={p:log(p) for p in P}
    theta2=sum(v*v for v in theta.values())
    R=sum(theta[p]*theta.get(N-p,0) for p in P)
    pairs=[(p,N-p) for p in P if p<=N-p and N-p in theta]
    deletions={p for p,q in pairs}  # smaller endpoint; central counts once
    e={p:(-theta[p] if p in deletions else 0.) for p in P}
    E=sum(t*t for t in e.values())
    # A competing nonnegative prime-power weight f suppresses these endpoints only.
    # Composite sums on 2p,3p,6 are computed by direct divisor enumeration.
    f=[0.]*(3*N+1)
    spf3=spf_sieve(3*N)
    for k in range(2,3*N+1):
        p=spf3[k];u=k
        while u%p==0:u//=p
        if u==1:f[k]=0. if k in deletions else log(p)
    def D(n):
        ds=sum(f[d]+(f[n//d] if d*d!=n else 0.) for d in range(1,isqrt(n)+1) if n%d==0)
        return ds-log(n)
    leaves=[p for p in P if p not in (2,3)]
    m=len(leaves)
    a,b=e.get(2,0),e.get(3,0);d6=D(6)
    Ed=sum(D(2*p)**2+D(3*p)**2 for p in leaves)+m*d6*d6
    rhs=sum((e[p]+a+b)**2 for p in leaves)+(m-1)*(a*a+b*b)
    assert abs((Ed-E)-rhs)<1e-7*max(1,Ed)
    assert abs(R-sum(theta[p]*theta[q]*(1 if p==q else 2) for p,q in pairs))<1e-7*max(1,R)
    preds=[]
    for alpha in (.36,.4,.45,.48):
        z=N**alpha
        S=set(k for k in range(2,N) if spf[k]>z)
        dot=sum(theta.get(k,0) for k in S)
        # minimum E(a u)/a^2 over a>0 vs d_N(u)^2
        residual=len(S)-dot**2/theta2
        cap=sum(1 for p in S if p<=N-p and N-p in S)
        preds.append({'alpha':alpha,'rough_points':len(S),'rough_pair_distance_squared':cap,'optimal_normalized_error':residual,'ratio':residual/cap if cap else None})
    critical=[]
    for L in (1.05,1.2,1.5,2.):
        z=math.sqrt(N)/L
        Erough=sum(log(n)**2 for n in range(2,N) if ((spf[n]>z)!=(spf[n]==n)))
        critical.append({'L':L,'error_over_N':Erough/N,'asymptotic':4*(log(L)-(1-L**-2)/2)})
    return {'N':N,'ordered_true_weighted_pairs':R,'cone_distance_squared':E,'deleted_prime_count':len(deletions),'weighted_triangle_energy':Ed,'rough_predictor':preds,'near_sqrt_predictor':critical}
import math
if __name__=='__main__':
    print(json.dumps([check(N) for N in [10000,100000,300000]],indent=2))

