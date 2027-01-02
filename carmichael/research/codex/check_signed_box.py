"""Finite face checks and exact character-sum identities in Note 27.
No estimate for an infinite family is certified by these examples.
"""
from itertools import combinations,product
from math import gcd
from collections import Counter
if not __debug__:
    raise RuntimeError("assertions required")


def faces(terms):
    pts=set(terms)|{(0,0)}
    count=0
    for a,b in combinations(terms,2):
        d=a[0]*b[1]-a[1]*b[0]
        if not d:
            continue
        def cross(t):
            return (b[0]-a[0])*(t[1]-a[1])-(b[1]-a[1])*(t[0]-a[0])
        if min(d*cross(t) for t in pts)>=0:
            assert abs(d) in (1,2)
            assert sum(cross(t)==0 for t in pts)==2
            count+=1
    assert count>=2
    return count


def chi(t,p):
    return 0 if not t%p else 1 if pow(t,(p-1)//2,p)==1 else -1


def gauss_check(p,g,L):
    # Collect coefficients of the pth roots, including the constant.
    # Two integer vectors give identical sums iff they differ by a constant.
    events=Counter()
    for a in range(1,p):
        for k,u in product(range(p),repeat=2):
            D=L*L*g*g*u*u-4*L*((g*g*a*a*k+1-g*g*a*L)*u+a)
            events[a,k,u]=chi(D,p)
    total=0
    for x,h,j in product(range(p),range(1,p),range(p)):
        s=[0]*p
        for (a,k,u),ch in events.items():
            s[(x*a+h*k+j*u)%p]+=ch
        for a in range(1,p):
            for u in range(1,p):
                kap=(L*u*pow(4*a*a,-1,p)-pow(g*g*a*a,-1,p)
                     +L*pow(a,-1,p)-pow(g*g*a*u,-1,p))
                for y in range(1,p):
                    s[(x*a+j*u+h*kap+y)%p]-=chi(-4*L*u*h*y,p)
        assert len(set(s))==1
        total+=1
    return total


def full():
    hits=Counter()
    for a,b,c in combinations(range(1,55),3):
        if gcd(a*b,c)>1 or gcd(a,b)>1:
            continue
        den=a*b*c
        m=(-(a+b+c)*pow(a*b+b*c+c*a,-1,den))%den or den
        k=((a*b+b*c+c*a)*m+a+b+c)//den
        t=a*k-m
        g=gcd(a,t)
        assert t>0 and (b+c)%g==0
        A,L,u=a//g,t//g,(b+c)//g
        z=g*g*A*A*k+1-g*g*A*L
        assert (z*u+A)==L*b*c and gcd(z,L)==1
        assert L*L*g*g*u*u-4*L*(z*u+A)==L**2*(c-b)**2>0
        hits["unit" if g==1 else "shared" if gcd(g,L)>1 else "other"]+=1
    assert len(hits)==3
    return dict(hits)


if __name__=="__main__":
    base=[(-2,1),(-2,0),(-1,0),(-1,-1)]
    print("auxiliary face counts",[faces(base+[(0,1)]*j+[(1,0)]*x)
                                   for x,j in product(range(2),repeat=2)])
    print("graph face counts",[faces([(-2,0),(-1,1),(0,-1)]+[(1,0)]*x)
                               for x in range(2)])
    print("exact Gauss identities",sum(gauss_check(p,g,L) for p in [3,5,7]
                                      for g,L in [(1,1),(2,2),(2,1)]))
    print("integer solutions",full())
    print("PASS. Finite checks only.")
