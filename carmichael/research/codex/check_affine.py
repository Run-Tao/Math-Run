"""Finite, deterministic arithmetic checks for C3-Codex-01. Python stdlib."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def budgets():
    rows = [
        (169, 18, 25, 27, 33, F(58, 169), 89, 11, 14),
        (169, 18, 25, 27, 33, F(1, 3), F(257, 3), F(23, 3), F(32, 3)),
        (35, 4, 5, 5, 7, F(1, 3), F(55, 3), F(7, 3), F(10, 3)),
    ]
    for x, a, b, c, m, z, energy, ja, jk in rows:
        assert a+b+c+3*m == x
        assert F(x, 3) <= min(b+m, a-b+2*m)
        assert 2*x*z-c == energy
        assert m+c+a+ja == 2*x*z-c == m+c+(m-a)+jk
    assert 4*F(7, 12) == F(7, 3)


def check():
    counts = Counter()
    residue_witness = {}
    for a, s, k in product(range(1, 13), range(3, 48), range(1, 13)):
        t = 1 + k*a*a
        for h in range(1, 90):
            Q, rem = divmod(t*s+a, h)
            q = Q - a*s
            D = s*s - 4*q
            if rem or D <= 0 or q <= 0 or gcd(a*s, Q) != 1:
                continue
            counts["primitive"] += 1
            counts["square"] += int(isqrt(D)**2 == D)
            assert 4*Q == s*s+4*a*s-D
            assert (k*q*q+s*s-q) % Q == 0
            assert (h*D+4*a) % s == 0
            j = (h*D+4*a)//s
            assert j == h*(s+4*a)-4*t
            key = (a, s, D, k % Q)
            assert residue_witness.setdefault((a, s, D), key) == key
            assert 16*s*(t*s+a) == (k*(D-s*s)**2+12*s*s+4*D
                                     + 4*Q*(k*(4*a*s+D-s*s)+4))
            for u, v in [(1, 0), (4, 1), (1, 2), (-2, 3), (3, -1)]:
                w = u*a+v*s
                R = (u-4*v)*s*s+4*w*s-u*D
                J = k*(w-v*s)**2*s+u*(u-v)*s+u*w
                assert R == 4*u*Q and J == u*u*(t*s+a)
                assert 4*J % R == 0
                assert 16*w*w+4*u*D*(u-4*v) > 0
                counts["line"] += 1
            # Last two choices force the two exceptional branches.
            for u, v, w in [(0, 0, 1), (1, 0, -1), (-1, a, 0),
                            (1, 1, -1), (-Q, a*a*s, 2), (D, 0, -j)]:
                l = u*h+v*k+w*s
                Z = v*s*s + (4*a*v+4*a*a*u)*s - v*D
                N = 4*((a*a*l+v)*s-a*a*w*s*s+a*v)
                assert h*Z == N
                if v:
                    counts["zero Z" if Z == 0 else "regular Z"] += 1
                    assert Z != 0 or u % Q == 0
                elif u:
                    assert (l*D+4*a*u) % s == 0
                    if l*D+4*a*u == 0:
                        counts["degenerate slope"] += 1
                        assert u*j == -w*D
                        assert (4*a) % gcd(j, D) == 0
    assert counts["primitive"] > counts["square"] > 0
    for name in ["zero Z", "degenerate slope", "regular Z"]:
        assert counts[name] >= counts["primitive"]
    return dict(sorted(counts.items()))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    budgets()
    print(check())
    print("Exact scale identities and finite arithmetic checks passed.")
