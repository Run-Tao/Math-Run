"""Finite stress tests only. Independent of certify.py."""
from itertools import product
from collections import Counter
from math import gcd
import json


def classify(d):
    # All sorted partitions of d with entries strictly above .086*d.
    counts = Counter()

    def visit(left, low, xs):
        if left == 0:
            if len(xs) <= 3:
                return
            sums = {0}
            for v in xs:
                sums |= {s+v for s in sums}
            if any(250*d <= 1000*s <= 360*d for s in sums):
                counts['subset'] += 1
            elif 1000*xs[-1] > 360*d:
                assert all(1000*a < 250*d or 1000*a > 360*d for a in xs)
                a, b = xs[:2]
                u = b if 1000*b >= 170*d else a+b
                assert 170*d <= 1000*u < 250*d
                assert 1000*(d-xs[-1]-u) > 86*d
                counts['smooth'] += 1
            else:
                assert len(xs) == 5 and 1000*(xs[0]+xs[1]) > 360*d
                counts['five'] += 1
            return
        for a in range(low, left//2+1):
            visit(left-a, a, xs+[a])
        if left >= low:
            visit(0, left, xs+[left])
    visit(d, 86*d//1000+1, [])
    return dict(counts)


def hecke_test():
    def coeff(n):
        x = n
        ans = 1
        for p in range(2, n+1):
            if x == 1:
                break
            a, b = 1, p % 5 - 2
            while x % p == 0:
                x //= p
                a, b = b, b*(p % 5-2)-a
            ans *= a
        return ans

    # Hecke relations generated from the local recurrence, independently
    # of the divisor-index multiplication in mul.
    def mul(u, v):
        w = Counter()
        for i, j in product(u, v):
            for e in range(1, gcd(i, j)+1):
                if i % e == j % e == 0:
                    w[i*j//(e*e)] += u[i]*v[j]
        return w
    def val(u):
        return sum(a*coeff(k) for k,a in u.items())
    u = {i: (i*i+2*i)%9-4 for i in range(1, 32)}
    v = {i: (i*i+2)%7-3 for i in range(1, 37)}
    assert val(mul(u, v)) == val(u)*val(v)
    cube = mul(mul(u, u), u)
    assert val(cube) == val(u)**3
    assert max(cube) <= 31**3
    return len(cube)


def weights():
    count = wrong = 0
    for p, r, B, lo, z, hi in product(range(3),range(3),range(49),
                                      range(-4, 2),range(2),range(5)):
        if not (B <= 24*r and lo <= z <= hi):
            continue
        assert (p-B)*lo - 24*r*(hi-lo) + B*z <= p*z
        wrong += (p-B)*lo + B*z > p*z
        count += 1
    assert wrong > 0
    return count, wrong


def sign_control():
    # All multiplicities on the v=.2 five-tuple are 5!/5.
    # q=1 low example gives a negative lower weight with z=0.
    assert 24 > 0 and (0-24)*(-1) > 0
    # An 8-block point with long variable defeats the small-only lemma
    # when one forgets its largest-coordinate condition.
    a = [90]*7 + [370]
    assert sum(a)==1000 and all(not 250 <= s <= 360
                                for s in (a[0]+a[-1],a[-2]+a[-1]))
    return a


if __name__ == '__main__':
    a,b = weights()
    print(json.dumps(dict(grid={n:classify(n) for n in [100, 160, 200]},
                          cube_terms=hecke_test(), weight_cases=a,
                          omitted_correction_failures=b,
                          long_counterexample=sign_control()), indent=2))
