"""Exact signed tests of C3-Codex-03 for sigma=1."""
from collections import Counter
from itertools import permutations
from math import gcd


def check(A, B, C, M):
    assert A <= B <= C and M < B*C < A**3
    counts = Counter()
    for b in range(B, 2*B):
        for c in range(C, 2*C):
            if gcd(b, c) != 1:
                continue
            q = b*c
            offset = -pow(b+c, -1, q)
            pts = []
            for a in range(A, 2*A):
                if gcd(a, q) != 1:
                    continue
                m = M + (offset - pow(a, -1, q) - M) % q
                if m < 2*M:
                    pts.append((a, m))
            size = len(pts)
            counts["total"] += size*(size-1)*(size-2)
            for (a, ma), (r, mr), (l, ml) in permutations(pts, 3):
                d, f = mr-ma, ml-mr
                nums = a*r*d+a-r, r*l*f+r-l, a*l*(d+f)+a-l
                assert all(z and z % q == 0 for z in nums)
                p, t, u = [z//q for z in nums]
                x, n, y, e = a*t, l*p, r*u, p+t-u
                assert y == x+n and x*d-n*f == e
                assert (l-a)*p == (r-a)*u-a*e != 0
                assert (a*r*d+a-r)//p == q
                g = gcd(x, n)
                assert e % g == 0
                v = abs(n)//g
                residue = ((e//g)*pow(x//g, -1, v)) % v
                assert (d-residue) % v == 0
                counts["nonprimitive"] += g > 1
                counts["negative_n"] += n < 0
                if min(abs(x), abs(n), abs(y)) <= 5*M*g:
                    counts["short"] += 1
                    continue
                assert e and 0 < min(residue, v-residue) < M
                assert (residue if 2*residue < v else residue-v) == d
                counts["area" if abs(e)*A <= 5*M else "arc"] += 1
    assert counts["area"]+counts["short"]+counts["arc"] == counts["total"]
    assert 2*counts["negative_n"] == counts["total"]
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    total = Counter()
    for box in [(16, 16, 20, 125), (32, 32, 32, 192), (40, 40, 41, 200)]:
        total.update(check(*box))
    assert all(total[key] for key in ("short", "area", "arc", "nonprimitive"))
    print("Combined", dict(sorted(total.items())))
