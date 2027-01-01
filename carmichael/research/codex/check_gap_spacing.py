"""Finite checks for C3-Codex-22. No test of asymptotic constants."""
from fractions import Fraction as F
from math import isqrt
from bisect import bisect_left, bisect_right


def derivatives(alpha, s):
    # Evaluate at s^2, with s rational and positive.
    value = s if alpha == F(1, 2) else s ** -2
    return value, alpha * value / s**2, alpha * (alpha - 1) * value / s**4


def stationary():
    count = 0
    for alpha in (F(1, 2), F(-1)):
        beta = alpha / (alpha - 1)
        assert beta in (F(-1), F(1, 2)) and beta != alpha
        for i in range(8, 20):
            for j in range(i+1, i+9):
                for t in (F(1, 2), F(1), F(7, 4)):
                    s, r = F(i, 10), F(j, 10)
                    a, da, dda = derivatives(alpha, s)
                    c, dc, ddc = derivatives(alpha, r)
                    b, v = (r*r - s*s) / 2, F(2)
                    p, q = t * (dc - da), t * dc  # dual labels divided by V
                    assert abs(q-p) == abs(q) + abs(p)
                    assert (ddc-dda)/b * (b*ddc) - ddc**2 == -dda*ddc
                    lhs = t * (c-a) - p*s*s - q*b*v
                    # Compute the beta power of |q/(alpha*t)| exactly.
                    def power(z):
                        z = abs(z / (alpha*t))
                        if beta == -1:
                            return 1/z
                        root = F(isqrt(z.numerator), isqrt(z.denominator))
                        assert root**2 == z
                        return root
                    assert lhs == t * (1-alpha) * (power(q)-power(q-p))
                    count += 1
    return count


def enumerate_energy():
    # Rigorous enclosures of both lists, including any values on bin edges.
    scale = 2**80
    cases, labels, max_ratio = 0, 0, F(0)
    for m in (8, 16, 32, 64, 128):
        for h0 in (1, m//4, m//2, m):
            for reciprocal in (False, True):
                def val(n):
                    return (scale*m//n if reciprocal
                            else isqrt(scale**2*n//m))
                a = sorted(val(n+h)-val(n)
                           for n in range(m, 2*m)
                           for h in range(h0, 2*h0))
                assert len(a) == m*h0
                labels += len(a)
                for width in (F(1, m**3), F(1, m**2), F(1, m)):
                    w = width*scale
                    assert w.denominator == 1
                    def energy(r):
                        return sum(bisect_right(a, x+r)-bisect_left(a, x-r) for x in a)
                    lo, hi = energy(int(w)-2), energy(int(w)+2)
                    assert len(a) <= lo <= hi <= len(a)**2
                    max_ratio = max(max_ratio, hi/(m*h0*(1+width*m*m)))
                    cases += 1
    return labels, cases, max_ratio


if __name__ == "__main__":
    print("Stationary actions and Hessians:", stationary())
    for j in range(5, 105):
        eta = F(1, j)
        assert (2-eta)*(1+eta) - (2+eta) == -eta**2
        assert (1-eta)*(2-eta) <= 2-eta
    print("Recursion exponent checks:", 100)
    labels, cases, max_ratio = enumerate_energy()
    print("Labels / tested widths:", labels, cases)
    print("Largest sampled upper count divided by MH(1+w M^2):", max_ratio)
    print("Finite checks only. No asymptotic constant inferred.")
