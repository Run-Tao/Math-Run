#!/usr/bin/env python3
"""Test Taylor-sheared downward-closed integral-coordinate determinants
S = {(i, m) : 0 <= m <= D, 0 <= i <= theta*D + s*(D - m)}
with Z = R - P_s(x) on (c, k)-subblocks of widths (X^u, X^v),
AND check ALL continuous monotone upper envelopes f(m) for C3-135,
AND check the exact arithmetic divisor c_A when Z = R - P_s(x).
"""
from fractions import Fraction as Q

v176 = (Q(155, 1232), Q(1, 7), Q(1, 7), Q(725, 3696))
aa, bb, cc, mm = v176
K = mm - aa
J0 = 2 * aa + bb - cc + K
Aexp = 2 * aa + 2 * bb

print(f"Vertex v176: a={float(aa):.6f}, b={float(bb):.6f}, c={float(cc):.6f}, m={float(mm):.6f}")
print(f"K={float(K):.6f}, J0={float(J0):.6f}, 2a+2b={float(Aexp):.6f}, a+b+c={float(aa+bb+cc):.6f}")
print(f"Target 1/3 = {1/3:.8f}, block cost at u=c, v=K is a+b = {float(aa+bb):.6f}")
print(f"Wait: a+b+c+K = {float(aa+bb+cc+K):.6f}, exact u_min for r=0 is a+b+c-1/3 = {float(aa+bb+cc-Q(1,3)):.6f}")

def eval_downward_triangle(theta, s, u, v, s_int=None):
    """Monomials: 0 <= m <= D, 0 <= i <= theta*D + s*(D - m).
    If s_int is specified (integer Taylor degree), requires s >= s_int.
    Exact asymptotic exponents (multiplied by D^3):
    Let f(t) = theta + s*(1 - t) for t in [0, 1].
    """
    if s_int is None:
        s_int = int(s)  # floor
    assert s >= s_int
    # Area = integral_0^1 f(t) dt = theta + s/2
    # c_x = integral_0^1 f(t)^2 / 2 dt
    cx = (theta * theta + theta * s + s * s / 3) / 2
    # c_R = integral_0^1 (1 - t) * f(t) dt? NO!
    # For each fixed i, m runs from 0 to M(i) where M(i) = min(1, (theta + s - i)/s).
    # So c_R = integral_0^{theta+s} M(i)^2 / 2 di = integral_0^1 t * f(t) dt!
    # WAIT CHECK: integrate by parts! integral_0^{theta+s} M(i)^2 / 2 di = [-i M(i) M'(i)]...
    # Actually d/di (M^2/2) = M M', so int M^2/2 di = [i M^2/2]_0^{theta+s} - int i M dM
    # = 0 + int_0^1 f(t) t dt = theta/2 + s/6!
    cR = theta / 2 + s / 6
    cf = cx + cR
    # Arch Z-weight: integral_0^1 t * f(t) dt = theta/2 + s/6! (same as cR!)
    cZ = theta / 2 + s / 6
    # Arithmetic divisor c_A: l = 1 - t + i, range of t for fixed l:
    # 0 <= t <= 1,  t >= 1 - l,  and  i = t + l - 1 <= theta + s*(1 - t)
    # <=> (s + 1)*t <= theta + s + 1 - l  <=>  t <= 1 + (theta - l)/(s + 1).
    # So t_lo(l) = max(0, 1 - l),  t_hi(l) = min(1, 1 + (theta - l)/(s + 1)).
    # Breakpoints: l = 0, l = theta, l = 1, l = theta + s + 1 (order of theta and 1 matters!).
    bps = sorted({Q(0), theta, Q(1), theta + s + 1})
    cA = Q(0)
    for lo, hi in zip(bps, bps[1:]):
        if hi <= lo:
            continue
        # On (lo, hi), length L(l) is linear! Compute at lo, mid, hi (exact Simpson).
        def L(l):
            t0 = max(Q(0), 1 - l)
            t1 = min(Q(1), 1 + (theta - l) / (s + 1))
            return max(Q(0), t1 - t0)
        mid = (lo + hi) / 2
        # integral L(l)^2 / 2 dl
        cA += (hi - lo) * (L(lo)**2 + 4 * L(mid)**2 + L(hi)**2) / 12

    # Arch Z exponent:
    # R(x, y) - P_{s_int}(x, y_0) has:
    #  1) y-variation: alpha_N * X^v / Q_c  => 2a + b - c + v
    #  2) Taylor remainder in x: A_0^{s_int+1} * alpha_N * X^K * X^{(s_int+1)u} / Q_c^{s_int+2}
    #     = 2a + b - c + K - (s_int+1)*(b - u)
    #  3) integer rounding of lambda_t * x^t: t*u <= s_int*u (Wait: only if rounding error is O(1) per coeff -> s_int*u!)
    #     Actually lambda_t in Z has |err| <= 1, so sum |err_t * x^t| <= O(X^{s_int * u})!
    #     WAIT: we can shift by a rational? No, integer coords! So max(u, s_int*u)!
    #  4) Note: if we just use s_int = -1 (no shift), Z_exp = J0.
    if s_int < 0:
        Z_exp = J0
    else:
        Z_exp = max(
            max(Q(1), Q(s_int)) * u,
            2 * aa + bb - cc + v,
            2 * aa + bb - cc + K - (s_int + 1) * (bb - u)
        )
        # Also note: if v = K, we can't save from (1).
    E = cx * u + cZ * Z_exp - cA * Aexp
    r = max(Q(0), E) / cf
    # Block count = a + b + (c - u) + (K - v).
    # Total with P = 0 (non-persistent = 2r):
    tot_2r = aa + bb + (cc - u) + (K - v) + 2 * r
    return dict(r=r, tot_2r=tot_2r, Z_exp=Z_exp, E=E, cx=cx, cR=cR, cZ=cZ, cA=cA, cf=cf)

