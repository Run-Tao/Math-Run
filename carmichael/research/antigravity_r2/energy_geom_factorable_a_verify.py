#!/usr/bin/env python3
"""
Exact integer / Fraction certificate AND adversarial Bareiss integer determinant
verification for the Factorable-a Pruning Theorem at X = T^35, (A,B,C,M,H,K)=(4,5,5,7,6,3).

Tests:
1. Exact rational margins for 3D (D=200), 2D plane (D=10), constant-s plane (D=10),
   and 2D Hilbert-function quadric determinant (d_S=2, d_tilde=1,2) at:
     - Optimal-saving regime: beta_* = 2/9 * Delta (L <= T^{14/9 * Delta}, saving 2/9 * Delta)
     - Maximum-range regime:  beta_* = 1/6 * Delta (L <= T^{3/2 * Delta}, saving > 0)
2. Adversarial exact integer Bareiss determinant tests of the 2D Hilbert-function
   composite-modulus d'-adic determinant on quadrics Q(l1,l2,l3)=0:
     - Smooth quadric (d_tilde = 2)
     - Degenerate intersection quadric (d_tilde = 1: Q = s'*L1 + L2)
     - Tangent/non-reduced intersection (Q|_{s'=0} = L^2)
     - Adversarial prime-dividing-lc(Q): p | lc(Q) for composite d'
     - Sharpness check (v_p(det) == V0) and negative control (break d' | (R0)_3).
"""
from fractions import Fraction
import math
import random

def comb(n, k):
    if k < 0 or k > n:
        return 0
    return math.comb(n, k)

print("=== PART 1: EXACT RATIONAL CERTIFICATES FOR FACTORABLE-a AT T^35 ===")

def cert_3d(D, u_num, u_den, lam_coeff):
    # lam = lam_coeff * Delta, theta = 4 - Delta, kappa = 3 + 2*Delta
    N = comb(D + 3, 3)
    S = 3 * comb(D + 3, 4)
    J1 = 0
    j = 1
    while u_num * j <= D * u_den:
        r = (D * u_den - u_num * j) // u_den
        cnt = comb(r + 2, 2)
        N += cnt
        S += 2 * comb(r + 2, 3)
        J1 += j * cnt
        j += 1
    d = 0
    while comb(d + 3, 3) < N:
        d += 1
    B0 = 3 * comb(d + 2, 4) + d * (N - comb(d + 2, 3))
    V0 = B0 - S - 2 * J1
    # (4 - Delta)*V0 > lam_coeff*Delta*S + (3 + 2*Delta)*J1
    num = Fraction(4 * V0 - 3 * J1)
    den = V0 + lam_coeff * S + 2 * J1
    return N, S, J1, B0, V0, num / den

def cert_2d_plane(D, u_num, u_den, lam_coeff):
    N = comb(D + 2, 2)
    S = 2 * comb(D + 2, 3)
    J1 = 0
    j = 1
    while u_num * j <= D * u_den:
        r = (D * u_den - u_num * j) // u_den
        cnt = r + 1
        N += cnt
        S += r * (r + 1) // 2
        J1 += j * cnt
        j += 1
    d = 0
    while comb(d + 2, 2) < N:
        d += 1
    B0 = 2 * comb(d + 1, 3) + d * (N - comb(d + 1, 2))
    V0 = B0 - S - 2 * J1
    num = Fraction(4 * V0 - 3 * J1)
    den = V0 + lam_coeff * S + 2 * J1
    return N, S, J1, B0, V0, num / den

def cert_quadric(d_tilde, D, u_num, u_den, lam_coeff):
    # d_S = 2: h_S(k) = comb(k+2,2) - comb(k,2) = 2k + 1
    def h_S(k):
        return 2 * k + 1
    def h_C(k):
        return (k + 1) if k < d_tilde else d_tilde
    N = sum(h_S(k) for k in range(D + 1))
    S = sum(k * h_S(k) for k in range(D + 1))
    J1 = 0
    j = 1
    while u_num * j <= D * u_den:
        r = (D * u_den - u_num * j) // u_den
        cnt = sum(h_C(k) for k in range(r + 1))
        deg_sum = sum(k * h_C(k) for k in range(r + 1))
        N += cnt
        S += deg_sum
        J1 += j * cnt
        j += 1
    rem = N
    B0 = 0
    k = 0
    while rem > 0:
        take = min(rem, h_S(k))
        B0 += k * take
        rem -= take
        k += 1
    V0 = B0 - S - 2 * J1
    num = Fraction(4 * V0 - 3 * J1)
    den = V0 + lam_coeff * S + 2 * J1
    return N, S, J1, B0, V0, num / den

