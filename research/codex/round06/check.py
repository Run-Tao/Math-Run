"""Finite checks of the reciprocal phase, signed Hecke reindexing and a square."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd,log
from cmath import exp,pi
from pathlib import Path
import json


def reciprocity():
    total=shared=nonintegral=0
    examples=[]
    for q,t1,t2 in product(range(2,9),range(2,9),range(2,9)):
        if gcd(t2,q*t1)!=1:
            continue
        for n1 in range(2,26):
            for f in (-2,-1,1,2):
                n2=n1-q*f
                if n2<2 or gcd(n1,n2)>1 or gcd(n1,q*t1)>1 or gcd(n2,q*t2)>1:
                    continue
                a=n1*n2+1
                if gcd(a,q*t1*t2)>1:
                    continue
                for h in (-2,3,7,11):
                    left=Fraction(a*h*pow(n1*t2,-1,q*t1),q*t1)
                    left+=Fraction(a*h*pow(n2*q*t1,-1,t2),t2)
                    target=Fraction(a*h*f*pow(n2*t1,-1,n1*t2),n1*t2)
                    rest=Fraction(a*h,q*t1*t2*n1)
                    assert (left-target-rest).denominator==1
                    total+=1
                    shared+=int(gcd(q,t1)>1)
                    nonintegral+=int((left-target).denominator!=1)
                    if len(examples)<1 and gcd(q,t1)>1 and Fraction(1,4)<rest%1<Fraction(3,4):
                        examples.append(dict(q=q,t1=t1,t2=t2,n1=n1,n2=n2,a=a,h=h,angle=str(rest%1)))
    assert total>2000 and shared and nonintegral and examples
    return dict(tested=total,q_t1_not_coprime=shared,
                mismatch_when_dropped=nonintegral,large_phase=examples[0])


def divs(n):
    return [a for a in range(1,n+1) if n%a==0]


def mu(n):
    if n==1:
        return 1
    p=divs(n)[1]
    return 0 if n%(p*p)==0 else -mu(n//p)


@lru_cache(None)
def hecke(n):
    # An arbitrary integral unramified Hecke sequence.
    if n==1:
        return 1
    p=next(i for i in range(2,n+1) if n%i==0)
    return (p%5-2)*hecke(n//p)-(hecke(n//(p*p)) if n%(p*p)==0 else 0)


def separate(n,q):
    j=n
    while gcd(j,q)>1:
        j//=gcd(j,q)
    return n//j,j


def fourier(n,q):
    # A test on the ramified sector, identically zero on the units.
    d,j=separate(n,q)
    return (0 if d==1 else 2*d-1)*hecke(j)


def shift():
    total=overlap=0
    for q in (6,12,35,49):
        assert fourier(1,q)==0
        for a in range(1,75):
            if gcd(a,q)>1:
                continue
            for y in range(1,110):
                val=sum(mu(d)*hecke(a//d)*fourier(y//d,q) for d in divs(gcd(a,y)))
                assert val==fourier(a*y,q)
                total+=1
                overlap+=int(gcd(a,y)>1 and gcd(y,q)>1)
    assert overlap>0
    expanded=0
    for q in range(2,45):
        m=25
        pieces={}
        for i in range(m+1,2*m+1):
            d,j=separate(i,q)
            pieces.setdefault(d,{})[j]=i%7-3
        for d,coeff in pieces.items():
            pol=sum(v*hecke(k) for k,v in coeff.items())
            folded=Counter()
            for i,j in product(coeff,repeat=2):
                for e in divs(gcd(i,j)):
                    folded[i*j//(e*e)]+=coeff[i]*coeff[j]
            assert fourier(d,q)*pol**2==sum(v*fourier(d*k,q) for k,v in folded.items())
            expanded+=1
    return dict(shift=total,both_gcd=overlap,fourth_moment_pieces=expanded)


def gaps():
    # Count all equal ratios, check the grouping at each nonzero scale.
    cases=scales=0
    high=0
    for S in (3,6,12,24):
        for H in sorted({1,2,S//2,S}):
            for F in (1,4):
                terms=Counter()
                for p,q in product(range(S+1,2*S+1),repeat=2):
                    for a,b in product(range(1,H+1),repeat=2):
                        t=a*q-b*p
                        if t:
                            for f in range(1,F+1):
                                terms[p*q,f*t]+=1
                energies=Counter()
                for (_,y),count in terms.items():
                    energies[1<<(abs(y).bit_length()-1)]+=count**2
                for y,val in energies.items():
                    high=max(high,val/(H*S*y))
                    assert val<2000*H*S*y
                    scales+=1
                cases+=1
    # The coefficient regrouping mod c must preserve the full square,
    # with both signs and complex weights on s and h.
    def phase(t,c):
        return exp(2j*pi*(t%c)/c)
    err=0
    for c,d,a in [(35,4,9),(11,3,5),(13,12,27),(14,9,11)]:
        source=0
        folded=Counter()
        for f in [1,2,3]:
            inner=0
            items=[(s,h,complex(s-6,h)) for s in range(5,9)
                   for h in [-2,-1,1,2] if gcd(s,a*c)==1]
            for s,h,w in items:
                inner+=w*phase(a*h*f*pow(d*s,-1,c),c)
            source+=abs(inner)**2
            for (p,h,w),(q,k,v) in product(items,repeat=2):
                folded[p*q,f*(h*q-k*p)]+=w*v.conjugate()
        after=sum(w*phase(a*y*pow(d*z,-1,c),c) for (z,y),w in folded.items())
        err=max(err,abs(source-after))
    assert err<1e-9
    return dict(grids=cases,nonempty_scales=scales,largest_energy_ratio=high,
                square_error=err)


def geometry():
    cert=json.loads((Path(__file__).parent/'certificate.json').read_text())
    boxes=cert['bands']['rectangles']
    H=0.
    exact=0.
    for a,b,c,d in boxes:
        a,b,c,d=(v/1e6 for v in (a,b,c,d))
        H+=log(b/a)*log(d/c)
        # Integrate the smaller marked variable by midpoint quadrature,
        # evaluating the other integral in closed form.
        for i in range(300):
            t=a+(b-a)*(i+.5)/300
            exact+=(b-a)/300*log(d*(1-t-c)/(c*(1-t-d)))/(t*(1-t))
    assert exact>float(cert['model']['box_lower'][1])
    return dict(harmonic=H,triple_area_midpoint=exact)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    print(json.dumps(dict(phase=reciprocity(),algebra=shift(),gaps=gaps(),
                          geometry=geometry()),indent=2))
