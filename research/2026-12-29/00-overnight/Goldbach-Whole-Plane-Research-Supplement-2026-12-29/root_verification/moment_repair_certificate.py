"""Representative finite moment-repair certificate on actual primes.
Exact rational matrix identities + directed rational log enclosures.
Not an algorithm for proving Goldbach, and not a verification of the infinite theorem.
"""
from fractions import Fraction as Q
import json, math
import numpy as np
from fixed_prime_subset_demo import sieve
S=10**30
K=40

def log_unit_bounds(r):
    z=(r-1)/(r+1)
    assert 0<=z<=Q(1,3)
    z2=z*z
    term=z
    a=Q(0)
    for k in range(K):
        a += 2*term/(2*k+1)
        term*=z2
    tail=2*term/((2*K+1)*(1-z2))
    return a,a+tail

def log_bounds(p):
    m=p.bit_length()-1
    assert 2**m<=p<2**(m+1)
    lo2,hi2=log_unit_bounds(Q(2))
    lo,hi=log_unit_bounds(Q(p,2**m))
    lo=(lo+m*lo2)*S
    hi=(hi+m*hi2)*S
    return lo.numerator//lo.denominator, -((-hi.numerator)//hi.denominator)

def inverse(A):
    n=len(A)
    w=[list(row)+[Q(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        pivot=next(i for i in range(j,n) if w[i][j])
        w[j],w[pivot]=w[pivot],w[j]
        v=w[j][j];w[j]=[x/v for x in w[j]]
        for i in range(n):
            if i!=j:
                v=w[i][j]
                w[i]=[a-v*b for a,b in zip(w[i],w[j])]
    B=[row[n:] for row in w]
    assert [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)]for i in range(n)]==[[Q(i==j) for j in range(n)]for i in range(n)]
    return B

def mul_interval(c,b):
    l,u=b
    return (c*l,c*u) if c>=0 else (c*u,c*l)

def main():
    L,N,M=16,16**5,60
    p=sieve(N)
    mult=p.astype(np.int8)
    mult[N-L:]=0;mult[N//2]=0
    x=np.arange(L+1,N//2,dtype=np.int64)
    x=x[p[x]&p[N-x]]
    rng=np.random.default_rng(20261229)
    for r in range(M):
        v=x[x%M==r]
        for a,b in zip(v[::2],v[1::2]):
            e=int(rng.choice([-1,1]))
            mult[a]=1+e;mult[N-a]=1-e
            mult[b]=1-e;mult[N-b]=1+e
        if len(v)%2:
            a=int(v[-1]);e=int(rng.choice([-1,1]))
            mult[a]=1+e;mult[N-a]=1-e
    keep=mult>0
    assert not np.any(keep[1:N]&keep[N-1:0:-1])
    A=N//4;h=22000;mod=6;T=40
    d=mult-p.astype(np.int8)
    results=[]
    for a in (1,5):
        corrected=[]
        for c in [Q(1,6),Q(1,2),Q(5,6)]:
            # 1/6-width bin about each center; select T eligible unchanged primes.
            zlo=c-Q(1,12);zhi=c+Q(1,12)
            lo=A+math.ceil(h*zlo);hi=A+math.floor(h*zhi)
            candidates=[n for n in range(lo,hi+1) if n%mod==a and mult[n]==1]
            assert len(candidates)>=T,(a,c,len(candidates))
            corrected.append(candidates[:T])
        # Rational matrix: additive correction delta_i is applied to each prime in bin i.
        mat=[[sum((Q(n-A,h)**m for n in col),Q(0)) for col in corrected] for m in range(3)]
        inv=inverse(mat)
        changes=[(n,int(d[n])) for n in range(A,A+h) if n%mod==a and d[n]!=0]
        # Rigorous interval for b_m = -sum d(n)log(n) z^m
        ints=[]
        for m in range(3):
            lo=hi=0
            for n,sg in changes:
                l,u=log_bounds(n)
                c=-sg*(n-A)**m
                if c>=0: lo+=c*l;hi+=c*u
                else: lo+=c*u;hi+=c*l
            ints.append((Q(lo,S*h**m),Q(hi,S*h**m)))
        deltas=[]
        for i,row in enumerate(inv):
            intervals=[mul_interval(c,b) for c,b in zip(row,ints)]
            dl=sum(z[0] for z in intervals);du=sum(z[1] for z in intervals)
            min_log_lower=min(Q(log_bounds(n)[0],S) for n in corrected[i])
            # Exact rational positivity margin; the desired weights are log p + delta_i.
            assert dl > -min_log_lower/2 and du < min_log_lower/2,(a,i,float(dl),float(du))
            deltas.append({'bin':i,'delta_lower_radix':str(dl),'delta_upper_radix':str(du),
                'delta_lower_approx':float(dl),'delta_upper_approx':float(du),
                'min_log_lower':float(min_log_lower)})
        results.append(dict(residue=a,changed_before_repair=len(changes),selected_primes=corrected,
              exact_rational_inverse_verified=True,exact_weight_range_verified=True,deltas=deltas))
    print(json.dumps(dict(N=N,cell_start=A,length=h,modulus=mod,moments=[0,1,2],
       primes_in_each_selected_bin=T,log_expansion_terms=K,log_interval_fixed_point_scale=S,
       exact_support_unchanged=True,exact_zero_pair_support=True,classes=results),indent=2))
if __name__=='__main__':main()