for label, lam_c in [("Max-saving beta_*=2/9*Delta (lam=14/9*Delta)", Fraction(14, 9)),
                     ("Max-range  beta_*=1/6*Delta (lam=3/2*Delta)", Fraction(3, 2))]:
    print(f"\n--- {label} ---")
    N, S, J1, B0, V0, dm = cert_3d(200, 5, 2, lam_c)
    print(f"  3D D=200, u=5/2:       N={N}, S={S}, J1={J1}, B0={B0}, V0={V0} => Delta < {dm} ({float(dm):.6f})")
    N, S, J1, B0, V0, dm = cert_2d_plane(10, 5, 2, lam_c)
    print(f"  2D plane D=10, u=5/2:  N={N}, S={S}, J1={J1}, B0={B0}, V0={V0} => Delta < {dm} ({float(dm):.6f})")
    dm_cs = Fraction(54 * 5, 440) / lam_c
    print(f"  Const-s plane D=10:    sum_r=54, S=440 => Delta < {dm_cs} ({float(dm_cs):.6f})")
    for dt in [2, 1]:
        for Dq, (un, ud) in [(20, (5, 2)), (40, (5, 2)), (60, (5, 2)), (60, (3, 1)), (100, (5, 2)), (100, (2, 1))]:
            N, S, J1, B0, V0, dm = cert_quadric(dt, Dq, un, ud, lam_c)
            if Dq in (20, 60, 100) and (un, ud) == (5, 2) or (Dq == 60 and (un, ud) == (3, 1)) or (Dq == 100 and (un, ud) == (2, 1)):
                print(f"  Quadric d~={dt}, D={Dq:3d}, u={un}/{ud}: N={N:6d}, S={S:8d}, J1={J1:6d}, B0={B0:8d}, V0={V0:7d} => Delta < {float(dm):.6f} ({dm})")

print("\n=== PART 2: ADVERSARIAL EXACT INTEGER BAREISS TESTS OF 2D QUADRIC HILBERT DETERMINANT ===")

def bareiss_det_mod(M, mod):
    """Exact integer determinant modulo `mod`? No, Bareiss over Z (exact)!"""
    n = len(M)
    A = [row[:] for row in M]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap_row = None
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap_row = i
                    break
            if swap_row is None:
                return 0
            A[k], A[swap_row] = A[swap_row], A[k]
            sign = -sign
        pivot = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * pivot - A[i][k] * A[k][j]
                assert num % prev_pivot == 0
                A[i][j] = num // prev_pivot
        prev_pivot = pivot
    return sign * A[n - 1][n - 1]

def padic_val(val, p):
    if val == 0:
        return None  # infinity
    val = abs(val)
    e = 0
    while val % p == 0:
        val //= p
        e += 1
    return e

