"""Codex 38. Exact finite tests of the short-k transfer, in log_Z units.

This tests the exponent implications and selected polynomial identities.
It does not establish the analytic determinant or divisor estimates.
"""
from fractions import Fraction as F
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("assertions required")

U, B0, D0, K, J, GAMMA = map(F, (13, 32, 64, 5, 37, 17))
DELTA = F(4)
P = F(7, 4)
CUT = 27
STRICT = F(213, 100)
UPPER = F(107, 50)


def surface(theta, kappa):
    cx = (theta**2 + theta + F(1, 3)) / 2
    cd = theta / 2 + F(1, 6)
    cf = cx + cd
    return (cx * U + (cd + F(1, 6)) * J - cd * (D0 + K - kappa)) / cf


def height(i, j, r, f, kappa):
    # A lower affine bound for each branch. The slopes in kappa are <= j.
    lines = [(i * U, 0), (B0 if f < j else F(0), j),
             (r * D0 - i * (B0 - U), f),
             (i * U + r * GAMMA - j * (GAMMA / 2 + DELTA), F(j, 2))]
    if f < j and r >= 2:
        lines.append((min(2 * B0, B0 + 2 * (r - 1) * U,
                          B0 + (r - 1) * D0 - (2 * r - 3) * (B0 - U)), j))
    if (i, j) == (2, 2):
        lines.append((2 * U + 1, 2))
    assert all(0 <= slope <= j for _, slope in lines)
    return max(base + slope * kappa for base, slope in lines)


def peak_curve(kappa):
    count = 0
    best = (F(0), ())
    for i, j in product(range(1, CUT), range(2, CUT)):
        for r in range(1, min(i, j) + 1):
            ell = i - r
            # In all cases r <= f < j the weakest specialized bound has f = r.
            for f in sorted({r, j}):
                count += 1
                h = height(i, j, r, f, kappa)
                need = (((2 * P - 1) * ell + j * P**2) * U +
                        (ell + j) * J - ell * D0 - ell * (K - kappa) -
                        (2 * P - 1) * (h + (j - r) * B0 - j * kappa))
                cap = need / (ell + j * P)**2
                best = max(best, (cap, (i, j, r, f, h)))
    return count, best


def resonance(kappa):
    rho = (GAMMA + kappa) / 2
    assert 0 < rho - DELTA - kappa < 30 and rho - DELTA < GAMMA
    assert 1 + 2 * kappa < 30
    lattice = 15 + (rho - DELTA) + (rho - DELTA - kappa)
    quadratic = 15 + 3 * kappa + 3
    assert lattice == 24
    values = [max(lattice, quadratic) + K - kappa + k * kappa
              for k in (1, 2, 3)]
    assert all(v < 32 + k for k, v in enumerate(values, 1))
    return lattice, quadratic, values


def finite_identities():
    # Simultaneous basis change and height transform, including a point at U=0.
    q, s, k0 = 5 * 11, 5 + 11, 7
    d, e = q * q, s * s - q
    n0 = d * k0 + e
    for n in range(1, 9):
        for width in range(5):
            support = {(i, m) for m in range(n + 1)
                       for i in range(width + m + 1)}
            assert sum(n - m for i, m in support) == (
                width * n * (n + 1) // 2 + n * (n + 1) * (n + 2) // 6)
            for i, m in support:
                for a, k in ((3, 5), (7, k0), (8, 13)):
                    Q = q + s * a
                    R = F(d * k + e, Q)
                    z = 1 - Q * R / n0
                    assert z == F(-d * (k - k0), n0)
                    value = F(0)
                    for t in range(n - m + 1):
                        assert all((i + h, m + t) in support for h in range(t + 1))
                        value += comb(n - m, t) * a**i * R**(m + t) * F(-Q, n0)**t
                    assert value == a**i * R**m * z**(n - m)
    # The transformed multiplication identity is polynomial after clearing Q^r.
    for j, a, t in product(range(1, 8), (2, 7, 9), (-9, 0, 5)):
        Q = q + s * a
        L = 1 + F(Q * t, n0)
        assert L != 0
        y = (Q * t / L - n0) / d
        for h in range(j + 1):
            assert L**j * y**h == F(-n0, d)**h * L**(j - h)


def main():
    finite_identities()
    # kappa_* = (85 - 5 sqrt(247))/3. Compare only positive square roots.
    assert 0 < 85 - 3 * UPPER < 85 - 3 * STRICT
    assert (85 - 3 * UPPER)**2 < 25 * 247 < (85 - 3 * STRICT)**2
    for theta in (F(1, 3), F(5, 7), F(3, 2)):
        z = 3 * theta + 1
        threshold = (170 - 25 * z - 247 / z) / 6
        assert surface(theta, threshold) == F(1, 2)
    count, peak = peak_curve(UPPER)
    assert peak[1][:4] == (4, 3, 2, 3)
    assert peak[0] < F(49, 100)
    assert U / CUT < F(49, 100)
    root = surface(F(5, 7), STRICT)
    assert F(49, 100) < root < F(1, 2)
    good = 2 * root
    print("types", count, "peak at upper endpoint", peak, "tail", U / CUT)
    print("strict kappa", STRICT, "root", root, "block", good)
    print("good pair, triple", 33 + good, 33 + 2 * good)
    print("bad per centre, then aggregate vertex/pair/triple", resonance(UPPER))
    print("PASS. The unrestricted far pairs and triples remain open.")


if __name__ == "__main__":
    main()
