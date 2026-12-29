"""Exact finite checks for the mixed-core local sieve formula.
Not a verification of asymptotic errors or BV. Uses integer/exact rational arithmetic.
"""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod, lcm
import json
from pathlib import Path

def primes(B):
    return [p for p in range(2,B+1) if all(p%d for d in range(2,int(p**.5)+1))]
def smooth(a, ps):
    for p in ps:
        while a%p==0:a//=p
    return a==1
def rough(b, ps):
    return b>1 and all(b%p for p in ps)
def phi(n):
    return sum(gcd(i,n)==1 for i in range(n))
def egcd(a,b):
    if b==0:return (a,1,0)
    g,x,y=egcd(b,a%b)
    return (g,y,x-(a//b)*y)

stats=dict(pair_cases=0, degenerate_cases=0, incompatible_cases=0,
           bonferroni_checks=0, prime_residue_cases=0)
for B in (3,5,7):
    ps=primes(B)
    cores=[a for a in range(2,21) if smooth(a,ps)]
    for N in range(32,121,2):
        for a,c in product(cores, repeat=2):
            actual=sum(1 for b in range(2,N//a+1)
                       if rough(b,ps) and (N-a*b)%c==0 and rough((N-a*b)//c,ps))
            g,x,y=egcd(a,c)
            if N%g:
                assert actual==0
                stats['incompatible_cases']+=1
                continue
            b0=x*(N//g); d0=y*(N//g)
            stepb=c//g; stepd=a//g
            # Integer interval b0+stepb*t>=2, d0-stepd*t>=2.
            lo=-((b0-2)//stepb); hi=(d0-2)//stepd
            ts=range(lo,hi+1); T=len(ts)
            bad={p:{j for j in range(p) if (b0+stepb*j)%p==0 or (d0-stepd*j)%p==0} for p in ps}
            if any(len(bad[p])==p for p in ps):stats['degenerate_cases']+=1
            by_t=sum(all(t%p not in bad[p] for p in ps) for t in ts)
            assert by_t==actual
            full_period=prod(ps)
            exact_period=sum(all(t%p not in bad[p] for p in ps) for t in range(full_period))
            density=prod(Fraction(p-len(bad[p]),p) for p in ps)
            assert density==Fraction(exact_period,full_period)
            # Actual Bonferroni count brackets direct count for every truncation.
            for m in range(len(ps)+1):
                s=0; main=Fraction()
                for k in range(m+1):
                    for subset in combinations(ps,k):
                        s+=(-1)**k*sum(all(t%p in bad[p] for p in subset) for t in ts)
                        main+=(-1)**k*prod(Fraction(len(bad[p]),p) for p in subset)
                if m%2==0: assert s>=actual and main>=density
                else: assert s<=actual and main<=density
                if m==len(ps):assert s==actual and main==density
                stats['bonferroni_checks']+=1
            stats['pair_cases']+=1
        # Local density among all admissible reduced residues modulo a*primorial.
        for a in cores:
            if gcd(a,N)!=1:continue
            modulus=a*prod(ps)
            eligible=[m for m in range(modulus) if m%a==N%a and gcd(m,modulus)==1]
            assert eligible
            allowed=sum(all(((N-m)//a)%p!=0 for p in ps) for m in eligible)
            # Divisibility of integer quotient is well-defined because modulus is a*primorial.
            gs=[Fraction() if N%p==0 else Fraction(phi(a),phi(a*p)) for p in ps]
            predicted=prod(1-x for x in gs)
            assert predicted==Fraction(allowed,len(eligible))
            stats['prime_residue_cases']+=1
print(json.dumps(stats,indent=2))
Path(__file__).with_name("mixed-class-certificate.json").write_text(json.dumps(stats,indent=2)+"\n")
