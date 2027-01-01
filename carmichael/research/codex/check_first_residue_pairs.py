"""Finite checks for C3-Codex-16. No asymptotic claim is tested numerically."""
from fractions import Fraction as F
from math import gcd, isqrt
from itertools import product


def centered(x, q):
    r = x % q
    return r - q if 2*r > q else r


def phase_numerator(a, b, c):
    return (b*b*pow(b*(a+c), -1, a*a)
            + a*a*pow(a*(b+c), -1, b*b)) % (a*b)**2


def divisors(n):
    assert n != 0
    n = abs(n)
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            yield d
            if d*d < n:
                yield n//d


def compare():
    points = tails = nonunits = zero = negative = verified = empty = 0
    hits = 0
    for a, b in product(range(2, 14), range(3, 19)):
        if gcd(a, b) != 1:
            continue
        q, s = a*b, a+b
        D = s*s-q
        for u in ((-7, -2, 1, 3, 6, 8, 31) if (a, b) == (2, 3) else (-7, -2, 1, 3, 6, 8)):
            if q*q <= abs(u):
                continue
            direct = set()
            by_z = set()
            by_divisor = set()
            R = (q*q)//17
            for c in range(2, 32):
                if gcd(c, q) != 1:
                    continue
                points += 1
                Q, S, P = q+s*c, s+c, q*c
                k = centered(u*S*pow(P, -1, Q), Q)
                zero += k == 0
                negative += k < 0
                nonunits += gcd(q, u) > 1
                assert (k*P-u*S) % Q == 0
                m = (k*P-u*S)//Q
                z = q*k-s*m-u
                assert c*z == q*m+u*s
                assert z*Q == q*q*k+u*D
                assert z*(c+a)-u*b == a*a*(b*k-m)
                assert z*(c+b)-u*a == b*b*(a*k-m)
                assert (z+u)*(b-a) == b*b*(a*k-m)-a*a*(b*k-m)
                ph = phase_numerator(a, b, c)
                assert (z-u*ph) % (q*q) == 0
                assert (F(z, q*q) - F(k, Q)) == F(u*D, q*q*Q)
                for y, t, x in ((b, c, a), (a, c, b)):
                    q0, s0 = y*t, y+t
                    assert (q0*q0*k+u*(s0*s0-q0)) % Q == 0
                    assert (q0*k-s0*m-u)*x == q0*m+u*s0
                z0 = centered(u*ph, q*q)
                tails += z != z0
                if abs(z0) <= R:
                    direct.add((c, z0))
            # Independently solve (5), starting from the centered lift.
            for z in range(-R, R+1):
                for c in range(2, 32):
                    if (z*(c+a)-u*b) % (a*a) or gcd(c, q) != 1:
                        continue
                    if (z*(c+b)-u*a) % (b*b):
                        continue
                    assert (z*c-u*s) % q == 0
                    m = (z*c-u*s)//q
                    assert (z+s*m+u) % q == 0
                    by_z.add((c, z))
            # Enumerate divisors of the signed resultant instead of c.
            k_max = (R*(q+31*s)+abs(u)*D)//(q*q)
            for k in range(-k_max, k_max+1):
                V = q*q*k+u*D
                for Q in divisors(V):
                    if (Q-q) % s:
                        continue
                    c = (Q-q)//s
                    z = V//Q
                    if 2 <= c <= 31 and gcd(c, q) == 1 and abs(z) <= R:
                        by_divisor.add((c, z))
            assert direct == by_z == by_divisor
            hits += len(direct)
            verified += 1
            empty += not direct
    print("Phase/digit tests:", points, "nonunits:", nonunits,
          "negative/zero digits:", negative, zero, "lift changes:", tails)
    print("Three-way counts:", verified, "hits:", hits, "empty:", empty)
    assert min(nonunits, tails, hits, negative, empty, zero) > 0


def basepoint_tests():
    points = pairs = tests = 0
    for b, c in product(range(4, 20), range(5, 24)):
        if gcd(b, c) != 1:
            continue
        q, s = b*c, b+c
        D = s*s-q
        for u in (1, -1, 6):
            r, t = F(-q, s), F(-u*D, q*q)
            assert 1/(t/u+1/(r*r)) == q and -q/r == s
            labels = []
            for a in range(2, 25):
                if gcd(a, q) != 1:
                    continue
                Q = q+s*a
                k = centered(u*(s+a)*pow(a*q, -1, Q), Q)
                assert (k*q*q+u*D) % Q == 0
                assert (a*r.denominator-r.numerator) % Q == 0
                assert (k*t.denominator-t.numerator) % Q == 0
                labels.append((a, k, Q))
                points += 1
            for (a, k, Q), (x, y, V) in product(labels, repeat=2):
                pairs += 1
                for f in (lambda x, y: a*y-x*k,
                          lambda x, y: a*a+x*x+k*y+a*x*y,
                          lambda x, y: (a-x)**2+(k-y)**2):
                    m = f(x, y)
                    z = f(r, t)-m
                    assert z.numerator % V == 0
                    tests += 1
    print("Fiber points:", points, "ordered pairs:", pairs,
          "polynomial specialization tests:", tests)


def exponents():
    count = 0
    for d in (F(0), F(1, 2)):
        a, b, v = 3-d, F(3), 1+4*d/3
        H = 5-4*d/3
        assert 6-12+2*d+H < 0
        assert 2*b-H == v
        assert a+b+v == 7+d/3 < 8
        assert a+b+3*v/2 == F(15, 2)+d <= 8
        assert b+2*v <= 2*b+v == 7+4*d/3 < 8
        assert a+b+2*v == 8+5*d/3
        assert 8-(a+b+3*v/2) == F(1, 2)-d
        assert 8-(2*b+v) == 1-4*d/3
        count += 8
    for e in range(2, 11):
        for J in range(1, 21):
            n = e*J
            assert F(n-1, e) >= J-1
            count += 1
    print("Endpoint and monomial exponent checks:", count)


if __name__ == "__main__":
    compare()
    basepoint_tests()
    exponents()