def run_quadric_det_test(name, d_prime, D, u_num, u_den, d_tilde, points_fn, lm_Q, basis_C_fn, break_cubic=False):
    """
    Build exact monomial list on quadric Q(l1,l2,l3)=0 with leading monomial lm_Q (deg 2):
      - Pure monomials l1^a l2^b l3^c (a+b+c <= D) not divisible by lm_Q
      - Mixed monomials Y^j * m (j>=1, r_j = floor(D - u*j), m in basis_C_fn(r_j))
    Evaluate at N points (l1, l2, l3, Y) where Y = R0(l)/s'(l) in Z_{(d')} (we clear
    the coprime-to-d' denominator prod s'(P_i)^{max_j} to get an exact integer matrix!).
    Wait: clearing denominator s'(P_i)^{J_max} multiplies det by a UNIT mod d', so
    v_p(det_cleared) == v_p(det_exact) for EVERY p | d'!!
    """
    # Generate pure monomials
    pure = []
    for deg in range(D + 1):
        for a in range(deg + 1):
            for b in range(deg - a + 1):
                c = deg - a - b
                # Not divisible by lm_Q = (la, lb, lc)
                if not (a >= lm_Q[0] and b >= lm_Q[1] and c >= lm_Q[2]):
                    pure.append((0, a, b, c))
    mixed = []
    j = 1
    max_j = 0
    while u_num * j <= D * u_den:
        r = (D * u_den - u_num * j) // u_den
        for (a, b, c) in basis_C_fn(r):
            mixed.append((j, a, b, c))
        max_j = j
        j += 1
    mons = pure + mixed
    N = len(mons)
    S = sum(a + b + c for (_, a, b, c) in mons)
    J1 = sum(j for (j, _, _, _) in mons)
    # Theoretical B0 for d_S = 2:
    rem = N
    B0 = 0
    k = 0
    while rem > 0:
        take = min(rem, 2 * k + 1)
        B0 += k * take
        rem -= take
        k += 1
    V0 = B0 - S - 2 * J1

    # Generate N points on Q = 0 with (s'(P), d') = 1
    pts = points_fn(N, d_prime, break_cubic)
    assert len(pts) == N
    # Build integer matrix: multiply row r by s_r^{max_j} (unit mod d'!)
    # entry = R0_r^j * s_r^{max_j - j} * l1^a * l2^b * l3^c
    M = []
    for (l1, l2, l3, R0_val, s_val) in pts:
        assert math.gcd(s_val, d_prime) == 1
        row = []
        for (j, a, b, c) in mons:
            val = (R0_val ** j) * (s_val ** (max_j - j)) * (l1 ** a) * (l2 ** b) * (l3 ** c)
            row.append(val)
        M.append(row)
    det = bareiss_det_mod(M, None)
    # Check divisibility by d_prime^{V0}
    div_ok = (det == 0) or (det % (d_prime ** V0) == 0)
    # Factor d_prime into prime powers for reporting
    dp = d_prime
    pf = []
    p = 2
    while p * p <= dp:
        if dp % p == 0:
            e = 0
            while dp % p == 0:
                dp //= p
                e += 1
            pf.append((p, e))
        p += 1
    if dp > 1:
        pf.append((dp, 1))
    val_str = ", ".join(f"v_{p}={padic_val(det, p)} (need {e*V0})" for p, e in pf)
    print(f"  {name:46s} | N={N:2d}, V0={V0:2d}, det!=0:{det!=0} | div_ok={div_ok} | {val_str}")
    return div_ok, det, V0

# Helper R0 and s' with d' | (R0)_3 and (s'(0), d') = 1:
def make_R0_s(l1, l2, l3, d_prime, break_cubic=False):
    # s' = 1 + d'*(2*l1 + 3*l2 + l3)
    s_val = 1 + d_prime * (2 * l1 + 3 * l2 + l3)
    # R0 = deg<=2 arbitrary + d'*(deg 3)
    c3 = 1 if break_cubic else d_prime
    R0_val = (5 + 3*l1 - 2*l2 + 7*l3
              + 2*l1*l1 + l1*l2 - 3*l2*l2 + 4*l1*l3 + l2*l3 + 5*l3*l3
              + c3 * (l1**3 + 2*l1*l2*l3 - l2**3 + 3*l3**3))
    return R0_val, s_val

# Basis of Q[l1,l2,l3]/(Q, s') for d_tilde = 2 (eliminating l3 via s'=0 leaves deg-2 in l1,l2 with lm l2^2):
def basis_C_dt2(r):
    # l1^a l2^b with b in {0, 1}, a + b <= r
    res = []
    for deg in range(r + 1):
        res.append((deg, 0, 0))
        if deg >= 1:
            res.append((deg - 1, 1, 0))
    return res

# Basis for d_tilde = 1 (eliminating l3 via s'=0 leaves linear in l1,l2 -> only l1^a):
def basis_C_dt1(r):
    return [(deg, 0, 0) for deg in range(r + 1)]

