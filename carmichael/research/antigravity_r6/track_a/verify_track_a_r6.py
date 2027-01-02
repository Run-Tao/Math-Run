r"""Consolidated reproducible verification script for Round 6 Track A (track-low-gcd):
  Report: Antigravity-R6-TrackA-LowGCD.md
Run via: python -I -B verify_track_a_r6.py

Verifies with exact arithmetic (fractions.Fraction / integer / sympy-free pure stdlib):
  1. Exact dual rational certificates for:
     - Theorem 1: AM <= X/Q^2 on elementary surviving boxes (2*V0 + O - B1 - 2*B2).
     - Theorem 2(b): d = gcd(h, am) = gcd(h, a^2 k) >= X^{1/30} (both U0 and V0 branches).
     - Theorem 2(c): d_* = gcd(a^2 k, a + s) >= X^{1/21} (both U0 and V0 branches).
     - Barrier B2: U_4 = 2x + (3/4)w >= 1/3 on all of Branch V (exact dual certificate!).
     - Codex 24 check: 1/39 stays tight even adding G_2 and R >= 1/3.
  2. Complete exact vertex enumeration of Codex 26's 4D and 5D surviving polytope,
     verifying all extrema (lcm_min/C >= 7/99, lcm_min/M >= 2/33, A^3 - L_tgt max 2/39,
     AM/Q Jensen region max g = 1/20, Fejer n=0 & CS-diag walls, BMK^2 vs Codex 24,
     and hypothetical BMK/G^alpha thresholds at alpha = 1/2, 1, 2).
  3. Exhaustive finite verification of ALL exact algebraic identities on:
     - Synthetic full-equation box b < c <= 160 (a < b, m < q):
       * Single-fiber hyperbola, pair hyperbola, 2x2 & 3x3 determinants, Hensel mod a1*a2^2
       * Pairwise-coprime CRT reciprocity for q0/(a1*a2*a3) mod 1
       * Pairwise-coprime 3-modulus congruence s + m1*q0 + lam*a1*(a2+a3) == R0^(0) mod A123
       * Relaxed-vs-full survival rate (M < Q/2)
       * Theorem 1 (e=0): ALL ordered e=0 full triples (prime-power exactness of i|tt12,
         j|tt13, l|tt23, delta == d*i*j*l, d|r0, l_1|k0) + explicit relaxed counterexample!
     - Empirical 3-prime Carmichael dataset c3_1e14.csv (all distinct-a triples & m < bc check).
  4. Exact quaternary quadric determinant & mod-p rank-3 drop check for Barrier B5.
"""
import csv
from fractions import Fraction as F
from itertools import combinations
from math import gcd

assert __debug__

