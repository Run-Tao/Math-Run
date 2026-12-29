"""Finite representative block for paired reflection obstruction.
The actual primes and zero constructed representations are exact boolean checks.
Mellin, FFT, and triangle-bound checks are floating point diagnostics.
The modulus M=60 is an illustrative grouping, not a claimed asymptotic stage.
"""
import numpy as np, math, json
from fixed_prime_subset_demo import sieve

def main():
    L,N,M=16,16**5,60
    p=sieve(N)
    mult=p.astype(np.int8)
    mult[N-L:]=0
    mult[N//2]=0
    x=np.arange(L+1,N//2,dtype=np.int64)
    x=x[p[x]&p[N-x]]
    rng=np.random.default_rng(20261229)
    paired=[]; singles=[]
    for r in range(M):
        v=x[x%M==r]
        for a,b in zip(v[::2],v[1::2]):
            eps=int(rng.choice([-1,1]))
            paired.append((int(a),int(b),eps))
            mult[a]=1+eps
            mult[N-a]=1-eps
            mult[b]=1-eps
            mult[N-b]=1+eps
        if len(v)%2:
            a=int(v[-1]);eps=int(rng.choice([-1,1]))
            singles.append((a,eps))
            mult[a]=1+eps
            mult[N-a]=1-eps
    keep=mult>0
    assert np.all(~keep|p)
    assert not np.any(keep[1:N]&keep[N-1:0:-1])
    assert np.all(mult[:L+1]==p[:L+1])
    d=(mult-p.astype(np.int8))
    # Each whole four-point group cancels normalized D in every residue mod M.
    for a,b,eps in paired:
        assert a%M==b%M
        assert int(d[a])+int(d[b])==0
        assert int(d[N-a])+int(d[N-b])==0
        assert int(mult[a])*int(mult[N-a])==int(mult[b])*int(mult[N-b])==0
    for q in [q for q in range(1,M+1) if M%q==0]:
        four_points=np.array([n for a,b,e in paired for n in (a,b,N-a,N-b)])
        assert np.all(np.bincount(four_points%q,weights=d[four_points],minlength=q)==0)
    # For chi mod 3, exact congruence equality for each adjacent lower/upper pair.
    nn=np.arange(N+1)
    chi=np.array([0,1,-1],dtype=np.int8)[nn%3]
    logn=np.zeros(N+1);logn[1:]=np.log(nn[1:])
    fixed_weight_diff=d*logn
    check=[]
    for s in (0.125+0j,0.25+3j,0.5+20j):
        h=np.zeros(N+1,dtype=np.complex128);h[1:]=logn[1:]*np.exp(-s*logn[1:])
        for t in (128,N//4,N//2,3*N//4,N):
            z=complex(np.sum(d[:t+1]*chi[:t+1]*h[:t+1]))
            expr=0j;bound=0.
            def val(a): return chi[a]*h[a] if a<=t else 0j
            for a,b,e in paired:
                dz=e*((val(a)-val(b))-(val(N-a)-val(N-b)))
                expr+=dz
                bound+=abs(val(a)-val(b))+abs(val(N-a)-val(N-b))
            for a,e in singles:
                expr+=e*(val(a)-val(N-a))
                bound+=abs(val(a))+abs(val(N-a))
            guard=np.flatnonzero(p[N-L:t+1])+N-L if t>=N-L else np.array([],dtype=int)
            if len(guard):
                expr-=np.sum(chi[guard]*h[guard])
                bound+=float(np.sum(np.abs(chi[guard]*h[guard])))
            assert abs(z-expr)<1e-8*max(1,bound)
            assert abs(z)<=bound+1e-8
            check.append(dict(s=str(s),prefix=int(t),observed_abs=abs(z),
                exact_group_identity_roundoff=abs(z-expr),variation_triangle_bound=bound))
    print(json.dumps(dict(N=N,L=L,M=M,actual_prime_count=int(p.sum()),
        original_goldbach_ordered_pairs=int(np.sum(p[1:N]&p[N-1:0:-1])),
        retained_prime_count=int(keep.sum()),constructed_pairs=0,
        four_point_groups=len(paired),unmatched_orbits=len(singles),
        exact_all_group_residue_counts_cancel=True,
        fft_4N_grid_sup=float(np.max(np.abs(np.fft.rfft(fixed_weight_diff,n=4*N)))),
        finite_mellin_checks=check),indent=2))
if __name__=='__main__':main()
