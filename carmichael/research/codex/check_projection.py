"""Finite regression checks for C3-Codex-02. No primality assumption."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm


def verify():
    count = Counter()
    for a, b, c in combinations(range(1, 55), 3):
        s, d = b+c, c-b
        if gcd(a, b*c) != 1 or gcd(b, c) != 1:
            continue
        Q = b*c+a*s
        abc = a*b*c
        m = (-(a+s) * pow(Q, -1, abc)) % abc or abc
        # Also test another period above the least positive solution.
        for mm in (m, m+abc):
            k, rem = divmod(mm*Q+a+s, abc)
            assert not rem
            h = a*k-mm
            assert h*Q == (1+a*a*k)*s+a
            assert h*b*b+a == s*(h*(a+b)-1-a*a*k)
            assert Q*(a*b*k-(a+b)*mm-1) == k*a*a*b*b+a*a+a*b+b*b
            assert gcd(b, s) == gcd(a, Q) == 1
            lift = lcm(s, a*a)
            assert (h+lift)*Q % (a*a) == (s+a) % (a*a)
            assert ((h+lift)*b*b+a) % s == 0
            count["tuples"] += 1
            # Test a nonprimitive pair and force the exceptional equality too.
            for n, z in [(1, 1), (1, -2), (6, 4), (h//gcd(d, h), d//gcd(d, h)),
                         ((h*b*b+a)//s, b*b)]:
                e = n*d-z*h
                w = 2*n*b+e
                assert n*s == z*h+w
                value = b*b*w-a*z
                assert value % s == 0
                if value:
                    assert (n*s-w)//z == h
                    count["nonzero"] += 1
                else:
                    assert z % (b*b) == 0 and b*b*w//z == a
                    count["exception"] += 1
                count["nonprimitive"] += int(gcd(n, z) > 1)
            # Arbitrary inhomogeneous shift and a nonlinear test mod s.
            w = a*b-c*c+5
            r = (h*h+w) % s
            assert (a*a+(w-r)*b**4) % s == 0
            count["quadratic"] += 1
    assert count["exception"] >= count["tuples"] > 0
    assert count["nonprimitive"] >= count["tuples"]
    assert 18+25+27-26 == 44
    assert 4+5+5-6+2*F(3, 2)+F(2, 3) == F(35, 3)
    assert 4+5+6+5-2*F(25, 6) == F(35, 3)
    assert 18+25+26+27-2*19 == 58
    return dict(sorted(count.items()))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    print(verify())
    print("Divisibility identities and scale checks passed.")
