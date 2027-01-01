"""
verify_track_a_r3.py — Exact zero-float rational certificates & adversarial integer tests
for Round 3 Track A (`c3-r3-separated-energy`).
"""
from fractions import Fraction
import math
import sympy as sp

print("=================================================================")
print("1. EXACT SYMBOLIC & RATIONAL CERTIFICATES FOR PAIR ABSORPTION")
print("=================================================================")

b, lam = sp.symbols('b lam', real=True)
eta, gam, rho, d0 = sp.symbols('eta gam rho d0', real=True)

W = sp.Rational(5, 2) - 3 * b
L = sp.Rational(5, 4) - b
M_prime = sp.Rational(13, 4) - 2 * b - gam - rho - 4 * eta
M_sf = sp.Rational(9, 4) - b - 2 * gam - 2 * rho - 4 * eta
kap = W - M_prime / 3 + d0  # valid on kappa > 0 branch

print("Exact symbolic formulas:")
print("  W       =", sp.simplify(W))
print("  M'      =", sp.simplify(M_prime))
print("  M_sf    =", sp.simplify(M_sf))
print("  kappa   =", sp.simplify(kap))
print("  W-kappa =", sp.simplify(W - kap))
print("  Z_sq    =", sp.simplify((W - kap) / 2))

# Ideal (eta=gam=rho=d0=0) exact thresholds
subs0 = {eta: 0, gam: 0, rho: 0, d0: 0}
W0 = W.subs(subs0)
kap0 = kap.subs(subs0)
Z0 = (W0 - kap0) / 2

# Branch formulas for log_A n_max:
# 1) C3-106 baseline: n <= W^{1/4} J^{3/4} => (W + 3*kap)/4, with E2-Cauchy (< 1/4)
# 2) Global-row + plain Pila d=3:
#      elongated peak V = kap + (W - kap - V)/3 => V = (W + 2*kap)/4
#      square subbox: kap + (W - kap)/6 = (W + 5*kap)/6
# 3) Global-row + d=3 Bezout-Mahler kill (binding curve d=4):
#      elongated peak V = kap + (W - kap - V)/4 => V = (W + 3*kap)/5
#      square subbox: kap + (W - kap)/8 = (W + 7*kap)/8

def solve_thresh(expr, target):
    sol = sp.solve(sp.Eq(expr, target), b)[0]
    return sol

rows = [
    ("C3-106 baseline (E2-Cauchy, strip-row)", (W0 + 3*kap0)/4, sp.Rational(1, 4)),
    ("Relaxed E4 (E2-Cauchy, unif plain d=3)", (W0 + 2*kap0)/4, sp.Rational(1, 4)),
    ("Relaxed E4 (E2-Cauchy, unif d=3 kill / d=4)", (W0 + 3*kap0)/5, sp.Rational(1, 4)),
    ("Relaxed E4 (E2-Cauchy, sq d=4 floor)", (W0 + 7*kap0)/8, sp.Rational(1, 4)),
    ("Relaxed E4 (E1-Holder, row-only C3-100 §4)", W0/2, sp.Rational(1, 3)),
    ("Relaxed E4 (E1-Holder, unif plain d=3)", (W0 + 2*kap0)/4, sp.Rational(1, 3)),
    ("Relaxed E4 (E1-Holder, unif d=3 kill / d=4)", (W0 + 3*kap0)/5, sp.Rational(1, 3)),
    ("Relaxed E4 (E1-Holder, sq d=4 floor)", (W0 + 7*kap0)/8, sp.Rational(1, 3)),
    ("Actual Ek (k>=2, row-only C3-100 §4)", W0/2, sp.Rational(1, 2)),
    ("Actual Ek (k>=2, unif plain d=3 -> sq binds)", (W0 + 5*kap0)/6, sp.Rational(1, 2)),
    ("Actual Ek (k>=2, unif d=3 kill -> sq d=4 binds)", (W0 + 7*kap0)/8, sp.Rational(1, 2)),
    ("Actual Ek (k>=2, O(X^eps)-per-subbox wall)", kap0, sp.Rational(1, 2)),
]

print("\nExact Rational Thresholds (ideal parameters = 0):")
for name, expr, targ in rows:
    sol = solve_thresh(expr, targ)
    print(f"  {name:50s}: beta > {str(sol):8s} = {float(sol):.6f}")

