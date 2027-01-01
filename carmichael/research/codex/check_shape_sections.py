"""Exact finite arithmetic checks for C3-Codex-17, with no primality filter."""
from fractions import Fraction
from math import gcd, isqrt
from itertools import product


def poly(coeffs, x, y):
    return sum(v*x**i*y**j for i, j, v in coeffs)


def symmetric_norm(coeffs, s, p):
    # Trace of b^r+c^r. Compute G(b,c)G(c,b) without lifting the pair.
    d = max(i+j for i, j, _ in coeffs)
    tr = [2, s]
    for i in range(2, 2*d+1):
        tr.append(s*tr[-1]-p*tr[-2])
    twice = 0
    for i, j, v in coeffs:
        for r, t, w in coeffs:
            u, z = i+t, j+r
            twice += v*w*p**min(u, z)*tr[abs(u-z)]
    return twice/2 if isinstance(twice, Fraction) else twice//2


def roots_of_product(n):
    for t in range(1, isqrt(n)+1):
        if n % t == 0:
            yield t, n//t
            if t*t != n:
                yield n//t, t


def check():
    total = norms = exceptional = regular = nonvertical = 0
    selected = []
    for a in range(1, 19):
        for b in range(a+1, 38):
            if gcd(a, b) != 1:
                continue
            for c in range(b+1, 64):
                if gcd(a*b, c) != 1:
                    continue
                P, S, Q = a*b*c, a+b+c, a*b+(a+b)*c
                m = -S*pow(Q, -1, P) % P
                if not 0 < m < P:
                    continue
                k = (Q*m+S)//P
                s, p = b+c, b*c
                h, L = a*k-m, 1+a*a*k
                assert k*P == Q*m+S
                assert h > 0 and h*Q == L*s+a
                assert gcd(L, Q) == 1 and (a+h*b*b) % s == 0
                assert ((a*b)**2*k+(a+b)**2-a*b) % Q == 0
                assert (L*s+a) % Q == (L*p-a*a) % Q == 0
                assert (a+b)*(a+c) == Q+a*a
                total += 1
                if total % 37:
                    continue
                selected.append((a, b, c, h, k))
                for coeffs in (
                    [(1, 0, 1), (0, 0, -b)],
                    [(0, 3, 1), (2, 1, 3), (0, 0, -c**3-3*b*b*c)],
                    [(1, 1, h), (1, 0, h*a-L), (0, 1, h*a-L), (0, 0, -a)],
                    [(2, 0, 1), (0, 1, 1), (0, 0, -b*b-c)],
                ):
                    d = max(i+j for i, j, _ in coeffs)
                    v = symmetric_norm(coeffs, s, p)
                    assert v == poly(coeffs, b, c)*poly(coeffs, c, b) == 0
                    E = L**(2*d)*symmetric_norm(
                        coeffs, Fraction(-a, L), Fraction(a*a, L))
                    assert E.denominator == 1 and E.numerator % Q == 0
                    norms += 1
                    exceptional += E == 0
                    regular += E != 0
                # Construct a nonsymmetric exceptional conic through the point.
                # h*Q + (L*s+a)*(b_var-b-1) vanishes and V=h is nonzero.
                J = [(1, 0, 1), (0, 0, -b-1)]
                assert poly(J, b, c) == -1
                V = h
                assert V*Q+(L*s+a)*poly(J, b, c) == 0 and V % h == 0
                r = h*a-L
                assert (h*b+r)*(h*c+r) == r*r+a*h
                nonvertical += 1
    assert min(regular, exceptional, nonvertical) > 0
    print("First residues and vertical completions:", total)
    print("Symmetric norm tests:", norms, "ordinary/exceptional:", regular, exceptional)
    print("Constructed exceptional conics:", nonvertical)
    return selected


def factor_recovery(points):
    # Reconstruct b,c from the signed divisors of (7), on small values.
    seen = 0
    for a, b, c, h, k in points:
        r = h*a-(1+a*a*k)
        n = r*r+a*h
        if n > 2000000:
            continue
        candidates = set()
        for x, y in roots_of_product(n):
            for sign in (1, -1):
                if (sign*x-r) % h == (sign*y-r) % h == 0:
                    pair = ((sign*x-r)//h, (sign*y-r)//h)
                    u, v = pair
                    assert h*u*v+r*(u+v) == a
                    candidates.add(pair)
        assert (b, c) in candidates and (c, b) in candidates
        seen += 1
    assert seen > 10
    print("Signed factor reconstructions:", seen)


def check_persistent():
    # Reduce arbitrary monomials modulo bc+a(b+c). Generate relations
    # Q*U+(L*(b+c)+a)*V through both conjugate points.
    def reduce_term(i, j, v, a, out):
        if i and j:
            reduce_term(i-1, j, -a*v, a, out)
            reduce_term(i, j-1, -a*v, a, out)
        else:
            out[i-j] = out.get(i-j, 0)+v

    count = 0
    for a, k, r, i in product(range(1, 21), range(1, 21), range(5), range(3)):
        L = 1+a*a*k
        out = {}
        for x, y, v in [(1, 1, a), (1, 0, a*a), (0, 1, a*a)]:
            reduce_term(x+i, y+1, v, a, out)
        assert all(v == 0 for v in out.values())
        for x, y, v in [(1, 0, L), (0, 1, L), (0, 0, a)]:
            reduce_term(x+r, y+i, v, a, out)
        d = max(abs(j) for j, v in out.items() if v)
        assert d > 0 and out.get(d, 0) % L == out.get(-d, 0) % L == 0
        count += 1
    print("Mixed monomial reductions and leading divisibility:", count)
    for d in (Fraction(0), Fraction(1, 2)):
        assert (15-(7-2*d/3))/9 == Fraction(8, 9)+2*d/27
        assert Fraction(3, 4) < Fraction(8, 9)+2*d/27 < 1
    for j in range(1, 101):
        assert sum(i*(i+1) for i in range(j+1)) == j*(j+1)*(j+2)//3


def scale_checks():
    tested = 0
    for a, b, c, m in product(range(9), repeat=4):
        if not a <= b <= c or m < a or m > a+b+c:
            continue
        x = a+b+c+3*m
        assert 4*m <= x
        assert 4*a+min(4*b, Fraction(4*c, 3)) <= x
        assert 7*min(b+c, m+a, m+b-a) <= 2*x
        tested += 1
    assert 7*min(2+2, 3+1, 3+2-1) == 2*(1+2+2+9)
    print("Ordered exponent grid tests:", tested, "vertical tie: 2/7")


if __name__ == "__main__":
    factor_recovery(check())
    scale_checks()
    check_persistent()