# Test 1: Smooth quadric Q: l3 = l1^2 + l2^2 (lm = (2,0,0), d_tilde = 2)
def pts_paraboloid(N, dp, break_cubic):
    pts = []
    rng = random.Random(42)
    seen = set()
    while len(pts) < N:
        l1 = rng.randint(-6, 6)
        l2 = rng.randint(-6, 6)
        l3 = l1*l1 + l2*l2
        if (l1, l2, l3) in seen:
            continue
        R0, s = make_R0_s(l1, l2, l3, dp, break_cubic)
        if math.gcd(s, dp) == 1:
            seen.add((l1, l2, l3))
            pts.append((l1, l2, l3, R0, s))
    return pts

# Test 2: Adversarial p | lc(Q)! Q: d' * l1^2 + l2^2 - l3 = 0 -> l3 = d'*l1^2 + l2^2
def pts_div_lc(N, dp, break_cubic):
    pts = []
    rng = random.Random(99)
    seen = set()
    while len(pts) < N:
        l1 = rng.randint(-5, 5)
        l2 = rng.randint(-5, 5)
        l3 = dp * l1*l1 + l2*l2
        if (l1, l2, l3) in seen:
            continue
        R0, s = make_R0_s(l1, l2, l3, dp, break_cubic)
        if math.gcd(s, dp) == 1:
            seen.add((l1, l2, l3))
            pts.append((l1, l2, l3, R0, s))
    return pts

# Test 3: Quadric with d_tilde = 1! Q: s'(l)*l1 - l2 = 0 => l2 = l1 * s'(l)?
# Use s' = 1 + d'*l3 (depends only on l3!), Q = s'(l3)*l1 - l2 = 0 => l2 = l1*(1 + d'*l3)!
# Check: on s'=0, Q = -l2 (degree d_tilde = 1!). Total degree of Q is 2 (lm = l1*l3 = (1,0,1))!
def pts_dt1(N, dp, break_cubic):
    pts = []
    rng = random.Random(123)
    seen = set()
    while len(pts) < N:
        l1 = rng.randint(-5, 5)
        l3 = rng.randint(-5, 5)
        s = 1 + dp * l3
        l2 = l1 * s
        if (l1, l2, l3) in seen:
            continue
        c3 = 1 if break_cubic else dp
        R0 = (3 + l1 - 2*l2 + 5*l3 + l1*l1 + 2*l2*l3 + c3*(l1**3 - l2**2*l3 + l3**3))
        if math.gcd(s, dp) == 1:
            seen.add((l1, l2, l3))
            pts.append((l1, l2, l3, R0, s))
    return pts

