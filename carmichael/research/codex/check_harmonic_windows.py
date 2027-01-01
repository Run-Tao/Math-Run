"""Exact exponent and finite consistency checks for C3-Codex-15.

No numerical quadrature and no inference from a finite count to an asymptotic.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def kernel(n):
    for i in range(isqrt(n), 0, -1):
        if n % (i * i) == 0:
            return n // (i * i)


def exponent_checks():
    # Each bound minus its target is affine in delta, eta and log_T N.
    # The endpoint interpolation parameter for N need only be 0 or 1.
    rows = 0
    for d, m, top in product((F(0), F(1, 100)), (F(0), F(1, 20)), (0, 1)):
        n = (4 + 11*d/6) if top else (1 + 4*d/3)
        s, c, l = n-2*d, 3+d/2, -3+3*d/2
        f = F(4, 3) + 13*d/54
        a, b, t, z = (F(4, 3)-d/2-m, 2-13*d/9-m, 4-5*d/6-m,
                      F(8, 3)-5*d/27-m)
        g3, g4 = F(1, 2)+5*d/6+m, F(1, 3)+5*d/9+m
        assert a > F(2, 3)-85*d/18-m and b > F(4, 3)-19*d/3-m
        assert t >= 4-17*d/6-m and z > F(22, 15)-10*d/9-m
        assert g3 <= F(1, 2)+19*d/3+m and g4 <= F(1, 3)+17*d/9+m
        assert l+n/2+F(1, 10) < 0 and f+l-d+F(1, 10) < 0 and s > 0
        costs = {
            "one high": c+3*(s+a)/4,
            "one low": c+l+3*n/2-2*d+a/2,
            "pair square": c+3*n/4,
            "pair gap": c+s/2+3*b/4,
            "pair density": c+s+l/2+3*b/4,
            "pair low": c+l+n-d+b/2,
            "triple": c+n/2-d+t/2,
            "zero mode": c+s+z/2-f,
            "second derivative": c+s+z/2-n/2,
            "short progressions": c+s+3*z/4+3*(f-n)/4+d,
            "residue error": c+z/2+f,
        }
        for i, g in ((3, g3), (4, g4)):
            costs[f"gcd {i} high"] = c+s-(F(i, 2)-1)*g
            costs[f"gcd {i} low"] = c+l+2*s-(i-1)*g
            costs[f"gcd {i} tail"] = c+l+2*s+d-(i-1)*n/2
        z2 = F(32, 11)-20*d/33-m
        f2 = F(16, 11)+d/33
        assert z2 > z and f2+l-d+F(1, 10) < 0
        scale = c+s+z2/2
        costs.update({
            "joint zero": scale-f2,
            "joint large G": scale-n/2,
            "joint residue": scale+f2-s,
            "joint capped": scale+f2+z2/3-n/3-2*s/3,
            "joint rotation": scale+z2/2-s,
            "joint error one": scale+z2/8-s/2,
            "joint error two": scale+f2/3+z2/4-2*s/3,
        })
        if top:
            assert costs["joint zero"] == 7-m/2
            assert costs["joint error two"] == 7-3*m/4
        for name, value in costs.items():
            assert value <= 7-m/2, (d, m, top, name, value)
        if top:
            for name in ("one high", "pair density", "short progressions"):
                assert costs[name] == 7-3*m/4
            assert costs["triple"] == costs["zero mode"] == 7-m/2
            assert costs["gcd 3 low"] == 7-2*m and costs["gcd 4 low"] == 7-3*m
        rows += len(costs)
    print("Affine endpoint inequalities:", rows)


def test_residues():
    # Exact comparison ||2h sqrt(d)|| <= 1/B by squared integer inequalities.
    checked = hits = 0
    for D, h, B in product((1, 4, 16, 64, 256, 1024), range(1, 25), (2, 5, 16, 64)):
        b = 4*h*h
        brute = set()
        for d in range(D, 2*D):
            if isqrt(d)**2 == d:
                continue
            checked += 1
            m = isqrt(b*d) + (4*b*d > (2*isqrt(b*d)+1)**2)
            if (B*m-1)**2 <= B*B*b*d <= (B*m+1)**2:
                brute.add((d, m))
        bound = (2*isqrt(2*b*D)+3)//B
        via_norm = set()
        for m in range(max(1, isqrt(b*D)-1), isqrt(2*b*D)+2):
            for a in range(-bound + (m*m+bound) % b, bound+1, b):
                if a == 0:
                    continue
                d = (m*m-a)//b
                if D <= d < 2*D and (B*m-1)**2 <= B*B*b*d <= (B*m+1)**2:
                    via_norm.add((d, m))
        assert brute == via_norm, (D, h, B)
        hits += len(brute)
    print("Nonsquare progression tests:", checked, "hits:", hits)


def test_kernels():
    exact = nontrivial = collisions = blocks = 0
    seen = {}
    for x, y in product(range(1, 101), repeat=2):
        q = kernel(x*y)
        u = isqrt(x*y//q)
        assert x*y == q*u*u
        if q > 1:
            key = (q, x+y, u)
            pair = tuple(sorted((x, y)))
            assert seen.setdefault(key, pair) == pair
            collisions += 1
        q = kernel(x)
        for a in range(1, 7):
            # x is the smaller radicand for this oriented gap.
            z = y-x-a*a*q
            if z > 0 and z*z == 4*a*a*q*x:
                v = isqrt(x//q)
                assert x == q*v*v and y == q*(v+a)**2
                exact += 1
                nontrivial += (q > 1)
    ks = [kernel(j) for j in range(1, 257)]
    for i, p in enumerate(ks, 1):
        for j, r in enumerate(ks, 1):
            g = gcd(p, r)
            q1, q2 = p//g, r//g
            assert gcd(g, q1*q2) == gcd(q1, q2) == 1
            q = q1*q2
            assert i*j == q*(g*isqrt(i//p)*isqrt(j//r))**2
            blocks += 1
    print("Pair norm uniqueness tests:", collisions, "oriented exact gaps:", exact)
    assert nontrivial > 0
    print("Exact gaps with nontrivial kernel:", nontrivial)
    print("Shared-kernel decompositions:", blocks)


def test_square_roots():
    tested = 0
    for b in range(1, 513):
        roots = Counter(z*z % b for z in range(b))
        # 4 * 2^omega(b) is deliberately loose at the prime 2.
        v, k = b, 0
        for p in range(2, b+1):
            if v % p == 0:
                k += 1
                while v % p == 0:
                    v //= p
            if v == 1:
                break
        for a in range(b):
            assert roots[a]**2 <= (4 * 2**k)**2 * gcd(a, b)
            tested += 1
    print("Square-root residue counts:", tested)


def test_joint():
    # Dyadic reciprocal thresholds 1/X and 1/Y. Check (5)'s two
    # necessary return conditions without floating-point square roots.
    ntests = returned = small = large = swapped = 0
    ks = [i for i in range(1, 15) if kernel(i) == i]
    for i, j, h, g in product(ks, ks, range(1, 5), range(1, 129)):
        if gcd(i, j) != 1 or i*j == 1:
            continue
        for X, Y in ((2, 3), (4, 5), (8, 3), (8, 16)):
            ntests += 1
            p, r, b, c = i, j, X, Y
            if X*X*i < Y*Y*j:
                p, r, b, c = j, i, Y, X
                swapped += 1
            B = 4*h*h*p
            m, n = isqrt(B*g), isqrt(4*h*h*r*g)
            m += 4*B*g > (2*m+1)**2
            n += 16*h*h*r*g > (2*n+1)**2
            if not (b*m-1)**2 <= b*b*B*g <= (b*m+1)**2:
                continue
            if not (c*n-1)**2 <= c*c*4*h*h*r*g <= (c*n+1)**2:
                continue
            assert p*(c*n-2)**2 <= m*m*r*c*c <= p*(c*n+2)**2
            assert (b*(m*m-B*g))**2 <= 9*B*g
            returned += 1
            small += g < B*b*b
            large += g >= B*b*b
    assert small and large and 0 < swapped < ntests
    print("Joint return tests:", ntests, "hits:", returned, "small/large:", small, large)


if __name__ == "__main__":
    exponent_checks()
    test_residues()
    test_kernels()
    test_square_roots()
    test_joint()