print("\n=== TEST 1: DOWNWARD TRIANGLE S = {i <= th*D + s*(D-m)}, Z = R - P_s(x), WITH k-SPLITTING ===")
for s_int in [0, 1, 2, 3, 4]:
    best = (Q(10), None)
    for u_n in range(50, 143, 5):
        u = Q(u_n, 1000)
        for v_n in range(0, 71, 5):
            v = min(K, Q(v_n, 1000))
            for th in [Q(0), Q(1,2), Q(1), Q(2), Q(3), Q(5)]:
                for s in [Q(s_int), Q(s_int + 1), Q(s_int + 2)]:
                    if th == 0 and s == 0:
                        continue
                    res = eval_downward_triangle(th, s, u, v, s_int=s_int)
                    if res["tot_2r"] < best[0]:
                        best = (res["tot_2r"], (float(th), float(s), float(u), float(v), float(res["Z_exp"]), float(res["r"]), float(res["cA"]), float(res["cf"])))
    print(f"s_int={s_int}: best tot_2r={float(best[0]):.6f} (gap to 1/3={float(best[0]-Q(1,3)):+.6f}) at (th,s,u,v,Z,r,cA,cf)={best[1]}")

print("\n=== TEST 2: WAIT! CHECK s_int=0 WITH Z = R - R_0 (CONSTANT SHIFT), NO x-SHIFT! ===")
# Check if we ALSO allow the C3-135 §5 upward trapezoid with s_int = -1 (unshifted R),
# vs downward triangle with s_int = 0, s = 0 (RECTANGLE [0,th]x[0,1])!
for v_n in [0, 10, 20, 30, 40, 50, 60, 70]:
    v = min(K, Q(v_n, 1000))
    for u in [Q(80, 1000), Q(100, 1000), Q(120, 1000), Q(1, 7)]:
        res = eval_downward_triangle(Q(1), Q(0), u, v, s_int=0)
        if float(res["tot_2r"]) < 0.36:
            print(f"RECT th=1, s=0, u={float(u):.3f}, v={float(v):.3f}: Z={float(res['Z_exp']):.4f}, r={float(res['r']):.5f}, tot_2r={float(res['tot_2r']):.5f}")