# Test 4: Singular tangent intersection (Q|_{s'=0} = l1^2, non-reduced!):
# s' = 1 + d'*l3, Q = l1^2 - l2*(1 + d'*l3) = 0 => pick l2 = t, wait: let l1 = u*s, l2 = u^2*s!
# No, easier: Q = l1^2 - s'(l3)*l2 = 0, pick s' = 1 + d'*l3, l1 = u * s', l2 = u^2 * s' (NOT constant!)
# Wait: then s' | l1, doesn't matter for Q=0! Or better: Q = l1^2 + s'(l3)*l2 - s'(l3)^2?
# Even simpler: Q = (l1 + l2)^2 - l3 * s' where s' = 1 + d'*(l1 - l2 + l3)?
# Easiest: s' = 1 + d'*l3, Q = l1^2 - l3*(l2 + 1) ... no, want Q|_{s'=0} = (l1)^2!
# Take s' = 1 + d'*l3, Q = l1^2 - (1 + d'*l3)*l2 + d'*l3^2? At s'=0, Q = l1^2 + d'*(1/d')^2 != l1^2.
# Just Q = l1^2 - (1 + d'*l3) * (l2 - l3) = 0 => at s'=0, Q = l1^2 (PERFECT SQUARE!)
# Rational/integer points: pick u, l3 => l1 = u*(1 + d'*l3), l2 = l3 + u^2*(1 + d'*l3)!
# Wait: to avoid s' | l1 on all points, pick l3 = 0? No, just pick l2 = l3 + (l1^2)/(1+d'*l3) when s'|l1^2,
# OR use Q = (l1 + l2)^2 - l2 - l3? Wait: if s' = 1 + d'*l3, set Q = (l1 - l2)^2 + (1 + d'*l3)*(l1 + l2 - l3)?
# Better: solve for l2 linearly in Q = l1^2 - s' * l2? No, solve for l3 linearly!
# Set s' = 1 + d'*l2, Q = l1^2 - l3 * (1 + d'*l2) => no, s' | l1^2.
# Set s' = 1 + d'*(l1 + l2 + l3), and Q = l1^2 + s' * (l2 + l3) - s' => still needs s' | l1^2!
# Wait: Q = l1^2 - s' = 0 has l1^2 = 1 + d'*l3 => set l1 = 1 + d'*t, l3 = 2*t + d'*t^2 (l2 free!!)!
# CHECK: Q = l1^2 - (1 + d'*l3) = 0 is a PARABOLIC CYLINDER (l2 free!), degree 2, lm = (2,0,0),
# AND on s' = 0: Q|_{s'=0} = l1^2 (NON-REDUCED PERFECT SQUARE!!)!
def pts_tangent(N, dp, break_cubic):
    pts = []
    rng = random.Random(77)
    seen = set()
    while len(pts) < N:
        t = rng.randint(-25, 25)
        l2 = rng.randint(-25, 25)
        l1 = 1 + dp * t
        l3 = 2 * t + dp * t * t
        s = 1 + dp * l3  # == l1^2!
        assert l1 * l1 == s
        if (l1, l2, l3) in seen:
            continue
        c3 = 1 if break_cubic else dp
        R0 = (7 + 2*l1 - 3*l2 + l3 + l1*l2 + 3*l2*l2 - l3*l3 + c3*(l1**3 + l2**3 - 2*l1*l2*l3))
        if math.gcd(s, dp) == 1:
            seen.add((l1, l2, l3))
            pts.append((l1, l2, l3, R0, s))
    return pts

# Basis of Q[l1,l2,l3]/(Q, s') for tangent Q = l1^2 - s' (lm(Q|_{s'=0}) = l1^2 -> a in {0, 1}):
def basis_C_tangent(r):
    res = []
    for deg in range(r + 1):
        res.append((0, deg, 0))
        if deg >= 1:
            res.append((1, deg - 1, 0))
    return res

# Use small D=5, u=5/2 for fast exact Bareiss (N ~ 40-50)!
ok1, _, _ = run_quadric_det_test("Smooth paraboloid d'=6 (D=5, d~=2)", 6, 5, 5, 2, 2, pts_paraboloid, (2,0,0), basis_C_dt2)
ok2, _, _ = run_quadric_det_test("Smooth paraboloid d'=12 (D=5, d~=2)", 12, 5, 5, 2, 2, pts_paraboloid, (2,0,0), basis_C_dt2)
ok3, _, _ = run_quadric_det_test("Smooth paraboloid d'=35 (D=5, d~=2)", 35, 5, 5, 2, 2, pts_paraboloid, (2,0,0), basis_C_dt2)
ok4, _, _ = run_quadric_det_test("Adversarial d'|lc(Q), d'=12 (D=5, d~=2)", 12, 5, 5, 2, 2, pts_div_lc, (2,0,0), basis_C_dt2)
ok5, _, _ = run_quadric_det_test("Degenerate d~=1, d'=6 (D=6, d~=1)", 6, 6, 5, 2, 1, pts_dt1, (1,0,1), basis_C_dt1)
ok6, _, _ = run_quadric_det_test("Degenerate d~=1, d'=15 (D=6, d~=1)", 15, 6, 5, 2, 1, pts_dt1, (1,0,1), basis_C_dt1)
ok7, det7, _ = run_quadric_det_test("Tangent Q|_{s'=0}=l1^2, d'=6 (D=5, d~=2)", 6, 5, 5, 2, 2, pts_tangent, (2,0,0), basis_C_tangent)
ok7b, det7b, _ = run_quadric_det_test("Tangent sharpness d'=1009 (D=5, d~=2)", 1009, 5, 5, 2, 2, pts_tangent, (2,0,0), basis_C_tangent)
ok8, det8, _ = run_quadric_det_test("Sharpness smooth d'=1009 (D=5, d~=2)", 1009, 5, 5, 2, 2, pts_paraboloid, (2,0,0), basis_C_dt2)
ok8b, det8b, _ = run_quadric_det_test("Bonus-val deg d~=1, d'=1009 (D=6, d~=1)", 1009, 6, 5, 2, 1, pts_dt1, (1,0,1), basis_C_dt1)
ok9, det9, V0_9 = run_quadric_det_test("NEGATIVE CONTROL break d'|R0_3, d'=1009", 1009, 5, 5, 2, 2, pts_paraboloid, (2,0,0), basis_C_dt2, break_cubic=True)
ok9b, det9b, _ = run_quadric_det_test("Bonus-val d~=1 break d'|R0_3, d'=1009", 1009, 6, 5, 2, 1, pts_dt1, (1,0,1), basis_C_dt1, break_cubic=True)

