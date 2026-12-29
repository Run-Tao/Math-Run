#!/usr/bin/env python3
"""Explicit prime subset: P(p) and, for p odd, nextPow2(p)-p not prime."""
from math import isqrt
import argparse
import json


def primes(M):
    P=bytearray(b'\x01')*(M+1); P[:2]=b'\x00\x00'
    for p in range(2,isqrt(M)+1):
        if P[p]: P[p*p::p]=b'\x00'*((M-p*p)//p+1)
    return P


def run(j):
    assert 3<=j<=22
    M=2**j; P=primes(M); B=bytearray(M+1)
    for p in range(3,M+1,2):
        if P[p]:
            m=1<<p.bit_length()
            B[p]=not P[m-p]    # m-p < p <= M
    powers=[]
    for t in range(2,j+1):
        n=1<<t
        old=sum(1 for a in range(2,n//2+1) if P[a] and P[n-a])
        new=sum(1 for a in range(2,n//2+1) if B[a] and B[n-a])
        assert new==0
        powers.append([n,old,new])
    counts={}
    for offsets in [(0,),(0,2),(0,4),(0,2,6),(0,2,6,8)]:
        def count(mask): return sum(all(mask[n+h] for h in offsets) for n in range(1,M-max(offsets)+1))
        counts[str(offsets)]=[count(P),count(B)]
    return dict(limit=M,checked_powers=powers,counts_all_and_retained=counts)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--max-j',type=int,default=18)
    print(json.dumps(run(ap.parse_args().max_j),indent=2))

