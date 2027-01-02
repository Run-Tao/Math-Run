"""Finite exact checks for Codex 42. These do not test the open estimate."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run without -O so that the assertions are enabled.")


def center(a, n):
    return (a + n // 2) % n - n // 2


def unit_lift(u, n, P):
    u %= n
    while gcd(u, P) != 1:
        u += n
        assert u < P
    return u


def verify_rows():
    flags = Counter()
    witness = None
    for b in range(3, 18):
        for c in range(b + 1, 36):
            if gcd(b, c) != 1:
                continue
            q, P = b * c, b * c * c
            ib = pow(b, -1, c)
            V, U = q * ib, 1 - q * ib**2
            assert (V - c) % (c * c) == V % b == V**2 % P == 0
            assert gcd(U, P) == 1
            labels = [a for a in range(1, b) if gcd(q, a) == 1]
            for X, Y in product(labels, repeat=2):
                if X == Y:
                    continue
                H, L, d = X + Y, X * Y, Y - X
                for shift in range(-1, 2):
                    delta = center(d * pow(L, -1, q), q) + shift * q
                    t, rem = divmod(L * delta - d, q)
                    assert not rem and t and delta
                    x = ((b * t + H * delta) * pow(L, -1, c) + delta * ib) % c
                    D = delta - V * x
                    assert (D * (L + V * H) - U * d) % P == 0
                    assert ((D - V) * (L + V * H) - U * d) % P != 0
                    h0, h = gcd(delta, q), gcd(D, P)
                    assert h0 == gcd(d, q) and h == gcd(d, P)
                    assert h % h0 == 0 and abs(d) >= h
                    N0, N = q // h0, P // h
                    eta0 = pow(delta // h0, -1, N0)
                    base = U * pow(D // h, -1, N) % N
                    eta = unit_lift(base, N, P)
                    alpha, beta = h * V + eta, h * V - eta
                    assert gcd(alpha * beta, P) == 1
                    assert (h * L + alpha * X + beta * Y) % P == 0
                    W = (h + alpha * pow(Y, -1, P)) % P
                    assert (X * W + beta) % P == 0
                    assert ((2 * X + d)**2 - (d // h0) * eta0 * (d * delta + 4)) % N0 == 0
                    for lam in (1, 2, 3):
                        if lam**2 < N:
                            R, S = center(lam * V, N), center(lam * eta, N)
                            j, rem = divmod(lam * L + R * H - S * (d // h), N)
                            assert not rem
                            rhs = h * lam * P * j + (h * R)**2 - S**2
                            assert (h * lam * X + h * R - S) * (h * lam * Y + h * R + S) == rhs
                            assert (rhs + (lam * eta)**2) % N == 0 and rhs % N
                        if lam**2 < N0:
                            S0 = center(lam * eta0, N0)
                            j0, rem = divmod(lam * L - S0 * (d // h0), N0)
                            assert not rem
                            rhs0 = h0 * lam * q * j0 - S0**2
                            assert (h0 * lam * X - S0) * (h0 * lam * Y + S0) == rhs0
                            assert rhs0 % N0
                    flags["all"] += 1
                    flags["h>h0"] += int(h > h0)
                    flags["h=h0>1"] += int(h == h0 > 1)
                    flags["nontrivial unit lift"] += int(base != eta)
                    flags["common label factor"] += int(gcd(X, Y) > 1)
                    flags["negative lift"] += int(delta < 0)
                    flags["zero residue"] += int(x == 0)
                    flags["h not coprime to N"] += int(gcd(h, N) > 1)
                    flags["h>h0 odd prime"] += int(h > h0 and (h // h0) % 2 == 1)
                    if (b, c, X, Y, shift) == (11, 14, 1, 5, 0):
                        witness = (delta, x, h0, h)
                        assert (h0, h) == (2, 4)
    assert witness and min(flags.values()) > 0
    print("Weak rows", dict(flags))
    print("Witness (delta, x, h0, h)", witness)


def det(a):
    # Bareiss elimination with exact integer divisions.
    a = [r[:] for r in a]
    n, sign, prev = len(a), 1, 1
    for k in range(n - 1):
        if not a[k][k]:
            pivot = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j], rem = divmod(a[k][k] * a[i][j] - a[i][k] * a[k][j], prev)
                assert not rem
        prev = a[k][k]
    return sign * a[-1][-1]


def verify_determinants():
    count, nonzero = 0, 0
    for P in (64, 81, 125, 2**4 * 3**2, 5**2 * 7**2, 1009):
        for h in (1, 2, 3, 5, 6, 12, 25):
            for alpha, beta in ((1, -1), (7, 11), (13, 17)):
                if gcd(P, alpha * beta) > 1:
                    continue
                points = []
                for X in range(1, P):
                    if gcd(X * (h * X + beta), P) != 1:
                        continue
                    Y = -alpha * X * pow(h * X + beta, -1, P) % P
                    points.append((X, Y))
                    if len(points) == 9:
                        break
                if len(points) < 9:
                    continue
                m = [[X**a * Y**b for a, b in product(range(3), repeat=2)]
                     for X, Y in points]
                z = det(m)
                assert z % P**5 == 0
                count += 1
                nonzero += int(z != 0)
    assert nonzero
    print("Nine-column determinants", count, "nonzero", nonzero)


def verify_contents():
    n = 0
    for h, alpha, beta, r, s, t, w in product(range(-2, 3), repeat=7):
        # G = f (rXY + sX + tY + w)
        a = h * r
        b1, b2 = alpha * r + h * s, beta * r + h * t
        d1, d2 = alpha * s, beta * t
        e, g1, g2 = h * w + alpha * t + beta * s, alpha * w, beta * w
        u, v = alpha * r - h * s, beta * r - h * t
        assert b1**2 - 4 * a * d1 == u**2
        assert b2**2 - 4 * a * d2 == v**2
        assert 2 * a * g1 - b1 * e + 2 * d1 * b2 == u * (h * w - alpha * t + beta * s)
        assert 2 * a * g2 - b2 * e + 2 * d2 * b1 == v * (h * w - beta * s + alpha * t)
        n += 1
    for P in range(2, 257):
        for C in range(1, P * P + 1):
            if P * P % C == 0:
                M = C // gcd(C, P)
                assert C % (M * M) == 0
                assert C * gcd(C, P) == M * gcd(C, P)**2
    # Reconstruction of the factorization when all four invariants vanish.
    for a, b1, b2, e in product(range(-3, 4), repeat=4):
        if not a:
            continue
        d1, d2 = F(b1**2, 4 * a), F(b2**2, 4 * a)
        g1, g2 = (b1 * e - 2 * d1 * b2) / (2 * a), (b2 * e - 2 * d2 * b1) / (2 * a)
        E = e - F(b1 * b2, 2 * a)
        for X, Y in product(range(3), repeat=2):
            L = X * Y + F(b1 * X + b2 * Y, 2 * a)
            G = (a * X**2 * Y**2 + b1 * X**2 * Y + b2 * X * Y**2
                 + d1 * X**2 + e * X * Y + d2 * Y**2 + g1 * X + g2 * Y)
            assert G == L * (a * L + E)
    print("Four-invariant checks", n)


def rect(s, t):
    ij = [(a, b) for a in range(s + 1) for b in range(t + 1)]
    eks = []
    for e in range(-t, s + 1):
        m = max(0, -e)
        for k in range(min(s - e, t) - m + 1):
            eks.append((e + m + k, m + k))
    assert sorted(eks) == ij
    return len(ij), sum(min(a, b) for a, b in ij), sum(a + b for a, b in ij)


def verify_exponents():
    A, q, P = 13, 32, 49
    assert P > F(18, 5) * A
    # u denotes log_Z(h), including both ends of each affine comparison.
    for u in (0, 12):
        lam, R, S = 24 - u, P - u - 12, P - u - (12 - u)
        assert 2 * lam < P - u
        assert max(lam + 2 * A, R + A, S + A - u) - (P - u) == 1
    assert A - 12 == 1
    for u in (0, F(19, 2)):
        lam, S = F(19, 2) - u, q - F(19, 2)
        assert 2 * lam < q - u
        assert max(lam + 2 * A, S + A - u) - (q - u) == F(7, 2)
    for u in (F(19, 2), A):
        assert max(A - u, A - F(q - u, 2), 2 * A - q) <= F(7, 2)
    assert rect(2, 2) == (9, 5, 18)
    n = 10
    N, b, S = rect(n, n)
    gaps = []
    for i, j, v, w in ((1, 1, 0, 0), (1, 2, 1, 3), (2, 1, 1, 3), (2, 2, 1, F(5, 2))):
        Np, bp, Sp = rect(n - i, n - j)
        assert b - bp - v * Np > 0
        gap = F(18, 5) * (b - bp - v * Np) - (S - Sp) + w * Np
        gaps.append(gap)
        print((i, j), "N*", N - Np, "N'", Np, "Delta b", b - bp, "Delta S", S - Sp, "gap", gap)
    assert gaps == [50, 23, 23, F(1, 2)]
    assert 44 + 2 == 44 + 2 * F(7, 2) - 5 == 46
    for c, m in ((64, 7), (101, 13), (144, 25)):
        kernel = [F(max(0, m - abs(center(x, c))), m**2) - F(1, c) for x in range(c)]
        assert sum(kernel) == 0 and sum(map(abs, kernel)) <= 2
        assert max(map(abs, kernel)) <= F(1, m)


if __name__ == "__main__":
    verify_rows()
    verify_determinants()
    verify_contents()
    verify_exponents()
    print("All finite checks passed.")