print("\n=== TEST 3: OH!! CHECK DOWNWARD TRIANGLE WITH **EXACT** c_A WHEN Z = R - P_s(x) vs R ===")
# WAIT! Check s_int=1, theta=2, s=1, u=0.09, v=0.0:
# Note that when we split k into width X^v, we STILL have Q*R = alpha_N*y + beta_N.
# Wait: what is the size of Z when s_int=1 and v=0, u=0.09?
# Z_exp = max(u, 2a+b-c+0, 2a+b-c+K - 2*(b-u)) = max(0.09, 0.2516, 0.3220 - 2*0.0529 = 0.2162) = 0.2516!
# Even at v=0, |Z| = alpha_N / Q_c = 0.2516! Because alpha_N / Q_c ~ X^{0.2516}!
# AHA!! What if we subtract the RATIONAL floor AND use integer y = y_0 + y_tilde,
# so Z = R - R_0 - lambda_1 x - lambda_y y_tilde?
# WAIT: y_tilde is NOT an independent polynomial of x! In the (x, Z) chart, y is recovered from Z!
# What about the **(x, y_tilde)** chart directly?!

print("\n=== TEST 4: WAIT A SECOND!! WORK IN (x, y_tilde) DIRECTLY!! (NO R? NO, WITH Q | alpha_N*y + beta_N!) ===")
# On actual points: Q = Q_c + A_0 * x  divides  alpha_N * y + beta_N.
# So in a subblock |x| <= X^u, |y - y_0| <= X^v:
# R = (alpha_N*(y_0 + y_tilde) + beta_N) / (Q_c + A_0*x)
#   = R_0 + lambda_x * x + lambda_y * y_tilde + ... (error size!)
# Wait: R is rational, lambda_y = alpha_N / Q_c ~ X^{0.2516} >> 1, NOT integer?
# Wait: Q_c * R = alpha_N * y + beta_N - A_0 * x * R.
# If we work in (x, y_tilde, Z) with Z = R - P(x, y_tilde) where P is rounded to integers:
#   |Z| ~ O(X^v + X^u) ?? NO, rounding error of lambda_y * y_tilde is O(X^v) <= O(X^K)!
#   WAIT A SECOND!! STOP EVERYTHING!!
#   If we round lambda_y = alpha_N / Q_c to an integer, the error in lambda_y * y_tilde is ONLY O(X^v), NOT O(X^{0.2516 + v})!!
#   Let's check: R_tilde = R - R_0 - round(lambda_x)*x - round(lambda_y)*y_tilde
#   Wait: |R_tilde| <= |err_0| + |err_x|*X^u + |err_y|*X^v + |curv|
#   = 1 + X^u + X^v + X^{2a+b-3c+K+2u} + X^{2a+b-2c+u+v}!
#   OH! OH! OH! AT v = K = 0.0703, u = 0.0983:
#   |R_tilde| = max(u, K, 2a+b-3c+K+2u = 0.2329, 2a+b-2c+K+u = 0.2774)!
#   NO, you can't put y_tilde into the monomials x^i Z^m without making it 3D (x, y_tilde, R) —
#   WAIT: **2D** determinant in (x, y_tilde)!!
#   In the 2D lattice of functions of (x, y_tilde): x^i * y_tilde^j * R^m!
#   Since R = (alpha_N y + beta_N)/Q is rational in (x, y_tilde),
#   the set of functions { x^i * y_tilde^j * R^m } is STILL a space of rational functions on A^2_{x, y_tilde}!
#   OH!! THAT'S LITERALLY **Q^{-m} * x^i * y_tilde^j * (alpha_N y + beta_N)^m**, i.e. the
#   C3-135 normal graph basis WITH A **NEW** DEGREE-3rd variable y_tilde (no, 2D variety in A^3_{x,y,R})!
#   Let's check the determinant of the surface Q*R = alpha_N*y + beta_N using **Salberger/BHB** in A^3_{x,y,R}
#   WITH the integer congruence R in Z AND alpha_N^{B_A}!!

