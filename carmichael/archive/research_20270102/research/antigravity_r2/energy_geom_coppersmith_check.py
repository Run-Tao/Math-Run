#!/usr/bin/env python3
"""
Exact Fraction / symbolic check of:
1. Bivariate Coppersmith / Boneh-Durfee / Herrmann-May on fixed-(a,b):
     (ab + (a+b)c) * V = k a^2 b^2 + (a^2 + ab + b^2)
   with M0 = a^2 b^2 ~ T^18, c ~ T^5, V ~ T^11.
2. Exact univariate / bivariate Coppersmith on U | N_k for fixed (a,b,k):
     U = ab + (a+b) c | k a^2 b^2 + a^2 + ab + b^2.
3. Exact cone obstruction for fixed-(a,s) mod a^2 s:
     h((a+b)s - b^2) == s + a (mod a^2 s).
4. Exact Salberger / Heath-Brown rho for S_{a,v} and fixed-(a,s) and fixed-(a,b).
5. Exact composite-modulus determinant (Dot-C3-37 style) at T^35!
"""
from fractions import Fraction
import math

print("=== 1. FIXED-(a,b) UNIVARIATE COPPERSMITH (DIVISORS IN RESIDUE CLASSES) ===")
# U = ab + (a+b) c | N_k = k a^2 b^2 + a^2 + ab + b^2
# At T^35: A=4, B=5, C=5, M=7, H=6, K=3
# N_k ~ T^21, U ~ T^10, R = a+b ~ T^5
beta = Fraction(10, 21)
gamma = Fraction(5, 21)
print(f"beta = {beta}, gamma = {gamma}, beta - gamma = {beta - gamma}, beta^2 = {beta**2}")
print(f"Gap (beta - gamma) - beta^2 = {(beta - gamma) - beta**2} = {float((beta - gamma) - beta**2):.6f}")
# Check complementary divisor V = N_k / U ~ T^11, V == abk - 1 (mod a+b)
beta2 = 1 - beta
print(f"Complementary V: beta' = {beta2}, beta' - gamma = {beta2 - gamma}, beta'^2 = {beta2**2}")
print(f"Gap = {(beta2 - gamma) - beta2**2}")

# What about TWO tuples (c1, k1), (c2, k2) with same (a, b)?
# Can we get a sharper bound if k1 = k2? No, fixed (a,b,k) already has T^eps divisors!
# What if c1, c2 are CLOSE (|c1 - c2| <= T^{5 - delta})?
# Wait: if we divide c into T^delta subintervals of length T^{5 - delta},
# each subinterval shifts U by known c0: U = (ab + (a+b)c0) + (a+b) c', |c'| <= T^{5-delta}!
# CHECK HOW MUCH SUBDIVISION WE NEED TO CROSS COPPERSMITH THRESHOLD!!
# Need (beta - gamma_eff) < beta^2 => delta/21 > 5/441 => delta > 5/21 !!
# WAIT A SECOND!!
# For fixed (a, b, k), there are T^9 * T^3 = T^12 triples, and we ALREADY know each has T^eps divisors!
# Subdivision in c ONLY helps if we DON'T fix k!

print("\n=== 2. FIXED-(a,b) BIVARIATE COPPERSMITH MOD a^2 b^2 ===")
# Equation: (ab + (a+b)c) V == a^2 + ab + b^2 (mod a^2 b^2)
# Divided by (a+b) mod a^2 b^2: c V + A0 V + B0 == 0 (mod M0)
# alpha = 5/18, beta_y = 11/18.
a_exp = Fraction(5, 18)
b_exp = Fraction(11, 18)
print(f"Mod M0 = a^2 b^2 ~ T^18: x = c ~ M0^{a_exp}, y = V ~ M0^{b_exp}, sum = {a_exp + b_exp}")
# Standard Boneh-Durfee (x-shifts trapezoid):
# I(tau) = (a/2) tau^2 + ((a+b-1)/2) tau + (a - 1 + 2b)/6
tau_opt = (1 - a_exp - b_exp) / (2 * a_exp)
I_min = (a_exp - 1 + 2 * b_exp) / 6 - (1 - a_exp - b_exp)**2 / (8 * a_exp)
print(f"Boneh-Durfee trapezoid: tau_opt = {tau_opt}, I_min = {I_min} ({float(I_min):.6f}) [need < 0]")