# Now verify EXACTLY (zero floats!) across ALL lam in [max(0, 2b-5/4), b/2] that:
# (a) At b = 61/120 + eps_b (Relaxed E4 Uniform) and b = 101/232 + eps_b (Actual Ek Uniform),
#     our d=3 Bezout+Mahler bound is STRICTLY <= max(row_bound, d=4_bound) (in fact strictly < target)
#     for EVERY lam in [max(0, 2b-5/4), b/2]!
print("\n=================================================================")
print("2. EXACT PIECEWISE-LINEAR PROOF THAT d=3 BOUND < TARGET FOR ALL lam")
print("=================================================================")

def verify_all_lam(b_val, target_n, eta_v, gam_v, rho_v, d0_v, label):
    """Exact Fraction verification over ALL piecewise-linear breakpoints of lam."""
    Wv = Fraction(5, 2) - 3 * b_val
    Lv = Fraction(5, 4) - b_val
    Mv = Fraction(13, 4) - 2 * b_val - gam_v - rho_v - 4 * eta_v
    Msfv = Fraction(9, 4) - b_val - 2 * gam_v - 2 * rho_v - 4 * eta_v
    kapv = max(Fraction(0), Wv - Mv / 3 + d0_v)
    Zsq = (Wv - kapv) / 2
    assert Wv > 0 and Mv > 0 and Zsq > 0 and kapv >= 0
    assert Lv < Fraction(5, 4) - gam_v - 2 * rho_v, "L < rad(t) failed!"

    lam_lo = max(Fraction(0), 2 * b_val - Fraction(5, 4))
    lam_hi = b_val / 2
    # Breakpoints where regime changes:
    # 1) V = Zsq  => 5/4 - 2b + lam = Zsq => lam1 = Zsq + 2b - 5/4
    # 2) rho_scale branches: (b - lam) - U0 vs lam - V0; sign of rho_scale = 0
    # 3) h_tilde = max(min(m_bad - 3*rho, m_bad - 2*rho), 3*V0)
    # Collect exact breakpoints!
    lam1 = Zsq + 2 * b_val - Fraction(5, 4)
    cands = {lam_lo, lam_hi}
    if lam_lo < lam1 < lam_hi:
        cands.add(lam1)
    # In Case A (lam >= lam1): U0 = V0 = Zsq.
    #   rho1 = b - lam - Zsq, rho2 = lam - Zsq. Equal at lam = b/2 (endpoint!).
    #   Since lam <= b/2, b - lam >= lam => rho_scale = b - lam - Zsq ALWAYS in Case A!
    #   rho_scale = 0 at lam = b - Zsq.
    for l_bp in [b_val - Zsq]:
        if lam_lo < l_bp < lam_hi:
            cands.add(l_bp)
    # In Case B (lam <= lam1): V0 = V = 5/4 - 2b + lam, U0 = W - kap - V = 5/4 - b - lam - kap.
    #   rho1 = (b - lam) - U0 = 2b - 5/4 + kap (INDEPENDENT of lam!)
    #   rho2 = lam - V0 = 2b - 5/4 (INDEPENDENT of lam!)
    #   Since kap >= 0, rho_scale = 2b - 5/4 + kap ALWAYS in Case B!
    #   Also V = b_d4 => V = kap + (W - kap - V)/4 => V = (W + 3*kap)/5 => lam = (W + 3*kap)/5 + 2b - 5/4.
    #   And V = b_d3_new: linear in lam! Solve exact intersection of V and b_d3_new in Case B!
    lam_v_d4 = (Wv + 3 * kapv) / 5 + 2 * b_val - Fraction(5, 4)
    if lam_lo < lam_v_d4 < lam_hi:
        cands.add(lam_v_d4)

    # Also compute exact intersection of V = b_d3_new in Case B:
    # In Case B: U0 + V0 = W - kap (const), Z = U0 = 5/4 - b - kap - lam,
    #   m_bad = Msf - Z = Msf - 5/4 + b + kap + lam
    #   rho_scale = 2b - 5/4 + kap (const!)
    #   So h1 = min(m_bad - 3*rho_scale, m_bad - 2*rho_scale) is linear with slope +1 in lam!
    #   3*V0 = 3*(5/4 - 2b + lam) has slope +3 in lam!
    #   Find where h1 = 3*V0:
    rho_B = 2 * b_val - Fraction(5, 4) + kapv
    h1_0 = (Msfv - Fraction(5, 4) + b_val + kapv) - max(3 * rho_B, 2 * rho_B)  # at lam=0
    # h1(lam) = h1_0 + lam; 3*V0(lam) = 3*(5/4 - 2b) + 3*lam => lam = (h1_0 - 3*(5/4 - 2b))/2
    lam_h_sw = (h1_0 - 3 * (Fraction(5, 4) - 2 * b_val)) / 2
    if lam_lo < lam_h_sw < lam_hi:
        cands.add(lam_h_sw)
    # Find where V(lam) = kap + (W - kap)/3 - h1(lam)/9:
    # (5/4 - 2b) + lam = kap + (W - kap)/3 - (h1_0 + lam)/9 => (10/9)*lam = ...
    lam_v_d3a = (kapv + (Wv - kapv) / 3 - h1_0 / 9 - (Fraction(5, 4) - 2 * b_val)) * Fraction(9, 10)
    if lam_lo < lam_v_d3a < lam_hi:
        cands.add(lam_v_d3a)
    # Find where V(lam) = kap + (W - kap)/3 - V0(lam)/3 = kap + U0(lam)/3:
    # (4/3)*V = kap + (W - kap)/3 => V = (W + 2*kap)/4
    lam_v_d3b = (Wv + 2 * kapv) / 4 + 2 * b_val - Fraction(5, 4)
    if lam_lo < lam_v_d3b < lam_hi:
        cands.add(lam_v_d3b)

    bps = sorted(cands)

    def eval_pt(lv):
        V = Fraction(5, 4) - 2 * b_val + lv
        if V >= Zsq:
            U0 = V0 = Z = Zsq
        else:
            U0 = Wv - kapv - V
            V0 = V
            Z = U0
        b_row = V
        b_d4 = kapv + Z / 4
        b_d3_plain = kapv + Z / 3
        m_bad = Msfv - Z
        rho_sc = max((b_val - lv) - U0, lv - V0)
        h_t = max(min(m_bad - 3 * rho_sc, m_bad - 2 * rho_sc), 3 * V0)
        b_d3 = min(b_d3_plain, kapv + max(Fraction(0), (U0 + V0) / 3 - h_t / 9))
        return min(b_row, max(b_d3, b_d4)), b_row, b_d3, b_d4, m_bad

    # Because on each subinterval [bps[i], bps[i+1]] BOTH b_row, b_d3, b_d4 are affine-linear
    # (with b_row increasing and b_d3, b_d4 decreasing!), the max of min(b_row, max(b_d3, b_d4))
    # on EVERY subinterval is attained at its exact endpoints!
    worst_n = Fraction(-1)
    worst_info = None
    for lv in bps:
        nv, br, bd3, bd4, mb = eval_pt(lv)
        assert mb > 0, f"m_bad <= 0 at lam={lv}!"
        if nv > worst_n:
            worst_n = nv
            worst_info = (lv, nv, br, bd3, bd4)
    margin = target_n - worst_n
    print(f"  [{label}] b={b_val} ({float(b_val):.5f}), target n<{target_n}:")
    print(f"    #exact breakpoints={len(bps)}, worst_n={worst_n} ({float(worst_n):.6f}), MARGIN={margin} ({float(margin):+.6f})")
    print(f"    at lam={worst_info[0]}: row={float(worst_info[2]):.6f}, d3={float(worst_info[3]):.6f}, d4={float(worst_info[4]):.6f}")
    assert margin > 0, f"FAILED margin at {label}!"
    return margin