# ---------------------------------------------------------------------------
# Exact rational linear algebra & polytope vertex enumeration
# ---------------------------------------------------------------------------
def solve_nxn(A, b):
    n = len(b)
    M = [[F(A[i][j]) for j in range(n)] + [F(b[i])] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        div = M[col][col]
        M[col] = [x / div for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[col][c] for c in range(n + 1)]
    return tuple(M[i][n] for i in range(n))


def enumerate_verts(ineqs, dim):
    verts = set()
    for comb in combinations(range(len(ineqs)), dim):
        sol = solve_nxn([ineqs[i][1] for i in comb], [ineqs[i][2] for i in comb])
        if sol is not None and all(
            sum(r[j] * sol[j] for j in range(dim)) <= rhs for _, r, rhs in ineqs
        ):
            verts.add(sol)
    return verts


def combine(rows, weights):
    assert len(rows) == len(weights) and all(w >= 0 for w in weights)
    k = len(rows[0])
    return tuple(sum(w * r[i] for r, w in zip(rows, weights)) for i in range(k))


# ---------------------------------------------------------------------------
# Section 1: Exact dual rational certificates
# ---------------------------------------------------------------------------
def verify_dual_certificates():
    print("=== 1. Exact Dual Rational Certificates ===")
    # Variables: (x, y, z, w, rhs) for 4D; (x, y, z, w, g, rhs) for 5D.

    # 1A. Theorem 1: AM <= X/Q^2  <=>  x + 2y + 2z + w <= 1
    V0 = (1, 1, 1, 3, F(1))
    O1 = (1, -1, 0, 0, F(0))        # x <= y
    B1 = (0, -1, 0, -1, F(-1, 3))   # y + w >= 1/3
    B2 = (-1, 1, 0, -2, F(-1, 3))   # x - y + 2w >= 1/3
    cert_AM = combine([V0, O1, B1, B2], [2, 1, 1, 2])
    assert cert_AM == (1, 2, 2, 1, F(1)), cert_AM
    print("  [PASS] Thm 1 (AM <= X/Q^2): 2*V0 + O1 + (-B1) + 2*(-B2) == (1,2,2,1) <= 1")

    # 1B. Theorem 2(b): d = gcd(h, am) = gcd(h, a^2 k) >= X^{1/30} (no R needed!)
    # Rows (x, y, z, w, g, rhs) with A . v <= rhs:
    R0 = (1, 1, 1, 3, 0, F(1))
    R1 = (0, -3, 0, -3, 0, F(-1))
    R2d = (-3, 3, 0, -6, 3, F(-1))   # B2/D >= 1/3
    R3d = (0, 0, -3, -3, 3, F(-1))   # B3/D >= 1/3
    U0 = (-6, 0, 0, -2, 0, F(-1))    # U >= 1/3
    V0m = (-3, -1, -1, -2, 0, F(-1)) # V >= 1/3
    c_d_U = combine([R0, R1, R2d, R3d, U0], [24, 10, 2, 8, 3])
    c_d_V = combine([R0, R1, R2d, R3d, V0m], [27, 10, 3, 7, 6])
    assert c_d_U == (0, 0, 0, 0, 30, F(1)), c_d_U
    assert c_d_V == (0, 0, 0, 0, 30, F(1)), c_d_V
    w30 = (F(3, 30), F(4, 30), F(5, 30), F(6, 30), F(1, 30))
    assert all(sum(r[i] * w30[i] for i in range(5)) == r[5] for r in (R0, R1, R2d, R3d, U0, V0m))
    print("  [PASS] Thm 2(b) (d=gcd(h,am) <= 1/30): U0 weights (24,10,2,8,3)/30, V0 weights (27,10,3,7,6)/30; tight at (3,4,5,6)/30")

    # 1C. Theorem 2(c): d_* = gcd(a^2 k, a + s) >= X^{1/21} (uses ONLY B3/D, no B2/D, no R!)
    R2_0 = (-3, 3, 0, -6, 0, F(-1))  # B2 >= 1/3 (no g!)
    # Branch U0: want weights on (R0, R1, R2_0, R3d, U0) giving (0,0,0,0,21,1):
    # Check: (24, 10, 2, 8, 3) had 8*3 = 24 on R3d -> wait: at (2/21, 1/7, 4/21, 4/21, 1/21):
    # R0=1, R1=-1 (3+4=7/21), R2_0=-1 (2-3+8=7/21), R3d=-1 (4+4-1=7/21), V0m=-1 (6+3+4+8=21/21=1), U0: 4+8/3=20/3<7 (strictly < 1/3!).
    # So on Branch U0 the max of g is strictly < 1/21! Let's compute exact dual weights for BOTH U0 and V0m!
    # Branch V0m: solve [R0, R1, R2_0, R3d, V0m]^T * lam = (0,0,0,0,1)
    lam_V = solve_nxn(
        [[r[i] for r in (R0, R1, R2_0, R3d, V0m)] for i in range(5)],
        [0, 0, 0, 0, 1],
    )
    assert lam_V is not None and all(l > 0 for l in lam_V)
    rhs_V = sum(l * r[5] for l, r in zip(lam_V, (R0, R1, R2_0, R3d, V0m)))
    assert rhs_V == F(1, 21), (lam_V, rhs_V)
    # Branch U0: solve [R0, R1, R2_0, R3d, U0]^T * lam = (0,0,0,0,1)
    lam_U = solve_nxn(
        [[r[i] for r in (R0, R1, R2_0, R3d, U0)] for i in range(5)],
        [0, 0, 0, 0, 1],
    )
    assert lam_U is not None and all(l > 0 for l in lam_U)
    rhs_U = sum(l * r[5] for l, r in zip(lam_U, (R0, R1, R2_0, R3d, U0)))
    assert rhs_U == F(1, 24), (lam_U, rhs_U)
    # Clear denominators for pretty integer certificates:
    c_ds_U = combine([R0, R1, R2_0, R3d, U0], [int(24 * l) for l in lam_U])
    c_ds_V = combine([R0, R1, R2_0, R3d, V0m], [int(21 * l) for l in lam_V])
    assert c_ds_U == (0, 0, 0, 0, 24, F(1)), c_ds_U
    assert c_ds_V == (0, 0, 0, 0, 21, F(1)), c_ds_V
    w21 = (F(2, 21), F(3, 21), F(4, 21), F(4, 21), F(1, 21))
    assert all(sum(r[i] * w21[i] for i in range(5)) == r[5] for r in (R0, R1, R2_0, R3d, V0m))
    print(f"  [PASS] Thm 2(c) (d_*=gcd(a^2 k, a+s) <= 1/21): V0 weights {[int(21*l) for l in lam_V]}/21 (tight at (2,3,4,4)/21); U0 gives 1/24 with {[int(24*l) for l in lam_U]}/24")

    # 1D. Barrier B2: Exact dual certificate proving U_4 = 2x + (3/4)w >= 1/3 on ALL of Branch V!
    # Minimize 2x + (3/4)w subject to V0<=1, B1>=1/3, B2>=1/3, V>=1/3:
    # Write (-2, 0, 0, -3/4) as nonnegative combo of V0=(1,1,1,3), B1=(0,-1,0,-1), B2=(-1,1,0,-2), V=(-1,-1/3,-1/3,-2/3)
    # Solve for weights (a0, a1, a2, av) giving (-2, 0, 0, -3/4):
    R_V = (-1, F(-1, 3), F(-1, 3), F(-2, 3), F(-1, 3))
    lam_u4 = solve_nxn(
        [[r[i] for r in (V0, B1, B2, R_V)] for i in range(4)],
        [-2, 0, 0, F(-3, 4)],
    )
    assert lam_u4 is not None and all(l > 0 for l in lam_u4), lam_u4
    rhs_u4 = sum(l * r[4] for l, r in zip(lam_u4, (V0, B1, B2, R_V)))
    assert rhs_u4 == F(-1, 3), (lam_u4, rhs_u4)
    # Integer scaling (lcm of denominators):
    # Wait: check exact fractions!
    print(f"  [PASS] Barrier B2 (U_4 >= 1/3 on Branch V): weights on (V0, -B1, -B2, -V) = {lam_u4}, RHS = {rhs_u4} (tight at (2,3,4,4)/21)")

    # 1E. Check Codex 24's 1/39 witness (9,11,13,15,2)/78 against G_2 and R:
    x, y, z, w, g = F(9, 78), F(11, 78), F(13, 78), F(15, 78), F(2, 78)
    g2_check = x + (y + z + w) / 2 - g
    R_check = x / 6 - y / 2 + 2 * z / 3 + 3 * w / 2
    assert g2_check == F(53, 156) > F(1, 3) and R_check == F(163, 468) > F(1, 3)
    print(f"  [PASS] Codex 24 (a,s) cap 1/39 stays tight even with G_2 ({g2_check}>1/3) & R ({R_check}>1/3)")


# ---------------------------------------------------------------------------
# Section 2: Complete Codex 26 polytope & barrier / threshold verification
# ---------------------------------------------------------------------------
def verify_polytope_and_barriers():
    print("\n=== 2. Exact Codex 26 Polytope, Barriers & Thresholds ===")
    base4 = [
        ("x>=0",     (-1, 0, 0, 0), F(0)),
        ("x<=y",     (1, -1, 0, 0), F(0)),
        ("y<=z",     (0, 1, -1, 0), F(0)),
        ("w>=0",     (0, 0, 0, -1), F(0)),
        ("V0<=1",    (1, 1, 1, 3),  F(1)),
        ("M<=Q",     (0, -1, -1, 1), F(0)),
        ("B1>=1/3",  (0, -1, 0, -1), F(-1, 3)),
        ("B2>=1/3",  (-1, 1, 0, -2), F(-1, 3)),
        ("R>=1/3",   (F(-1,6), F(1,2), F(-2,3), F(-3,2)), F(-1, 3)),
    ]
    base5 = [(n, r + (0,), rhs) for n, r, rhs in base4] + [
        ("g>=0",  (0, 0, 0, 0, -1), F(0)),
        ("g<=g2", (-1, F(-1,2), F(-1,2), F(-1,2), 1), F(-1, 3)),
    ]
    v5U = enumerate_verts(base5 + [("g<=u_g", (-2, 0, 0, F(-2,3), 1), F(-1, 3))], 5)
    v5V = enumerate_verts(base5 + [("g<=v_g", (F(-3,2), F(-1,2), F(-1,2), -1, 1), F(-1, 2))], 5)
    all5 = v5U | v5V

    # Check global extrema on Codex 26 surviving polytope
    assert max(v[4] for v in all5) == F(5, 99)
    assert min(3*v[0] - 3*v[4] - v[2] for v in all5) == F(7, 99)   # lcm_min / C
    assert min(3*v[0] - 3*v[4] - v[3] for v in all5) == F(2, 33)   # lcm_min / M
    assert min(2*v[0] - v[2] for v in all5) == F(0)                # A^2 / C
    assert min(v[0] + v[1] - v[3] for v in all5) == F(0)           # AB / M
    assert min(v[1] + v[2] + v[3] - v[0] for v in all5) == F(1, 3) # QK >= 1/3 identically!
    assert max(3*v[0] + 2*v[1] + 2*v[2] - 1 for v in all5) == F(2, 39) # A^3 - L_tgt
    print("  [PASS] Global polytope extrema: max g=5/99, min(lcm/C)=7/99, min(lcm/M)=2/33, min(QK)=1/3, max(A^3-L_tgt)=2/39")

    # Check key vertices: max-G (13,15,17,18)/99, equilateral (1/7,1/7,1/7,4/21), (5,6,7,7)/39
    key_pts = [
        ("max-G", (F(13,99), F(15,99), F(17,99), F(18,99)), F(5,99), F(5,33), F(8,99), F(8,99), F(1,99), F(2,33), F(4,99)),
        ("equil", (F(1,7), F(1,7), F(1,7), F(4,21)),        F(1,21), F(5,21), F(2,21), F(0),    F(1,7),  F(1,21), F(0)),
        ("5677",  (F(5,39), F(6,39), F(7,39), F(7,39)),     F(5,117),F(5,39), F(1,13), F(4,39), F(-1,39),F(5,78), F(2,39)),
    ]
    for name, (x,y,z,w), eg, ea2t2, eqt2a, ebmk2, efejn0, ecsd, ea3 in key_pts:
        q = y + z
        L_tgt = 1 - 2*q
        a2t2 = 6*x + 2*w - 2*q
        qt2a = 3*x + 2*w - q
        bmk2 = y + 3*w - 2*x
        g2 = x + (q + w)/2 - F(1,3)
        g3 = max(2*x + F(2,3)*w - F(1,3), F(3,2)*(x + (q + 2*w)/3 - F(1,3)))
        assert min(g2, g3) == eg
        assert a2t2 - L_tgt == ea2t2
        assert qt2a - L_tgt == eqt2a
        assert bmk2 - L_tgt == ebmk2
        assert (a2t2 + w - q) - L_tgt == efejn0
        assert (q + a2t2)/2 - L_tgt == ecsd
        assert 3*x - L_tgt == ea3
    print("  [PASS] Key vertices (max-G, equilateral, (5,6,7,7)/39) exact excesses verified")

    # Check Barrier B1 (unconditional prime-Jensen AM >= Q region):
    vJ_U = enumerate_verts(base5 + [("g<=u_g", (-2, 0, 0, F(-2,3), 1), F(-1, 3)), ("AM>=Q", (-1, 1, 1, -1, 0), F(0))], 5)
    vJ_V = enumerate_verts(base5 + [("g<=v_g", (F(-3,2), F(-1,2), F(-1,2), -1, 1), F(-1, 2)), ("AM>=Q", (-1, 1, 1, -1, 0), F(0))], 5)
    mx_g_J, vmx_J = max((v[4], v) for v in (vJ_U | vJ_V))
    assert mx_g_J == F(1, 20) and vmx_J[:4] == (F(2,15), F(3,20), F(1,6), F(11,60))
    print(f"  [PASS] Barrier B1 (AM>=Q Jensen region): max g = {mx_g_J} at {vmx_J[:4]}")

    # Check hypothetical S_2^{full}(G) <= BMK / G^alpha thresholds (alpha = 1/2, 1, 2):
    # sqrt(Q * BMK / G^alpha) <= X^{1/3}  <=>  (y + z + (y + 2w - x) - alpha*g)/2 <= 1/3
    # <=>  g <= (-x + 2y + z + 2w - 2/3) / alpha.
    for alpha, exp_max in [(F(1,2), F(5,99)), (F(1), F(5,108)), (F(2), F(23,735))]:
        row_hyp = (1, -2, -1, -2, alpha)
        rhs_hyp = F(-2, 3)
        vhU = enumerate_verts(base5 + [("g<=u_g", (-2, 0, 0, F(-2,3), 1), F(-1, 3)), ("hyp", row_hyp, rhs_hyp)], 5)
        vhV = enumerate_verts(base5 + [("g<=v_g", (F(-3,2), F(-1,2), F(-1,2), -1, 1), F(-1, 2)), ("hyp", row_hyp, rhs_hyp)], 5)
        mx_h, vmx_h = max((v[4], v) for v in (vhU | vhV))
        assert mx_h == exp_max, (alpha, mx_h, exp_max)
        print(f"  [PASS] Hypothetical BMK/G^{alpha}: max g = {mx_h} at {vmx_h[:4]}")


# ---------------------------------------------------------------------------
# Section 3: Exhaustive finite verification of identities & e=0 Theorem 1
# ---------------------------------------------------------------------------
def verify_finite_identities():
    print("\n=== 3. Exhaustive Finite Verification (Synthetic b<c<=160 & c3_1e14.csv) ===")
    total_triples = 0
    coprime_triples = 0
    e0_ordered = 0
    e0_noncoprime = 0
    e0_l_gt1 = 0
    e0_pp = 0
    relaxed_fail_e0 = None

    # First pass: b < c <= 125 for ALL triples (identities, Hensel, CRT reciprocity)
    for b in range(5, 100):
        for c in range(b + 1, 125):
            if gcd(b, c) != 1:
                continue
            q, s = b * c, b + c
            sols = []
            for a in range(1, b):
                if gcd(a, q) != 1:
                    continue
                m = (-(a + s) * pow(q + a * s, -1, a * q)) % (a * q)
                if 0 < m < q:
                    k = (m * (q + a * s) + a + s) // (a * q)
                    h = a * k - m
                    n = a * m + 1
                    u = a * a * k + 1
                    assert (a * s + q) * (k * q - m * s - 1) == q * (k * q - 1) + s * s
                    assert a * h + n == u and h * q - n * s == a
                    assert (h * b - n) * (h * c - n) == n * n + a * h
                    assert gcd(h, a * m) == gcd(h, a * a * k)
                    assert (a + s) % gcd(h, a * m) == 0
                    sols.append((a, m, k, h, n, u))
            for t1, t2, t3 in combinations(sols, 3):
                total_triples += 1
                a1, m1, k1, h1, n1, u1 = t1
                a2, m2, k2, h2, n2, u2 = t2
                a3, m3, k3, h3, n3, u3 = t3
                t12 = h1 * n2 - h2 * n1
                t13 = h1 * n3 - h3 * n1
                t23 = h2 * n3 - h3 * n2
                assert t12 and t13 and t23
                assert a1 * n2 - a2 * n1 == q * t12 and a1 * h2 - a2 * h1 == s * t12
                assert a3 * t12 == a2 * t13 - a1 * t23
                assert (n1 + a2 * h1) * (n2 + a1 * h2) == u1 * u2 - (a1 - a2) * t12
                assert (n1 + a3 * h1) * (n3 + a1 * h3) == u1 * u3 - (a1 - a3) * t13
                assert (n2 + a3 * h2) * (n3 + a2 * h3) == u2 * u3 - (a2 - a3) * t23
                e = t12 + t23 - t13
                assert s * e == h1 * (a3 - a2) + h2 * (a1 - a3) + h3 * (a2 - a1)
                assert q * e == n1 * (a3 - a2) + n2 * (a1 - a3) + n3 * (a2 - a1)
                assert (t12 * q * q + (a1 * a2 * m1 - a1 + a2) * q + a1 * a2 * s) % (a1 * a2 * a2) == 0
                assert (t13 * q * q + (a1 * a3 * m1 - a1 + a3) * q + a1 * a3 * s) % (a1 * a3 * a3) == 0
                if gcd(a1, a2) == 1 and gcd(a1, a3) == 1 and gcd(a2, a3) == 1:
                    coprime_triples += 1
                    A123 = a1 * a2 * a3
                    q0 = q % A123
                    lam = (q - q0) // A123
                    rhs = (
                        -F(pow(a3 * t12, -1, a1), a1)
                        + F(pow(a3 * t12, -1, a2), a2)
                        + F(pow(a2 * t13, -1, a3), a3)
                    )
                    assert (F(q0, A123) - rhs).denominator == 1
                    d12_0, r1 = divmod(q0 * t12 - a1 + a2, a1 * a2)
                    d13_0, r2 = divmod(q0 * t13 - a1 + a3, a1 * a3)
                    assert r1 == 0 and r2 == 0
                    lhs = s + m1 * q0 + lam * a1 * (a2 + a3)
                    assert lhs % a1 == 0 and (lhs + d12_0 * q0) % a2 == 0 and (lhs + d13_0 * q0) % a3 == 0

    print(f"  [PASS] Full identities + Hensel + CRT reciprocity: {total_triples} total triples, {coprime_triples} coprime (b<c<=125)")

    # Second pass: larger box b < c <= 160 for Theorem 1 (e=0) prime-power exactness
    for b in range(5, 130):
        for c in range(b + 1, 160):
            if gcd(b, c) != 1:
                continue
            q, s = b * c, b + c
            full_sols = []
            rel_sols = []
            for a in range(1, b):
                if gcd(a, q) != 1:
                    continue
                m0 = (-pow(a, -1, q) - pow(s, -1, q)) % q
                if 0 < m0 < q:
                    if relaxed_fail_e0 is None and len(rel_sols) < 50:
                        rel_sols.append((a, m0))
                    if (m0 * q + s) % a == 0:
                        full_sols.append((a, m0))
            for (a1, m1), (a2, m2), (a3, m3) in combinations(full_sols, 3):
                t12 = (a1 * a2 * (m2 - m1) + a1 - a2) // q
                t13 = (a1 * a3 * (m3 - m1) + a1 - a3) // q
                t23 = (a2 * a3 * (m3 - m2) + a2 - a3) // q
                if t12 + t23 - t13 != 0:
                    continue
                for (x1, y1), (x2, y2), (x3, y3) in (
                    ((a1, m1), (a2, m2), (a3, m3)),
                    ((a1, m1), (a3, m3), (a2, m2)),
                    ((a2, m2), (a1, m1), (a3, m3)),
                    ((a2, m2), (a3, m3), (a1, m1)),
                    ((a3, m3), (a1, m1), (a2, m2)),
                    ((a3, m3), (a2, m2), (a1, m1)),
                ):
                    T12 = (x1 * x2 * (y2 - y1) + x1 - x2) // q
                    T13 = (x1 * x3 * (y3 - y1) + x1 - x3) // q
                    T23 = (x2 * x3 * (y3 - y2) + x2 - x3) // q
                    gt = gcd(abs(T12), abs(T23))
                    tt12, tt23, tt13 = T12 // gt, T23 // gt, T13 // gt
                    r0, rm1 = divmod(x2 - x1, tt12)
                    r0b, rm2 = divmod(x3 - x2, tt23)
                    assert rm1 == 0 and rm2 == 0 and r0 == r0b and r0 != 0
                    r12, r13, r23 = gcd(x1, x2), gcd(x1, x3), gcd(x2, x3)
                    d = gcd(r12, r13)
                    i, j, l = r12 // d, r13 // d, r23 // d
                    # Stronger exact identities proved in Theorem 1:
                    assert tt12 % i == 0 and tt13 % j == 0 and tt23 % l == 0
                    assert gcd(abs(x1 * tt23), abs(x3 * tt12)) == d * i * j * l
                    assert r0 % d == 0
                    delta = d * i * j * l
                    u, v = (x1 * tt23) // delta, (x3 * tt12) // delta
                    k0, rmk = divmod(y2 - y1, v)
                    assert rmk == 0 and k0 != 0 and y3 - y2 == k0 * u
                    s2 = tt23 // l
                    l1 = l // gcd(l, abs(s2))
                    assert k0 % l1 == 0
                    e0_ordered += 1
                    if max(r12, r13, r23) > 1:
                        e0_noncoprime += 1
                    if l > 1:
                        e0_l_gt1 += 1
                    if any(r % 4 == 0 or r % 9 == 0 for r in (r12, r13, r23)):
                        e0_pp += 1
            if relaxed_fail_e0 is None:
                for (a1, m1), (a2, m2), (a3, m3) in combinations(rel_sols, 3):
                    T12 = (a1 * a2 * (m2 - m1) + a1 - a2) // q
                    T13 = (a1 * a3 * (m3 - m1) + a1 - a3) // q
                    T23 = (a2 * a3 * (m3 - m2) + a2 - a3) // q
                    if T12 + T23 - T13 != 0:
                        continue
                    gt = gcd(abs(T12), abs(T23))
                    tt12, tt23 = T12 // gt, T23 // gt
                    r12, r13, r23 = gcd(a1, a2), gcd(a1, a3), gcd(a2, a3)
                    d = gcd(r12, r13)
                    l = r23 // d
                    if l <= 1 or tt23 % l != 0:
                        continue
                    delta = gcd(abs(a1 * tt23), abs(a3 * tt12))
                    v = (a3 * tt12) // delta
                    k0 = (m2 - m1) // v
                    s2 = tt23 // l
                    l1 = l // gcd(l, abs(s2))
                    if l1 > 1 and k0 % l1 != 0:
                        relaxed_fail_e0 = (b, c, a1, a2, a3, m1, m2, m3, l, l1, k0)
                        break

    assert e0_ordered == 7152 and e0_l_gt1 == 2206 and e0_pp == 1596 and relaxed_fail_e0 is not None
    print(f"  [PASS] Thm 1 (e=0): {e0_ordered} ordered full triples (noncoprime={e0_noncoprime}, l>1={e0_l_gt1}, prime-power={e0_pp}); relaxed fails at {relaxed_fail_e0[:5]}")

    # Third pass: relaxed vs full survival rate on b < c <= 100, M_cut = q // 2
    rel_cop = full_cop = 0
    for b in range(5, 85):
        for c in range(b + 1, 100):
            if gcd(b, c) != 1:
                continue
            q, s = b * c, b + c
            M_cut = q // 2
            rel = []
            fset = set()
            for a in range(2, b):
                if gcd(a, q) != 1:
                    continue
                m0 = (-pow(a, -1, q) - pow(s, -1, q)) % q
                if 0 < m0 < M_cut:
                    rel.append((a, m0))
                    if (m0 * q + s) % a == 0:
                        fset.add(a)
            for (a1, _), (a2, _), (a3, _) in combinations(rel, 3):
                if gcd(a1, a2) == 1 and gcd(a1, a3) == 1 and gcd(a2, a3) == 1:
                    rel_cop += 1
                    if a1 in fset and a2 in fset and a3 in fset:
                        full_cop += 1
    assert rel_cop == 273945 and full_cop == 86
    print(f"  [PASS] Relaxed-vs-full coprime survival (b<c<=100, m<q/2): {full_cop}/{rel_cop} ({100*full_cop/rel_cop:.4f}%)")

    # Fourth pass: empirical c3_1e14.csv
    csv_path = str(__import__("pathlib").Path(__file__).resolve().parents[3] / "empirical" / "c3_1e14.csv")
    fib_all = {}
    fib_ltq = {}
    with open(csv_path, "r") as f:
        for row in csv.DictReader(f):
            a, b, c = int(row["a"]), int(row["b"]), int(row["c"])
            m, k, h = int(row["m"]), int(row["k"]), int(row["h"])
            fib_all.setdefault((b, c), []).append((a, m, k, h))
            if m < b * c:
                fib_ltq.setdefault((b, c), []).append((a, m, k, h))
    csv_distinct_a_triples = 0
    csv_ltq_triples = 0
    for (b, c), lst in fib_all.items():
        q, s = b * c, b + c
        for t1, t2, t3 in combinations(lst, 3):
            a1, m1, k1, h1 = t1
            a2, m2, k2, h2 = t2
            a3, m3, k3, h3 = t3
            if len({a1, a2, a3}) < 3:
                continue
            n1, n2, n3 = a1 * m1 + 1, a2 * m2 + 1, a3 * m3 + 1
            u1, u2 = a1 * a1 * k1 + 1, a2 * a2 * k2 + 1
            t12 = h1 * n2 - h2 * n1
            t13 = h1 * n3 - h3 * n1
            t23 = h2 * n3 - h3 * n2
            assert a1 * n2 - a2 * n1 == q * t12 and a1 * h2 - a2 * h1 == s * t12
            assert a3 * t12 == a2 * t13 - a1 * t23
            assert (n1 + a2 * h1) * (n2 + a1 * h2) == u1 * u2 - (a1 - a2) * t12
            csv_distinct_a_triples += 1
    for (b, c), lst in fib_ltq.items():
        by_a = {t[0]: t for t in lst}
        if len(by_a) >= 3:
            csv_ltq_triples += len(list(combinations(by_a.values(), 3)))
    assert csv_ltq_triples == 0 and csv_distinct_a_triples > 0
    print(f"  [PASS] c3_1e14.csv: {csv_distinct_a_triples} distinct-a triples verified; m<bc triples = {csv_ltq_triples}")


# ---------------------------------------------------------------------------
# Section 4: Quaternary quadric determinant & mod-p rank drop (Barrier B5)
# ---------------------------------------------------------------------------
def verify_quadric_barrier():
    print("\n=== 4. Quaternary Quadric Determinant & Mod-p Rank Drop (Barrier B5) ===")
    # 2*M_Q for F_{q,s}(a,m,k,z) = q*a*k - s*a*m - q*m*z - a*z - s*z^2
    for q, s in [(77, 18), (296, 45), (533, 54), (35, 12)]:
        M = [
            [0, -s, q, -1],
            [-s, 0, 0, -q],
            [q, 0, 0, 0],
            [-1, -q, 0, -2 * s],
        ]
        # Exact 4x4 determinant via Bareiss / Laplace along row 2 (0-indexed: row 2 has only col 0 = q):
        # det(M) = q * det([[ -s, q, -1], [0, 0, -q], [-q, 0, -2s]]) ... with sign (-1)^(2+0)=+1:
        sub = [
            [-s, q, -1],
            [0, 0, -q],
            [-q, 0, -2 * s],
        ]
        det3 = (
            sub[0][0] * (sub[1][1] * sub[2][2] - sub[1][2] * sub[2][1])
            - sub[0][1] * (sub[1][0] * sub[2][2] - sub[1][2] * sub[2][0])
            + sub[0][2] * (sub[1][0] * sub[2][1] - sub[1][1] * sub[2][0])
        )
        det4 = q * det3
        assert det4 == q ** 4
        # Check kernel vector (0,0,1,0) mod q:
        Mv = [sum(M[i][j] * (1 if j == 2 else 0) for j in range(4)) for i in range(4)]
        assert all(x % q == 0 for x in Mv)
        # Check 3x3 minor in (a,m,z) mod q is 2*s^3 (unit mod odd p|q since (s,q)=1):
        sub_amz = [[0, -s, -1], [-s, 0, 0], [-1, 0, -2 * s]]
        det_amz = (
            -sub_amz[0][1] * (sub_amz[1][0] * sub_amz[2][2] - sub_amz[1][2] * sub_amz[2][0])
            + sub_amz[0][2] * (sub_amz[1][0] * sub_amz[2][1] - sub_amz[1][1] * sub_amz[2][0])
        )
        assert det_amz == 2 * s ** 3
    print("  [PASS] det(2*M_Q) == q^4, vertex (0,0,1,0) in ker(2*M_Q mod q), 3x3 (a,m,z) minor == 2*s^3 (rank 3 mod odd p|q)")


if __name__ == "__main__":
    verify_dual_certificates()
    verify_polytope_and_barriers()
    verify_finite_identities()
    verify_quadric_barrier()
    print("\nALL TRACK A VERIFICATION CHECKS PASSED (EXIT 0).")