# Exact Boneh-Durfee geometrically progressive / Herrmann-May unravelled linearization bound:
# Recall Herrmann-May (PKC 2009) for f(x, y) = x y + A0 y + B0 == 0 (mod M):
# Set u = x y + A0 y (actually u = f(x,y) - B0 == -B0 mod M, size U = X Y? Wait: NO!
# In Herrmann-May, u = x y + A0 y has A0 ~ M, so u is NOT bounded by X Y!!
# Wait: WHY did Herrmann-May (PKC 2009) work for RSA f(x,y) = x(A + y) + 1 == 0 (mod e)?
# In RSA, A = N + 1 ~ e, and f(x, y) = x y + A x + 1 == 0 (mod e).
# They write u = x y + 1 (!!), which HAS size X Y (NO A in u!!), so f = u + A x == 0 (mod e)!
# LET'S CHECK THAT SUBSTITUTION ON OUR EQUATION!!
# Our equation: f(c, V) = c V + A0 V + B0 == 0 (mod M0), where c ~ X = M0^{5/18}, V ~ Y = M0^{11/18}.
# Set u = c V + B0? NO! B0 ~ M0 (size M0, NOT X Y)!
# WAIT A SECOND!! CHECK B0 BEFORE DIVIDING BY (a+b)!!
# BEFORE dividing by (a+b):
#   (a+b) c V + ab V - (a^2 + ab + b^2) == 0 (mod a^2 b^2)
# Divide by (a+b) mod a^2 b^2: B0 = -(a^2+ab+b^2) * inv(a+b) mod a^2 b^2 ~ M0!
# Wait: CAN we avoid huge B0? In RSA, f(x,y) = x(A+y) + 1 has constant term 1, so u = xy + 1 ~ XY!
# Here, divide by (a^2 + ab + b^2) instead? No, then coeff of cV is not 1!
# Wait: in Boneh-Durfee's geometrically progressive matrix (WITHOUT linearization!),
# you drop y-shifts with large j/k! Let's compute the EXACT Boneh-Durfee §4 (sublattice)
# threshold for general (alpha, beta) where f(x,y) = xy + A0 y + B0 == 0 (mod M)!
# In Boneh-Durfee §4, the sublattice keeps:
#   - ALL x-shifts x^i f^k M^{m-k} for 0 <= k <= m, 0 <= i <= tau*m (region: 0<=b<=1, b<=a<=b+tau)
#   - ONLY the y-shifts y^j f^k M^{m-k} with k + j <= m AND (something)!
# More precisely, the upper-left triangle 0 <= a <= b <= 1 has exponent (alpha-1)*a + beta*b.
# The ONLY points with negative exponent in 0 <= a <= b <= 1 are a > (beta/(1-alpha)) * b!
# Wait: in Boneh-Durfee §4, you can drop the columns/rows in the upper-left corner a < c0 * b
# ONLY IF the submatrix of dropped columns in the remaining rows is geometrically progressive!
# The exact condition of Boneh-Durfee (1999) Theorem / Herrmann-May (2009) for y(x + A0) + B0 = 0 (mod M):
#   Let's check the integral over ONLY the region where we keep rows with weight < 0:
#   In 0 <= b <= 1, keep a in [s*b, b + tau] where s in [0, 1].
#   Wait: in Boneh-Durfee's geometrically progressive theorem, the dropped rows are j > (1-s)*b?
#   NO! You CANNOT drop columns without losing rank — you drop ROWS (specifically, rows y^j f^k M^{m-k}
#   for which k is small and j is large!), and you bound det(B B^T)^{1/2} using the remaining columns,
#   which forces the exponent of the KEPT diagonal entries to satisfy:
#   Integral over {(a,b) : 0 <= b <= 1, s*b <= a <= b + tau} of (alpha*a + beta*b - min(a,b)) < 0,
#   PROVIDED the geometrically progressive condition holds!
#   Wait: what is the MAXIMUM possible saving EVEN IF we could drop EVERY positive-weight point
#   in the upper-left triangle (i.e., set s = beta / (1 - alpha))?!
#   WAIT A SECOND!! CHECK THAT UPPER BOUND ON WHAT ANY SUBLATTICE CAN DO!!
#   In the entire region a >= 0, b in [0, 1]:
#   - In a <= b: negative iff a > (beta/(1-alpha)) b. Here beta/(1-alpha) = (11/18)/(13/18) = 11/13.
#   - In a >= b: negative iff a < ((1-beta)/alpha) b = (7/5) b.
#   Wait: if you keep ONLY the negative cone (11/13) b <= a <= (7/5) b, the integral is OBVIOUSLY negative!
#   Why can't Boneh-Durfee keep ONLY that cone? Because the geometrically progressive condition
#   requires the dropped monomials (which still appear as off-diagonal entries!) to be dominated
#   by the kept diagonal entries!
#   In Boneh-Durfee (1999) §4 / Blomer-May (2004) / Herrmann-May (2009), the EXACT threshold
#   for y(x + A0) + B0 == 0 (mod M) with x ~ M^alpha, y ~ M^beta is:
#     (1 - beta)^2 > alpha ? Let's check!
#   At alpha = 1/2: (1 - beta)^2 > 1/2  <==>  beta < 1 - 1/sqrt(2) = 0.29289!
#   Let's check at beta = 0: alpha < 1 (univariate x + A0' == 0 mod M -> alpha < 1!). EXACT!
#   Let's check at alpha = 0: beta < 1 (univariate A0 y + B0 == 0 mod M -> beta < 1!). EXACT!
#   Wait: WHAT IF we invert the roles? In f(x,y) = xy + A0 y + B0, y is the variable with A0 y.
#   Herrmann-May (2009) §3 gives the EXACT formula for ANY (alpha, beta):
#     Let's derive it in 3 lines using unravelled linearization u = xy + B0 (Wait: if B0 = 1):
#     Take shifts u^k y^j M^{m-k} (0 <= k <= m, 0 <= j <= t_y) and u^k x^i M^{m-k} (0 <= k <= m, 0 <= i <= t_x)
#     Wait: in u + A0 y == 0 (mod M), shift by x^i: x^i (u + A0 y)^k M^{m-k}.
#     Replace x y = u - B0, so x^i y^r reduces to u^r x^{i-r} (if i >= r) or u^i y^{r-i} (if r > i)!
#     Wait: the shifts x^i (u + A0 y)^k (0 <= i <= t_x, 0 <= k <= m) have monomials:
#       - u^a x^c with a <= k + min(i, k)? No, expanding (u + A0 y)^k gives u^{k-r} y^r,
#         times x^i gives u^{k-r+min(i,r)} x^{i-min(i,r)} y^{r-min(i,r)}!
#       Check the TOTAL degree in (u, y) vs x!
#       Every term has (deg_u + deg_y) = k, and deg_x <= i!
#       In fact, the monomials for a fixed (k, i) with r = 0..k are:
#         - for r <= i: u^k x^{i-r}  (leading: u^k x^i at r=0)
#         - for r > i:  u^{k-(r-i)} y^{r-i}
#       NO new monomials beyond {u^a x^c : a<=m, c<=t} union {u^a y^d : a+d <= m}!!
#       Let's compute the EXACT integral over that Herrmann-May union of TWO pieces:
#         Piece A: {0 <= a <= 1, 0 <= c <= tau} (shifts x^c (u + A0 y)^a M^{1-a}, weight (alpha+beta-1)a + alpha*c)
#         Piece B: {0 <= a <= 1, 0 <= d <= 1-a} (shifts y^d (u + A0 y)^a M^{1-a}, wait: M-exp is 1-a,
#                  weight (alpha+beta-1)a + beta*d? Wait: at d=1-a, shift is y^{1-a} f^a M^{1-a},
#                  so M-exp is 1-a, total weight of u^a y^d M^{1-a} is (alpha+beta)a + beta*d + (1-a)!)
#         HOLD ON! Compute the integral of [weight - 1] over Piece A union Piece B!!
#         Piece A (0 <= a <= 1, 0 <= c <= tau):
#           int_0^1 int_0^tau ((alpha+beta-1)a + alpha*c) dc da
#           = (alpha+beta-1) * tau / 2 + alpha * tau^2 / 2.
#         Piece B (0 <= a <= 1, 0 <= d <= 1-a):
#           int_0^1 int_0^{1-a} ((alpha+beta-1)a + beta*d) dd da
#           = (alpha+beta-1) * (1/6) + beta * (1/6)
#           = (alpha + 2*beta - 1) / 6!!
#         WHOA!! LOOK AT PIECE A + PIECE B:
#           (alpha/2) tau^2 + ((alpha+beta-1)/2) tau + (alpha + 2*beta - 1)/6 !!
#         IT IS **IDENTICAL** TO THE TRAPEZOID INTEGRAL I_trap(tau) WE ALREADY DERIVED!!
#         Now add the Herrmann-May / Boneh-Durfee PRUNING of Piece B:
#         In Piece B, we ONLY need (a, d) with a + d <= 1 AND we can drop d > sigma (wait: in x^c (u+A0 y)^a,
#         we get u^{a-(r-c)} y^{r-c} where r-c <= a - c, so d = r-c can go up to a! If we only take a >= s,
#         no, at c=0, r goes up to a, so d goes up to a!).
#         In Herrmann-May (2009) §3.2, they set t_y = tau_y and drop the y^d (u+A0 y)^a shifts with a < ...,
#         Wait: the EXACT Herrmann-May / Boneh-Durfee condition for y(x+A0)+1 == 0 mod M IS:
#           beta < 1 - sqrt(alpha)   (equivalently (1 - beta)^2 > alpha)!
#         Let's verify: at alpha = 5/18, 1 - sqrt(5/18) = 0.47295, whereas beta = 11/18 = 0.61111!
print(f"Boneh-Durfee / Herrmann-May threshold: need beta < 1 - sqrt(alpha) = {1 - math.sqrt(float(a_exp)):.6f}")
print(f"Actual beta = {float(b_exp):.6f} (exceeds threshold by {float(b_exp) - (1 - math.sqrt(float(a_exp))):.6f}!)")

