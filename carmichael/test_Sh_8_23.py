#!/usr/bin/env python3
"""
1. Verify exact CRT formula for q0 / (a1*a2*a3) mod 1.
2. Measure exact empirical cancellation in S(h) for h = 1, 2, 3 as A = T grows!
"""
import cmath
import math
from fractions import Fraction


def modinv(x, m):
    return pow(x % m, -1, m)


def verify_q0_formula():
    import random
    rng = random.Random(12345)
    ok = 0
    for _ in range(5000):
        a1 = rng.randint(5, 80)
        a2 = rng.randint(5, 80)
        a3 = rng.randint(5, 80)
        if len({a1, a2, a3}) < 3:
            continue
        if math.gcd(a1, a2) != 1 or math.gcd(a1, a3) != 1 or math.gcd(a2, a3) != 1:
            continue
        t13 = rng.randint(1, 80)
        t23 = rng.randint(1, 80)
        N = a2 * t13 - a1 * t23
        if N == 0 or N % a3 != 0:
            continue
        t12 = N // a3
        if math.gcd(t12, a1 * a2) != 1 or math.gcd(t13, a3) != 1 or math.gcd(t23, a3) != 1:
            continue
        # Solve for unique q0 mod a1*a2*a3
        r1 = (-a2 * modinv(t12, a1)) % a1
        r2 = (a1 * modinv(t12, a2)) % a2
        r3 = (a1 * modinv(t13, a3)) % a3
        # CRT
        L = a1 * a2 * a3
        q0 = (
            r1 * (a2 * a3) * modinv(a2 * a3, a1)
            + r2 * (a1 * a3) * modinv(a1 * a3, a2)
            + r3 * (a1 * a2) * modinv(a1 * a2, a3)
        ) % L
        assert (t12 * q0 - (a1 - a2)) % (a1 * a2) == 0
        assert (t13 * q0 - (a1 - a3)) % (a1 * a3) == 0
        assert (t23 * q0 - (a2 - a3)) % (a2 * a3) == 0

        lhs = Fraction(q0, L)
        rhs = (
            Fraction(-modinv(a3 * t12, a1), a1)
            + Fraction(modinv(a3 * t12, a2), a2)
            + Fraction(modinv(a1 * t23, a3), a3)
        )
        assert (lhs - rhs).denominator == 1, f"Formula failed! diff={lhs-rhs}"
        # Also check reciprocity of ALL THREE terms!
        # -inv(a3*t12, a1)/a1 + inv(a3*t12, a2)/a2 + inv(a1*t23, a3)/a3
        ok += 1
        if ok >= 500:
            break
    print(f"[PASS] Exact q0/(a1*a2*a3) formula verified on {ok} pairwise-coprime 6-tuples.")


def test_S_h_cancellation():
    print("\n=== EMPIRICAL CANCELLATION IN S(h) FOR A = T ===")
    for A in (6, 8, 10, 12):
        T = A
        # Enumerate pairwise coprime (a1, a2, a3) in [A, 2A), t12, t13, t23 in [-T, T]\{0}
        # with a1*t23 - a2*t13 + a3*t12 = 0, (t12, a1*a2)=1, (t13, a3)=1, (t23, a3)=1
        # Do via fixing Z = a3*t12, X = a1*t23, Y = X + Z = a2*t13!
        # Build list of (a, t) for each product value!
        prod_map = {}
        for a in range(A, 2 * A):
            for t in range(-T, T + 1):
                if t == 0:
                    continue
                val = a * t
                prod_map.setdefault(val, []).append((a, t))

        count = 0
        sums = {1: 0j, 2: 0j, 3: 0j}
        sum_by_a3t12_abs = 0.0

        for Z, list3 in prod_map.items():
            for a3, t12 in list3:
                sub = 0j
                for X, list1 in prod_map.items():
                    Y = X + Z
                    list2 = prod_map.get(Y)
                    if not list2:
                        continue
                    if math.gcd(X, a3) != 1:
                        continue
                    inv_X_a3 = modinv(X, a3)
                    for a1, t23 in list1:
                        if math.gcd(a1, a3) != 1 or math.gcd(Z, a1) != 1:
                            continue
                        inv_Z_a1 = modinv(Z, a1)
                        for a2, t13 in list2:
                            if a2 == a1 or a2 == a3 or a1 == a3:
                                continue
                            if math.gcd(a2, a1) != 1 or math.gcd(a2, a3) != 1 or math.gcd(Z, a2) != 1:
                                continue
                            inv_Z_a2 = modinv(Z, a2)
                            phase = (-inv_Z_a1 / a1) + (inv_Z_a2 / a2) + (inv_X_a3 / a3)
                            count += 1
                            e1 = cmath.exp(2j * math.pi * phase)
                            sums[1] += e1
                            sums[2] += e1 * e1
                            sums[3] += e1 * e1 * e1
                            sub += e1
                sum_by_a3t12_abs += abs(sub)

        print(
            f"  A=T={A:2d} | count={count:7d} (sqrt={math.sqrt(max(count,1)):7.1f}) | "
            f"|S(1)|={abs(sums[1]):8.2f} (|S1|/count={abs(sums[1])/count:.4f}, |S1|/sqrt={abs(sums[1])/math.sqrt(count):.2f}) | "
            f"|S(2)|={abs(sums[2]):8.2f} | sum_{{a3,t12}}|sub|/count={sum_by_a3t12_abs/count:.4f}"
        )


if __name__ == "__main__":
    verify_q0_formula()
    test_S_h_cancellation()