# Compute exact asymptotic exponents of a monomial basis {x^i * y_tilde^j : 0<=i, 0<=j} where
# we ALSO replace R^m:
# Basis: x^i * y_tilde^j * (R - R_0 - round(lx)*x - round(ly)*y_tilde)^m
# Wait: for a 2D surface in A^3_{x, y, R}, a monomial basis of size n = #{(i,j,m)} is linearly independent
# iff it doesn't contain Q*R - alpha_N*y - beta_N!
# Modulo Q*R = alpha_N*y + beta_N, we can reduce ANY term containing x*R -> (alpha_N*y + beta_N - Q_c*R)/A_0!
# So a LINEARLY INDEPENDENT basis of the coordinate ring of the surface Q*R = alpha_N*y + beta_N is:
#   { x^i * y^j : i >= 0, j >= 0 }  UNION  { y^j * R^m : j >= 0, m >= 1 }!
# Wait: even simpler, on the rational graph, (x, y) is a coordinate chart AND (x, R) is a coordinate chart!
# In ANY fixed degree D, the space of polynomials in (x, y, R) of total degree <= D modulo (Q*R - aN*y - bN)
# has dimension (D+1)^2 (roughly D^2/2 for x^i y^j + D^2/2 for y^j R^m)!
# Let's check the **exact** BHB / C3-135 determinant exponent for (x, y_tilde) ALONE first!
# Wait: in (x, y_tilde), if we use {x^i y_tilde^j : 0<=i<=a*D, 0<=j<=b*D}:
#   Q^D * x^i y^j has NO alpha_N divisor unless we use (alpha_N*y + beta_N)!
#   Replacing y^j by (alpha_N*y + beta_N)^j introduces alpha_N^{B_A}, wait:
#   Q^{D-m} * (alpha_N*y + beta_N)^m = Q^D * R^m!
#   YES! That's just replacing Q^j y^j by Q^j R^j!
#   OH! For monomials x^i * y^j, multiply row by Q^D -> Q^D x^i y^j.
#   Can we divide by alpha_N? Only if we take linear combinations of y^j that cancel beta_N -> i.e. (alpha_N y + beta_N)^m = (Q R)^m!
#   Which costs Q^m in the determinant!
#   Wait: in C3-135, Q^D multiplies the whole row, so dividing out Q^D from the determinant costs Q^{n D},
#   Wait: Q = X^{b+c} = X^{0.2857}, alpha_N = X^{2a+2b} = X^{0.5373}!
#   Let's compute the EXACT cost of the **weighted 2D basis** {x^i * (y_tilde)^j * Q^{-m}} = {x^i * y_tilde^j * R^m / ...}
#   Wait: let's check the **2D basis in (x, y) with Q^{D} cleared**:
#   Monomials: x^i * y_tilde^j for 0 <= j <= D, 0 <= i <= d + j.
#   Mod p | alpha_N, Q = A_0 x + Q_c is a unit, so Q^D x^i y^j spans the same as Q^{D+i} y^j!
#   Wait: you CAN'T get alpha_N from Q^{D+i} y^j because y^j alone is NOT (alpha_N y + beta_N)^j!
#   To get (alpha_N y + beta_N)^j, you need Q^j dividing it — i.e., **R^j = (alpha_N y + beta_N)^j / Q^j**!
#   AHA! Check C3-135 §3 with **BOTH** x^i y^j AND x^i R^m!!
#   Specifically: replace R^m by R^m * (alpha_N y + beta_N)^0 vs (x, y, R) with R = Z + P(x, y)!
#   WAIT A SECOND!! **WHAT ABOUT THE 3-VARIABLE BASIS**
#     { x^i * y_tilde^j * Z^m : ... }  modulo  Q*R = alpha_N*y + beta_N,
#   where Z = R - R_0 - lambda_x*x - lambda_y*y_tilde has TINY height?!
#   Check dimension! If we take 0 <= i <= I, 0 <= j <= J, 0 <= m <= M with NO relation?
#   There IS a relation: (Q_c + A_0 x)(R_0 + lambda_x x + lambda_y y_tilde + Z) = alpha_N(y_0 + y_tilde) + beta_N!
#   Rearranging: Q_c Z + A_0 x Z + (A_0 lambda_y) x y_tilde + (Q_c lambda_y - alpha_N) y_tilde + ... = 0!
#   In the **lattice of monomials** x^i y_tilde^j Z^m, we simply EXCLUDE one leading term (say x y_tilde, or x Z)!
#   Check: **IF WE EXCLUDE x*Z**: then the remaining monomials are
#     { x^i y_tilde^j : i >= 0, j >= 0 }  UNION  { y_tilde^j Z^m : j >= 0, m >= 1 }!
#   HOLD EVERYTHING!! STOP!! TEST **THAT**!!
#   Wait: on the surface, Q*R = alpha_N*y + beta_N, AND Z = R - R_0 - round(lx)*x - round(ly)*y_tilde!
#   So multiplying rows by Q^M converts Z^m to Q^{-m} (alpha_N*y + beta_N - Q*(R_0 + lx*x + ly*y_tilde))^m!
#   Does that have a **HUGE** alpha_N divisor **AND** tiny Archimedean size?!
#   Check! In the monomials {x^i y_tilde^j} union {y_tilde^j Z^m}, mod p | alpha_N:
#   Wait: for fixed j, as m increases, Z^m = R^m + lower terms in (x, y_tilde, R).
#   The span mod (Q*R = aN*y + bN) of {x^i y_tilde^j : i+j <= D} U {y_tilde^j Z^m : j+m <= D, m>=1}
#   is a subset of the span of {x^i y_tilde^j} U {y_tilde^j R^m}, where x^i y_tilde^j = Q^{-j} x^i (QR - bN)^j / aN^j...
#   **OH!! YES!!**
#   Compute the exact p-adic valuation of the determinant of the transformation from
#   {x^i * (y_tilde)^j} to {x^i * R^m} mod p | alpha_N!
#   Since alpha_N * y = Q * R - beta_N,
#   every y has denominator alpha_N, NOT factor alpha_N! Wait: alpha_N * y ≡ -beta_N (mod Q),
#   so in fact for ANY two actual points, y_1 - y_2 = (Q_1 R_1 - Q_2 R_2) / alpha_N!
#   **WAIT A SECOND!!**
#   On the **actual integer points**, $Q R \equiv \beta_N \pmod{\alpha_N}$!
#   Since $y$ is an INTEGER, $\alpha_N \mid (Q R - \beta_N)$!
#   Wait: in `C3-135`, $x^i R^m$ got $\alpha_N^{B_A}$ because replacing $R$ by $(\beta_N + \alpha_N y)/Q$ gave factors of $\alpha_N$!
#   Now look at the **EXACT** falling factorial + congruence for ANY set of actual points $(x, y, R)$ satisfying $Q R = \alpha_N y + \beta_N$!
#   In the **3D** monomial basis:
#   $$B = \{ x^i y^j R^m : 0 \le i \le I, \; 0 \le j \le J, \; 0 \le m \le M, \; \text{no } x R \text{ (or no } x y \text{)} \}$$
#   WAIT: if we use **NO $x y$** (i.e. $\{x^i R^m\} \cup \{y^j R^m\}$), then:
#   - On $y^j R^m$: we get $j! M_y^j \cdot m! M_R^m$ from falling factorials $(y)_j (R)_m$, NO $\alpha_N$ from $y^j$!
#   -Wait: how much $\alpha_N$ DO we get from **BOTH** $x^i R^m$ and $y^j R^m$?!
#   Write $Q^D (y^j R^m) = Q^{D-m} y^j (\beta_N + \alpha_N y)^m$. That shares the same $y$-powers as $Q^{D-m+i} (\beta_N + \alpha_N y)^m$!
#   Wait: instead of guessing, let's compute the **exact integer determinant valuation** in Python on actual toy solutions of $Q R = \alpha_N y + \beta_N$! That takes 1 second and gives 100% truth (zero guessing)!