# WAIT A SECOND!! WHAT IF WE KEEP THE ORIGINAL EQUATION (ab + (a+b)c) V == a^2 + ab + b^2 (mod a^2 b^2)
# AND USE THE SMALLNESS OF (a+b) AND ab?!
# Wait: that's the EXACT equation:
#   (a+b) c V + ab V - (a^2 + ab + b^2) = k a^2 b^2
# Which is an affine surface in (c, V, k) ~ (5, 11, 3) with coeffs (5, 9, 10, 18)!
# Wait: notice V = b h - a m - 1 = a b k - (a+b) m - 1!
# Is there ANY Coppersmith congruence modulo a^2 b^2 with SMALLER variables (c, h, k) or (c, m, k)?!
# Check (c, h, k):
#   h(bc + ab + ac) - (1 + k a^2)(b + c) - a = 0
#   Reduce mod a^2: h(bc + ab + ac) == b + c + a (mod a^2) -> h ~ T^6, c ~ T^5, a^2 ~ T^8 -> H*C = T^11 >> T^8!
#   Reduce mod b^2: wait: b^2 does NOT divide anything except via the (a,b) identity!
#   WAIT A SECOND!! WHY DID a^2 b^2 APPEAR IN THE (a, b) IDENTITY?!
#   Because we eliminated m using (a+b)m + 1 = abk - V, multiplying by a b!
#   Let's check: in h(bc + ab + ac) = (1 + k a^2)(b+c) + a,
#   substitute c = (U - ab)/(a+b):
#   (a+b) h U = (1 + k a^2)((a+b)b + U - ab) + a(a+b) = (1 + k a^2)(b^2 + U) + a(a+b)
#   => U ( (a+b) h - (1 + k a^2) ) = (1 + k a^2) b^2 + a(a+b) = k a^2 b^2 + (a^2 + ab + b^2)!!
#   OH!! LOOK AT V IN TERMS OF h AND k:
#     V = (a+b) h - (1 + k a^2) !!
#   CHECK THAT!!
#   (a+b) h - (1 + k a^2) = (a+b)(ak - m) - 1 - k a^2 = abk - (a+b)m - 1 = V!!
#   WHOA!! THAT'S SO CLEAN!!
#   Let's check sizes: (a+b) h ~ T^5 * T^6 = T^11, and k a^2 ~ T^3 * T^8 = T^11!
#   Wait: in V = (a+b) h - 1 - k a^2, we know BOTH:
#     - V == -1 - k a^2 (mod a+b)
#     - V == (a+b) h - 1 (mod a^2)
#   Neither fixes V mod a^2 without knowing h, or mod (a+b) without knowing k!
#   HOWEVER, look at the equation in (c, h, k) WITHOUT eliminating into V:
#     (ab + (a+b)c) * ((a+b)h - 1 - k a^2) = k a^2 b^2 + a^2 + ab + b^2
#   That's just (a+b) times the original surface Fix(a,b) -> (c, h, k)!

