#!/usr/bin/env python3
"""Finite demonstration, not proof. Stdlib Python; deterministic, no files needed.
Usage: python3 real_prime_deletion.py --max-j 13 --run-length 1
       python3 real_prime_deletion.py --max-j 13 --run-length 3
"""
import argparse, json
from math import isqrt

TRAIN = {"identity":[(1,0)], "twins":[(1,0),(1,2)], "triplet":[(1,0),(1,2),(1,6)], "sophie":[(1,0),(2,1)]}
HOLD = {"cousins":[(1,0),(1,4)], "quadruplets":[(1,0),(1,2),(1,6),(1,8)], "progression_11n+1":[(11,1)]}

def sieve(M):
    a=bytearray(b"\1")*(M+1); a[0:2]=b"\0\0"
    for p in range(2,isqrt(M)+1):
        if a[p]: a[p*p::p] = b"\0"*((M-p*p)//p+1)
    return a

def hits(P, L, xmax):
    for n in range(1,xmax+1):
        t=tuple(a*n+b for a,b in L)
        if all(P[v] for v in t): yield t

def main(maxj, h):
    assert 4<=maxj<=17 and 1<=h<=6
    top=2**maxj
    P=sieve(max(3*top+31, 11*top+2))
    primes=[p for p in range(2,2*top+1) if P[p]]
    targets=[]; lost=set(); summary=[]
    for j in range(4,maxj+1):
        Y=2**j
        last=3*Y//2+2*(h-1)
        weight=[0]*(last+1)
        # Score upper bounds the normalized number of training hits destroyed.
        for L in TRAIN.values():
            inc=[0]*(last+1); num=0
            for tup in hits(P,L,last):
                active={v for v in tup if Y//2<=v<=last}
                if not active: continue
                num+=1
                for v in active: inc[v]+=1
            coeff=(1<<36)//max(1,num)
            for v in range(Y//2,last+1): weight[v]+=coeff*inc[v]
        # Exact complement sieve; use additive score as an upper bound when h>1.
        costs={}
        for N in range(Y,last+1,2):
            score=0
            for q in primes:
                if 2*q>N: break
                p=N-q
                if P[p]: score+=weight[p]
            costs[N]=score
        N=min(range(Y,3*Y//2+1,2),key=lambda M:sum(costs[M+2*t] for t in range(h)))
        T=[N+2*t for t in range(h)]; targets.extend(T)
        ds=set()
        for M in T:
            for q in primes:
                if 2*q>M: break
                if P[M-q]: ds.add(M-q)
        lost.update(ds)
        summary.append([Y,N,h,len(ds)])
    B=bytearray(P)
    for v in lost: B[v]=0
    for N in targets:
        assert not any(B[q] and B[N-q] for q in range(2,N//2+1))
    # Counting prefix held fixed for every system of forms; values themselves
    # can exceed the largest target (e.g. 11n+1), as in the theorem.
    data={}
    for name,L in {**TRAIN,**HOLD}.items():
        tp=sum(1 for _ in hits(P,L,top)); tb=sum(1 for _ in hits(B,L,top))
        assert tb<=tp
        data[name]={"train":name in TRAIN, "all_primes":tp,"retained":tb,"lost":tp-tb}
    print(json.dumps({"max_j":maxj,"param_X":top,"run_length":h,"dyadic":[{"Y":y,"first_missing_even":n,"run_length":l,"deleted_distinct_for_block":d} for y,n,l,d in summary],"exact_sumset_checks_passed":len(targets),"deleted_distinct_total":len(lost),"forms":data},indent=2))

if __name__=="__main__":
    pa=argparse.ArgumentParser();pa.add_argument("--max-j",type=int,default=13);pa.add_argument("--run-length",type=int,default=1)
    a=pa.parse_args();main(a.max_j,a.run_length)

