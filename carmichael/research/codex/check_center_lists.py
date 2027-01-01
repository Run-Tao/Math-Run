"""Finite checks for the two populations in C3-Codex-19."""
from collections import defaultdict
from fractions import Fraction
from math import gcd, isqrt


def divisors(n):
    for j in range(1, isqrt(n)+1):
        if n % j == 0:
            yield j
            if j*j != n:
                yield n//j


def centers():
    data = []
    # Full list, no coprimality masks. Exact interval for xi.
    A, B, M = 6, 14, 72
    dsum = upper = 0
    for a in range(A, 2*A):
        for k in range(1, 3*M//A+1):
            upper += sum(f*((2*M)//f) for f in divisors(a*a*k))
            for m in range(M, 2*M):
                n, h = a*m+1, a*k-m
                if not (0 < h <= 2*M and n <= 2*B*h and B*h <= 2*n):
                    continue
                d = gcd(h, n-1)
                assert d == gcd(h, a*a*k)
                dsum += d
                data.append((d, h//d, (n-1)//d, h, n))
    assert dsum <= upper
    print("Unfiltered centers:", len(data), "first moment:", dsum)

    same = distinct = ordered = groups = steps = 0
    uncapped = 0
    for d, u, v, h, n in data:
        by_level = defaultdict(set)
        # A constant enlargement of the near condition tests long lines.
        bound = 0
        for t, w, z, H, N in data:
            tau = h*N-H*n
            if abs(tau)*M*B*B > 5*n*N:
                continue
            e = u*z-w*v
            assert tau == d*t*e+h-H
            assert (tau-h) % t == 0
            same += e == 0
            distinct += e != 0
            ordered += 1
            uncapped += e != 0 and min(d, t)*A > B
            by_level[t, e].add((tau, w, z))
            bound = max(bound, abs(tau))
        for (t, e), visits in by_level.items():
            groups += 1
            T0, w0, z0 = min(visits)
            assert len(visits) <= 1+2*bound//(t*u)
            for tau, w, z in visits:
                assert (w-w0) % u == 0
                j = (w-w0)//u
                assert z-z0 == j*v and tau == T0-t*u*j
                steps += j != 0
    assert same and distinct and steps and uncapped
    print("Ordered near pairs:", ordered, "same/distinct:", same, distinct)
    print("Both scales > B/A, distinct:", uncapped, "line groups/steps:", groups, steps)


def actual():
    totals = mass = upper = strict = 0
    seen = defaultdict(int)
    for a in range(1, 18):
        for b in range(a+1, 34):
            if gcd(a, b) != 1:
                continue
            for c in range(b+1, 52):
                if gcd(a*b, c) != 1:
                    continue
                q, s = b*c, b+c
                Q, P, S = q+a*s, a*q, a+s
                m = -S*pow(Q, -1, P) % P
                if not m:
                    continue
                k = (m*Q+S)//P
                h, n = a*k-m, a*m+1
                d = gcd(h, a*m)
                star = gcd(a*a*k, S)
                assert h*Q == (1+a*a*k)*s+a and h*q-s*n == a
                assert gcd(h, n) == 1 and d == gcd(h, a*a*k)
                assert star == d*gcd(a*a*k//d, Q)
                assert d % gcd(m, k) == d % gcd(a, m) == 0
                assert star % gcd(a, s) == 0
                assert ((1+a*a*k)*s+a) % Q == 0
                seen[a, k, s, Q] += 1
                mass += d
                upper += star
                totals += 1
                strict += star > d
    assert mass <= upper and strict and max(seen.values()) == 1
    print("Actual tuples:", totals, "d/d-star sums:", mass, upper, "strict:", strict)


def products_check():
    # Use rho = 1/W^2 and |d-t(j+alpha)| <= rho*d, with t the smaller scale.
    # Verify the common Dirichlet approximation and factor reconstruction.
    cases = returns = negative = 0
    for W in (4, 6, 10, 17):
        for u in range(1, 21):
            for w0 in range(u):
                for e in (-7, -1, 0, 1, 4):
                    for d in (1, 3, 9, 19, 32):
                        A = w0-d*e
                        pairs = [(abs(v*A-r*u), v, r)
                                 for v in range(1, W+1)
                                 for r in ((v*A)//u, (v*A)//u+1)]
                        err, w, r = min(pairs)
                        assert err*W <= u
                        cases += 1
                        for t in range(1, d+1):
                            j0 = (u*d-t*A)//(u*t)
                            for j in range(j0-2, j0+4):
                                diff = u*d-t*(u*j+A)
                                if abs(diff)*W*W > u*d:
                                    continue
                                z = t*(w*j+r)
                                assert z > 0 and abs(w*d-z)*W <= 2*d
                                assert (w*d-z)*u == w*diff+t*(w*A-r*u)
                                assert (z//t-r)//w == j
                                returns += 1
                                negative += j < 0
    assert negative > 0
    print("Product approximations:", cases, "returns:", returns, "negative steps:", negative)


def scales():
    count = 0
    for i in range(101):
        delta = Fraction(i, 200)
        a, b, m = 3-delta, 3, 4+delta/3
        L = a+2*m-b
        K = m-a
        assert K-5*delta/3 == 1-delta/3
        assert m+b-delta/3 == 7
        assert L+delta/3 == 8 and m+b+1-delta/3 == 8
        assert a+m > 2*b and 1-delta/3 > delta/3
        count += 1
    print("Exact adjacent-scale tests:", count)


if __name__ == "__main__":
    centers()
    actual()
    scales()
    products_check()
