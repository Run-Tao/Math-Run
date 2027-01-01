"""Finite reciprocal order, lifted-locus and exponent checks for Note 18."""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt


def tau(n):
    ans = 0
    for j in range(1, isqrt(n)+1):
        if n % j == 0:
            ans += 1 + (j*j < n)
    return ans


def compare():
    direct, by_k, by_h = set(), set(), set()
    gcd_upper = gcd_lower = 0
    for a in range(1, 13):
        for b in range(a+1, 23):
            if gcd(a, b) != 1:
                continue
            for c in range(b+1, 35):
                if gcd(a*b, c) != 1:
                    continue
                P, s, Q = a*b*c, b+c, a*b+a*c+b*c
                m = -(a+s)*pow(Q, -1, P) % P
                if m <= 0:
                    continue
                k = (m*Q+a+s)//P
                h = a*k-m
                ell = h*(a+b)-1-a*a*k
                key = a, b, c, m, k, h
                assert 0 < k <= Q and 0 < h <= a*a*s
                direct.add(key)
                # Symbolic clearing for F=m*k+(a+b)*c in both coordinates.
                f = m*k+(a+b)*c
                assert Q*f == (k*P-a-s)*k+Q*(a+b)*c
                kh = h*Q-s-a
                assert kh == a*a*s*k
                assert (a*a*s)**2*f == (a*kh-h*a*a*s)*kh+(a*a*s)**2*(a+b)*c
                assert ell*s == a+h*b*b
                assert gcd(a, s) == gcd(h, s)
                assert (h*b-1-ell+a*h) % (a*a) == 0
                gcd_upper += gcd(a*a, h) > 1
                gcd_lower += gcd(h, s) > 1

                # Scan the digit range using only the fixed-k resultant.
                q = a*b
                D = (a+b)**2-q
                for j in range(1, Q+1):
                    V = q*q*j+D
                    if V % Q:
                        continue
                    if (j*P-s-a) % Q:
                        raise ArithmeticError("fixed-k congruence mismatch")
                    t = (j*P-a-s)//Q
                    if 0 < t < P:
                        by_k.add((a, b, c, t, j, a*j-t))

                # Recover all lifts from (5) using only the fixed-h chart.
                for f0 in range(1, a*a*s+1):
                    if (a+f0*b*b) % s:
                        continue
                    e = (a+f0*b*b)//s
                    if (f0*(a+b)-1-e) % (a*a):
                        continue
                    j = (f0*(a+b)-1-e)//(a*a)
                    t = a*j-f0
                    if 0 < t < P and j > 0:
                        by_h.add((a, b, c, t, j, f0))
    assert direct == by_k == by_h and gcd_upper and gcd_lower
    print("Three enumerations, same full tuples:", len(direct))
    print("Nonunit h against a^2/s:", gcd_upper, gcd_lower)


def residues():
    constant = quadratic = repeated = 0
    for a in range(1, 20):
        for h in range(1, 24):
            for s in range(3, 39):
                g = gcd(h, s)
                roots = [b for b in range(s) if gcd(b, s) == 1 and (a+h*b*b) % s == 0]
                if roots:
                    assert gcd(a, s) == g
                    assert len(roots) <= 4*tau(s//g)*g
                    constant += 1
            for ell in range(1, 9):
                hits = [b for b in range(a*a) if (h*(a+b)-1-ell) % (a*a) == 0]
                assert len(hits) in (0, gcd(h, a*a))
                quadratic += 1
                repeated += len(hits) > 1
    assert repeated > 0
    print("Constant-sum classes:", constant, "quadratic tests:", quadratic,
          "multiple classes:", repeated)
    for a, H, j in product(range(1, 51), (1, 3, 20, 37, 100), (1, 2)):
        assert sum(gcd(h, a**j) for h in range(1, H+1)) <= H*tau(a**j)


def scales():
    tested = 0
    for a, b, c, m in product(range(11), repeat=4):
        if not a <= b <= c or not a <= m <= a+b+c or a+m < b:
            continue
        V, X = a+b+c, a+b+c+3*m
        R = min(Fraction(b, 2), Fraction(c, 3), 2*a-Fraction(b, 2))
        assert 6*max(0, R) <= V
        assert 7*min(V, m+max(0, R)) <= 2*X
        assert 3*(a+min(b, a+m-b)) <= 3*m+V
        tested += 1
    assert 7*(1+2+3) == 2*(1+2+3+3*5)
    print("Regular and whole-level exponent tests:", tested)


if __name__ == "__main__":
    compare()
    residues()
    scales()
