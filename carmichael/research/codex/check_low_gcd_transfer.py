"""Exact certificates for C3-Codex-26, not a proof of the low-gcd estimate."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd

assert __debug__
O = (1,-1,0,0,0,0)
W = (1,1,1,3,0,1)
B = (0,-3,0,-3,0,-1)
P = (-6,-3,-3,-3,6,-2)
S = (-1,3,-4,-9,0,-2)
J = (-6,0,0,-2,3,-1)
K = (-3,-1,-1,-2,2,-1)


def combine(rows, nums):
    assert min(nums) >= 0 and len(rows) == len(nums)
    return tuple(sum(n*r[i] for r,n in zip(rows, nums)) for i in range(6))


def gamma(x,y,z,w,L):
    g2 = x+(y+z+w)/2 - L/3
    g3 = max(2*x+2*w/3-L/3, (3*x+y+z+2*w-L)/2)
    return g2, g3, max(0,min(g2,g3))


def scale(*args):
    return gamma(*map(F,args))


assert combine([W,B,P,S,J],[129,49,15,21,3]) == (0,0,0,0,99,5)
assert combine([O,W,B,S,K],[15,57,16,9,21]) == (0,0,0,0,42,2)
assert scale(13,15,17,18,99) == (5,5,5)
assert all(sum(a*b for a,b in zip(row,(13,15,17,18,5))) <= 99*row[-1]
           for row in (O,W,B,P,S,J))
assert 13-15+2*18 >= 33
assert scale(4,5,5,7,35) == (F(5,6), 1, F(5,6))
assert scale(2,3,3,4,20)[2] == scale(5,8,8,10,51)[2] == 0
for i in range(101):
    d = F(i,1000)
    assert scale(3-d,3,3,4+d/3,21)[2] == 1-5*d/6
print("Dual identities, witness, three benchmark boxes and 101 ray checks: OK")

tests = 0
for n in range(6,13):
    for xs in (list(range(2,2+n)), [6*i for i in range(1,n+1)],
               [i*(i+1) for i in range(1,n+1)]):
        for g in range(1,20):
            degrees = [sum(x!=y and gcd(x,y)>=g for y in xs) for x in xs]
            H = sum(degrees)
            edges = [(x,y,z) for x,y,z in combinations(xs,3)]
            if 20*H < n*n:
                low = sum(max(gcd(x,y),gcd(x,z),gcd(y,z)) < g for x,y,z in edges)
                assert 6*low >= n*(n-1)*(n-2)-3*H*n
            else:
                x = xs[degrees.index(max(degrees))]
                ds = [d for d in range(g,x+1) if x%d==0]
                assert ds
                r = max(sum(y%d==0 for y in xs) for d in ds)
                assert 20*r*len(ds) >= n
                high = sum(gcd(x,y)*gcd(x,z)*gcd(y,z) >= g**3
                           for x,y,z in edges)
                assert 6*high >= r*(r-1)*(r-2)
            tests += 1
print("Finite neighbor-set checks:", tests)