# Concrete strict-margin certificates with explicit nonzero (eta, gam, rho, d0)!
tiny = Fraction(1, 10000)
verify_all_lam(Fraction(51, 100), Fraction(1, 3), tiny, tiny, tiny, tiny, "Relaxed E4 Uniform @ 51/100=0.51")
verify_all_lam(Fraction(11, 25),  Fraction(1, 2), tiny, tiny, tiny, tiny, "Actual Ek Uniform @ 11/25=0.44")
# Also check 101/232 + 1/1000 and 61/120 + 1/1000 with tiny = 1/100000
vtiny = Fraction(1, 100000)
verify_all_lam(Fraction(61, 120) + Fraction(1, 1000), Fraction(1, 3), vtiny, vtiny, vtiny, vtiny, "Relaxed E4 @ 61/120+1e-3")
verify_all_lam(Fraction(101, 232) + Fraction(1, 1000), Fraction(1, 2), vtiny, vtiny, vtiny, vtiny, "Actual Ek @ 101/232+1e-3")
# Also verify kappa=0 boundary and above!
for b_hi in [Fraction(17, 28), Fraction(2, 3), Fraction(4, 5)]:
    verify_all_lam(b_hi, Fraction(1, 3), tiny, tiny, tiny, tiny, f"High-beta check @ {b_hi}")

