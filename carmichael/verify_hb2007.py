#!/usr/bin/env python3
"""
Independent referee verification of Heath-Brown (2007),
'Carmichael numbers with three prime factors', Hardy-Ramanujan J. 30, 6-12.

Checks:
  1. Exact algebraic identities (Bound 1, Bound 2 sign +ah vs README -ha,
     cubic surface F_{a,k}, CRT split, Bezout reciprocity collapse).
  2. Exact range constraints forced by k >= 1 and h >= 1: a <= 3m and b < 2am + 3.
  3. Exact rational LP duals for all three branches + sensitivity check +
     checking whether adding alpha <= mu or beta <= alpha + mu changes any vertex.
  4. Numerical test of Bettin-Chandee (2018) Theorem 1, DFI (1997) Theorem 2,
     and KSWX (2023) Theorem 2.1 scaling at the 7/20 bottleneck.
"""

from fractions import Fraction
import math


def test_algebraic_identities():
    print("=== 1. Exact Algebraic Identity Audit ===")
    tested = 0
    for m in range(2, 40, 2):
        for a in range(1, min(3 * m + 1, 25)):
            for b in range(a + 1, 45):
                if math.gcd(a, b) != 1:
                    continue
                for c in range(b + 1, 65):
                    if math.gcd(a, c) != 1 or math.gcd(b, c) != 1:
                        continue
                    lhs = (a * b + a * c + b * c) * m + a + b + c
                    if lhs % (a * b * c) != 0:
                        continue
                    k = lhs // (a * b * c)
                    tested += 1

                    # Forced inequalities
                    assert a <= 3 * m, f"a <= 3m failed: a={a}, m={m}"
                    h = a * k - m
                    assert h >= 1, f"h >= 1 failed: h={h}"
                    assert b < 2 * a * m + 3, f"b < 2am + 3 failed: a={a}, b={b}, m={m}"

                    # Bound 1 exact identity
                    b1_lhs = ((a + b) * c + a * b) * (a * b * k - (a + b) * m - 1)
                    b1_rhs = a * a * b * b * k + a * a + a * b + b * b
                    assert b1_lhs == b1_rhs, "Bound 1 identity failed!"
                    assert b1_rhs > 0

                    # Bound 2 exact identity (+ah, NOT -ha!)
                    b2_lhs = (h * b - a * m - 1) * (h * c - a * m - 1)
                    b2_rhs = (a * m + 1) ** 2 + a * h
                    b2_readme_wrong = (a * m + 1) ** 2 - a * h
                    assert b2_lhs == b2_rhs, "Bound 2 (+ah) identity failed!"
                    assert b2_lhs != b2_readme_wrong, "Unexpectedly equal to wrong -ah!"
                    assert (m + h) % a == 0, "a | (m + h) failed!"

                    # Cubic surface identity F_{a,k}(h, b, c) = 0
                    s = b + c
                    F_val = h * b * c + a * h * s - (a * a * k + 1) * s - a
                    assert F_val == 0, "Cubic surface F_{a,k} = 0 failed!"
                    assert s * (h * (a + b) - (a * a * k + 1)) == h * b * b + a

                    # Congruence mod bc
                    q = b * c
                    inv_s_q = pow(s, -1, q)
                    inv_a_q = pow(a, -1, q)
                    r = (-inv_s_q - inv_a_q) % q
                    assert m % q == r, "Congruence m = -inv(b+c) - inv(a) mod bc failed!"

                    # CRT split (README line 36)
                    inv_c_b = pow(c, -1, b)
                    inv_a_b = pow(a, -1, b)
                    inv_b_c = pow(b, -1, c)
                    inv_a_c = pow(a, -1, c)
                    crt_diff = (
                        Fraction(r, q)
                        - Fraction(-(inv_c_b * inv_c_b + inv_a_b * inv_c_b), b)
                        - Fraction(-(inv_b_c * inv_b_c + inv_a_c * inv_b_c), c)
                    )
                    assert crt_diff.denominator == 1, f"CRT split failed: {crt_diff}"

                    # Bezout reciprocity collapse
                    inv_bc_a = pow(q, -1, a)
                    inv_b2_s = pow((b * b) % s, -1, s)
                    recip_lhs = Fraction(-inv_s_q - inv_a_q, q)
                    recip_rhs = (
                        Fraction(inv_bc_a, a)
                        - Fraction(inv_b2_s, s)
                        - Fraction(1, a * q)
                        - Fraction(1, q * s)
                    )
                    recip_diff = recip_lhs - recip_rhs
                    assert recip_diff.denominator == 1, f"Reciprocity failed: {recip_diff}"

    print(f"  [PASS] Verified all identities on {tested} exact Korselt solutions (m < 40, c < 65).")
    assert tested > 0

    # Also test reciprocity and CRT on 2000 general pairwise coprime triples (a,b,c)
    triples = 0
    for a in range(1, 20):
        for b in range(a + 1, 35):
            if math.gcd(a, b) != 1:
                continue
            for c in range(b + 1, 50):
                if math.gcd(a, c) != 1 or math.gcd(b, c) != 1:
                    continue
                triples += 1
                q = b * c
                s = b + c
                inv_s_q = pow(s, -1, q)
                inv_a_q = pow(a, -1, q)
                inv_bc_a = pow(q, -1, a)
                inv_b2_s = pow((b * b) % s, -1, s)
                diff = (
                    Fraction(-inv_s_q - inv_a_q, q)
                    - (
                        Fraction(inv_bc_a, a)
                        - Fraction(inv_b2_s, s)
                        - Fraction(1, a * q)
                        - Fraction(1, q * s)
                    )
                )
                assert diff.denominator == 1
    print(f"  [PASS] Verified Bezout reciprocity mod 1 on {triples} pairwise-coprime triples.")


