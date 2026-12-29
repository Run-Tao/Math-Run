#!/usr/bin/env python3
"""Exact integral certificate for all DFT magnitudes at N=2310.
See the accompanying proof for the exact autocorrelation -> magnitude conversion.
No randomness. This synthetic model makes no prime-representation claim.
Python standard library; --fft adds an optional numerical illustration.
"""
from math import prod, gcd, sqrt, log, lcm
from collections import Counter
import json, sys

primes=(3,5,7,11)
P=prod(primes)
N=2*P
def legendre(n,p):
    if not n%p: return 0
    x=pow(n%p,(p-1)//2,p)
    assert x in (1,p-1)
    return 1 if x==1 else -1
def chi(n):
    return prod(legendre(n,p) for p in primes)
q=[int(gcd(n,N)==1) for n in range(N)]
E=[a*chi(n) for n,a in enumerate(q)]
f=[a+b for a,b in zip(q,E)]
assert all(E[-n]==-E[n] for n in range(N))
assert all(f[n]+f[-n]==2*q[n] for n in range(N))
assert all(f[n]*f[-n]==0 for n in range(N))
def conv(a,b): return sum(x*b[-n] for n,x in enumerate(a))
assert sum(q)==480 and sum(f)==480 and conv(E,E)==-480
assert conv(f,f)==0 and conv(q,q)==480 and conv(q,E)==0
divs=[d for d in range(1,N+1) if N%d==0 and d%P]
classes=0
for d in divs:
    for a in range(d):
        assert sum(E[a::d])==0
        classes+=1
C=[sum(E[n]*E[(n+h)%N] for n in range(N)) for h in range(N)]
Cp=[0 if h%2 else prod((p-1 if h%p==0 else -1) for p in primes)
    for h in range(N)]
assert C==Cp
# Each local correlation p*delta_0-1 has exact DFT magnitude/eigenvalue
# p−p=0 at the trivial additive character, p otherwise.
sq=[prod((0 if k%p==0 else p) for p in primes) for k in range(N)]
assert sum(sq)==N*sum(x*x for x in E)
assert Counter(sq)=={0:1350,1155:960}
out={"N":N,"odd_squarefree_P":P,"primes":primes,
 "support":sum(q),"oriented_support":sum(t!=0 for t in f),"mass_q":sum(q),"mass_f":sum(f),
 "conv_at_target":{"q*q":conv(q,q),"q*E":conv(q,E),"E*E":conv(E,E),"f*f":conv(f,f)},
 "exact_matching_divisor_moduli":divs,"exact_residue_classes_tested":classes,
 "integer_autocorrelations_tested":N,
 "exact_counts_DFT_norm_squared":dict(sorted(Counter(sq).items())),
 "grid_max_abs_exact":"sqrt(1155)","grid_max_abs_float":sqrt(P),
 "continuous_uniform_bound":"sqrt(1155) * (3 + log(2310))",
 "continuous_uniform_upper_float":sqrt(P)*(3+log(N))}
assert sum(f[n]*chi(n) for n in range(N))==480
assert sum(q[n]*chi(n) for n in range(N))==0
out["large_conductor_character_moments"]={"f":480,"q":0}
T=lcm(*range(1,12))
assert T==27720
qt=q*(T//N); ft=f*(T//N)
assert all(sum(qt[r::d])==sum(ft[r::d]) for d in range(1,12) for r in range(d))
assert all(ft[n]*ft[-n]==0 for n in range(T))
out["all_small_moduli_periodic_lift"]={"target":T,"moduli":list(range(1,12)),
    "all_residues_tested":66,"mass":sum(ft),"baseline_target":sum(qt[n]*qt[-n] for n in range(T)),
    "oriented_target":0,"cyclic_Fourier_max_exact":"12 sqrt(1155)"}
if '--fft' in sys.argv:
    import numpy as np
    F=np.fft.fft(E)
    out['numerical_fft_max_squared_discrepancy']=float(np.max(np.abs(np.abs(F)**2-sq)))
    d=32*N
    z=np.fft.fft(E,n=d)
    k=int(np.argmax(np.abs(z)))
    out['optional_oversampled_grid']={"points":d,"k":k,"maximum_abs_numerical":float(abs(z[k]))}
print(json.dumps(out,indent=2))