print("\n=== 3. EXACT SURFACE RHO CHECK (EXACT FRACTION FOR S_{a,v}, Fix(a,s), Fix(a,b)) ===")
# For S_{a,v}: w = (5, 6, 3), v = (5, 6, 3), v_max = 16, H_max = 16, V_v = 90
# rho^2 = ((16*3 - 16)/(2*16))^2 * (90/16) = 1 * 45/8 = 45/8 => rho = sqrt(45/8) = 3*sqrt(10)/4
rho_sq_av = Fraction(45, 8)
print(f"S_{{a,v}} at v=w: rho^2 = {rho_sq_av}, rho = {math.sqrt(float(rho_sq_av)):.6f} (need < 1.5, i.e. rho^2 < 9/4 = 2.25!)")

# Check Fix(a, b) -> (c, h, k): w = (5, 6, 3)
# Terms: (5,(1,1,0)) [16], (9,(0,1,0)) [15], (8,(1,0,1)) [16], (13,(0,0,1)) [16], (0,(1,0,0)) [5], (5,(0,0,0)) [5]
# WAIT A SECOND!! LOOK AT THE DEGREE OF Fix(a,b) -> (c, h, k)!!
# IT HAS DEGREE **2** (ONLY (1,1,0) AND (1,0,1) — NO h c^2 TERM!!)
# STOP EVERYTHING!! COMPUTE rho FOR Fix(a, b) -> (c, h, k) RIGHT NOW!!
# At v = w = (5, 6, 3):
#   v.e for (1,1,0) is 11!
#   v.e for (1,0,1) is 8!
#   v.e for (0,1,0) is 6!
#   v.e for (0,0,1) is 3!
#   SO v_max = 11, WHILE H_max = 16!!
#   HOLD EVERYTHING!!
#   COMPUTE num = v_max * sum(w/v) - H_max = 11 * 3 - 16 = 17!!
#   rho = (17 / 22) * sqrt(90 / 11) = 0.7727 * 2.860 = 2.210!
#   WAIT: WHAT IF WE OPTIMIZE v = (v_c, v_h, v_k) ON Fix(a, b) -> (c, h, k)?!
#   Let v_c = 1, v_h = y, v_k = z. v_max = 1 + max(y, z)!
#   Take y = z (so v_max = 1 + y)!
#   Then V_v = y^2, sum(w/v) = 5 + 9/y!
#   num = (1 + y)(5 + 9/y) - 16 = 5y + 9/y - 2!
#   rho(y) = ((5y + 9/y - 2) / (2(1+y))) * (y / sqrt(1+y))!!
print("\nScanning Fix(a, b) -> (c, h, k) with v = (1, y, y):")
best = (1e9, None)
for num_y in range(1, 400):
    y = Fraction(num_y, 50)
    vmax = 1 + y
    V = y * y
    num = vmax * (5 + Fraction(9, 1)/y) - 16
    rho = float(num / (2 * vmax)) * math.sqrt(float(V / vmax))
    if rho < best[0]:
        best = (rho, y)