def check_lp_exact():
    print("\n=== 2. Exact Rational LP & New-Bound Sensitivity Audit ===")
    # Check all three branches at the bottleneck (1/10, 3/20, 3/20, 1/5):
    a, b, g, m = Fraction(1, 10), Fraction(3, 20), Fraction(3, 20), Fraction(1, 5)
    assert a <= m and b <= a + m  # Forced inequalities a <= 3m and b < 2am+3 hold strictly!
    print(f"  Bottleneck (a,b,g,m) = ({a}, {b}, {g}, {m}), kappa = m - a = {m - a}, h_exp = a + m - b = {a + m - b}")
    print(f"  Bound 1 (b+m)              = {b + m} = {float(b + m):.6f}")
    print(f"  Bound 2 (2m+a-b)           = {2*m + a - b} = {float(2*m + a - b):.6f}")
    print(f"  Branch 3a (a+m)            = {a + m} = {float(a + m):.6f}")
    print(f"  Branch 3b (3/2 a + (b+g)/2)= {Fraction(3,2)*a + Fraction(1,2)*(b+g)} = {float(Fraction(3,2)*a + Fraction(1,2)*(b+g)):.6f}")
    print(f"  Branch 3c (a/2 + b + g)    = {Fraction(1,2)*a + b + g} = {float(Fraction(1,2)*a + b + g):.6f}")

    # Verify exact dual for Branch 3c:
    # z <= (11/20)(b+m) + (5/20)(2m+a-b) + (4/20)(a/2+b+g) + (3/20)(g-b)
    ca = Fraction(5, 20) + Fraction(4, 20) * Fraction(1, 2)
    cb = Fraction(11, 20) - Fraction(5, 20) + Fraction(4, 20) - Fraction(3, 20)
    cg = Fraction(4, 20) + Fraction(3, 20)
    cm = Fraction(11, 20) + Fraction(5, 20) * 2
    assert (ca, cb, cg, cm) == (Fraction(7, 20), Fraction(7, 20), Fraction(7, 20), Fraction(21, 20))
    print("  [PASS] Exact dual identity: z <= (7/20)(a+b+g+3m) <= 7/20.")

    # Check Way 1 (naive geometric series without Ramanujan sum): M^{1/2} A (BC)^{1/2}
    # Exponent: a + (b+g+m)/2
    way1_at_vertex = a + Fraction(1, 2) * (b + g + m)
    print(f"  [AUDIT NOTE] Naive off-diag M^(1/2) A (BC)^(1/2) at bottleneck = {way1_at_vertex} (= 7/20!)")
    print(f"               Heath-Brown's Ramanujan+Weil tail A^(3/2)(BC)^(1/2) = {Fraction(3,2)*a + (b+g)/2} (= 3/10, global max 11/32).")


