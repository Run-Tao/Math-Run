"""Exact finite checks for Codex 12. All projections use integer arithmetic."""

from fractions import Fraction
from functools import cache
from math import gcd, isqrt, lcm


@cache
def divisors(d):
    small = [e for e in range(1, isqrt(d)+1) if d % e == 0]
    return tuple(small + [d//e for e in small if e*e != d])


@cache
def mu(d):
    return 1 if d == 1 else -sum(mu(e) for e in divisors(d) if e < d)


def primitive(values, d):
    """Length times the projection onto the exact period d, stored modulo d."""
    N = len(values)
    assert N % d == 0
    out = [0]*d
    for e in divisors(d):
        factor = mu(d//e)*e
        if factor:
            sums = [sum(values[r::e]) for r in range(e)]
            for i in range(d):
                out[i] += factor*sums[i % e]
    return out


def all_projections(values):
    N = len(values)
    parts = {d: primitive(values,d) for d in divisors(N)}
    for i,v in enumerate(values):
        assert sum(p[i % d] for d,p in parts.items()) == v*N
    energy = sum(Fraction(sum(x*x for x in p), d) for d,p in parts.items())
    assert energy == N*sum(x*x for x in values)
    return parts


def experiment(A, B, t, z, j, left):
    assert gcd(t,z) == 1 and A <= B
    Lstar = t*j
    moduli = [a for a in range(A, 2*A) if gcd(a,t) == 1]
    tau = lambda x: len(divisors(x))
    functions = {}
    high = {}
    modes = []
    conditional = 0
    for a in moduli:
        I = [l for l in range(left, left+Lstar) if gcd(l,a) == 1 and (z*l-a) % t == 0]
        values = [sum((q*l-t) % a == 0 for l in I) for q in range(a)]
        functions[a] = values
        parts = all_projections(values)
        high[a] = [sum(b[q % d] for d,b in parts.items() if d > j) for q in range(a)]
        for q,val in enumerate(values):
            assert abs(a*val-high[a][q]) <= 2*j*tau(a)**2
        for d,b in parts.items():
            if d <= j:
                continue
            modes.append((a,d,b))
            for u in divisors(d):
                for v in range(u):
                    for e in divisors(d):
                        w = gcd(u,e)
                        measured = sum((q*l-t) % e == 0 for q in range(v,d,u) for l in I)
                        allowed = sum((v*l-t) % w == 0 for l in I)
                        assert measured*e == (d//u)*w*allowed
                        assert allowed*w <= j+w
                    row = b[v::u]
                    assert sum(abs(x) for x in row) <= len(row)*tau(d)*(j+u)
                    assert sum(x*x for x in row) <= len(row)*2*tau(d)**2*d*(j+u)
                    conditional += 1

    tests = extended = cancellation = residual = 0
    for a,d,x in modes:
        for b,e,y in modes:
            g, L = gcd(d,e), lcm(d,e)
            # Test an asymmetric subcollection of original ordered index pairs.
            if (a+2*b+d+3*e) % 5 == 0:
                continue
            product = [x[r % d]*y[r % e] for r in range(L)]
            energy = sum(p*p for p in product)
            assert energy == sum(sum(i*i for i in x[v::g])*sum(i*i for i in y[v::g])
                                 for v in range(g))
            assert energy <= L*4*(tau(d)*tau(e))**2*d*e*(j+g)*(j+1)
            parts = all_projections(product)
            kept = [0]*L
            for n,p in parts.items():
                if n <= B or L*n <= B*B*min(g,j):
                    extended += int(n>B and n==L and any(p))
                    cancellation += int(n>B and n<L and any(p))
                    for i in range(L):
                        kept[i] += p[i % n]
                else:
                    residual += int(gcd(a,b) < t and any(p))
            assert sum(i*i for i in kept) <= L*L*energy
            tests += 1

    star_tests = 0
    for q in range(B**2,B**2+41):
        assert q > t
        pos = {a: functions[a][q % a] for a in moduli}
        h = {a: Fraction(high[a][q % a],a) for a in moduli}
        F = sum(pos.values())
        tau_max = max(tau(a) for a in moduli)
        div_max = max(tau(abs(q*l-t)) for l in range(left,left+Lstar))
        for threshold in (1, t, t+1, A//2, 2*A):
            small = big = Fraction(0)
            bound = tau_max*((1+Fraction(Lstar,threshold))*div_max
                             + 4*tau_max**2*Fraction(j,threshold))
            for a in moduli:
                others = [b for b in moduli if gcd(a,b) >= threshold]
                assert sum(abs(h[b]) for b in others) <= bound
                big += h[a]*sum(h[b] for b in others)
                small += h[a]*sum(h[b] for b in moduli if b not in others)
            assert small+big == sum(h.values())**2
            assert abs(big) <= bound*(F+2*j*tau_max**2)
            star_tests += 1
    return conditional, tests, extended, cancellation, residual, star_tests


def main():
    cases = [(12,16,3,1,3,-4), (14,22,5,2,4,1), (16,27,4,3,5,-10),
             (19,33,5,4,6,-8), (18,29,1,0,5,-2)]
    counts = [sum(col) for col in zip(*(experiment(*c) for c in cases))]
    assert all(counts)
    print("Boxes:",len(cases))
    print("Conditional residue classes:",counts[0])
    print("Ordered high-mode products:",counts[1])
    print("Nonzero projections above B retained (n = L, n < L):",*counts[2:4])
    print("Nonzero remaining projections with original gcd < t:",counts[4])
    print("Original-gcd splits with explicit divisor majorants:",counts[5])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
