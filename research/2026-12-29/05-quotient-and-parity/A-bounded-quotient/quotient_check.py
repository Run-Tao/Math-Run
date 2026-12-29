#!/usr/bin/env python3
"""Exact saturation / quotient traces for finite character sets.
Uses integer/rational linear algebra only; no actual L-function inputs."""
import itertools, random, json
from math import gcd,prod
from functools import reduce
from collections import defaultdict
import sympy as sp
from sympy import ZZ
from sympy.matrices.normalforms import smith_normal_decomp

def rows_cyclic(freq,d):
    k=len(freq)-1
    es=[(0,)*k]+[tuple(int(j==i) for j in range(k)) for i in range(k)]
    bins=defaultdict(list)
    for i,j in itertools.combinations_with_replacement(range(k+1),2):
        bins[(freq[i]+freq[j])%d].append(tuple(a+b for a,b in zip(es[i],es[j])))
    rows=set()
    for v in bins.values():
        for w in v[1:]:
            row=tuple(a-b for a,b in zip(w,v[0]))
            if any(row):rows.add(row)
    return sorted(rows)

def sat(A,k):
    if not A:return 1,[]
    M=sp.Matrix(A);r=len(A)
    D,S,T=smith_normal_decomp(M,domain=ZZ)
    assert D==S*M*T
    assert r==M.rank() and len(T.tolist())==k
    Ti=T.inv()
    assert all(x==int(x) for x in Ti)
    B=[tuple(map(int,Ti.row(i))) for i in range(r)]
    index=abs(int(sp.prod(D[i,i] for i in range(r))))
    assert 1<=index<=2**r
    piv=M.rref()[1][:r]
    minor=abs(int(M[:,list(piv)].det()))
    assert index<=minor<=2**r
    return index,B

def cyclic_trace(n,freq):
    assert freq[0]==0 and len(set(freq))==len(freq)
    k=len(freq)-1; d=n; A=[]; stages=[]; indexold=1; oldd=n
    total_quot=1
    while True:
        rows=rows_cyclic(freq,d);activation=[]
        for row in rows:
            if sp.Matrix(A+[row]).rank()>len(A):
                image=sum(a*u for a,u in zip(row,freq[1:]))%n
                assert image%d==0
                A.append(row)
                index,B=sat(A,k)
                newd=reduce(gcd,[n]+[sum(a*u for a,u in zip(v,freq[1:]))%n for v in B])
                assert oldd%newd==0 and index%indexold==0
                step=oldd//newd; bound=index//indexold
                assert step<=bound
                total_quot*=step
                activation.append(dict(R=row,image=image,rank=len(A),quotient_index=step,saturation_index_ratio=bound))
                oldd,indexold=newd,index
        idx,B=sat(A,k)
        newd=reduce(gcd,[n]+[sum(a*u for a,u in zip(v,freq[1:]))%n for v in B])
        assert d%newd==0 and n//newd==total_quot and n//newd<=2**len(A)
        stages.append(dict(modulus_before=d,modulus_after=newd,rank=len(A),quotient_order=n//newd,saturation_index=idx,activations=activation))
        if newd==d:break
        d=newd
    return dict(n=n,frequencies=freq,steps=stages)

def cascade(m,symmetric=True):
    a=[5**i for i in range(m)]
    L=4*max(a)+1; n=2**m*L;f=[0]
    for j,x in enumerate(a,1):
        f.extend([x,x+n//2**j])
        if symmetric:f.extend([(-x)%n,(-x-n//2**j)%n])
    out=cyclic_trace(n,f)
    assert [x['quotient_order'] for x in out['steps']]==[2**i for i in range(1,m+1)]+[2**m]
    return out

def all_rows(k):
    E=[(0,)*k]+[tuple(int(i==j) for i in range(k)) for j in range(k)]
    P={tuple(a+b for a,b in zip(x,y)) for x,y in itertools.product(E,repeat=2)}
    return sorted({tuple(a-b for a,b in zip(x,y)) for x,y in itertools.product(P,repeat=2)}-{(0,)*k})

def det(A):
    r=len(A); M=[list(row) for row in A];value=0
    for p in itertools.permutations(range(r)):
        inv=sum(p[i]>p[j] for i in range(r) for j in range(i+1,r))
        value+=(-1 if inv%2 else 1)*prod(M[i][p[i]] for i in range(r))
    return value

def determinant_test(k,exhaustive):
    rows=all_rows(k);rng=random.Random(20261229+k);result=[]
    for r in range(1,k+1):
        worst=0;tests=0;cols=list(itertools.combinations(range(k),r))
        if exhaustive: cases=((rr,cc) for rr in itertools.combinations(rows,r) for cc in cols)
        else: cases=((rng.sample(rows,r),rng.choice(cols)) for _ in range(3000))
        for rr,cc in cases:
            z=abs(det([[v[j] for j in cc] for v in rr]))
            assert z<=2**r
            worst=max(worst,z);tests+=1
        exact=det([[2*int(i==j) for j in range(r)] for i in range(r)])
        assert exact==2**r
        result.append(dict(rank=r,tests=tests,max_abs_det=worst,sharp_witness=exact))
    return dict(K=k,rows=len(rows),exhaustive=exhaustive,test=result)

def tight_c2(k):
    E=[0]+[1<<i for i in range(k)]
    assert all(E[i]^E[i]==0 for i in range(1,k+1))
    return dict(K=k,collision_rows=[[2*int(i==j) for j in range(k)] for i in range(k)],saturation_index=2**k,
                quotient_order=len({reduce(lambda a,b:a^b,v,0) for v in itertools.product(*[(0,x) for x in E[1:]])}))

if __name__=='__main__':
    a=cyclic_trace(100,[0,1,51,4,29]);assert [x['quotient_order'] for x in a['steps']]==[2,4,4]
    b=cyclic_trace(100,[0,1,51,99,49,4,29,96,71]);assert [x['quotient_order'] for x in b['steps']]==[2,4,4]
    print(json.dumps(dict(c100=a,c100_conjugate=b,cascade3=cascade(3),determinant_checks=[determinant_test(k,k<=3) for k in range(1,6)],tight_examples=[tight_c2(k) for k in (2,3,4)]),indent=2))