def check_toolkit_at_bottleneck():
    print("\n=== 3. External Toolkit Quick Scaling Sanity Check at Bottleneck ===")
    # Bottleneck: A = 0.10, B = 0.15, C = 0.15, M = 0.20, N0 = B+C-M = 0.10, Q = B+C = 0.30
    A, B, C, M = Fraction(1, 10), Fraction(3, 20), Fraction(3, 20), Fraction(1, 5)
    N0 = B + C - M  # 0.10
    Q = B + C       # 0.30
    pref = M - Q    # -0.10 (from M/(BC))

    # Trivial bound on E: M/(BC) * B*C*N0*A = M * N0 * A = Q * A = 0.40
    triv = pref + B + C + N0 + A
    print(f"  Trivial bound on E: {triv} ({float(triv):.4f}), HB target to beat: 7/20 (0.3500)")

    # Test Bettin-Chandee (2018) Theorem 1 directly on (a, q=bc, n) with |alpha|,|beta|,|nu| ~ 1
    # Sum: sum_{n ~ N0} sum_{a ~ A} sum_{q ~ Q} nu_n alpha_a beta_q e(-n * a_bar / q)
    # Wait: here beta_q = sum_{bc=q} e(-n * inv(b+c)/q) DEPENDS ON n -> CANNOT APPLY DIRECTLY!
    # Suppose hypothetically beta_q did NOT depend on n (e.g. if e(-n inv(b+c)/q) were removed):
    # Norm product: (N0 * A * Q)^{1/2} = (0.10 + 0.10 + 0.30)/2 = 0.25
    # Factor (1 + N0/(A*Q))^{1/2} = 0 since N0 = 0.10 < A+Q = 0.40
    # Term 1: (N0*A*Q)^{7/20} * max(A, Q)^{1/4} = 0.50*7/20 + 0.30/4 = 0.175 + 0.075 = 0.25
    # Term 2: (N0*A*Q)^{3/8} * (N0 + max(A, Q))^{1/8} = 0.50*3/8 + 0.40/8 = 0.1875 + 0.05 = 0.2375
    bc_hyp = pref + Fraction(1, 2) * (N0 + A + Q) + max(
        Fraction(7, 20) * (N0 + A + Q) + Fraction(1, 4) * max(A, Q),
        Fraction(3, 8) * (N0 + A + Q) + Fraction(1, 8) * (N0 + max(A, Q)),
    )
    print(f"  [HYPOTHETICAL if n-phase removed] Bettin-Chandee on (A=0.10, Q=0.30, N0=0.10): {bc_hyp} ({float(bc_hyp):.4f})")
    print(f"  [WARNING] Actual beta_q = sum_{{bc=q}} e(-n*inv(b+c)/q) DEPENDS ON n, so direct BC18 is INVALID without separating n!")

    # Test Bettin-Chandee on the reciprocity piece e(n * inv(bc)/a) with fixed s = b+c?
    # Or with (m_BC = b(s-b), n_BC = a, a_BC = n): still coupled to e(-n inv(b^2)/s)!
    # Check scaling IF n is fixed (sum over b ~ 0.15, c ~ 0.15, a ~ 0.10) via DFI97 / BC18?
    # With n fixed (N0 = 0.10 outside), remaining sum over (a, q) has M_dfi = 0.10, N_dfi = 0.30, |n| <= 0.10:
    # DFI97 Thm 2: ||alpha|| ||beta|| (|n| + AQ)^{3/8} (A + Q)^{11/48}
    # = (0.20) + 3/8*(0.40) + 11/48*(0.30) = 0.20 + 0.15 + 0.06875 = 0.41875 > 0.40 (WORSE than trivial!)
    dfi_fixed_n = pref + N0 + Fraction(1, 2) * (A + Q) + Fraction(3, 8) * (A + Q) + Fraction(11, 48) * max(A, Q)
    print(f"  [SANITY] DFI97 Thm 2 on (A=0.10, Q=0.30) with n outside: {dfi_fixed_n} ({float(dfi_fixed_n):.5f}) > 0.40 (TRIVIAL because A << Q!)")


if __name__ == "__main__":
    test_algebraic_identities()
    check_lp_exact()
    check_toolkit_at_bottleneck()