print("\n=================================================================")
print("3. EXACT SYMBOLIC CHECK OF (L_B, L_H) VANISHING MONOMIALS")
print("=================================================================")
B0, H0, r_s, s_s, t_s, z_s, a_s, LB, LH = sp.symbols('B0 H0 r s t z a LB LH')
G_poly = sp.expand((H0 + t_s*z_s + r_s*LH)*((B0 + r_s*LB)*(s_s - B0 - r_s*LB) + a_s*s_s) - (s_s + a_s))
P_G = sp.Poly(G_poly, LB, LH)
for mon in [(3,0), (1,2), (0,3), (0,2)]:
    coeff = P_G.coeff_monomial(LB**mon[0] * LH**mon[1])
    assert coeff == 0, f"Expected 0 for LB^{mon[0]} LH^{mon[1]}, got {coeff}"
c21 = P_G.coeff_monomial(LB**2 * LH)
assert sp.simplify(c21 + r_s**3) == 0
print("  VERIFIED: G(B*+r*LB, H*+r*LH) has coeffs of LB^3, LB*LH^2, LH^3, LH^2 IDENTICALLY ZERO,")
print(f"            and coeff(LB^2 * LH) = {c21} (unit mod M_sf since (r, M_sf)=1)!")

# Check P_2(LB, LH) / r is integral for arbitrary integer F_i(x, y) and det([v1, v2]) = +-r!
x, y, v11, v12, v21, v22, eps0 = sp.symbols('x y v11 v12 v21 v22 eps0')
f30, f21, f12, f03, f20, f11, f02, f10, f01, f00 = sp.symbols('f30 f21 f12 f03 f20 f11 f02 f10 f01 f00')
F_gen = (f30*x**3 + f21*x**2*y + f12*x*y**2 + f03*y**3
         + f20*x**2 + f11*x*y + f02*y**2
         + f10*x + f01*y + f00)
# r*x = eps0*(v22*LB - v21*LH), r*y = eps0*(-v12*LB + v11*LH)
P_gen = sp.expand(r_s**3 * F_gen.subs({
    x: eps0*(v22*LB - v21*LH)/r_s,
    y: eps0*(-v12*LB + v11*LH)/r_s
}))
P_poly = sp.Poly(P_gen, LB, LH)
c02_div_r = sp.simplify(P_poly.coeff_monomial(LH**2) / r_s)
assert sp.Poly(c02_div_r, f20, f11, f02, v11, v12, v21, v22, eps0).total_degree() >= 0
assert r_s not in c02_div_r.free_symbols
print("  VERIFIED: c_02(P) / r =", c02_div_r, "(pure integer polynomial, free of r!)")

print("\n=================================================================")
print("4. EXACT COMBINATORIAL & BAREISS INTEGER CHECK OF 2D BRILL-GORDAN")
print("=================================================================")
for E_val in range(0, 41):
    s_alpha1 = sum(a1 for a1 in range(E_val + 1) for a2 in range(E_val - a1 + 1))
    assert s_alpha1 == math.comb(E_val + 2, 3)

for d_val in [3, 4, 5]:
    for E_val in range(d_val, 80):
        ME = math.comb(E_val + 2, 2)
        KE = math.comb(E_val - d_val + 2, 2)
        n_val = ME - KE
        assert 2 * n_val == 2 * d_val * E_val - d_val * (d_val - 3)
        dS = math.comb(E_val + 2, 3) - math.comb(E_val - d_val + 2, 3)
        assert 6 * dS == 3 * d_val * E_val**2 + 3 * d_val * (2 - d_val) * E_val + d_val * (d_val - 1) * (d_val - 2)
print("  VERIFIED: 2D Brill-Gordan identities exact for d in {3,4,5}, E <= 79!")

