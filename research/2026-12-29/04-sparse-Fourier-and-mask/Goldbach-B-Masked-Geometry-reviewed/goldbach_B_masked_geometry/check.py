"""Masked geometry finite check with true integer sieve and composite divisor observations.
The certificates for a calibrated candidate do not consult primality beyond z; true primality
is used independently only to validate the asserted identities and record actual outcomes.
Floating logarithmic arithmetic, not interval-certified."""
from math import isqrt,log,cos,sqrt
import json
def smallest_prime_factor(N):
    s=list(range(N+1))
    for p in range(2,isqrt(N)+1):
        if s[p]==p:
            for n in range(p*p,N+1,p):
                if s[n]==n:s[n]=p
    return s
def divisor_sums(a,N):
    h=[0.0]*(2*N+1)
    for d in range(1,N):
        if a[d]:
            for n in range(d,2*N+1,d):h[n]+=a[d]
    return h
def check(N,z,s,mode='plain'):
    rough=[False]*(N+1)
    for n in range(2,N):rough[n]=s[n]>z
    A=[n for n in range(2,N-1) if rough[n] and rough[N-n]]
    midpoint=int(N%2==0 and N//2 in A)
    m=(len(A)+midpoint)//2
    B=sum(s[n]!=n for n in A)
    truth=sum(1 for n in A if s[n]==n and s[N-n]==N-n)
    both=sum(1 for n in A if s[n]!=n and s[N-n]!=N-n)
    assert truth==len(A)-2*B+both
    a=[0.0]*N
    for n in range(2,N):
        if rough[n]:
            if mode=='plain' or (mode=='calibrated' and n<=N/z):a[n]=log(n)
            else:a[n]=log(n)*(0.9+0.15*cos(0.007*n))
    h=divisor_sums(a,N)
    r=[0.0]*N
    for n in range(2,N):
        if rough[n]:r[n]=h[2*n]-log(2*n)+log(2)
    # Candidate-independent proof uses only the anchor calibration and r.
    direct=sum((a[n]/log(n)-(s[n]==n))**2 for n in A)
    obs=0.; coarse=0.;maxerr=0.
    for n in A:
        correction=0.
        # proper z-rough divisors, found here by validation SPF; the calibrated formula uses none.
        if s[n]!=n:
            p=s[n];q=n//p; correction=r[p]+(r[q] if q!=p else 0.)
        adjusted=r[n]+0.5*log(n)*(isqrt(n)**2==n)
        v=adjusted-correction
        obs+=(v/log(n))**2
        direct_local=a[n]-log(n)*(s[n]==n)
        maxerr=max(maxerr,abs(v-direct_local))
        if mode!='uncalibrated': assert abs(correction)<1e-10
        ds=[s[n],n//s[n]] if s[n]!=n else []
        coarse+=3*(adjusted/log(n))**2+3*sum((r[d]/log(n))**2 for d in set(ds))
    assert abs(obs-direct)<1e-8*max(1.,direct) and obs<=coarse+1e-8
    d2=sum(min((a[n]/log(n))**2,(a[N-n]/log(N-n))**2) for n in A if n<N-n)+(a[N//2]/log(N//2))**2*midpoint
    return {'N':N,'z':z,'mode':mode,'candidate_orbits':m,'oriented_candidates':len(A),'midpoint':midpoint,'composite_endpoints':B,'both_composite_oriented':both,'true_prime_prime_oriented':truth,'weighted_error_squared':direct,'composite_observation_error_squared':obs,'Cauchy_upper_bound':coarse,'zero_cone_distance_squared':d2,'certificate_passed':obs<d2,'max_reconstruction_error':maxerr}
if __name__=='__main__':
    rows=[]
    for N in (10000,100000,300000):
        s=smallest_prime_factor(N)
        for alpha in (.36,.4,.45,.48):
            d=check(N,N**alpha,s);d['alpha']=alpha;rows.append(d)
        for L in (1.1,1.5,2):
            d=check(N,sqrt(N)/L,s);d['L']=L;rows.append(d)
        for mode in ('calibrated','uncalibrated'):
            rows.append(check(N,N**.4,s,mode))
    print(json.dumps(rows,indent=2))

