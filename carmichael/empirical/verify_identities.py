#!/usr/bin/env python3
"""
Track C (c3-empirical): Exact symbolic + numerical verification of all
algebraic identities, congruences, reciprocity formulas, and README.md sign checks
for 3-prime Carmichael numbers (Heath-Brown 2007 parameterization).
"""

from fractions import Fraction
import math
import random
import sympy as sp


def inv_mod(x, mod):
    return pow(x % mod, -1, mod)


def frac_mod1(f: Fraction) -> Fraction:
    return f - math.floor(f)


def check_symbolic_identities():
    print("=== 1. SymPy Exact Symbolic Identity Checks ===")
    a, b, c, m, k, h, s = sp.symbols("a b c m k h s", integer=True)

    # Core Korselt equation: (ab + ac + bc)m + a + b + c = abck
    korselt = (a * b + a * c + b * c) * m + a + b + c - a * b * c * k

    # Bound 1: ((a+b)c + ab)(abk - (a+b)m - 1) - (a^2 b^2 k + a^2 + ab + b^2)
    b1_lhs = ((a + b) * c + a * b) * (a * b * k - (a + b) * m - 1)
    b1_rhs = a**2 * b**2 * k + a**2 + a * b + b**2
    b1_diff = sp.expand(b1_lhs - b1_rhs + (a + b) * korselt)
    # Wait: check exact sign of korselt multiple!
    b1_diff_pos = sp.expand(b1_lhs - b1_rhs + (a + b) * korselt)
    b1_diff_neg = sp.expand(b1_lhs - b1_rhs - (a + b) * korselt)
    print(f"  Bound 1 diff + (a+b)*K = {b1_diff_pos}")
    print(f"  Bound 1 diff - (a+b)*K = {b1_diff_neg}")
    assert b1_diff_pos == 0 or b1_diff_neg == 0, "Bound 1 identity failed!"
    sign_b1 = "+ (a+b)*K" if b1_diff_pos == 0 else "- (a+b)*K"
    print(f"  [PASS] Bound 1 exact: LHS - RHS = {-1 if b1_diff_pos==0 else 1}*({sign_b1.split(' ')[1]}) (i.e. vanishes when K=0)")

    # Bound 2: substitute h = a*k - m => k = (m + h)/a, or m = a*k - h
    b2_lhs = (h * b - a * m - 1) * (h * c - a * m - 1)
    b2_rhs_plus = (a * m + 1) ** 2 + a * h
    b2_rhs_minus = (a * m + 1) ** 2 - a * h
    # Multiply by 1 and substitute h = a*k - m directly:
    b2_plus_sub = sp.expand((b2_lhs - b2_rhs_plus).subs(h, a * k - m))
    b2_minus_sub = sp.expand((b2_lhs - b2_rhs_minus).subs(h, a * k - m))
    print(f"  Bound 2 (+ah) mod K: expand(diff / K) ->")
    q_plus, r_plus = sp.div(b2_plus_sub, korselt, c)
    q_minus, r_minus = sp.div(b2_minus_sub, korselt, c)
    print(f"    +ah: quotient = {sp.factor(q_plus)}, remainder = {sp.expand(r_plus)}")
    print(f"    -ah: quotient = {sp.factor(q_minus)}, remainder = {sp.expand(r_minus)}")
    assert sp.expand(r_plus) == 0, "Bound 2 (+ah) failed!"
    assert sp.expand(r_minus) != 0, "Bound 2 (-ah) unexpectedly passed!"
    print("  [PASS] Bound 2 EXACT SIGN CONFIRMED: (hb - am - 1)(hc - am - 1) = (am + 1)^2 + ah  (README.md has WRONG sign '- ha'!)")

    # Surface identity: (b+c)(h(a+b) - (a^2 k + 1)) == h b^2 + a  with m = a*k - h
    surf_lhs = (b + c) * (h * (a + b) - (a**2 * k + 1))
    surf_rhs = h * b**2 + a
    surf_sub = sp.expand((surf_lhs - surf_rhs).subs(h, a * k - m))
    print(f"  Surface diff (subs h = a*k - m): {sp.factor(surf_sub)}")
    print(f"  Surface diff + K = {sp.expand(surf_sub + korselt)}")
    print(f"  Surface diff - K = {sp.expand(surf_sub - korselt)}")
    assert sp.expand(surf_sub + korselt) == 0 or sp.expand(surf_sub - korselt) == 0, "Surface identity failed!"
    print("  [PASS] Surface exact: (b+c)(h(a+b) - (a^2*k + 1)) = h*b^2 + a when K=0 and h=a*k-m")

    # Also verify exact algebraic relation between Surface and Bound 2:
    # (b+c)(h(a+b) - (a^2k+1)) - (hb^2 + a) = hbc + ah(b+c) - (a^2k+1)(b+c) - a
    F_ak = sp.expand(surf_lhs - surf_rhs)
    print(f"  F_{{a,k}}(h,b,c) = {F_ak}")