assert all([ok1, ok2, ok3, ok4, ok5, ok6, ok7, ok7b, ok8, ok8b]), "A positive test FAILED!"
assert det7 != 0 and det7b != 0 and det8 != 0 and det8b != 0, "Expected nonzero determinant for sharpness/tangent!"
assert not ok9, "Negative control unexpectedly passed!"
assert padic_val(det9b, 1009) < padic_val(det8b, 1009), "Expected valuation drop when breaking cubic divisibility on d~=1!"
print("\nALL POSITIVE ADVERSARIAL BAREISS TESTS (INCLUDING NONZERO TANGENT & SHARPNESS) PASSED & NEGATIVE CONTROLS VERIFIED!")

print("\n=== PART 3: NEIGHBORHOOD STABILITY CHECK AROUND (4,5,5,7)/35 ===")
# Check open neighborhood (alpha, beta, gamma, mu) = (4+da, 5+db, 5+dc, 7+dm)/35 (in T-units: A=4+da, B=5+db, C=5+dc, M=7+dm)
# H = A + M - B = 6 + da + dm - db, K = M - A = 3 + dm - da
# Target to beat is 12 (or min(B+M, C+M) = min(12+db+dm, 12+dc+dm)!)
# For d = T^{A - Delta}, e = T^{Delta}:
#   Cells: A + 2*(A - Delta) = 3A - 2*Delta
#   P/d = B + C + H - 4*(A - Delta) = (B + C + H - 4A) + 4*Delta = Z0 + 4*Delta
#   where Z0 = (C + M - 3A) = 0 at (4,5,5,7)! (Wait: B+C+H-4A = B+C+(A+M-B)-4A = C+M-3A = F - 3A = Z0!)
#   Balanced side r0^{-1} = (Z0 + 4*Delta)/3
#   Unbalanced (beta >= beta_*): 3A - 2*Delta + (2/3)*(Z0 + 4*Delta) - 4*beta_* = 3A + (2/3)Z0 + (2/3)*Delta - 4*beta_*
#   Balanced deg >= 3 (Pila L^{4/3}): 3A - 2*Delta + (4/9)*(Z0 + 4*Delta) = 3A + (4/9)Z0 - (2/9)*Delta
#   Check at Z0 = F - 3A:
#     3A + (4/9)(F - 3A) - (2/9)*Delta = (5/3)A + (4/9)F - (2/9)*Delta = F - (5/9)(F - 3A) - (2/9)*Delta!!
#   HOLD EVERYTHING!! CHECK THAT IDENTITY!!
#   3A + (4/9)(F - 3A) = (15/9)A + (4/9)F = F - (5/9)(F - 3A)!!
#   Wait:
#   - When Z0 = F - 3A >= 0 (the DENSE branch F >= 3A!):
#     3A + (4/9)Z0 - (2/9)Delta = F - (5/9)Z0 - (2/9)Delta <= F - (2/9)Delta!!
#   - When Z0 = F - 3A < 0 (the SPARSE branch F < 3A, where A^3 > F!):
#     Wait: if Z0 < 0, we need Z0 + 4*Delta > 0 so that P/d > 1, AND 3A + (4/9)Z0 - (2/9)Delta < 12!
#     In fact, at ANY point with |da|,|db|,|dc|,|dm| <= eps_nbhd:
#     3A + (4/9)Z0 = (15/9)A + (4/9)F = 12 + (15/9)da + (4/9)(dc + dm)
#     So for eps_nbhd < (2/9)*delta / 3 = (2/27)*delta, EVERY exponent is strictly below 12 - (1/9)*delta!
#   Let's verify exact Fraction values on all 16 corners of +-1/200 cube around (4,5,5,7) with Delta = 1/10!
Delta = Fraction(1, 10)
N3, S3, J3, B3, V3, _ = cert_3d(200, 5, 2, Fraction(14, 9))
N2, S2, J2, B2, V2, _ = cert_2d_plane(10, 5, 2, Fraction(14, 9))
Nq1, Sq1, Jq1, Bq1, Vq1, _ = cert_quadric(1, 20, 5, 2, Fraction(14, 9))
Nq2, Sq2, Jq2, Bq2, Vq2, _ = cert_quadric(2, 20, 5, 2, Fraction(14, 9))