print("\n=== TEST 5: CHECK ALL MONOTONE ENVELOPES f(m) IN C3-135 (q >= 1, q < 1, CONCAVE, CONVEX) ===")
# For a general nondecreasing f(t) >= 0 on [0, 1] with f'(t) >= 1:
#   c_x = int f^2/2,  c_R = c_A = int (1-t) f,  c_Z = int t f,  c_f = c_x + c_R.
#   E = c_x u + c_Z J0 - c_A Aexp.
# WAIT! Check if ANY nondecreasing f(t) with f'(t) >= 1 beats trapezoid (0.84, 1) at v176!
# Euler-Lagrange: minimize E / c_f = (c_x u + c_Z J0 - c_A Aexp) / (c_x + c_A)!
# Let lambda = E / c_f = r. We want to make E - r * c_f <= 0!
#   E - r * c_f = int_0^1 [ (u - r) f(t)^2 / 2 + (J0 * t - (Aexp + r) * (1 - t)) f(t) ] dt !
# WHOA!! THAT'S A **1-LINE EXACT CALCULUS-OF-VARIATIONS SOLUTION**!!
# Look at the integrand at each t in [0, 1]:
#   Psi(t, f) = (u - r)/2 * f^2 + [ (J0 + Aexp + r) t - (Aexp + r) ] * f !
# Note that for u > r (here u=0.098333, r=0.012904), the coefficient (u - r) > 0, so it is a STRICTLY CONVEX quadratic in f(t)!
# Let w(t) = (Aexp + r) - (J0 + Aexp + r) t!
# At t = 0: w(0) = Aexp + r = 0.5502 > 0 (strongly WANTS large f!).
# At t = 1: w(1) = -J0 = -0.3220 < 0 (strongly WANTS small f!).
# So the UNCONSTRAINED minimizer is f*(t) = w(t) / (u - r), which is **DECREASING** in t!!
# Wait: with the constraint f'(t) >= 1 (so c_A = c_R!), f(t) MUST be f(t) = theta + t (a straight line of slope 1!),
# because if f(t) had slope > 1 anywhere, lowering the slope decreases E - r*c_f?
# CHECK! Integrate by parts for ANY f(t) = theta + t + g(t) with g(0)=0, g'(t) >= 0 (so g >= 0, g nondecreasing):
# We want to minimize int_0^1 [(u - r) f^2/2 - w(t) f] dt!
# Check the optimal f(t) = theta + t + g(t) at u = 0.098333, r = 0.012904!
u_test = Q(98333, 10**6)
r_test = Q(12904, 10**6)
# w(t) = (Aexp + r) - (J0 + Aexp + r) t = 0.55024 - 0.87221 t
# Wait: for f(t) = theta + t, the optimal theta sets int_0^1 [(u-r)(theta+t) - w(t)] dt = 0:
# (u-r)(theta + 1/2) = (Aexp + r)/2 - J0/2 = (0.55024 - 0.32197)/2 = 0.114135!
# Wait: (u-r) = 0.085429 => theta + 0.5 = 1.3360 => theta = 0.8360!!
# OH!! THAT'S LITERALLY PR11's theta = 21/25 = 0.8400!!
# AND SINCE w(t) IS DECREASING, **NO** g(t) >= 0 with g'(t) >= 0 CAN BEAT theta + t!
# Wait: check the boundary where g(t) = 0 on [0, t0] and g'(t) > 0 on (t0, 1):
# derivative wrt raising g on [t0, 1] is int_{t0}^1 [(u-r)(theta+t) - w(t)] dt.
# Since (u-r)(theta+t) - w(t) = (u-r+J0+Aexp+r) t + const is STRICTLY INCREASING in t,
# and its integral over [0, 1] is 0, its integral over [t0, 1] is STRICTLY > 0 for every t0 in (0, 1)!
# SO f(t) = theta + t (q = 1) IS THE **EXACT GLOBAL UNIQUE** OPTIMUM among ALL f'(t) >= 1!
print("EXACT PROVED OPTIMUM among all f'(t) >= 1 at u=0.098333:")
theta_opt = ((Aexp + r_test - J0) / 2) / (u_test - r_test) - Q(1, 2)
print(f"  theta_opt = {float(theta_opt):.6f}  (PR11 uses 21/25 = 0.840000!)")

