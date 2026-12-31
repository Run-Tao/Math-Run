"""C3-Codex-09. Exact finite stress tests using only the standard library."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, lcm

if not __debug__:
    raise SystemExit("Run without -O.")


def actual():
    count = edges = nonlinear = zero = degenerate = 0
    for a, b0, c0 in combinations(range(1, 59), 3):
        Q = b0*c0+a*(b0+c0)
        abc = a*b0*c0
        if gcd(Q, abc) != 1:
            continue
        for k in range((a+b0+c0)*pow(abc, -1, Q) % Q, 2200, Q):
            m, rem = divmod(k*abc-a-b0-c0, Q)
            if rem or m <= 0:
                continue
            count += 1
            h, t = a*k-m, 1+a*a*k
            for b, c in ((b0, c0), (c0, b0)):
                U, V = h*(a+b)-t, h*(a+c)-t
                R = t*b*b+a*b+a*a
                L = t*b+a*a*h+a*(1-t)
                assert (a+b)*L-a*a*U == R == Q*U
                assert L == (a+c)*U > 0 and gcd(U, a*b*h) == 1
                assert gcd(U, c-b) == gcd(U, V)
                forms = (c-b, b+c, b-2*c, b+3*c, 2*b-c)
                g = lcm(*(gcd(U, f) for f in forms))
                assert (b+c)*(b-2*c)*(b+3*c)*(2*b-c)*(c-b) % g == 0
                for i, f in enumerate((g, (c-b)**2-b-1, (b-2)*c*c+c+b,
                                       c*c+b*c+b**3+1, (c-b)*(c+b)*(2*b-c))):
                    r = gcd(U, f)
                    zero += f == 0
                    if r == 1:
                        continue
                    edges += 1
                    nonlinear += i in (1, 2, 3)
                    assert (a+h*b*b) % ((b+c)*r) == 0
                    assert R % r == 0
                    B, C, H = b % r, c % r, h % r
                    res = H*(B*C+a*(B+C))-t*(B+C)-a
                    assert res % r == 0
                    assert (res//r + V*(b//r) + Q*(h//r)) % r == 0
                    e = gcd(r, V, Q)
                    assert (c-b) % e == (b+2*a) % e == (4*t-1) % e == 0
                    degenerate += e > 1
    assert min(edges, nonlinear, zero, degenerate) > 0
    print("Tuples, edge tests with r>1, nonlinear r>1, F=0, e>1:",
          count, edges, nonlinear, zero, degenerate)


def resultant_RK(t, a, coeff):
    # R = t X^2 + a X + a^2. Use the Newton sums of its two roots.
    n = len(coeff)-1
    s = [F(2), F(-a, t)]
    for _ in range(2, n+1):
        s.append(-(a*s[-1]+a*a*s[-2])/t)
    prod = F(a*a, t)
    z = sum(coeff[i]**2*prod**i for i in range(n+1))
    z += sum(coeff[i]*coeff[j]*prod**i*s[j-i]
             for i in range(n+1) for j in range(i+1, n+1))
    ans = t**n*z
    assert ans.denominator == 1
    return ans.numerator


def bad_support():
    tests = (
        # K = lc_C(F)*disc_C(F), or the constant-in-C polynomial.
        ((4, 4), lambda b, c: (c-b)**2-b-1),
        ((-2, -15, 16, -4), lambda b, c: (b-2)*c*c+c+b),
        ((-4, 0, 1, -4), lambda b, c: c*c+b*c+b**3+1),
        ((-1, 1), lambda b, c: b-1),
        ((18,), lambda b, c: 18*c+b**2),
    )
    small = [p for p in range(2, 42) if all(p % i for i in range(2, isqrt(p)+1))]
    simultaneous = degree_drops = good_roots = checks = 0
    for a in range(1, 34):
        for k in range(1, 39):
            t = 1+a*a*k
            delta = 4*t-1
            for coeff, poly in tests:
                J = resultant_RK(t, a, coeff)
                L = sum(c*(-2*a)**i for i, c in enumerate(coeff))
                for p in small:
                    if a % p == 0:
                        continue
                    if J % p == delta % p == 0:
                        assert L % p == 0
                        simultaneous += 1
                    if J % p:
                        for b in range(p):
                            if (t*b*b+a*b+a*a) % p:
                                continue
                            assert sum(c*b**i for i, c in enumerate(coeff)) % p
                            good_roots += 1
                            roots = [c for c in range(p) if poly(b, c) % p == 0]
                            assert len(roots) <= 2
                            for c in roots:
                                assert (poly(b, c+p)-poly(b, c)) % (p*p)
                    if coeff[-1] % p == 0:
                        degree_drops += 1
                    checks += 1
    assert min(simultaneous, degree_drops, good_roots) > 0
    print("Prime tests, simultaneous bad primes, K degree drops, good b roots:",
          checks, simultaneous, degree_drops, good_roots)


def powers():
    ramified = scans = 0
    for p in (2, 3, 5, 7, 11):
        for v in range(1, 11):
            r = p**v
            if r > 1000:
                break
            for a in range(1, 18):
                if a % p == 0:
                    continue
                for k in range(1, 28):
                    t = 1+a*a*k
                    g = gcd(r, 4*t-1)
                    roots = sum((t*b*b+a*b+a*a) % r == 0 for b in range(r))
                    assert roots**2 <= 4*g
                    ramified += (g > 1 and roots > 0)
                    scans += 1
    assert ramified
    print("Prime-power tests, ramified tests with roots:", scans, ramified)
    for eta in (F(1, 10000), F(1, 2), F(1), F(2)):
        for y in (1+eta, F(4)):
            assert max(11, 7+y, F(25, 2)-y/2) <= 12-eta/2
    print("Endpoint budgets including eta=2 passed")


if __name__ == "__main__":
    actual()
    bad_support()
    powers()
    print("PASS (finite checks only)")