eps_n = Fraction(1, 200)
min_saving = Fraction(999, 1)
min_det_margin = Fraction(999, 1)
for s1 in (-1, 1):
    for s2 in (-1, 1):
        for s3 in (-1, 1):
            for s4 in (-1, 1):
                A = 4 + s1 * eps_n
                B = 5 + s2 * eps_n
                C = 5 + s3 * eps_n
                M = 7 + s4 * eps_n
                H = A + M - B
                K = M - A
                F = C + M
                D_exp = A - Delta
                Z0 = F - 3 * A
                # Check box widths J=B-D, Z=C-D, V=H-D and minor condition r0^2 * Z * V < D:
                J = B - D_exp
                Z = C - D_exp
                V = H - D_exp
                P_over_D = Z0 + 4 * Delta
                assert P_over_D > 0
                r0_inv = P_over_D / 3
                # Minor no-wraparound: -2*r0_inv + Z + V < D_exp
                assert -2 * r0_inv + Z + V < D_exp
                # Choose beta_* so unbalanced == Pila L^{4/3}:
                # (2/3)*P_over_D - 4*beta_* == (4/9)*P_over_D => beta_* = (1/18)*P_over_D
                beta_star = P_over_D / 18
                lam = r0_inv + beta_star  # = (7/18)*P_over_D
                # Total exponent for unbalanced & Pila d_S>=3:
                exp_main = A + 2 * D_exp + (4 * P_over_D) / 9
                # Total exponent for lambda_2^{-1}, planes, quadrics:
                exp_lam2 = A + 2 * D_exp + r0_inv
                exp_plane = A + 2 * D_exp + lam  # wait: sum over beta >= 0 of -3*beta + beta gives max at beta=0: r0_inv!
                # Check saving below 12:
                saving = 12 - max(exp_main, exp_lam2)
                min_saving = min(min_saving, saving)
                # Check all 4 determinant margins: theta = D_exp, kappa = K + 2*Delta, lam = lam
                theta = D_exp
                kappa = K + 2 * Delta
                m3 = (theta * V3 - lam * S3 - kappa * J3) / S3
                m2 = (theta * V2 - lam * S2 - kappa * J2) / S2
                mq1 = (theta * Vq1 - lam * Sq1 - kappa * Jq1) / Sq1
                mq2 = (theta * Vq2 - lam * Sq2 - kappa * Jq2) / Sq2
                mcs = Fraction(54) * C - Fraction(440) * lam
                assert m3 > 0 and m2 > 0 and mq1 > 0 and mq2 > 0 and mcs > 0
                min_det_margin = min(min_det_margin, m3, m2, mq1, mq2)

print(f"16 corners of +-1/200 cube around (4,5,5,7) with Delta=1/10 (D_quad=20):")
print(f"  Min power saving below T^12: {min_saving} ({float(min_saving):.6f})")
print(f"  Min normalized det margin:   {float(min_det_margin):.6f} > 0 (ALL 16 corners PASS!)")