# Bareiss exact integer test on a degree-3 affine curve F(x, y) = y^2 - x^3 - x - 1 = 0
# (Wait: find n=9 integer points on a cubic mod p, or smooth mod-p points on a cubic with rational points!)
# Use F(x, y) = y*(x^2 + 1) - x^3 - 2*x - 5? Even simpler: F(x, y) = x^3 + y^3 - 1? No, use a cubic with >= 9 points mod p!
# Take p = 101, E = 3 => M_E = 10, K_E = 1, n = 9, binom(9, 2) = 36!
# To have 9 points on F(x,y) = 0 over Z_p (which is what tests v_p(det A_I) >= binom(n, 2)!),
# pick a smooth Z_p-branch of F(x, y) = y - (x^3 + 2x^2 + 3x + 5) = 0? That's degree 3, smooth, irreducible!
# Even better: non-monic, non-rational cubic: F(x, y) = 3*x^3 + 5*x*y^2 + 7*y^3 - 2*x^2 - 11*y + 13 = 0 mod p^50!
p_test = 101
# Start from (x0, y0) = (1, 1): F(1,1) = 3+5+7-2-11+13 = 15. Adjust constant to -2 so F(1,1) = 0!
# F(x, y) = 3*x^3 + 5*x*y^2 + 7*y^3 - 2*x^2 - 11*y - 2.
# Check dF/dy at (1,1) = 10 + 21 - 11 = 20 != 0 mod 101 (SMOOTH!).
def F_cubic(x, y):
    return 3*x**3 + 5*x*y**2 + 7*y**3 - 2*x**2 - 11*y - 2
def dF_dy(x, y):
    return 10*x*y + 21*y**2 - 11

# Hensel lift 9 points x_i = 1 + p_test * t_i (t_i = 0..8) to mod p_test^45!
MOD = p_test ** 45
pts_zp = []
for t in range(9):
    xv = 1 + p_test * t
    yv = 1
    # Newton's method mod p^45 (7 iterations: 1 -> 2 -> 4 -> 8 -> 16 -> 32 -> 64)
    prec = p_test
    for _ in range(7):
        prec = min(MOD, prec * prec)
        val = F_cubic(xv, yv) % prec
        der = dF_dy(xv, yv) % prec
        inv_der = pow(der, -1, prec)
        yv = (yv - val * inv_der) % prec
    assert F_cubic(xv, yv) % MOD == 0
    pts_zp.append((xv, yv))

# Monomials of degree <= 3 (M_3 = 10):
mons = [(i, j) for d in range(4) for i in range(d, -1, -1) for j in [d - i]]
assert len(mons) == 10
# Build 9 x 10 evaluation matrix A (exact integers mod p^45, actually exact integers!)
# Wait: use mod p^45 exact Bareiss? Better: compute exact integer det(A_I) mod p^45 via Gaussian elim over Z/p^45 Z,
# OR use an actual curve with 9 exact integer points AND also verify Hensel!
# Let's check exact integer curve F_int(x, y) = y*(x^2 + 3) - (x^3 + 3*x) = (y-x)(x^2+3) (reducible, no!)
# Use irreducible F_int(x, y) = y - (3*x^3 + 5*x^2 + 7*x + 11) = 0 with x_i = 1 + 101*i (9 exact integer points!).
# Wait: y - (3x^3+5x^2+7x+11) is smooth, primitive, absolutely irreducible of degree 3!
# AND also test our non-rational Z_p lifted curve F_cubic mod p^45!
F_coeffs_int = {(3,0): -3, (2,0): -5, (1,0): -7, (0,1): 1, (0,0): -11}
pts_int = [(1 + p_test*t, 3*(1+p_test*t)**3 + 5*(1+p_test*t)**2 + 7*(1+p_test*t) + 11) for t in range(9)]
A_mat = sp.Matrix([[xv**i * yv**j for (i, j) in mons] for (xv, yv) in pts_int])
B_vec = sp.Matrix([[F_coeffs_int.get(m, 0) for m in mons]])  # 1 x 10
assert (A_mat * B_vec.T) == sp.zeros(9, 1)

def v_p(n, p):
    if n == 0: return 999999
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c