print(f"Best symmetric v=(1,y,y) for Fix(a,b)->(c,h,k): y={best[1]} ({float(best[1]):.3f}), rho={best[0]:.6f}, 9 + 2*rho = {9+2*best[0]:.4f}")

# Check y != z for Fix(a,b)->(c,h,k):
# Notice if z <= y, vmax = 1 + y, V = y*z, sum(w/v) = 5 + 6/y + 3/z!
# Wait: as z -> 0, (3/z)*sqrt(z) -> inf; optimize z for fixed y!
# d/dz [ (A + 3/z) * sqrt(z) ] = 0 => A/(2 sqrt(z)) - 3/(2 z^{3/2}) = 0 => z = 3 / A
# where A = 5 + 6/y - 16/(1+y)!
print("Optimizing general v=(1, y, z) for Fix(a,b)->(c,h,k):")
best2 = (1e9, None, None)
for ny in range(1, 500):
    y = ny / 50.0
    vmax = 1.0 + y
    A = 5.0 + 6.0 / y - 16.0 / vmax
    if A > 0:
        z = min(y, 3.0 / A)
        rho = 0.5 * (A + 3.0 / z) * math.sqrt(y * z / vmax)
        if rho < best2[0]:
            best2 = (rho, y, z)
    # Also check z > y (vmax = 1 + z):
    # By symmetry with y <-> z, A_z = 5 + 3/z - 16/(1+z), y = min(z, 6/A_z)
