"""Finite identities and exact linear certificates for C3-Codex-24."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
assert __debug__


def certificates():
    base = [(1, 1, 1, 3, 0), (0, -3, 0, -3, 0),
            (-3, 3, 0, -6, 3), (0, 0, -3, -3, 3)]
    for row, weights, den, witness in (
        ((-6, 0, 0, -2, 3), (24, 10, 2, 8, 3), 39, (9, 11, 13, 15, 2)),
        ((-3, -1, -1, -2, 2), (27, 10, 3, 7, 6), 42, (5, 6, 7, 8, 1)),
        ((-6, 0, 0, -2, 0), (24, 10, 2, 8, 3), 30, (3, 4, 5, 6, 1)),
        ((-3, -1, -1, -2, 0), (27, 10, 3, 7, 6), 30, (3, 4, 5, 6, 1)),
    ):
        rows = base + [row]
        assert min(weights) > 0 and weights[0]-sum(weights[1:]) == 1
        assert [sum(w*r[i] for w, r in zip(weights, rows))
                for i in range(5)] == [0, 0, 0, 0, den]
        P = [F(a, den*witness[-1]) for a in witness]
        assert 0 <= P[4] <= P[0] <= P[1] <= P[2] <= P[3]
        assert [sum(a*b for a, b in zip(r, P)) for r in rows] == [1,-1,-1,-1,-1]
    assert (2*4+F(14,3)-1, 4+F(10,3)+F(14,3)-F(2,3)) == (F(35,3),F(34,3))


def pair(a, m, b, n, q):
    r = gcd(a, b)
    assert (m-n) % r == 0
    t, rem = divmod(a*b*(n-m)+a-b, q)
    assert t and not rem
    e = gcd(a*b*r, a-b)//r
    assert gcd(a*b*r, t) == r*e and a*a % e == b*b % e == 0
    assert (q*t-a+b) % (a*b*r) == 0
    return t, e, a*b//e


def test():
    count = pairs = triples = extra = 0
    bad = None
    for b in range(5, 121):
        for c in range(b+1, 190):
            if gcd(b,c) != 1:
                continue
            q, s = b*c, b+c
            full, relaxed = [], []
            for a in range(2, b):
                if gcd(a,q) != 1:
                    continue
                m = (-(a+s)*pow(q+a*s, -1, a*q)) % (a*q)
                m0 = (-pow(a,-1,q)-pow(s,-1,q)) % q
                assert m % q == m0
                if bad is None:
                    for x, y in relaxed:
                        if (m0-y) % gcd(a,x):
                            bad = b,c,x,y,a,m0
                            break
                    relaxed.append((a,m0))
                if not 0 < m < q:
                    continue
                k, rem = divmod(m*(q+a*s)+a+s,a*q)
                assert not rem and k > 0
                h = a*k-m
                assert gcd(a,s) == gcd(a,m) == gcd(a,h)
                assert (h*b-a*m-1)*(h*c-a*m-1) == (a*m+1)**2+a*h
                full.append((a,m))
                count += 1
            for (x,m),(y,n) in combinations(full,2):
                pairs += 1
                _, e, _ = pair(x,m,y,n,q)
                extra += int(e>1)
            for (x,m),(y,n),(z,p) in combinations(full,3):
                t, e, L = pair(x,m,z,p,q)
                u, f, R = pair(y,n,z,p,q)
                v, _, _ = pair(x,m,y,n,q)
                assert z*v == y*t-x*u
                assert (lcm(L,R)*e*f) % (x*y*z//gcd(x,y)) == 0
                triples += 1
    assert min(triples,extra)>0 and bad
    print("Exact solutions / unordered pairs / triples:", count,pairs,triples)
    print("Pairs with e > 1:", extra)
    print("Relaxed failure (b,c,a1,m1,a2,m2):", bad)


if __name__ == "__main__":
    certificates()
    print("Four rational certificates and historical box: OK")
    test()
