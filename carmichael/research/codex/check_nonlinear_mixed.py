"""C3-Codex-10. Exact checks of overlaps, polynomial identities and margins."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, gcd, lcm

if not __debug__:
    raise SystemExit("Run without -O.")


def budgets():
    lo, hi = F(192450, 10**6), F(192451, 10**6)
    assert lo*lo*27 < 1 < hi*hi*27
    for p, side in ((F(12530035, 10**7), -1),
                    (F(12530036, 10**7), 1),
                    (F(627, 500), 1)):
        assert side*(27*(5-p)**2-(2*(16-5*p))**2) > 0
    margin1 = 5*lo - F(1, 2) - (F(1, 2)+8*hi)/1000
    p, tau = F(304, 100), F(1, 10**5)
    margin2 = 5-p-tau/2-(16-5*p+4*tau)*hi-F(5, 3)
    assert margin1 > F(45, 100) and margin2 > F(13, 100)
    for D in range(3, 501):
        assert 2*(comb(D+3, 3)-comb(D, 3)) == 3*D**2+3*D+2
        assert 2*(comb(D+3, 4)-comb(D, 4)) == D**3+D
    print("12530035/10^7 < p_* < 12530036/10^7 < 627/500")
    print("First margin per delta, second absolute margin, lower bounds:",
          margin1, margin2)
    print("Dimension and weight identities D=3..500 passed")


def mixed():
    count = combined = split = exceptional = repeated = 0
    gap_tests = ((2, 1), (1, 2), (1, 0), (3, -1))
    for a, b, c in combinations(range(1, 67), 3):
        Q = b*c+a*(b+c)
        abc = a*b*c
        if gcd(Q, abc) != 1:
            continue
        for k in range((a+b+c)*pow(abc, -1, Q) % Q, 2900, Q):
            m, rem = divmod(k*abc-a-b-c, Q)
            if rem or m <= 0:
                continue
            count += 1
            t, h = 1+a*a*k, a*k-m
            u, v = h*(a+b)-t, h*(a+c)-t
            P, g = u*v, gcd(u, v)
            N = t*(b+c)+a
            R = t*b*b+a*b+a*a
            assert t*Q+R == N*(b+a)
            assert (4*t-1) % gcd(g, Q) == 0
            ds = [gcd(c-b, x*m*b+y) for x, y in gap_tests]
            exceptional += ds[1] > 1
            D = lcm(*ds)
            W = lcm(g, D)
            for (x, y), d in zip(gap_tests, ds):
                assert (x*a*k*b*b+(y-2*x)*b+(2*y-x)*a) % d == 0
                assert (t*(y-x)**2+x*y) % gcd(g, d) == 0
            # F(B,C)=(C-B)^2-B-1 has diagonal -B-1.
            # The resultant against R is R(-1).
            poly = (c-b)**2-b-1
            J0 = t-a+a*a
            au, av = gcd(u, poly), gcd(v, poly)
            overlaps = gcd(au, av), gcd(au, W), gcd(av, W)
            assert J0 % lcm(*overlaps) == 0
            repeated += max(overlaps) > 1
            assert au*av*W <= lcm(au, av, W)*gcd(P, J0)**3
            assert gcd(P, poly) <= au*av
            assert g*D == W*gcd(g, D)
            combined += lcm(au, av, W) > max(au, av, W)
            split += min(au, av) > 1 and gcd(au, av) == 1
    assert min(combined, split, exceptional, repeated) > 0
    print("Actual tuples, mixed lcm, coprime two-edge splits, (1,2), overlaps:",
          count, combined, split, exceptional, repeated)


def assignments():
    # Verify the weighted enlargement in (3) on a dyadic interval.
    # v is supported on J. The other two divisors come from z1,z2.
    for Y in (9, 30, 120, 512):
        J = 2*3*11
        z1, z2 = 2**3*5*7, 3**2*7*11
        total = choices = 0
        for v in range(1, 2*Y):
            n = v
            while gcd(n, J) > 1:
                n //= gcd(n, J)
            if n > 1:
                continue
            for d in (j for j in range(1, z1+1) if z1 % j == 0 and gcd(j, v) == 1):
                for e in (j for j in range(1, z2+1) if z2 % j == 0 and gcd(j, v*d) == 1):
                    q = v*d*e
                    hits = (2*Y-1)//q-(Y-1)//q
                    assert hits*q <= 2*Y
                    total += hits*q
                    choices += 1
        assert total <= 2*Y*choices
    print("Assigned coprime weights v*d*e passed for Y=9,30,120,512")


if __name__ == "__main__":
    budgets()
    mixed()
    assignments()
    print("PASS (finite checks only)")
