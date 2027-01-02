#!/usr/bin/env python3
"""Exact finite algebra/alias checks for the full-modulus Carmichael projection.

No external packages, no asymptotic estimates. Integer checks only.
"""
from fractions import Fraction as F
from math import gcd
from itertools import product

def center(x,n):
    return (x+n//2)%n-n//2

def phase(a,b,p):
    P=a*b
    L=P*p*p
    Q=P+p*(a+b)
    e=a+b+p
    r=e*pow(Q,-1,L)%L
    T=P*p*pow(Q,-1,L)%L
    kap=pow(P,-1,p)
    return P,L,Q,e,r,T,kap

def norm_eq(a,b,p,m,k):
    return a*b*p*k-m*(a*b+p*(a+b))-(a+b+p)

def rows():
    for p in range(2,22):
        for a in range(2,15):
            for b in range(2,20):
                if gcd(a,b)*gcd(a,p)*gcd(b,p)==1:
                    yield a,b,p

def fracmod(x):
    return x-(x.numerator//x.denominator)

def check_actual_mod_and_harmonics():
    nr=0; nh=0; nm=0
    for a,b,p in rows():
        P,L,Q,e,r,T,kap=phase(a,b,p)
        assert gcd(Q,L)==1
        assert T//(P*p)==kap and T%(P*p)==0
        assert T%p**2==p
        assert (Q*r-e)%L==0
        for m,k in product((-10,0,1,3,20),(0,1,2,9)):
            full=norm_eq(a,b,p,m,k)
            cong=(m-k*T+r)%L
            assert (full%L==0)==(cong==0)
            if abs(full)<L:
                assert (full==0)==(cong==0)
            nm+=1
        # n may be any integer, not only the chosen residue. For each
        # centered ν and k-alias, j=(n-Pν)/p is exactly integral.
        for n in (-2*L-7,-L, -3,-1,0,1,5,L-1,L+7,3*L+11):
            v0=center(n*kap,p)
            for alias in (-2,0,3):
                v=v0+alias*p
                assert (n-P*v)%p==0
                j=(n-P*v)//p
                assert n==P*v+p*j
                assert (n*r-(p*j*r+P*v*r))%L==0
                assert (n*T-(L//p)*v)%L==0
                assert F(n,L)==F(j,P*p)+F(v,p*p)
                assert fracmod(F(n*r,L))==fracmod(F(j*r,P*p)+F(v*r,p*p))
                nh+=1
        nr+=1
    return nr,nm,nh

def check_full_alias_bijection():
    ct=0
    for p in range(2,10):
        for a in range(2,7):
            for b in range(2,8):
                if gcd(a,b)*gcd(a,p)*gcd(b,p)!=1:
                    continue
                P,L,Q,e,r,T,kap=phase(a,b,p)
                # ν mod p, j mod Pp parameterizes n mod L exactly.
                ns={(P*v+p*j)%L for v in range(p) for j in range(P*p)}
                assert len(ns)==L
                ct+=len(ns)
    return ct

def check_quotient_and_rotation():
    ct=0
    for a,b,p in rows():
        P,L,Q,e,r,T,kap=phase(a,b,p)
        s=a+b
        r0=r%(P*p)
        t=(r0*Q-e)//(P*p)
        assert r0*Q-e==P*p*t
        assert gcd(s,Q)==1
        assert (s*p*p*t-e)%Q==0
        assert (a*a*p*p*t-(a*a+a*p+p*p))%Q==0
        th=F(r0,P*p)
        assert th==F(t,Q)+F(e,P*p*Q)
        u=(s*p*p*t-e)//Q
        assert (Q*u+e)%(s*p*p)==0
        assert th==F(u,s*p*p)+F(e,s*p*p*Q)+F(e,P*p*Q)
        Du=r%(p*p)
        omega=F(Du,p*p)
        assert fracmod(s*th+omega)==fracmod(F(e,L))
        # Full common-circle lift, not only Θ.
        u2=(r*Q-e)//L
        lam=F(r,L)
        assert lam==F(u2,Q)+F(e,L*Q)
        assert (s*p**3*u2-e)%Q==0
        assert (a*a*p**3*u2-(a*a+a*p+p*p))%Q==0
        assert fracmod(p*lam)==th
        assert fracmod(P*lam)==omega
        ct+=1
    return ct

def phi(n):
    return sum(gcd(i,n)==1 for i in range(1,n+1))

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def check_coarsened_equality_and_gcd():
    ct=0; collisions=0; splits=0
    by_p={}
    for a,b,p in rows():
        P,L,Q,e,r,T,kap=phase(a,b,p)
        g=gcd(e,P)
        assert gcd(r,P)==g
        z=fracmod(F(r,P))
        assert z.denominator==P//g
        assert g==sum(phi(d) for d in divisors(P) if e%d==0)
        for d in divisors(g):
            da,db=gcd(d,a),gcd(d,b)
            assert da*db==d and gcd(da,db)==1
            assert a%da==0 and b%db==0
            assert (a+p)%db==0 and (b+p)%da==0
            if d>b and d>a:
                assert e%d==0 and e//d>0
            splits+=1
        by_p.setdefault(p,[]).append((P,g,z))
        ct+=1
    for p,records in by_p.items():
        classes={}
        for P,g,z in records:
            classes.setdefault(z,[]).append((P,g))
        for vals in classes.values():
            for P,g in vals:
                for P2,g2 in vals:
                    assert P2%(P//g)==0
                    assert P%(P2//g2)==0
                    collisions+=1
    return ct,splits,collisions


def check_exact_carrier_collisions():
    ct=0; gchecks=0; eqpairs=0; by_p={}
    for a,b,p in rows():
        P,L,Q,e,r,T,kap=phase(a,b,p)
        u=(r*Q-e)//L
        gQ=gcd(e,Q)
        assert gcd(u,Q)==gQ
        assert (a*a+a*p+p*p)%gQ==0
        theta0=fracmod(F(u,Q))
        assert theta0.denominator==Q//gQ
        assert gcd(theta0.denominator,p)==1
        by_p.setdefault(p,{}).setdefault(theta0,[]).append((Q,gQ))
        n=a*a+a*p+p*p
        assert gQ==sum(phi(d) for d in divisors(gQ))
        for d in divisors(gQ):
            assert n%d==0
            assert (b+a+p)%d==0
            gchecks+=1
        ct+=1
    for p,classes in by_p.items():
        for x,vals in classes.items():
            for Q,g in vals:
                for Q2,g2 in vals:
                    assert Q2%(Q//g)==0
                    eqpairs+=1
        # A nonintegral ℓ/p shift cannot map between rational fractions
        # whose denominators are coprime to p, for composite p as well.
        for x in classes:
            for ell in range(1,p):
                assert fracmod(x+F(ell,p)) not in classes
    return ct,gchecks,eqpairs

if __name__=="__main__":
    print("Actual full congruence rows, normal-equation tests, harmonic aliases:",
          check_actual_mod_and_harmonics())
    print("Complete finite harmonic residues in bijection:",check_full_alias_bijection())
    print("Exact quotient/single-circle/fixed-sum rotation checks:",
          check_quotient_and_rotation())
    print("Coarsened phase rows, CRT divisor splits, exact ordered collisions:",
          check_coarsened_equality_and_gcd())
    print("Exact carrier fractions, divisor splits, ordered collisions:",check_exact_carrier_collisions())
    print("PASS; finite identities only, not the near-energy estimate.")

