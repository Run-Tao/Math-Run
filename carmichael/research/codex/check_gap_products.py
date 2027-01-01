"""Exact finite checks for C3-Codex-06. No asymptotic assertion."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, prod

if not __debug__:
    raise SystemExit("Run without -O to enable assertions.")

TESTS = ((1, 0), (1, 1), (1, 2), (1, -1), (2, 1), (3, -4), (5, 2))


def phi(a, t, s, h):
    return h*(s*s+4*a*s)-4*t*s-4*a


def check_tuple(a, b, c, m, k, stats):
    t, h, d, s = 1 + a*a*k, a*k-m, c-b, b+c
    p0 = a*m+1
    u, v = h*b-p0, h*c-p0
    g = gcd(u, v)
    assert d % g == 0 and gcd(a*b, g) == 1
    assert (t*b*b+a*b+a*a) % g == 0
    ds = [gcd(d, lam*m*b+mu) for lam, mu in TESTS]
    assert ds[4] == gcd(2*m*b+1, 2*m*c+1)
    assert phi(a, t, s, h) == h*d*d
    w, big = lcm(g, *ds), g*prod(ds)
    assert d % w == 0 and big % w == 0
    stats["tuples"] += 1
    stats["overlap"] += gcd(g, lcm(*ds)) > 1
    stats["several entries"] += w > max(g, *ds)
    stats["even W"] += w % 2 == 0
    for (lam, mu), r in zip(TESTS, ds):
        assert gcd(lam*b, r) == 1
        assert (lam*a*k*b*b+(mu-2*lam)*b+(2*mu-lam)*a) % r == 0
        j = gcd(g, r)
        assert (lam*b-(mu-lam)*a) % j == 0
        assert (t*(mu-lam)**2+lam*mu) % j == 0
    for i, j in combinations(range(len(ds)), 2):
        x, y = TESTS[i]
        z, t1 = TESTS[j]
        assert (x*t1-y*z) % gcd(ds[i], ds[j]) == 0
    for r in {w, g, *ds}:
        s0, h0 = s % r, h % r
        j1, j2 = s//r, h//r
        c0 = phi(a, t, s0, h0)
        a1, a2 = 2*h0*(s0+2*a)-4*t, s0*(s0+4*a)
        assert c0 % r == 0
        assert (c0//r+a1*j1+a2*j2) % r == 0
        assert (4*gcd(r, 4*t-1)) % gcd(r, a1, a2) == 0
        stats["lifts"] += 1


def actual():
    stats = Counter()
    for a in range(1, 21):
        for b in range(a+1, 45):
            for c in range(b+1, 85):
                if gcd(a, b*c) != 1 or gcd(b, c) != 1:
                    continue
                q, abc = a*(b+c)+b*c, a*b*c
                assert gcd(abc, q) == 1
                first = ((a+b+c)*pow(abc, -1, q)) % q
                for k in range(first, 1500, q):
                    m, rem = divmod(k*abc-a-b-c, q)
                    if not rem and m > 0:
                        check_tuple(a, b, c, m, k, stats)
    assert all(stats[k] > 0 for k in ("overlap", "even W", "several entries"))
    print("actual", dict(stats))


def content():
    # For (1,2) the polynomial is a(kb^2+3). Check the bounded unit lifts.
    n = 0
    for p in (2, 3, 5, 7):
        for r in (p, p*p, p**3):
            for a, k in product(range(1, 15), range(1, 12)):
                roots = sum(gcd(b, r) == 1 and (a*(k*b*b+3)) % r == 0
                            for b in range(r))
                assert roots <= 4*gcd(a*gcd(k, 3), r)
                assert gcd(a, 4*a*a*k+3) <= 3
                n += 1
    print("exceptional prime-power samples", n)


def costs():
    for x in (F(0), F(1, 10), F(1, 5)):
        rho = (F(1, 5)+F(2, 6))*(1/(5-x)+1/(7+x))
        assert rho == 192/(30*(5-x)*(7+x))
        assert 1/rho <= F(175, 32) < F(117, 50)**2
    assert F(117, 50)+F(5, 2) == F(121, 25) > 2*F(117, 50)
    assert 7+F(2, 25)+F(121, 25) == 12-F(2, 25)
    for i in range(1, 101):
        eta = F(i, 100)
        assert 2+2*eta <= 4
        assert 7+(11-(1+2*eta/3))/2 == 12-eta/3
    print("boundary, persistent-component and overlap budgets passed")


if __name__ == "__main__":
    actual()
    content()
    costs()
