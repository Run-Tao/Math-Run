"""C3-Codex-07. Finite arithmetic checks, not a proof of the point count."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm

if not __debug__:
    raise SystemExit("Run without -O.")


def budgets():
    tau = F(1, 100000)
    upper = F(192451, 10**6)
    assert upper**2 * 27 > 1
    for p in (F(43, 20)-3*tau, F(302, 100)):
        base = p + tau/2
        r = upper * (16 - 4*p + 2*tau)
        exponents = (F(1, 10)+(6-p)/2, 2*r, r+(6-p+tau)/3)
        margins = [5-base-e for e in exponents]
        assert min(margins) > F(1, 1000)
        print("p", p, "margins", *(str(x) for x in margins))


def test_lifts():
    count = active = simultaneous = 0
    for a, b, c in combinations(range(1, 53), 3):
        q = b*c + a*(b+c)
        abc = a*b*c
        if gcd(q, abc) != 1:
            continue
        for k in range((a+b+c)*pow(abc, -1, q) % q, 1800, q):
            m, rem = divmod(k*abc-a-b-c, q)
            if rem or m <= 0:
                continue
            t, h = 1+a*a*k, a*k-m
            u, v = h*(a+b)-t, h*(a+c)-t
            norm = u*v
            assert norm == (a*m+1)**2 + a*h
            g, big = gcd(u, v), gcd(2*m*b+1, 2*m*c+1)
            assert (t+2) % gcd(g, big) == 0
            forms = (b, c, b+c, 2*b-c, b-2*c, 3*b+c)
            entries = [g, big, *(gcd(norm, f) for f in forms if f)]
            r = lcm(*entries)
            count += 1
            active += r > 1
            simultaneous += r > max(entries)
            for x, y in [(1, 1), (1, -1), (2, 3), (3, -5)]:
                w = y*t+x*a*a
                assert (w*w-y*w+y*y*t) % gcd(norm, x*a+y*h) == 0
            if r == 1:
                continue
            e = gcd(r, u, v, q)
            assert gcd(norm, 4*t-1) % e == 0
            b0, c0, h0 = b % r, c % r, h % r
            f0 = h0*(b0*c0+a*(b0+c0))-t*(b0+c0)-a
            assert f0 % r == 0
            assert (f0//r + v*(b//r) + u*(c//r) + q*(h//r)) % r == 0
    assert simultaneous
    print("tuples, nontrivial lcm, combined lcm", count, active, simultaneous)


def weights():
    # All cubic leading exponent patterns, checked via slab enumeration.
    n = 0
    for w in ((2, 3, 4), (2, 5, 5), (1, 1, 1)):
        for a in range(4):
            for b in range(4-a):
                lead = (a, b, 3-a-b)
                degree = sum(i*j for i, j in zip(w, lead))
                if degree < sum(w):
                    continue
                rho = F(degree, w[0]*w[1]*w[2])
                assert 27 <= sum(w)**2 * rho
                cap = 21
                pts = [v for v in product(range(cap+1), repeat=3)
                       if sum(i*j for i, j in zip(w, v)) <= cap]
                allowed = sum(any(i < j for i, j in zip(v, lead)) for v in pts)
                shifted = sum(sum(i*j for i, j in zip(w, v)) <= cap-degree for v in pts)
                assert allowed == len(pts)-shifted
                n += 1
    print("leading monomial cases", n)


if __name__ == "__main__":
    budgets()
    test_lifts()
    weights()
