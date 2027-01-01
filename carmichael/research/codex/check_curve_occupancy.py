"""Independent integer checks for Codex 14. Python standard library only."""

from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random


def convolution(x, y):
    out = [0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            out[i+j] += a*b
    return out


def evaluate(p,x):
    v = 0
    for a in reversed(p):
        v = v*x+a
    return v


def coefficients(q,s,u,z,D):
    g = s*z-q*u
    r = [z+s*D[0],s*D[1],s*D[2]]
    w = [g+q*D[0],q*D[1],q*D[2]]
    P = [u,g,0]
    assert all(q*q*P[i]-q*s*r[i]+s*s*w[i] == g*[s*s-q,q*q,0][i]
               for i in range(3))
    H2 = [-u*g,-g*g]
    H1 = [u*z,0,0,0]
    H0 = [-u*u,0,0,0,0,0]
    for i,d in enumerate(D):
        H1[i] -= u*s*d
        H1[i+1] -= 2*g*s*d
        H0[i] += u*d
    for i,d in enumerate(convolution(D,D)):
        H0[i+1] -= s*s*d
    return g, (P,r,w), (H2,H1,H0)


def quadratic(rows,x,k):
    a,b,c = (evaluate(p,k) for p in rows)
    return a*x*x+b*x+c


def content(rows):
    return gcd(*(a for row in rows for a in row))


def exercise(q,s,u,z,D,h,k):
    g,G,R = coefficients(q,s,u,z,D)
    if u*g == 0 or content(G) != 1:
        return None
    W = -g*h-s*evaluate(D,k)
    a = F(W,u)
    value = quadratic(R,h,k)
    assert u*u*quadratic(G,a,k) == -g*value
    assert s*value == u*u*((q+s*a)*h-((1+a*a*k)*s+a))
    c = content(R)
    assert c and u%c == 0 and s*s%c == 0
    return c


def cubic_checks():
    rng = Random(20270101)
    tested = nontrivial = even = maximal = 0
    for s in range(2,55):
        for _ in range(220):
            q = rng.randrange(1,3*s*s+1)
            if gcd(q,s)!=1:
                continue
            u = rng.choice([1,s,s*s,gcd(s,6)])*rng.randrange(-11,12)
            z = rng.randrange(-16,17)
            D = [rng.randrange(-12,13),rng.randrange(-8,9),rng.choice([-3,-1,1,2,4])]
            c = exercise(q,s,u,z,D,rng.randrange(-60,61),rng.randrange(-9,10))
            if c is None:
                continue
            tested += 1
            nontrivial += c>1
            even += c%2==0
            maximal += c==s*s
    # Sharp content examples, including a nonunit leading coefficient.
    for s in range(2,22):
        q = s*s+1
        c = exercise(q,s,s*s,1,[1,0,2],3,7)
        assert c == s*s
    assert nontrivial and even
    print("Primitive cubics, content > 1, even, full s^2:",tested,nontrivial,even,maximal)
    print("Explicit full-content examples:",20)


def multiple_powers():
    # Construct coefficient polynomials E, U, z, D of unequal lengths
    # and reconstruct their carries from G by exact long division.
    rng = Random(1414)
    checked = 0
    for s in range(2,23):
        for q in (s*s-1,s*s+1,s*s+s+1):
            for n in range(2,8):
                U,z,D = [[rng.randrange(-50,51) for _ in range(n)] for _ in range(3)]
                E = [s*b-q*a for a,b in zip(U,z)]
                p = [a+b for a,b in zip(U+[0],[0]+E)]
                r = [a+s*b for a,b in zip(z,D)]+[0]
                w = [a+q*b for a,b in zip(E,D)]+[0]
                L = [q*q*a-q*s*b+s*s*c for a,b,c in zip(p,r,w)]
                assert L == convolution(E,[s*s-q,q*q])
                for i in reversed(range(n)):
                    e, rem = divmod(L[i+1],q*q)
                    assert not rem and e==E[i]
                    L[i] -= e*(s*s-q)
                    assert (w[i]-e)//q == D[i]
                assert L[0]==0
                checked += 1
    print("Coefficient recovery:",checked)


def actual_checks():
    count = 0
    for b in range(2,40):
        for c in range(b+1,49):
            if gcd(b,c)!=1:
                continue
            s,q = b+c,b*c
            for a in range(1,b):
                if gcd(a,q)!=1:
                    continue
                Q = q+a*s
                residue = -(s+a)*pow(s*a*a,-1,Q) % Q
                for k in range(residue,161,Q):
                    h,rem = divmod((1+a*a*k)*s+a,Q)
                    m = a*k-h
                    if m<=0:
                        continue
                    assert rem==0 and (q*q*k+s*s-q)%Q==0 and Q*m==q*a*k-a-s
                    u,z = 1,q//s
                    g = s*z-q
                    d0,r = divmod(-g*h-a,s)
                    assert r==0 and g
                    D = [d0-k*k,0,1]
                    _,G,R = coefficients(q,s,u,z,D)
                    assert quadratic(G,a,k)==quadratic(R,h,k)==0
                    assert content(R)==1
                    count+=1
    print("Actual factor-pair incidences, no primality filter:",count)
    assert count>0


def exception_checks():
    # Check the root count in a full period, including nonunit u and modulus one.
    count = lifted = 0
    for s in range(2,55):
        for u in range(1,2*s+1):
            d = gcd(u,s)
            m = s//d
            for g in range(1,s+1):
                if g%d:
                    continue
                roots = [b for b in range(s) if gcd(b,s)==1 and (g-u*b*b)%s==0]
                allowed = [b for b in range(m)
                           if gcd(b,m)==1 and (g//d-(u//d)*b*b)%m==0]
                assert len(roots)<=d*len(allowed)
                assert all(b%m in allowed for b in roots)
                count += 1
                lifted += bool(roots) and d>1
    print("Root-class tests and occupied nonunit lifts:",count,lifted)
    assert lifted


def exponent_checks():
    for v in (F(1), F(76,75), F(51,50)):
        for i,j in product(range(10),repeat=2):
            W = 3*i+j*v
            if W<9:
                assert W<=8*v and 2*W-W*W/9<F(894,100)
            assert 2*W-W*W/8<=8
        assert (15+15*v-2*F(1095,100))/25<v/3
    for step in range(101):
        delta = F(step,10000)
        v = 1+4*delta/3
        eta = 4*delta/(3+4*delta)
        assert v<=F(51,50) and 6+v*(1-eta)==7 and 6+v-F(1,20)<7
    print("Monomial bounds: 300, adjacent boxes: 101")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    cubic_checks()
    multiple_powers()
    actual_checks()
    exception_checks()
    exponent_checks()