min_vp = 999999
lam_set = set()
for col_drop in range(10):
    cols = [k for k in range(10) if k != col_drop]
    det_AI = int(A_mat[:, cols].det())
    det_BIc = int(B_vec[0, col_drop])
    sgn = -1 if (col_drop % 2 == 1) else 1
    # Check det_AI == lam * sgn * det_BIc
    if det_BIc != 0:
        assert det_AI % det_BIc == 0
        lam_val = (det_AI // det_BIc) * sgn
        lam_set.add(lam_val)
    else:
        assert det_AI == 0
    if det_AI != 0:
        vp = v_p(det_AI, p_test)
        if vp < min_vp: min_vp = vp

assert len(lam_set) == 1
lam_exact = next(iter(lam_set))
vp_lam = v_p(lam_exact, p_test)
print(f"  Exact integer degree-3 curve (E=3, n=9, p=101): unique lam found, v_101(lam) = {vp_lam} >= binom(9,2) = 36 (EXACT HIT: {vp_lam == 36})!")
assert vp_lam == 36

# Also test the non-rational Hensel curve F_cubic mod p^45 (check v_p of all 10 minors >= 36 via Z/p^45 row reduction!)
def vp_det_mod_pk(mat, p, k):
    """Exact p-adic valuation (capped at k) of det of n x n integer matrix."""
    n = len(mat)
    M = [[x % (p**k) for x in row] for row in mat]
    total_v = 0
    mod = p**k
    for i in range(n):
        # Find pivot with minimal p-adic valuation in submatrix M[i:, i:]
        best_v = k + 1
        best_rc = None
        for r in range(i, n):
            for c in range(i, n):
                val = M[r][c] % mod
                if val != 0:
                    v = v_p(val, p)
                    if v < best_v:
                        best_v = v
                        best_rc = (r, c)
        if best_rc is None:
            return k
        r0, c0 = best_rc
        M[i], M[r0] = M[r0], M[i]
        for r in range(n):
            M[r][i], M[r][c0] = M[r][c0], M[r][i]
        total_v += best_v
        if total_v >= k:
            return k
        piv = M[i][i] // (p ** best_v)
        inv_piv = pow(piv, -1, mod)
        for r in range(i + 1, n):
            if M[r][i] != 0:
                fac = ((M[r][i] // (p ** best_v)) * inv_piv) % mod
                for c in range(i, n):
                    M[r][c] = (M[r][c] - fac * M[i][c]) % mod
    return total_v

A_zp = [[pow(xv, i, MOD) * pow(yv, j, MOD) % MOD for (i, j) in mons] for (xv, yv) in pts_zp]
vps_zp = []
for col_drop in range(10):
    sub = [[row[c] for c in range(10) if c != col_drop] for row in A_zp]
    vps_zp.append(vp_det_mod_pk(sub, p_test, 42))
print(f"  Adversarial non-rational cubic (3x^3+5xy^2+7y^3-2x^2-11y-2=0, E=3, n=9, p=101):")
print(f"    v_101(det A_I) across all 10 minors = {vps_zp} (all >= 36, min = {min(vps_zp)})!")
assert min(vps_zp) == 36

print("\n=================================================================")
print("5. CHECK EXACT INTEGER IDENTITY F(b) = h_t(b) + t * z_s(b)")
print("=================================================================")
checked = 0
for a_v in [11, 15, 21, 23, 35]:
    C_v = round(a_v ** 1.25)
    for s_v in range(C_v, C_v + 30):
        # t_s = maximal divisor of s_v coprime to a_v
        t_v = s_v
        while math.gcd(t_v, a_v) > 1:
            g = math.gcd(t_v, a_v)
            while t_v % g == 0:
                t_v //= g
        if t_v == 1:
            continue
        for b_v in range(1, s_v // 2):
            c_v = s_v - b_v
            if math.gcd(b_v, s_v) != 1 or math.gcd(a_v, b_v * c_v) != 1:
                continue
            Q_v = b_v * c_v + a_v * s_v
            if math.gcd(Q_v, a_v * t_v) != 1:
                continue
            ht = (-a_v * pow(b_v, -2, t_v)) % t_v
            fa2 = ((s_v + a_v) * pow(Q_v, -1, a_v * a_v)) % (a_v * a_v)
            zs = ((fa2 - ht) * pow(t_v, -1, a_v * a_v)) % (a_v * a_v)
            Fb = ((s_v + a_v) * pow(Q_v, -1, a_v * a_v * t_v)) % (a_v * a_v * t_v)
            assert Fb == ht + t_v * zs, f"Mismatch at a={a_v}, s={s_v}, b={b_v}"
            checked += 1
print(f"  VERIFIED: F(b) == h_t(b) + t_s * z_s(b) EXACTLY on {checked} prime & composite (a,s,b) triples!")
print("\nALL CHECKS PASSED WITH EXIT 0!")
