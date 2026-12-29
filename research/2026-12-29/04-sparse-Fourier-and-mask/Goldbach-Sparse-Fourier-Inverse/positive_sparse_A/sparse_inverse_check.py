#!/usr/bin/env python3
"""Exact finite cyclic group collision tests and a separated-support sample.
Numerical FFT tails at the end are diagnostics only."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import gcd,prod
import json
import sympy as sp
import numpy as np

def collision(n,freq):
    assert freq[0]==0 and len(set(freq))==len(freq)
    K=len(freq)-1
    v=[sp.zeros(1,K)]+[sp.Matrix(1,K,lambda _,j,i=i:int(i==j)) for i in range(K)]
    buckets=defaultdict(list)
    for i,j in product(range(K+1),repeat=2):
        buckets[(freq[i]+freq[j])%n].append(v[i]+v[j])
    rows=[]
    for p in buckets.values():
        rows.extend(tuple(map(int,w-p[0])) for w in p[1:] if w!=p[0])
    indep=[]
    rank=0
    for row in sorted(set(rows)):
        mat=sp.Matrix(indep+[row])
        if mat.rank()>rank:
            indep.append(row);rank+=1
    if rank==0:return dict(n=n,freq=freq,rank=0,minor=1,witness=None)
    A=sp.Matrix(indep)
    piv=A.rref()[1][:rank];D=abs(int(A[:,list(piv)].det()))
    assert 1<=D<=4**K
    witness=None
    for coeff in product(range(D),repeat=rank):
        nums=[sum(coeff[i]*indep[i][j] for i in range(rank)) for j in range(K)]
        if any(a%D for a in nums):continue
        w=[a//D for a in nums]
        r=sum(wi*fi for wi,fi in zip(w,freq[1:]))%n
        if r:
            order=n//gcd(n,r)
            assert sum(abs(a) for a in w)<=4*K and 1<order<=D
            witness=dict(word=w,image=r,order=order,length=sum(abs(a) for a in w))
            break
    return dict(n=n,freq=freq,rank=rank,minor=D,indep_rows=indep,witness=witness)

def c4():
    f=[F(2),F(2),F(0),F(0)]
    g=[f[(i+2)%4] for i in range(4)]
    roots=[(1,0),(0,-1),(-1,0),(0,1)]  # exp(-2π i/4)
    cf=[tuple(sum(f[i]*roots[(i*k)%4][j]/4 for i in range(4)) for j in range(2)) for k in range(4)]
    assert sum(f)==sum(g)==4 and sum(a*b for a,b in zip(f,g))==0
    assert cf==[(1,0),(F(1,2),-F(1,2)),(0,0),(F(1,2),F(1,2))]
    return dict(f=list(map(str,f)),g=list(map(str,g)),overlap='0',coeffs=[[str(x) for x in c] for c in cf],collision=collision(4,[0,1,3]))

def high_order_exact():
    n=257
    f={0:F(1),1:F(1,4),n-1:F(1,4)} # 1+cos/2≥1/2
    g={0:F(1),1:-F(1,4),n-1:-F(1,4)}
    fg=defaultdict(F)
    for i,a in f.items():
        for j,b in g.items():fg[(i+j)%n]+=a*b
    assert fg[0]==F(7,8) and collision(n,[0,1,n-1])['witness'] is None
    return dict(n=n,amplitude='1/2',overlap=str(fg[0]),nonzero_product_coeffs={str(i):str(a) for i,a in fg.items() if a},collision=collision(n,[0,1,n-1]))

def compact_sample(p,s=12,M=12):
    n=2*p
    # Exact rational polynomial bump on an arc of length 1/4,
    # C^{s-1} as a periodic function. Rescale exactly to mean1.
    a=F(1,4); raw=[]
    for j in range(n):
        x=F(j,n)
        raw.append((x*(a-x))**s if 0<x<a else F(0))
    mass=sum(raw)/n
    f=[a/mass for a in raw]
    assert sum(f)==n
    assert sum(f[j]*f[(j+p)%n] for j in range(n))==0
    cf=np.fft.fft(np.array([float(x) for x in f]))/n
    mask=np.minimum(np.arange(n),n-np.arange(n))<=M
    return dict(n=n,s=s,overlap_exact='0',mean_exact='1',kept_harmonics=M,
        tail_l2_float=float(np.linalg.norm(cf[~mask])),spectrum_norm_float=float(np.linalg.norm(cf)))
if __name__=='__main__':
    tests=[collision(202,[0,1,102]),collision(257,[0,1,2])]
    assert tests[0]['witness']['order']==2 and tests[1]['witness'] is None
    print(json.dumps(dict(c4=c4(),large_order_positive=high_order_exact(),lattice_tests=tests,
        polynomial_sampling=[compact_sample(p,M=M) for p in (101,211,503) for M in (4,8,12,24)]),indent=2))