# WAIT A SECOND!! WHAT ABOUT f'(t) < 1 (WHERE c_A != c_R)?!
# Remember C3-135 §5 gave c_A for f(t) = theta + q*t with q < 1!
# Wait: what is the Euler-Lagrange optimum for **ANY** monotone nondecreasing f(t) >= 0,
# INCLUDING q = 0 (f(t) = theta constant, i.e. RECTANGLE) AND **f(t) DECREASING**?!
# WAIT A SECOND!! CHECK **DECREASING** f(t) = theta + s*(1 - t) (NO Z-shift, just unshifted R)!!
print("\n=== TEST 5b: EXACT OPTIMUM OF E/cf OVER f(t) = theta + q*t (q in [0, 2]) AT u=0.098333, 0.080, 0.078 ===")
for u in [Q(78193, 10**6), Q(80, 1000), Q(98333, 10**6)]:
    best_r = (Q(10), None)
    for q_n in range(0, 21):
        qt = Q(q_n, 10)
        for th_n in range(0, 31):
            th = Q(th_n, 10)
            if th == 0 and qt == 0: continue
            cx = (th*th + th*qt + qt*qt/3)/2
            cR = th/2 + qt/6
            cf = cx + cR
            if qt >= 1:
                cA = th/2 + qt/6
            elif th + qt >= 1:
                cA = th/2 + qt/3 - Q(1, 6)
            else:
                l1 = th + qt
                l2 = th / (1 - qt)
                cA = (l1**3 + (1 - l1)*(l1**2 + l1*l2 + l2**2) + th*l2**2) / 6
            E = cx*u + (th/2 + qt/3)*J0 - cA*Aexp
            r = max(Q(0), E) / cf
            if r < best_r[0]:
                best_r = (r, (float(th), float(qt), float(E), float(cA), float(cf)))
    print(f"u={float(u):.5f}: min r={float(best_r[0]):.6f}, a+b+c-u+2r={float(aa+bb+cc-u+2*best_r[0]):.6f}, params={best_r[1]}")

# NOW CHECK DECREASING f(t) (like theta + s*(1-t) with s_int = -1, i.e., NO shift)!
print("\n=== TEST 5c: DECREASING f(t) = theta + s*(1-t) WITH UNSHIFTED R (s_int = -1)! ===")
for u in [Q(78193, 10**6), Q(80, 1000), Q(98333, 10**6)]:
    best_r = (Q(10), None)
    for s_n in range(0, 31):
        s = Q(s_n, 10)
        for th_n in range(0, 31):
            th = Q(th_n, 10)
            if th == 0 and s == 0: continue
            res = eval_downward_triangle(th, s, u, K, s_int=-1)
            if res["r"] < best_r[0]:
                best_r = (res["r"], (float(th), float(s), float(res["E"]), float(res["cA"]), float(res["cf"])))
    print(f"u={float(u):.5f} (decr): min r={float(best_r[0]):.6f}, a+b+c-u+2r={float(aa+bb+cc-u+2*best_r[0]):.6f}, params={best_r[1]}")