def check_numerical_identities_and_reciprocity(num_triples=5000, seed=20261230):
    print(f"\n=== 2. Numerical Verification on {num_triples} Pairwise-Coprime Triples (a,b,c) ===")
    rng = random.Random(seed)
    tested = 0
    reciprocity_exact_ok = 0
    reciprocity_sb_ok = 0
    crt_split_ok = 0
    mod_abc_ok = 0
    b1_on_solutions = 0
    b2_plus_on_solutions = 0
    b2_minus_fail_on_solutions = 0
    surf_on_solutions = 0

    # Also test real 3-prime Carmichael numbers (first few known ones)
    known_c3 = [
        (3, 11, 17),     # 561
        (5, 13, 17),     # 1105
        (7, 13, 19),     # 1729
        (5, 17, 29),     # 2465
        (7, 13, 31),     # 2821
        (7, 23, 41),     # 6601
        (7, 19, 67),     # 8911
    ]
    print("  Checking 7 classic 3-prime Carmichael numbers:")
    for p, q, r in known_c3:
        m = math.gcd(p - 1, q - 1, r - 1)
        a, b, c = (p - 1) // m, (q - 1) // m, (r - 1) // m
        num = (a * b + a * c + b * c) * m + a + b + c
        den = a * b * c
        assert num % den == 0
        k = num // den
        h = a * k - m
        assert h > 0
        b1_l = ((a + b) * c + a * b) * (a * b * k - (a + b) * m - 1)
        b1_r = a * a * b * b * k + a * a + a * b + b * b
        assert b1_l == b1_r
        b2_l = (h * b - p) * (h * c - p)
        b2_r_plus = p * p + a * h
        b2_r_minus = p * p - a * h
        assert b2_l == b2_r_plus and b2_l != b2_r_minus
        sf_l = (b + c) * (h * (a + b) - (a * a * k + 1))
        sf_r = h * b * b + a
        assert sf_l == sf_r
        # Check congruence m ≡ -(b+c)^{-1} - a^{-1} (mod bc)
        bc = b * c
        rhs_r = (-inv_mod(b + c, bc) - inv_mod(a, bc)) % bc
        assert m % bc == rhs_r
        # Check exact Bezout reciprocity mod 1
        s = b + c
        lhs_f = frac_mod1(Fraction(-inv_mod(s, bc) - inv_mod(a, bc), bc))
        rhs_f = frac_mod1(
            Fraction(inv_mod(bc, a), a)
            - Fraction(inv_mod(b * b, s), s)
            - Fraction(1, a * b * c)
            - Fraction(1, bc * s)
        )
        assert lhs_f == rhs_f
        print(f"    n={p*q*r:5d} = {p}*{q}*{r}: (a,b,c,m,k,h)=({a},{b},{c},{m},{k},{h}) | "
              f"B2_lhs={b2_l} == p^2+ah={b2_r_plus} (!= p^2-ah={b2_r_minus}) | ALL OK")

    # Random pairwise-coprime triples (a, b, c) with 1 <= a < b < c <= 200
    while tested < num_triples:
        a = rng.randint(1, 150)
        b = rng.randint(a + 1, 200)
        if math.gcd(a, b) != 1:
            continue
        c = rng.randint(b + 1, 250)
        if math.gcd(a, c) != 1 or math.gcd(b, c) != 1:
            continue

        tested += 1
        bc = b * c
        s = b + c
        # Check gcd(s, bc) == 1 and gcd(a, bc) == 1 and gcd(b*b, s) == 1 automatically
        assert math.gcd(s, bc) == 1
        assert math.gcd(b * b, s) == 1

        # 1. Exact Bezout reciprocity mod 1 (with n = 1, and also check random n!)
        lhs_f = frac_mod1(Fraction(-inv_mod(s, bc) - inv_mod(a, bc), bc))
        rhs_f = frac_mod1(
            Fraction(inv_mod(bc, a), a)
            - Fraction(inv_mod(b * b, s), s)
            - Fraction(1, a * b * c)
            - Fraction(1, bc * s)
        )
        assert lhs_f == rhs_f, f"Reciprocity failed for ({a},{b},{c}): {lhs_f} != {rhs_f}"
        reciprocity_exact_ok += 1

        # 2. Check bc == b(s-b) form (from bound3 brief)
        rhs_sb = frac_mod1(
            Fraction(inv_mod(b * (s - b), a), a)
            - Fraction(inv_mod(b * b, s), s)
            - Fraction(1, a * b * c)
            - Fraction(1, bc * s)
        )
        assert lhs_f == rhs_sb
        reciprocity_sb_ok += 1

        # 3. Check README.md CRT split mod b and mod c
        inv_c_b = inv_mod(c, b)
        inv_b_c = inv_mod(b, c)
        crt_rhs = frac_mod1(
            Fraction(-(inv_mod(c * c, b) + inv_mod(a * c, b)), b)
            + Fraction(-(inv_mod(b * b, c) + inv_mod(a * b, c)), c)
        )
        assert lhs_f == crt_rhs, f"CRT split failed for ({a},{b},{c}): {lhs_f} != {crt_rhs}"
        crt_split_ok += 1

        # 4. Construct an exact integer solution (m, k) to (ab+ac+bc)m + a+b+c = abck
        abc = a * b * c
        S2 = a * b + a * c + b * c
        assert math.gcd(S2, abc) == 1
        m0 = (-(a + b + c) * inv_mod(S2, abc)) % abc
        # Ensure h = ak - m > 0: since k = (S2*m + a+b+c)/abc, h = (S2*m + a+b+c)/(bc) - m
        # = ((a*b + a*c)*m + a + b + c)/(bc) > 0 automatically for ALL m >= 0!
        m = m0 + rng.randint(0, 3) * abc
        if m == 0:
            m = abc
        assert (S2 * m + a + b + c) % abc == 0
        k = (S2 * m + a + b + c) // abc
        h = a * k - m
        assert h > 0
        assert m % bc == (-inv_mod(s, bc) - inv_mod(a, bc)) % bc
        mod_abc_ok += 1

        b1_l = ((a + b) * c + a * b) * (a * b * k - (a + b) * m - 1)
        b1_r = a * a * b * b * k + a * a + a * b + b * b
        assert b1_l == b1_r
        b1_on_solutions += 1

        b2_l = (h * b - a * m - 1) * (h * c - a * m - 1)
        b2_r_plus = (a * m + 1) ** 2 + a * h
        b2_r_minus = (a * m + 1) ** 2 - a * h
        assert b2_l == b2_r_plus
        b2_plus_on_solutions += 1
        assert b2_l != b2_r_minus
        b2_minus_fail_on_solutions += 1

        sf_l = (b + c) * (h * (a + b) - (a * a * k + 1))
        sf_r = h * b * b + a
        assert sf_l == sf_r
        surf_on_solutions += 1

        # Also check congruence conditions for Bound 1 and Bound 2
        d1_b1 = (a + b) * c + a * b
        assert (d1_b1 - a * b) % (a + b) == 0
        d1_b2 = h * b - a * m - 1
        assert (d1_b2 + a * m + 1) % h == 0

    print(f"  [PASS] Exact Bezout reciprocity mod 1:     {reciprocity_exact_ok}/{num_triples}")
    print(f"  [PASS] Reciprocity with b(s-b) mod a:      {reciprocity_sb_ok}/{num_triples}")
    print(f"  [PASS] README CRT split mod b + mod c:     {crt_split_ok}/{num_triples}")
    print(f"  [PASS] Full mod-abc & mod-bc congruences:  {mod_abc_ok}/{num_triples}")
    print(f"  [PASS] Bound 1 exact + d1 == ab (mod a+b): {b1_on_solutions}/{num_triples}")
    print(f"  [PASS] Bound 2 (+ah) + d1 == -p (mod h):   {b2_plus_on_solutions}/{num_triples}")
    print(f"  [PASS] Bound 2 (-ah) FAILS on ALL cases:   {b2_minus_fail_on_solutions}/{num_triples}")
    print(f"  [PASS] Surface identity exact:             {surf_on_solutions}/{num_triples}")

    # Also test random n for the reciprocity identity (since multiplying mod 1 by integer n preserves mod 1)
    n_ok = 0
    for _ in range(1000):
        a = rng.randint(1, 80)
        b = rng.randint(a + 1, 100)
        if math.gcd(a, b) != 1:
            continue
        c = rng.randint(b + 1, 120)
        if math.gcd(a, c) != 1 or math.gcd(b, c) != 1:
            continue
        n = rng.randint(-50, 50)
        bc = b * c
        s = b + c
        lhs_f = frac_mod1(Fraction(-n * (inv_mod(s, bc) + inv_mod(a, bc)), bc))
        rhs_f = frac_mod1(
            Fraction(n * inv_mod(b * (s - b), a), a)
            - Fraction(n * inv_mod(b * b, s), s)
            - Fraction(n, a * b * c)
            - Fraction(n, bc * s)
        )
        assert lhs_f == rhs_f
        n_ok += 1
    print(f"  [PASS] Scaled-by-n reciprocity mod 1:      {n_ok} random triples checked")

    # 3. Also double-check the exact proof of Bezout reciprocity in 2 lines!
    # Claim: -inv(s, bc)/bc == -inv(b^2, s)/s - 1/(bc*s) (mod 1)
    # Proof: multiply by bc*s: LHS = -s*inv(s,bc), RHS = -bc*inv(b^2,s) - 1.
    #   mod bc: LHS == -1 (mod bc), RHS == -1 (mod bc).
    #   mod s:  LHS == 0 (mod s), RHS == -b(s-b)*inv(b^2,s) - 1 == -(-b^2)*inv(b^2,s) - 1 == 1 - 1 == 0 (mod s)!
    # Claim: -inv(a, bc)/bc == inv(bc, a)/a - 1/(a*bc) (mod 1)
    # Proof: standard reciprocity: a*inv(a,bc) + bc*inv(bc,a) == 1 (mod a*bc) => -inv(a,bc)/bc == inv(bc,a)/a - 1/(a*bc) (mod 1).
    print("\n=== 3. Exact 2-Line Proof of Bezout Reciprocity ===")
    print("  (i)  a*inv(a,bc) + bc*inv(bc,a) == 1 (mod abc)  =>  -inv(a,bc)/(bc) == inv(bc,a)/a - 1/(abc) (mod 1).")
    print("  (ii) s*inv(s,bc) - bc*inv(b^2,s) == 1 (mod bcs) since bc = b(s-b) == -b^2 (mod s)")
    print("       =>  -inv(s,bc)/(bc) == -inv(b^2,s)/s - 1/(bcs) (mod 1).")
    print("  Adding (i)+(ii) gives the exact Bezout Reciprocity identity mod 1.")


if __name__ == "__main__":
    check_symbolic_identities()
    check_numerical_identities_and_reciprocity(num_triples=5000)
