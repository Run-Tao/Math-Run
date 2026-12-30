#!/usr/bin/env python3
"""
Exact verification of algebraic & reciprocity identities for Bound 3
of Heath-Brown (2007) on 3-prime Carmichael numbers.
"""
import math
import random
from fractions import Fraction


def modinv(x, m):
    return pow(x % m, -1, m)


def verify_identities(n_trials=2000):
    rng = random.Random(20261230)
    checked = 0
    zero_gcd_as = 0
    nonunit_gcd_as = 0

    for _ in range(n_trials * 5):
        a = rng.randint(2, 300)
        b = rng.randint(2, 500)
        c = rng.randint(2, 500)
        if math.gcd(a, b) != 1 or math.gcd(a, c) != 1 or math.gcd(b, c) != 1:
            continue
        checked += 1
        s = b + c
        if math.gcd(a, s) == 1:
            zero_gcd_as += 1
        else:
            nonunit_gcd_as += 1

        bc = b * c
        abc = a * b * c

        # 1. Exact mod bc residue r_bc: a(b+c) m + a + b + c == 0 (mod bc)
        r_bc = (-(modinv(s, bc) + modinv(a, bc))) % bc
        assert (a * s * r_bc + a + s) % bc == 0

        # 2. Exact Bezout reciprocity mod 1 for r_bc / (bc):
        lhs = Fraction(r_bc, bc)
        rhs = (
            Fraction(modinv(b * c, a), a)
            - Fraction(modinv(b * b, s), s)
            - Fraction(1, abc)
            - Fraction(1, bc * s)
        )
        diff = lhs - rhs
        assert diff.denominator == 1, f"Reciprocity failed: {a},{b},{c}, diff={diff}"

        # 3. Also verify CRT split mod b and mod c:
        # r_bc / (bc) == -(c^{-2} + (ac)^{-1}) / b - (b^{-2} + (ab)^{-1}) / c (mod 1)?
        # Let's check exact CRT: r_bc = r_b (mod b), r_c (mod c),
        # r_bc / bc = r_b * c^{-1}_b / b + r_c * b^{-1}_c / c (mod 1)
        # where r_b = -c^{-1} - a^{-1} (mod b), so r_b * c^{-1}_b = -c^{-2} - (ac)^{-1} (mod b)!
        crt_rhs = (
            Fraction(-(modinv(c * c, b) + modinv(a * c, b)), b)
            + Fraction(-(modinv(b * b, c) + modinv(a * b, c)), c)
        )
        diff_crt = lhs - crt_rhs
        assert diff_crt.denominator == 1, f"CRT split failed: {a},{b},{c}, diff={diff_crt}"

        # 4. Exact mod abc residue R_abc: (ab + ac + bc) m + (a + b + c) == 0 (mod abc)
        e2 = a * b + a * c + b * c
        assert math.gcd(e2, abc) == 1
        R_abc = (-(a + b + c) * modinv(e2, abc)) % abc
        assert (e2 * R_abc + a + b + c) % abc == 0
        assert R_abc % bc == r_bc

        # CRT split of R_abc / (abc) into mod a, mod b, mod c:
        # Mod a: R_abc = -(b+c)(bc)^{-1} (mod a), multiply by (bc)^{-1} mod a -> -(b+c)(bc)^{-2} mod a
        # WAIT: check!
        R_crt = (
            Fraction(-(b + c) * modinv(b * b * c * c, a), a)
            + Fraction(-(a + c) * modinv(a * a * c * c, b), b)
            + Fraction(-(a + b) * modinv(a * a * b * b, c), c)
        )
        diff_R = Fraction(R_abc, abc) - R_crt
        assert diff_R.denominator == 1, f"mod abc CRT failed: {a},{b},{c}, diff={diff_R}"

        # Also check reciprocity of R_abc / (abc) via E_2 = ab + ac + bc:
        R_rec = Fraction((a + b + c) * modinv(abc, e2), e2) - Fraction(a + b + c, abc * e2)
        diff_R_rec = Fraction(R_abc, abc) - R_rec
        assert diff_R_rec.denominator == 1, f"mod abc E2 reciprocity failed: {diff_R_rec}"

        # Also check reciprocity on the mod-b, mod-c pieces!
        # Wait: -(c^{-2} + (ac)^{-1})/b -> -c^{-2}/b is reciprocal to b^{-1}/c^2? No, c^2 is huge.
        if checked >= n_trials:
            break

    print(f"[PASS] All 5 exact identities verified on {checked} pairwise-coprime triples "
          f"(gcd(a,s)=1: {zero_gcd_as}, gcd(a,s)>1: {nonunit_gcd_as}).")


if __name__ == "__main__":
    verify_identities(2000)
