"""Exact finite stress tests for C3-Codex-08. Standard Python only."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, gcd, prod
from random import Random


def radical(n):
    return prod(p for p in range(2, n + 1) if n % p == 0
                and all(p % d for d in range(2, p)))


def budgets():
    for q, maxima in (
        (F(1, 3), [F(11, 70), F(9, 56), F(107, 896), F(3, 20)]),
        (F(1, 2), [F(6, 35), F(103, 504), F(125, 896), F(7, 40)]),
    ):
        z = F(17, 4) - 3*q
        rows = []
        for b, g in [(z/7, 0), (0, z/5)]:
            ell = F(5, 4) - b - g
            w = 2*ell - b
            m = F(13, 4) - 2*b - g
            assert w - m/3 == q
            rows.append((ell/5, (2*w-1+b/2)/9, (2*w-1+3*b/2)/16, w/8))
        assert list(map(max, zip(*rows))) == maxima
        margin = q/2 - max(maxima)
        assert margin >= F(1, 168)
        print(f"q={q}: R threshold {z/7}, S threshold {z/5}, factor margin {margin}")
    for D in range(3, 151):
        B = comb(D + 2, 3)
        S = sum(comb(D - 3*j + 2, 2) for j in range(1, D//3 + 1))
        assert 0 <= B - 3*S <= D*D
        for p in range(4):
            # Leading monomial x^p y^(3-p).
            ex = sum(min(i//p if p else D, j//(3-p) if p < 3 else D)
                     for i in range(D + 1) for j in range(D + 1-i))
            assert ex == S
    print("Degree sums for D=3..150 and all four leading monomials passed")


def chart():
    rad = [radical(i) for i in range(126)]
    entries = pairs = mixed = signed = 0
    example = None
    for a in range(2, 49):
        for s in range(3, 126):
            t = s
            while gcd(t, a) > 1:
                t //= gcd(t, a)
            astar = rad[a] // gcd(rad[a], s)
            tstar = rad[t]
            bins = defaultdict(list)
            for B in range(1, s):
                if gcd(B, s) != 1 or gcd(a, B*(s-B)) != 1:
                    continue
                Q = B*(s-B)+a*s
                H = (-a * pow(B*B, -1, t)) % t
                z = (((s+a)*pow(Q, -1, a*a) - H)*pow(t, -1, a*a)) % (a*a)
                assert ((H+t*z)*Q-s-a) % (a*a*t) == 0
                bins[z].append((B, H, Q))
                entries += 1
            for z, data in bins.items():
                for (B, H, Q), (C, J, W) in combinations(data, 2):
                    if B+C == s:
                        continue
                    D = Q-W
                    assert D == (B-C)*(s-B-C)
                    R, S = gcd(D, a), gcd(D, s)
                    r, d = gcd(D, astar), gcd(D, tstar)
                    assert (a//rad[a])*gcd(a, s) >= R//r
                    assert (s//rad[s])*gcd(a, s) >= S//d
                    n = r*d
                    M = (astar//r)**2 * (tstar//d)
                    assert gcd(n, M) == 1
                    pairs += 1
                    mixed += (r > 1 and d > 1)
                    if (C-B) % n and (s-B-C) % n:
                        signed += 1
                        if example is None:
                            example = a, s, z, B, C, r, d
                    # Check both allowable CRT choices at once, by aligning
                    # the signs primewise, without assuming a global mirror.
                    b0 = C % n
                    assert (b0-B)*(b0+B-s) % n == 0
                    assert (H-J) % n == 0
                    # Same-class lift after choosing the second entry as anchor.
                    # For a genuinely different sign class use another lift:
                    # B' = C+n*i, H' = J+n*j, j fixed modulo r.
                    slope = (-(J+t*z)*(s-2*C)*pow(W, -1, r)) % r
                    for i in (-2, 1, 3):
                        j = slope*i + r*(1-i)
                        u, v = C+n*i, J+n*j
                        assert ((v+t*z)*(u*(s-u)+a*s)-s-a) % (r*r*d) == 0
                    if (B-C) % n == 0:
                        assert (H-J-slope*(B-C)) % (n*r) == 0
    assert mixed > 0 and signed > 0
    print(f"CRT chart: {entries} entries, {pairs} nonmirror pairs, "
          f"{mixed} mixed, {signed} split-sign")
    print("Split-sign witness (a,s,z,b1,b2,r,d):", example)


def determinant(a):
    """Fraction-free elimination with exact division checks."""
    old, sign = 1, 1
    for k in range(len(a)-1):
        j = next((j for j in range(k, len(a)) if a[j][k]), None)
        if j is None:
            return 0
        if j != k:
            a[k], a[j] = a[j], a[k]
            sign *= -1
        pivot = a[k][k]
        for j in range(k+1, len(a)):
            for i in range(k+1, len(a)):
                z = pivot*a[j][i]-a[j][k]*a[k][i]
                a[j][i], rem = divmod(z, old)
                assert rem == 0
        old = pivot
    return sign*a[-1][-1]


def prime_to(x, M):
    while gcd(x, M) > 1:
        x //= gcd(x, M)
    return x


def minors():
    # B=1,H=-33 mod 35 in a mixed class, affine basis (1,slope),(0,r).
    a, s, r, d = 33, 35, 11, 7
    n, M, b, h = r*d, 3**2*5, 1, 2
    Q = b*(s-b)+a*s
    z = ((s+a)*pow(Q, -1, a*a)-h)*pow(s, -1, a*a) % (a*a)
    slope = (-(h+s*z)*(s-2*b)*pow(Q, -1, r)) % r
    rng = Random(813285)
    checked = 0
    for P in (1, 2, 11, 22):
        for D in (3, 4, 6, 8):
            cols = [(i, j) for i in range(D+1) for j in range(D+1-i)]
            points = []
            while len(points) < len(cols):
                x = 1+P*rng.randrange(-500, 501)
                B = b+n*x
                Q = B*(s-B)+a*s
                if gcd(Q, M) > 1:
                    continue
                y0 = ((s+a)*pow(Q, -1, M)-s*z-h-n*slope*x)*pow(n*r, -1, M)
                y = 2+P*((y0-2)*pow(P, -1, M) % M + M*rng.randrange(-50, 51))
                H = h+n*(slope*x+r*y)
                assert ((H+s*z)*Q-s-a) % (a*a*s) == 0
                points.append((x, y))
            Delta = determinant([[x**i*y**j for i, j in cols] for x, y in points])
            assert Delta
            Bsum = comb(D+2, 3)
            Ssum = sum(comb(D-3*i+2, 2) for i in range(1, D//3 + 1))
            fac = prod(factorial(i)*factorial(j) for i, j in cols)
            div = M**Ssum * P**(2*Bsum) * prime_to(fac, M)
            assert Delta % div == 0
            checked += 1
    print(f"Mixed prime-power and factorial divisibility: {checked} nonzero minors")


if __name__ == "__main__":
    budgets()
    chart()
    minors()
    print("PASS (finite checks only)")
