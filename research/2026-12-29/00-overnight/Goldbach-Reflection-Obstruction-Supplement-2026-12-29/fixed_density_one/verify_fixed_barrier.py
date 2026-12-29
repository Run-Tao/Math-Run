#!/usr/bin/env python3
"""Finite illustration only: sieve of Eratosthenes + exact support checks.
Numerical AP/Fourier diagnostics are floating-point and do not prove bounds.
Run: python3 verify_fixed_barrier.py [--fft] [--seed 20261229]
Each stage uses a repeatable finite pseudorandom sign vector; the theorem
selects a good vector by the probabilistic method, not by this generator.
"""
import argparse, json, math, random
def sieve(m):
    a=bytearray(b"\x01")*(m+1)
    a[0]=a[1]=0
    for p in range(2,math.isqrt(m)+1):
        if a[p]:
            a[p*p:m+1:p]=bytes((m-p*p)//p+1)
    return a
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--seed",type=int,default=20261229)
    ap.add_argument("--fft",action="store_true")
    args=ap.parse_args()
    rng=random.Random(args.seed); targets=[2,16,65536]; m=targets[-1]
    prime=sieve(m)
    w=bytearray(prime) # F(n)=w[n] log n
    out={"scope":"integer supports exact; AP and optional FFT diagnostics floating-point",
         "seed":args.seed,"stages":[]}
    for L,N in zip(targets,targets[1:]):
        assert N==L**4 and N%4==0 and not prime[N//2]
        guard=[n for n in range(N-L,N+1) if prime[n]]
        for n in range(N-L,N+1): w[n]=0
        interior_pairs=0
        for x in range(L+1,N//2):
            y=N-x
            if prime[x] and prime[y]:
                interior_pairs+=1
                if rng.randrange(2): w[x],w[y]=2,0
                else: w[x],w[y]=0,2
        pairs_before=[(x,N-x) for x in range(1,N//2+1) if prime[x] and prime[N-x]]
        pairs_after=[(x,N-x) for x in range(1,N//2+1) if w[x] and w[N-x]]
        assert not pairs_after
        assert all(w[x] in (0,1,2) and (not w[x] or prime[x]) for x in range(N+1))
        Q_count=sum(prime[:N+1]); S_count=sum(n!=0 for n in w[:N+1])
        extra=sum(n==2 for n in w[:N+1]); changed=sum(a!=b for a,b in zip(prime[:N+1],w[:N+1]))
        row={"L":L,"N":N,"truth_prime_count":Q_count,"retained_prime_count":S_count,
             "deleted_prime_count":Q_count-S_count,"doubled_prime_count":extra,
             "guard_primes_deleted":len(guard),"interior_double_prime_orbits":interior_pairs,
             "changed_positions_total":changed,"original_unordered_Goldbach_pairs":len(pairs_before),
             "sample_original_pairs":pairs_before[:3],"remaining_unordered_pairs":len(pairs_after)}
        out["stages"].append(row)
    # Ensure later stages did not disturb earlier targets.
    for N in targets[1:]:
        assert sum(w[x]*w[N-x] for x in range(1,N))==0
    D=[((w[n]-1)*math.log(n) if prime[n] else 0.0) for n in range(m+1)]
    # Exact indexing of all prefixes/all residue classes, but logarithms are double.
    changed=[(n,d) for n,d in enumerate(D) if d]
    summed=0; worst=(0,None,None,None)
    for q in range(1,math.isqrt(m)+1):
        sums=[0.]*q; maxdev=0.
        for n,d in changed:
            a=n%q; sums[a]+=d; ad=abs(sums[a])
            if ad>maxdev: maxdev=ad
            if ad>worst[0]: worst=(ad,q,a,n)
        summed+=maxdev
    out["AP_float"]={"q_upto":math.isqrt(m),"all_prefixes_and_classes":True,
                     "sum_of_max_abs_discrepancies":summed,"largest_single_abs_q_a_t":worst}
    if args.fft:
        import numpy as np
        grid=1<<20
        h=np.fft.rfft(np.array(D),n=grid)
        i=int(np.argmax(np.abs(h)))
        out["FFT_float"]={"N_endpoint":m,"grid_q":grid,"max_abs":float(abs(h[i])),
                          "argmax_frequency_numerator":i,
                          "normalizing_sqrt_NlogN_loglogN":math.sqrt(m*math.log(m))*math.log(math.log(m))}
    print(json.dumps(out,indent=2,ensure_ascii=False))
if __name__=="__main__":main()
