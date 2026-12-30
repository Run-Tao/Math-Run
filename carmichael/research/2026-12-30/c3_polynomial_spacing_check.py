#!/usr/bin/env python3
"""Finite sanity checks, not a proof of the analytical graph bound."""
from math import gcd, prod
from random import Random

rng = Random(20261230)

def eval_int(cs, x):
    y = 0
    for c in reversed(cs):
        y = y*x + c
    return y

def ceil_div(e,m):
    return (e+m-1)//m

spacing_checks = 0
for m in range(1,101):
    for e in range(1,501):
        l = ceil_div(e,m)
        assert m*(l-1) < e <= m*l
        spacing_checks += 1
root_checks = 0
for p in (2,3,5,7):
    for e in range(1, min(7, 1+int(4096).bit_length()) ):
        modulus = p**e
        if modulus > 4096:
            continue
        for m in range(1,7):
            ell = ceil_div(e,m)
            for _ in range(20):
                cs = [rng.randint(-modulus,modulus) for _ in range(m+1)]
                if cs[-1] == 0 or all(c%p==0 for c in cs):
                    continue
                roots = {x%(p**ell) for x in range(modulus) if eval_int(cs,x)%modulus==0}
                assert len(roots)<=m, (p,e,m,cs,roots)
                root_checks += 1
crt_checks = 0
for _ in range(3000):
    m = rng.randrange(1,20)
    es = [rng.randrange(1,10) for _ in range(rng.randrange(1,5))]
    ps = (2,3,5,7)[:len(es)]
    D=prod(p**e for p,e in zip(ps,es)); L=prod(p**ceil_div(e,m) for p,e in zip(ps,es))
    assert L**m % D == 0
    crt_checks += 1
poly_checks=0
for _ in range(1500):
    m=rng.randrange(1,6); K=rng.randrange(1,100)
    ps=(2,3,5)
    es=[rng.randrange(0,4) for _ in ps]
    D=prod(p**e for p,e in zip(ps,es));L=prod(p**ceil_div(e,m) for p,e in zip(ps,es))
    cs=[rng.randint(-30,30) for _ in range(m+1)]
    if cs[-1]==0 or gcd(D,gcd(*cs))!=1:
        continue
    groups={}
    for x in range(-100,101):
        y=eval_int(cs,x)
        if y%D==0 and abs(y//D)<=K:
            groups[x%L]=groups.get(x%L,0)+1
    r=1
    while r**m<K: r+=1
    assert all(count<=m*(2*r+1) for count in groups.values()), (cs,D,L,m,K,groups)
    poly_checks+=1
print('Ceil inequalities:',spacing_checks,'PASS')
print('Primitive root-class tests (incl p=2):',root_checks,'PASS')
print('CRT modulus product checks:',crt_checks,'PASS')
print('Rational polynomial progression occupancy tests:',poly_checks,'PASS')
