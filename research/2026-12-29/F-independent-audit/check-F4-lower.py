"""Unconditional componentwise Riemann lower certificate; no >1 witness claimed."""
from fractions import Fraction as F
from itertools import product
from math import prod

def lower_box(box):
    # box=[(lower_v,upper_v),...], all endpoints are exact fractions
    assert all(0<=l<h<=1 for l,h in box)
    k=len(box)+1
    lo=[F(1)]*k
    hi=[F(1)]*k
    for i in range(k-2,-1,-1):
        lo[i]=lo[i+1]*box[i][0]
        hi[i]=hi[i+1]*box[i][1]
    lower=F(0)
    for bits in product((0,1),repeat=k):
        odd=sum(bits)%2
        low=sum(-hi[i] if b else lo[i] for i,b in enumerate(bits))/2
        high=sum(-lo[i] if b else hi[i] for i,b in enumerate(bits))/2
        lower+=-max(0,high) if odd else max(0,low)
    return max(F(0),lower)*prod(h-l for l,h in box)/(hi[0]*sum(hi))

def grid2(n):
    return sum(lower_box([(F(i,n),F(i+1,n))]) for i in range(n))

def ramp(a):
    return sum((-1)**sum(bits)*max(0,sum(x*(-1 if b else 1) for x,b in zip(a,bits))/2)
               for bits in product((0,1),repeat=len(a)))

if __name__=="__main__":
    # Coarse exact rational lower estimates on ln(2) increase.
    s=[grid2(n) for n in [2,4,8,16,32]]
    assert all(0<x<y<F(7,10) for x,y in zip(s,s[1:]))
    # The product of order-6 coordinates v_i in [255/256,1] lies
    # near six equal entries, where R_6=6 for unit inputs.
    b=[(F(255,256),F(1))]*5
    z=lower_box(b)
    assert z>0
    for k in (2,4,6,8):
        va=[(F(3,4),F(13,16))]*(k-1)
        val=lower_box(va)
        mid=[(l+h)/2 for l,h in va]
        a=[prod(mid[i:]) for i in range(k-1)]+[F(1)]
        assert val<=prod(h-l for l,h in va)*max(F(0),ramp(a))/(a[0]*sum(a))
    print("PASS exact Fraction: ln2 grid2 bounds",*[round(float(i),8) for i in s])
    print("PASS k=6 nonempty rational lower:",z)
    print("PASS k=2,4,6,8 exact midpoint sanity; NOT a >1 certificate")