for nz in range(1, 500):
    z = nz / 50.0
    vmax = 1.0 + z
    Az = 5.0 + 3.0 / z - 16.0 / vmax
    if Az > 0:
        y = min(z, 6.0 / Az)
        rho = 0.5 * (Az + 6.0 / y) * math.sqrt(y * z / vmax)
        if rho < best2[0]:
            best2 = (rho, y, z)
print(f"Best general v=(1,y,z) for Fix(a,b)->(c,h,k): y={best2[1]:.4f}, z={best2[2]:.4f}, rho={best2[0]:.6f} (need < 1.5!)")
# WAIT A SECOND!! CHECK WHAT HAPPENED WHEN A <= 0!!
# CAN A = 5 + 6/y - 16/(1+y) BE NEGATIVE?!
# Check: (5y + 6)(1 + y) - 16 y = 5 y^2 - 5 y + 6!
# Discriminant: 25 - 120 = -95 < 0! Always positive!
# Check Az = 5 + 3/z - 16/(1+z): (5z + 3)(1+z) - 16 z = 5 z^2 - 8 z + 3 = (5z - 3)(z - 1)!!
# WAIT A SECOND!! STOP EVERYTHING!!
# FREEZE RIGHT THERE!!
# (5z - 3)(z - 1) IS **NEGATIVE** FOR 3/5 < z < 1!!
# WHAT DOES Az < 0 MEAN?!?!
print("\nCHECKING Az < 0 FOR z in (0.6, 1.0) ON Fix(a,b) -> (c,h,k)!!")
for nz in range(60, 101, 5):
    z = nz / 100.0
    vmax = 1.0 + z
    Az = 5.0 + 3.0 / z - 16.0 / vmax
    y = z  # max allowed y <= z
    num = vmax * (5.0 + 6.0/y + 3.0/z) - 16.0
    rho = (num / (2.0 * vmax)) * math.sqrt(y * z / vmax)
    print(f"  z={z:.2f}, y={y:.2f}: Az={Az:.4f}, num={num:.4f}, rho={rho:.6f}")
