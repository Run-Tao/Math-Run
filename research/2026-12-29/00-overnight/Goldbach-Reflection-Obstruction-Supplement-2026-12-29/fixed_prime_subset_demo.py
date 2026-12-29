"""Illustrates a constructed reflection obstruction; not a test disproving Goldbach.
Python 3 + NumPy. Each independent experiment is the first block L -> L^4.
Checks of primality/support/absence of pair are exact integer/boolean.
FFT and weighted AP norms are diagnostic floating-point computations.
"""
import json, math
import numpy as np

def sieve(n):
    p = np.ones(n+1, dtype=bool)
    p[:2] = False
    for j in range(2, math.isqrt(n)+1):
        if p[j]:
            p[j*j:n+1:j] = False
    return p

def demo(L, seed):
    N = L**4
    p = sieve(N)
    mult = p.astype(np.int8)
    # freeze old prefix [1,L]; guard its reflected upper tail.
    mult[N-L:] = 0
    mult[N//2] = 0
    x = np.arange(L+1, N//2, dtype=np.int64)
    both = x[p[x] & p[N-x]]
    rng = np.random.default_rng(seed)
    choice = rng.integers(0,2,len(both),dtype=np.int8)
    wins = np.where(choice==0,both,N-both)
    loses = N-wins
    mult[wins] = 2
    mult[loses] = 0
    keep = mult>0
    assert np.all(~keep | p)
    assert not np.any(keep[1:N] & keep[N-1:0:-1])
    assert np.all(mult[:L+1] == p[:L+1])
    assert np.all((mult>=0)&(mult<=2))
    theta = np.zeros(N+1)
    theta[p] = np.log(np.flatnonzero(p))
    diff = (mult - p.astype(np.int8))*theta
    fft_sup_4N = float(np.max(np.abs(np.fft.rfft(diff, n=4*N))))
    idx = np.flatnonzero(diff)
    ap_sum = 0.
    for q in range(1,math.isqrt(N)+1):
        ap_sum += float(np.max(np.abs(np.bincount(idx % q, weights=diff[idx], minlength=q))))
    count = int(p.sum())
    possible_pair_count = int(np.count_nonzero(p[1:N]&p[N-1:0:-1]))
    assert possible_pair_count>0  # true prime set has pairs in these examples
    return dict(L=L,N=N,seed=seed,actual_prime_count=count,
         actual_ordered_goldbach_pairs=possible_pair_count,
         surviving_prime_count=int(keep.sum()),
         retained_fraction=float(keep.sum()/count),
         modified_nonzero_prime_weights=int(len(idx)),
         interior_unordered_double_prime_pairs=int(both.size),
         constructed_ordered_goldbach_pairs=0,
         fft_4N_grid_max_abs_error=fft_sup_4N,
         weighted_total_prime_mass_error=float(diff.sum()),
         sum_max_AP_abs_errors_q_le_sqrtN=ap_sum,
         FFT_scale_ratio=fft_sup_4N/(math.sqrt(N*math.log(N))*math.log(math.log(N))),
         AP_scale_ratio=ap_sum/(N**.75*math.log(N)**1.5))

if __name__=='__main__':
    print(json.dumps([demo(L, 20261229+L) for L in (8,16,32)],indent=2))
