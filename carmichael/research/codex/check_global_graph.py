"""Exact finite checks for C3-Codex-05. No asymptotic assertion."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
from random import Random

if not __debug__:
    raise SystemExit("Run without -O to enable assertions.")


def divisors(n):
    for i in range(1, isqrt(n)+1):
        if n % i == 0:
            yield i
            if i*i < n:
                yield n//i


def graph(a, k, ell, b, g):
    c = a + ell*g
    t = 1 + a*a*k
    q = b*c + a*(b+c)
    num = t*(b+c) + a
    rb = t*b*b + a*b + a*a
    assert (a+b)*num - t*q == rb
    return q, num, rb


def actual():
    count = Counter()
    for a in range(1, 10):
        for i in range(a+1, 23):
            for j in range(i+1, 36):
                if gcd(a, i*j) != 1 or gcd(i, j) != 1:
                    continue
                q = i*j + a*(i+j)
                for k in range(1, 201):
                    m, rem = divmod(k*a*i*j - a-i-j, q)
                    if rem or m <= 0:
                        continue
                    count["tuples"] += 1
                    t = 1 + a*a*k
                    h = a*k - m
                    for b, c in [(i, j), (j, i)]:
                        edge = k*a*b - m*(a+b) - 1
                        other = k*b*c - m*(b+c) - 1
                        d = gcd(edge, other)
                        assert edge > 0 and other > 0 and (c-a) % d == 0
                        for g in divisors(d):
                            ell, u = (c-a)//g, edge//g
                            q1, num, rb = graph(a, k, ell, b, g)
                            assert q == q1 and h*q == num and u*g*q == rb
                            assert g*u == h*(a+b) - t
                            assert u*g*(2*a+ell*g) == t*(b-a) + a + a*a*h
                            assert gcd(h, edge) == gcd(t, q) == 1
                            assert edge*(h*(a+c)-t) == (t-a*h)**2 + a*h
                            count["witnesses"] += 1
                            if g > 1:
                                count["nontrivial b" if b < c else "nontrivial c"] += 1
    assert min(count["nontrivial b"], count["nontrivial c"]) > 0
    print("actual", dict(count))


def determinant(rows):
    """Fraction-free elimination with exact division."""
    a = [row[:] for row in rows]
    sign = previous = 1
    for i in range(len(a)-1):
        if not a[i][i]:
            j = next((j for j in range(i+1, len(a)) if a[j][i]), None)
            if j is None:
                return 0
            a[i], a[j] = a[j], a[i]
            sign *= -1
        pivot = a[i][i]
        for j in range(i+1, len(a)):
            for k in range(i+1, len(a)):
                v = pivot*a[j][k] - a[j][i]*a[i][k]
                a[j][k], rem = divmod(v, previous)
                assert rem == 0
        previous = pivot
    return sign*a[-1][-1]


def degree_sum(n):
    return sum(j*max(0, min(j+1, n-j*(j+1)//2)) for j in range(n))


def local():
    """Rational graph points with rows cleared by GQ.
    Only good rows supply a valuation in the bound.
    """
    rng = Random(790531)
    assert [degree_sum(n) for n in (0, 1, 3, 6, 8)] == [0, 0, 2, 8, 14]
    count = Counter()
    for a, k, ell in [(1, 2, 1), (6, 5, 7), (3, 2, 4), (7, 8, 15)]:
        for p in [2, 3, 5, 7, 11, 13]:
            good = [(b, g) for b, g in product(range(p), repeat=2)
                    if (g * graph(a, k, ell, b, g)[0]) % p]
            assert good
            for trial in range(9):
                rows, classes = [], Counter()
                for j in range(8):
                    residue = good[(j % (1 + trial % 3)) % len(good)]
                    if trial >= 6 and j <= 1:
                        residue = (1, 0)
                    b, g = (r + p*rng.randint(1, 1000) for r in residue)
                    q, num, rb = graph(a, k, ell, b, g)
                    d = g*q
                    # Columns 1, b, G, h, u, b^2, bG, G^2 times d.
                    rows.append([d, b*d, g*d, g*num, rb, b*b*d, b*g*d, g*g*d])
                    if d % p:
                        classes[residue] += 1
                    else:
                        count["bad rows"] += 1
                exponent = sum(degree_sum(v) for v in classes.values())
                det = determinant(rows)
                assert det and det % (p**exponent) == 0
                count["nonzero minors"] += 1
                if det % (p**(exponent+1)):
                    count["exact valuations"] += 1
    assert all(count[key] for key in ("bad rows", "exact valuations"))
    print("local", dict(count))


def hilbert():
    # Integer weights are ten times (5, 5-x, 6, 6+x).
    for i in range(6):
        w, cap = (50, 50-i, 60, 60+i), 900
        series = [1] + [0]*cap
        for wt in w:
            for j in range(wt, cap+1):
                series[j] += series[j-wt]
        for wt in [110, 160-i]:
            for j in range(cap, wt-1, -1):
                series[j] -= series[j-wt]
        independent = Counter()
        for b, g, h, u in product(*(range(cap//k+1) for k in w)):
            if b*h or (g >= 2 and u):
                continue
            degree = sum(j*wt for j, wt in zip((b,g,h,u), w))
            if degree <= cap:
                independent[degree] += 1
        assert all(series[j] == independent[j] for j in range(cap+1))
    for x in (F(0), F(1, 4), F(1, 2)):
        rho = (F(1, 5)+F(1, 6)) * (1/(5-x)+2/(6+x))
        assert 1/rho == 30*(5-x)*(6+x)/(11*(16-x))
    a, b, c = 300000, 300000-11*227**2, 16*11*227**2-9000000
    assert a > 0 and b*b-4*a*c < 0
    assert F(227, 50) + F(23, 100) + 7 == 12-F(23, 100) == 7+F(477, 100)
    print("Hilbert coefficients", 6*(cap+1), "margin discriminant", b*b-4*a*c)


if __name__ == "__main__":
    actual()
    local()
    hilbert()
