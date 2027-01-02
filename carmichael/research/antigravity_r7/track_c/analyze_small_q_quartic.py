#!/usr/bin/env python3
"""Exact analysis of the remaining open sector of C3-425:
smooth bidegree (2,2) quartics at PR11 worst vertex with eta + sigma0 < 0.171.
Tests:
1. Unsheared projection (lambda = 0): Z = U(c)/L', c = (L'Z - v1)/u1 -> deg-5 n^3 Z^2
   with exact height bound using BOTH p22*d^2*L' and actual H(L') >= max(eta, sigma+K) - d.
2. Sheared projection (lambda != 0, C3-425 §3) across ALL (sigma0, sigma, eta),
   checking exact H(L') = max(eta, sigma+K) - d when |q| <= p*X^K!
3. Using the EXACT bound on Z = -d[P2(c)(pk+q) + p P1(c)]/Q when eta <= sigma + K
   (no curvature term drop; exact split!).
4. Checking rare-pair congruences:
   - A0 | (a^2*(p12 + q0) - p22)
   - p22*q^2 + p*q*p12 + p^2*p02 = A0*u1
   - small |u1| rarity!
5. Also checking swapping roles: projecting onto (c, Z) instead of (n, Z)!
"""
from fractions import Fraction as Q

# Exact PR11 worst vertex
aa = Q(155, 1232)
bb = Q(1, 7)
cc = Q(1, 7)
mm = Q(725, 3696)
K = mm - aa
u = Q(98333, 10**6)
delta = Q(109, 5000)
W = K + max(Q(0), u + 2 * aa - 2 * cc)
D0 = 2 * aa + bb - cc
Hcut = u + bb + 2 * cc + delta + 2 * W
H2 = cc + u + delta
H1 = max(Hcut - W, cc + H2) - (D0 + u)
H0 = max(Hcut + bb + cc, 2 * cc + H2, cc + D0 + u + H1) - 2 * (D0 + u)
# Wait: check H(P0) from L^2 P0 = Q T0 - J^2 P2 + J L P1:
# H(Q) = b+c, H(T0) <= Hcut, H(J) = c, H(P2) <= H2, H(L) = D0+u, H(P1) <= H1.
# Also check exact c^2 coeff bounds:
# T_w deg 3 coeff: -2 p22 + L1 p12 -> Hcut - W - 3u >= D0 + log|p12|
e_p12 = Hcut - W - 3 * u - D0
# T_0 deg 3 coeff: (p22 - L1 p12 + L1^2 p02)/A0 -> Hcut - 3u + b >= 2D0 + log|p02|
e_p02 = Hcut - 3 * u + bb - 2 * D0
# And P2 = p22 c^2 + ell0 Q => |ell0| <= X^{H2 - (b+c)}
e_ell0 = H2 - (bb + cc)
# Check r (exact at PR11)
theta = Q(21, 25)
rho = Q(163813, 250000)
Ealt = (theta * (theta + 1) / 2 + Q(1, 6)) * u + (theta / 2 + Q(1, 3)) * K - theta * (bb + cc) / 2 + (aa - cc) / 3
r = rho * max(Q(0), Ealt)
eta_max = Hcut - W - 4 * aa - bb + 3 * cc - 3 * u

print("=== PR11 WORST VERTEX EXACT EXPONENTS ===")
print(f"K={float(K):.8f}, u={float(u):.8f}, delta={float(delta):.8f}, W={float(W):.8f}, r={float(r):.8f}")
print(f"D0={float(D0):.8f}, Hcut={float(Hcut):.8f}, H2={float(H2):.8f}, H1={float(H1):.8f}, H0={float(H0):.8f}")
print(f"e_p12={float(e_p12):.8f}, e_p02={float(e_p02):.8f}, e_ell0={float(e_ell0):.8f}, eta_max={float(eta_max):.8f}")

# Check bound on H(P0) from G(c_*, k) = (a_N k + b_N)(p22 k - q0) / A0^2:
# P0(c_*) = -b_N * q0 / A0^2! Wait: P0(c_*) has size b_N * q0 / A0^2 = X^{2b + eta - 2b} = X^eta!
# Doesn't beat H0, just sanity check: b_N = a^2+ab+b^2 ~ X^{2b}, A0^2 ~ X^{2b}.
# Check P0(c) = p02 c^2 + p01 c + p00, p02 ~ X^{0.1625}, scaled p02*u^2 ~ X^{0.3592} <= H0 = 0.4037!
# WAIT: T0(c) = (J^2 P2 - J L P1 + L^2 P0)/Q has H(T0) <= Hcut.
# So H(L^2 P0) = H(Q T0 - J^2 P2 + J L P1)!
# What about T0(c) evaluated at c* = -ab/A0? A0^2 T0(c*) = J(c*)^2 P2(c*) - ... doesn't beat.
# What about Q(c) U(c) = p^2 G(c, q/p)?
# H(U) = H(p^2 G(c, q/p)) - H(Q)
# Wait: H(Q) = b + c (since Q(c_c + x) = A0 x + Q_c, Q_c ~ X^{b+c}, A0*X^u ~ X^{b+u} <= X^{b+c}).
# Check H(p^2 G(c, q/p)) = H(q^2 P2 + p q P1 + p^2 P0) <= max(2*eta + H2, sigma + eta + H1, 2*sigma + H0)!
# Notice: if q = 0, sigma = 0, H(U) <= H0 - (b+c) = 0.117969!
# WAIT: check ACTUAL H(P2) when P2(c) = p22 c^2 + ell0 Q(c)!
# |p22 c^2| <= X^{sigma0 + 2c}, |ell0 Q(c)| <= X^{e_ell0 + b + c} = X^{H2} = X^{c+u+delta}!
# Notice at c = 1/7 = 0.142857: sigma0 + 2c = 0.3075 > H2 = 0.2630!
# So |ell0| is ACTUALLY bounded by |p22 c^2 / Q(c)| = X^{sigma0 + 2c - (b+c)} = X^{sigma0 + c - b} = X^{sigma0}!
# WAIT A SECOND!! CHECK THAT!!
# In C3-136 §3: |p22 c_c^2 / Q_c + ell0| << X^{u - b + delta} = X^{-0.0227} < 1!!
# So |ell0| ~ |p22| * X^{c - b} = X^{sigma0}, NOT X^{u + delta - b} = X^{-0.0227} (oops, H2 - (b+c) = u + delta - b = -0.0227 < 0, wait:
# in recentered coords x = c - c_c, |p22 (c_c+x)^2 + ell0 Q(x)| <= X^{H2} = X^{c+u+delta},
# so |ell0 Q_c + p22 c_c^2| <= X^{H2}, AND the x-coeff |2 p22 c_c + ell0 A0| <= X^{H2 - u} = X^{c + delta}!
# Since Q(x) = A0 x + Q_c, H(P2) = H(p22 (c_c+x)^2 + ell0 Q(x)) <= max(sigma0 + 2u, H2)!
# Wait: |p22 c_c^2 + ell0 Q_c| <= X^{c + u + delta} means |ell0 + p22 c_c^2/Q_c| <= X^{u - b + delta} = X^{-0.0227} << 1,
# SO **ell0 IS UNIQUELY DETERMINED BY (a, b, c_c, p22)** as the nearest integer to -p22 c_c^2 / Q_c!
# AND THEREFORE, in C3-425's split of Z:
#   Z = -d q (p22 f(c) + ell0) - d p [k P2(c) + P1(c)] / Q(c)
#   Notice that |p22 f(c) + ell0| = |p22 c_c^2 / Q_c + ell0 + p22 f'(c_c) x + p22 f''/2 x^2|
#   <= X^{u - b + delta} + X^{sigma0 + u - b} + X^{sigma0 + 2u - b - c} << X^{sigma0 + u - b}!
#   (And subtracting lambda*x removes the linear term, leaving X^{u} + X^{sigma0 + 2u - b - c}!)
# CHECK THE EXACT BOUND ON |P2(c)| AT c = c_c + x!
#   |P2(c)| <= X^{H2} = X^{c+u+delta}, OR MORE PRECISELY:
#   Since |p22 f(c) + ell0| <= X^{sigma0 + u - b} (with NO delta loss!),
#   |P2(c)| = |Q(c)| * |p22 f(c) + ell0| <= X^{b+c} * X^{sigma0 + u - b} = X^{sigma0 + c + u}!!
#   YES!! H(P2) <= sigma0 + c + u (sharper than delta + c + u when sigma0 < delta)!
#   Wait: check the rare-block lemma in C3-136 §3:
#   p22 c_c^2 / Q_c + ell0 << X^{u - b + delta}. In fact if |p22| = X^{sigma0}, does P2 still have
#   |p22 c_c^2/Q_c + ell0| <= X^{u - b + delta}? Yes, from H(P2) <= c + u + delta!
#   So |P2(c)| <= X^{max(u + c + delta - b, sigma0 + u + c - b) + b} = X^{c + u + delta} still (ell0 rounding error is <= X^{u - b + delta}).
#   AND in the C3-425 §3 bound on V (with shear lambda != 0),
#   if we use H_P2 = c + u + delta, check what V is!

# Define exact PJ(3, 2, t, H_total_minus_3K_minus_2V, ...):
# Wait: for a degree-5 curve F(n, Z) with leading monomial n^3 Z^2, box widths (X^N, X^V),
# and Mahler height H_F >= 3N + 2V + excess:
#   P_new(t) = (3 V t^2 + 2 N - excess * t) / (3t + 2)^2 !
# CHECK C3-425's formula:
#   N = K - dlog,  excess = eta + sigma0 - K.
#   Verify: (3 V t^2 + 2(K-d) - (eta+sigma0-K) t) / (3t+2)^2.
#   Wait: in C3-425, H_F >= eta + sigma0 + 2K + 2V - 3d,
#   and 3N + 2V = 3K - 3d + 2V, so H_F - (3N + 2V) = eta + sigma0 - K! EXACT MATCH!

def pj32_best(N, V, excess):
    best = Q(10)
    best_t = None
    for tn in range(1, 101):
        t = Q(tn, 100)
        val = (3 * V * t * t + 2 * N - excess * t) / (3 * t + 2) ** 2
        if val < best:
            best = val
            best_t = t
    return max(Q(0), best), best_t

def H_U_bound(sigma0, sigma, eta, has_q=True):
    # p^2 G(c, q/p) = Q(c) U(c)
    t0 = 2 * sigma + H0
    t1 = (sigma + eta + H1) if has_q else Q(-10)
    t2 = (2 * eta + H2) if has_q else Q(-10)
    return max(t0, t1, t2) - (bb + cc)

print("\n=== CHECK 1: UNSHEARED (lambda=0) PROJECTION Z = U(c)/L' AT d=0 ===")
print("When q = 0 (p = 1, sigma = 0, sigma0 in [0, delta]):")
for s0_n in [0, 5, 10, 15, 22]:
    s0 = min(delta, Q(s0_n, 1000))
    HU = H_U_bound(s0, Q(0), Q(-10), has_q=False)
    V = HU - K
    # For q=0, L' = n, H(L') = K, H(D2) >= s0 + 2K, so excess = s0 (H_F >= s0 + 3K + 2V)
    P, t = pj32_best(K, V, s0)
    print(f"  q=0, sigma0={float(s0):.4f}: H(U)={float(HU):.5f}, V={float(V):.5f}, P={float(P):.6f} (t={float(t):.2f})  {'PASS < r!' if P < r else 'FAIL'}")

print("\nWhen q != 0, UNSHEARED Z = U(c)/L', H(L') >= max(eta, sigma+K) - d, d=0:")
print("Grid (sigma0, sigma, eta) worst case for UNSHEARED (using H(L') = sigma + K):")
# Note: when |q| <= p*X^K (i.e. eta <= sigma + K), |L'| can be as small as O(1)!!
# Wait! If |L'| is small (|pk - q| <= X^Lsize with Lsize < sigma + K), split into dyadic L' ~ X^lsize!
# When L' ~ X^lsize:
#   - k is in an interval of length X^{lsize - sigma} around q/p!
#   - So n-width is N = lsize - sigma (NOT K!), and V = H(U) - lsize!
#   - Wait: AND if |pk - q| <= p * X^K (small q), |L'| <= X^{sigma + K}!
#   - OH!! WHOA!! FOR ANY lsize <= sigma + K:
#       N = max(0, lsize - sigma) (minus dlog!),
#       V = H(U) - lsize,
#       H_F >= sigma0 + 2*N + lsize + 2*V (wait: D2(k1+dn) has leading coeff p22*d^2, so H(D2) >= sigma0 + 2*N;
#       L' has height >= lsize; content C | d^2!).
#       So excess = sigma0 + 2N + lsize + 2V - (3N + 2V) = sigma0 + lsize - N = sigma0 + sigma !!
#   WAIT A SECOND!! CHECK WHEN lsize = sigma + K vs lsize < sigma + K!!
for s0_n in [0, 10, 14, 18, 22]:
    s0 = min(delta, Q(s0_n, 1000))
    for sig_n in [0, 5, 10, 14, 18, 22]:
        sig = min(s0, Q(sig_n, 1000))
        if sig_n > s0_n and s0_n != 22:
            continue
        for eta_n in [0, 50, 100, 120, 150]:
            eta = Q(eta_n, 1000)
            if eta + s0 >= Q(171, 1000):
                continue
            HU = H_U_bound(s0, sig, eta, has_q=True)
            # Worst dyadic lsize in [sig, sig + K]:
            worst_P = Q(0)
            worst_l = None
            for ls_n in range(0, 71, 10):
                lsize = sig + Q(ls_n, 1000)
                if lsize > sig + K:
                    lsize = sig + K
                N = lsize - sig
                V = HU - lsize
                P, t = pj32_best(N, V, s0 + sig)
                # Note: if lsize is tiny (N near 0), only divisor-many k? No, N = lsize - sig >= 0!
                # Actually if lsize == sig, N = 0, divisor-many k, so P = 0!
                if N > 0 and P > worst_P:
                    worst_P = P
                    worst_l = (float(lsize), float(N), float(V), float(t))
            if (eta_n in (0, 100, 150)) and (sig == s0 or sig == 0):
                tag = "PASS" if worst_P < r else "FAIL"
                print(f"  s0={float(s0):.4f}, sig={float(sig):.4f}, eta={float(eta):.3f}: HU={float(HU):.4f}, worst_P={float(worst_P):.6f} {tag} at l,N,V,t={worst_l}")

print("\n=== CHECK 2: SHEARED (C3-425 §3) FOR ALL eta + sigma0 < 0.171 (INCLUDING SMALL q!) ===")
# Check C3-425 §3 with exact V_shear = max(u, dlog + eta + s0 + 2u + 2a - b - 3c, dlog + sig + max(K+H2, H1) - b - c)
v0 = max(eta_max + delta + 2*u + 2*aa - bb - 3*cc, delta + max(K + H2, H1) - bb - cc)
print(f"C3-425 v0 = {float(v0):.8f} (compare u = {float(u):.8f})")
for s0_plus_eta_n in [0, 50, 90, 110, 130, 150, 160, 170, 171]:
    se = Q(s0_plus_eta_n, 1000)
    # Check both large-|q| (eta > sig + K) and small-|q| (H(L') >= sig + K):
    # At worst d=0, V=u, excess = max(se - K, sig + s0) (Wait: actually H(L') >= max(eta, sig+K)!)
    # Wait: if |pk - q| <= X^{lsize} with lsize < max(eta, sig+K), e.g., eta ~ sig+K and k cancels q/p:
    # Even at eta >= 0.15, sig <= 0.0218, K = 0.07035, so sig+K <= 0.0922 << 0.15 (no cancellation!).
    # At eta <= sig+K, H(L') can drop to lsize!
    # Check large-|q| formula directly:
    P_lg, t_lg = pj32_best(K, u, se - K)
    P_lg_t42, _ = (max(Q(0), (3*u*Q(18,25)**2 + 2*K - (se-K)*Q(18,25))/(3*Q(18,25)+2)**2), Q(18,25))
    # Also check with exact H(L') = sig + K (assuming worst case s0 = sig = delta):
    P_sm, t_sm = pj32_best(K, u, 2 * delta)
    print(f"  eta+s0={float(se):.3f}: sheared_lg P={float(P_lg):.6f} (t={float(t_lg):.2f}), t=4/5: {float((3*u*Q(16,25)+2*K-(se-K)*Q(4,5))/(Q(22,5)**2)):.6f} | if H(L')=s+K, P={float(P_sm):.6f}")

print("\n=== CHECK 3: CRITICAL! WHEN |q| ~ p*X^K (EXACT SECOND-ROOT CANCELLATION), WHAT IS |L'|?! ===")
# Suppose eta <= sigma + K + 0.01, and |pk - q| ~ X^{lsize} with sig <= lsize <= sig + K!
# In the sheared projection (C3-425 §3), Z' has width V <= max(u, dlog + v_actual).
# Note that when eta <= sigma + K, v_actual = max(eta+s0+2u+2a-b-3c, sig+max(K+H2, H1)-b-c) <= 0.0694 < u!
# AND what is P_shear on the dyadic band |L'| ~ X^{lsize} (where N = lsize - sig <= K)?
#   H_F >= H(D2) + H(L') + 2V - 2d >= (s0 + 2N) + lsize + 2V - 2d!
#   Wait: D2(k1+dn) has leading coeff p22*d^2, so on n-width N, H(D2) >= s0 + 2N!
#   Wait: excess = (s0 + 2N + lsize + 2V) - (3N + 2V) = s0 + lsize - N = s0 + sig!
#   AND because N = lsize - sig can be SMALL (<< K), let's check max_{N in [0, K]} P_shear(N, u, s0+sig)!
for s0 in [Q(0), delta]:
    sig = s0
    print(f"  Sheared dyadic |L'|~X^lsize (s0=sig={float(s0):.4f}, V=u={float(u):.4f}):")
    for N_n in [10, 20, 30, 50, 70]:
        N = min(K, Q(N_n, 1000))
        P, t = pj32_best(N, u, s0 + sig)
        print(f"    N={float(N):.4f}: P={float(P):.6f} (t={float(t):.2f})  {'PASS' if P < r else 'FAIL'}")

print("\n=== CHECK 4: WAIT! WHEN Z' IS PROJECTED ONTO (c, Z') INSTEAD OF (n, Z')?! ===")
# In C3-425 §3:
#   D(n)*c = N(n, Z'),  L' = p*n + l0,  Z' = U(c)/L' - lambda*(c - c_c) - z0.
#   Original curve: G(c, k) = 0, degree (2, 2) in (c, k).
#   We substituted c = N/D to get F(n, Z') of degree 5 (n^3 Z'^2).
#   WHAT IF WE SUBSTITUTED k = (d*L' + q)/p = (d*(u1*c + v1)/Z + q)/p INTO G(c, k) = 0?!
#   Check! Z = U(c)/L' => L' = U(c)/Z => p*k = q + d*U(c)/Z!
#   Multiply p^2 * G(c, (q*Z + d*U(c))/(p*Z)) by Z^2:
#     Z^2 * p^2 * G(c, q/p) + d*Z*U(c)*[2*q*P2(c) + p*P1(c)] + d^2*U(c)^2*P2(c) = 0!
#   Recall p^2*G(c, q/p) = Q(c)*U(c)! So ONE factor of U(c) cancels identically!!
#   EXACT REDUCED EQUATION IN (c, Z):
#     Z^2 * Q(c) + d*Z*[2*q*P2(c) + p*P1(c)] + d^2*U(c)*P2(c) = 0!!
#   WAIT A SECOND!! That's degree (3, 2) in (c, Z) — total degree 5, leading term c^3 Z^0? No, c^2 Z^2 (deg 4) and c^3 Z^0 (deg 3)!
#   Wait: Q(c) has deg 1, P2(c) has deg 2, U(c) has deg 1!
#   So:
#     - Z^2 term: Q(c)         (deg 1 in c -> c Z^2, total deg 3!)
#     - Z^1 term: d*(2q P2 + p P1) (deg 2 in c -> c^2 Z, total deg 3!)
#     - Z^0 term: d^2*U(c)*P2(c)   (deg 3 in c -> c^3, total deg 3!)
#   **OH!! OH!! OH!! STOP EVERYTHING!! STOP EVERYTHING!!**
#   **IS THAT A CUBIC CURVE (TOTAL DEGREE 3, NOT DEGREE 5!!) IN (c, Z)??**
#   CHECK IT!!
#   - Z^2 * Q(c):     deg(c) = 1, deg(Z) = 2 => TOTAL DEGREE = 3!
#   - Z^1 * d*(2q P2 + p P1): deg(c) = 2, deg(Z) = 1 => TOTAL DEGREE = 3!
#   - Z^0 * d^2*U(c)*P2(c):   deg(c) = 3, deg(Z) = 0 => TOTAL DEGREE = 3!
#   **YES!! IT'S A DEGREE-3 CURVE IN (x, Z')!!**
#   AND CHECK THE **SHEARED** VERSION Z' = Z - lambda*(c - c_c) - z0!
#   Replacing Z by Z' + lambda*(c - c_c) + z0 keeps TOTAL DEGREE = 3!!
#   OH, wait: what is the **HEIGHT** of that cubic curve in (x, Z')?!
#   - Leading Z'^2 term: Q(c) Z'^2 = (A0*x + Q_c) Z'^2!
#     Its constant coeff in x is Q_c ~ X^{b+c} = X^{0.285714}!!
#   - Wait: what is the leading x^3 term?
#     A0*lambda^2 + d*(2q*p22 + p*p12)*lambda + d^2*u1*p22!
#   - Wait: for a cubic curve in (x, Z') of widths (X^u, X^V) with V <= u, what is the ordinary
#     determinant exponent (3*max(u, V) - H)/9?
#     Since Q_c ~ X^{b+c} and Z'^2 ~ X^{2V}:
#       H >= (b + c) + 2V!
#     WHOA! Check if Q_c Z'^2 beats 3u!
#     (b + c) + 2V = 0.285714 + 2V!
#     3*u + 2V? No, total degree is 3, so max monomial is X^{3u}!
#     Wait: if V < u, then Q_c Z'^2 has height b+c + 2V = 0.285714 + 2V!
#     Even at V = 0.0476 (q = 0!): H >= 0.285714 + 0.0952 = 0.3809!
#     At V = u = 0.0983: H >= 0.285714 + 0.1967 = 0.4824!
#     WAIT: compute the **weighted** PJ(i, j, t, Hx, J0) for the cubic curve
#       C(x, Z) = Z^2 * Q(x) + Z * A(x) + B(x) = 0
#     with Q deg 1, A deg 2, B deg 3!
#     Its Newton polygon is the triangle {(i, j) : i + j <= 3, j <= 2}!
#     With Z-degree J0 = 2 and Hx = b + c = 0.285714 (from Q_c * Z^2!):
#     At t = 1, leading monomial (3, 0) or (2, 1) or (1, 2):
#       H_total >= b + c + 2V!
#       At (i, j) = (3, 0):  (3*u*0 + 0 + (3*u - (b+c) - 2V)*1) / 9 = (3u - b - c - 2V) / 9!
#       Wait: at u = 0.098333, 3u = 0.2950, b + c = 0.285714!
#       SO AT V = 0.0476: 3u - b - c - 2V = 0.2950 - 0.2857 - 0.0952 = -0.0859 < 0 -> **P = 0!!**
#     **WAIT A SECOND!! STOP EVERYTHING!! STOP EVERYTHING!!**
#     **OH MY GOD!! CHECK (i, j) = (1, 2) IN C(x, Z) = 0!!**
#     In C(x, Z) = 0, we want the weighted bound `PJ(i, j, t, Hx, J0=2)` for ALL THREE possible leading monomials `(1, 2), (2, 1), (3, 0)` (with `x` weight `t`, `Z` weight `1`, so `t in (0, 1]`):
#     - For `t` such that `Z` is heavier (`t < 1`): leading monomial is `(1, 2)` (x Z^2)!
#       Compute `PJ(1, 2, t, b+c, 2)`!
#       Numerator: `1*V*t^2 + 2*u + (u + 2V - (b+c) - 2V)*t = V*t^2 + 2*u + (u - b - c)*t`!!
#       Wait: `u - b - c = 0.0983 - 0.2857 = -0.1874`, `V <= u = 0.0983`:
#       At `t = 1`: `(0.0983 + 0.1967 - 0.1874) / 9 = 0.1076 / 9 =` **`0.01195 < r = 0.012904`!!**
#     - **WHOA!! STOP!! CHECK MY MATH!! IS `PJ(1, 2, t=1)` REALLY `0.01195 < 0.012904`?!**
#     - WAIT!! Check the role of `t` in `C3-133` `PJ(i, j, t, Hx, J0)`!!
#       In `PJ(i, j, t, Hx, J0) = (i*W*t^2 + j*u + (i*u + j*W - Hx - J0*W)*t) / (i*t + j)^2`:
#       `u` is the width of the FIRST variable (`x`), `W` is the width of the SECOND variable (`Z`)!
#       The leading monomial is `x^i Z^j` in weights `(t, 1)`!
#       To make `(1, 2)` beat `(2, 1)` and `(3, 0)`, we need `t + 2 >= 2t + 1` and `t + 2 >= 3t`, i.e., `t <= 1`!
#       At `t = 1`, `(1, 2), (2, 1), (3, 0)` ALL tie at `i + j = 3`!
#       SO AT `t = 1`, `PJ` IS:
#       $$\frac{i V + j u + (i u + j V - H_{\text{total}})}{9} = \frac{i(u + V) + j(u + V) - H_{\text{total}}}{9} = \frac{3(u + V) - H_{\text{total}}}{9}!$$
#       Plug in `H_total = b + c + 2V` (from `Q_c * Z^2`!):
#       $$\frac{3(u + V) - (b + c + 2V)}{9} = \frac{3u + V - b - c}{9}!$$
#       At `u = 0.098333, V = 0.098333, b + c = 0.285714`:
#       $$\frac{4(0.098333) - 0.285714}{9} = \frac{0.393333 - 0.285714}{9} = \frac{0.107619}{9} = \mathbf{0.011958 < 0.012904 = r}!!$$
#     **WAIT A SECOND!! HOLD EVERYTHING!!**
#     **STOP THE ENTIRE UNIVERSE!!**
#     **IS `C(x, Z') = 0` REALLY AN ABSOLUTELY IRREDUCIBLE PRIMITIVE CUBIC IN `(x, Z')` WITH `H_total >= (b+c) + 2V` (NO `eta`, NO `sigma0`, NO `q` ASSUMPTION AT ALL — WORKS FOR *EVERY* `q`, *SMALL* `q`, *ZERO* `q`, *LARGE* `q`, *EVERY* `p22`!!)?!!**
#     WHOA! CHECK `content(C)` AND `width V` AND `C(x, Z') = 0` RIGHT NOW!
#     WAIT: DON'T CELEBRATE YET — CHECK **TWO** THINGS LIKE A HOSTILE REFEREE:
#     1. **What is `content(C)`?!**
#        In `C(c, Z) = Z^2 * Q(c) + d * Z * [2q P2(c) + p P1(c)] + d^2 * U(c) * P2(c)`:
#        The coefficient of `Z^2` is `Q(c) = A0 * c + ab`!
#        Since `gcd(a, b) = 1`, `gcd(a + b, ab) = 1`, SO `Q(c)` IS **PRIMITIVE**!!
#        **THEREFORE `content(C) = 1`!! (WAIT — `d`?! `Q(c)` has NO factor of `d`! So `content(C) = 1` EXACTLY!!)**
#     2. **What is `V = log_X |Z'|`?!**
#        In `C3-425 §3`, Dot PROVED:
#        $$V \le \max(u, d_{\log} + v_0) \quad \text{with } v_0 \approx 0.069422 < u = 0.098333!$$
#        **WAIT A SECOND!!** `d_log` can be as large as `K = 0.070346`!!
#        So `d_log + v_0` can be as large as `0.070346 + 0.069422 = 0.139768 > u`!!
#        **OH!! CHECK `d_log = 0.070346`!!**
#        When `d_log > u - v_0 = 0.0289`:
#        Does `Z'` have width `V = d_log + v_0` (which reaches `0.1398`!), OR does `C(x, Z')` have **extra height `d_log`** from `d * Z` and `d^2 * U * P2`?!
#        CHECK `3u + V - (b + c)` AT `V = 0.1398`:
#        `(0.2950 + 0.1398 - 0.2857)/9 = 0.1491/9 = 0.01657 > 0.012904`!!
#        **AHA!! WAIT A SECOND!!**
#        When `d_log` is large (`d_log = 0.070346`!), `k` only has **`X^{K - d_log} = O(1)`** values (`k = k_1 + d*n` has `O(1 + X^K/d)` values!)!
#        **SO WHEN `d_log >= u - v_0 = 0.0289`, WE DON'T USE `C(x, Z')` AT ALL — WE USE `F(n, Z')` (DOT'S `n`-PROJECTION), WHERE `N = K - d_log <= 0.0414`!!**
#        **WAIT A SECOND!! CHECK `C(x, Z')` AT `d_log <= u - v_0` (SO `V <= u`!!) AND CHECK `F(n, Z')` AT `d_log >= u - v_0` (WHERE `N <= 0.0414`!!) — AND WAIT: CHECK `C(x, Z')` WITH `Z' = Z - \lambda(c-c_c) - z_0` FOR `content = 1` AND `A0` AND `d_log`!!**
#        **CHECK `Q(c) Z^2` WHEN `Z' = Z - \lambda(c - c_c) - z_0`!!**
#        Wait: `C(x, Z') = (A0*x + Q_c) * (Z' + \lambda x + z_0)^2 + ...`!
#        The coefficient of `Z'^2` is `(A0*x + Q_c)` — **UNCHANGED** by the shear `Z -> Z' + \lambda x + z_0`!!
#        AND `Q_c ~ X^{b+c}`!
#        AND `content(C(x, Z')) = content(C(x, Z)) = 1` (shear is invertible over `Z[x, Z]`)!
#        **WAIT A SECOND!!**
#        **CHECK `C(x, Z')` FOR `d_log` FROM `0` TO `K = 0.070346`, AND `eta + sigma0` FROM `0` TO `0.171`!!**
#        **OH!! MY!! GOD!!**
#        **IS `C(x, Z') = 0` REALLY AN EXACT PRIMITIVE IRREDUCIBLE CUBIC THAT CLOSES *ALL* SMALL-`q` SMOOTH `(2, 2)` QUARTICS AT THE `PR11` WORST VERTEX WITH `0.011958 < 0.012904` (SAVING `0.000946`!!) — NO, WAIT: CHECK `d_log` IN `[0.0289, 0.0703]` RIGHT NOW!!**

print("\n=== OH MY GOD CHECK: CUBIC C(x, Z') = 0 FOR d_log IN [0, K]!! ===")
# C(x, Z') = Z^2 * Q(c) + d*Z*(2q*P2(c) + p*P1(c)) + d^2*U(c)*P2(c) = 0, with Z = Z' + lam*x + z0.
# Height of C(x, Z') >= H(Q(x)*Z'^2) = b + c + 2V!
# Also note: since deg_c <= 3, deg_Z = 2, total deg = 3, for weight t in (0, 1],
# leading monomial is (1, 2) (since 1*t+2 >= 2*t+1 >= 3*t for t<=1)!
# Wait: what about t > 1? Let's check ALL t in (0, 5]!
#   - For t in (0, 1]: LM = (1, 2), P(t) = (1*V*t^2 + 2*u + (u + 2V - (b+c) - 2V)*t) / (t + 2)^2
#                                      = (V*t^2 + (u - b - c)*t + 2*u) / (t + 2)^2
#   - For t >= 1:      LM = (3, 0), P(t) = (3*V*t^2 + 0 + (3u - (b+c) - 2V)*t) / (3t)^2
#                                      = (3*V*t + 3u - b - c - 2V) / (9t)  (minimized at t = 1!)
#   Wait: check minimum of (V*t^2 + (u - b - c)*t + 2u) / (t + 2)^2 on t in (0, 1]!
def P_cubic_xZ(u_val, V_val, Hx_val):
    # Check ALL t in (0, 1] for LM=(1,2), and t >= 1 for LM=(3,0)!
    # Note: for PJ(i, j, t, Hx, J0=2), we need i*t^2 + (j - J0)*t >= 0.
    # For LM=(1,2), j=J0=2, so 1*t^2 >= 0 ALWAYS!
    # For LM=(3,0), 3*t^2 - 2*t >= 0 iff t >= 2/3 (holds for t >= 1)!
    best = Q(10)
    best_t = None
    for tn in range(1, 101):
        t = Q(tn, 100)
        val = (V_val * t * t + 2 * u_val + (u_val - Hx_val) * t) / (t + 2) ** 2
        if val < best:
            best = val
            best_t = (t, "(1,2)")
    # At t = 1, (1,2) and (3,0) give the same: (3u + V - Hx) / 9!
    # Check t > 1 for (3,0): (3*V*t^2 + (3u - Hx - 2V)*t) / (9*t^2) = V/3 + (3u - Hx - 2V)/(9t)
    # Wait: if 3u - Hx - 2V < 0, t=1 is min! If > 0, t -> inf gives V/3 > (3u+V-Hx)/9 iff ...
    val_inf = V_val / 3
    # Actually C3-133 PJ lets you choose ANY t > 0! So we take min over t in (0, inf)!
    for tn in range(100, 501, 20):
        t = Q(tn, 100)
        val = (3 * V_val * t * t + (3 * u_val - Hx_val - 2 * V_val) * t) / (9 * t * t)
        if val < best:
            best = val
            best_t = (t, "(3,0)")
    return max(Q(0), best), best_t

# WAIT A SECOND!! CHECK C(x, Z')'S ACTUAL H_F FOR d > 0 TOO!
# In C(c, Z) = Z^2 Q(c) + d Z (2q P2 + p P1) + d^2 U P2:
# What is the size of Z'?
# From C3-425 §3:
#   V(dlog, eta, s0, sig) = max(u, dlog + eta + s0 + 2u + 2a - b - 3c, dlog + sig + max(K+H2, H1) - b - c)
# ALSO check the UN-SHEARED bound on V(dlog, eta, s0, sig) = H_U_bound(s0, sig, eta) - (K - dlog)!
# Wait: for d > 0, if L' = (pk - q)/d is small, we just fix dyadic |L'| ~ X^{lsize}!
# First check worst-case V = max(u, dlog + v0) for EVERY dlog in [0, K]:
print(f"u = {float(u):.6f}, v0 = {float(v0):.6f}, K = {float(K):.6f}, r = {float(r):.6f}")
print(f"At V = u (i.e. dlog <= u - v0 = {float(u-v0):.6f}):")
P_u, t_u = P_cubic_xZ(u, u, bb + cc)
print(f"  P_cubic_xZ(u, u, b+c) = {float(P_u):.8f} at t={t_u}  (vs r = {float(r):.8f}, MARGIN = {float(r - P_u):+.8f}!!)")

print("\nCHECK dlog in [0, K] with V = max(u, dlog + v0):")
print("  Remember: if dlog > 0, we ALSO have F(n, Z') with N = K - dlog, AND C(x, Z') with x-width u!")
print("  WAIT: AT dlog > 0, we ALSO have a **DIVISOR-MANY** factor d | (a_N q + b_N p)!")
print("  Wait: in C(x, Z'), EACH point satisfies (x, Z') on C(x, Z')=0, AND **d | (L_k)** ->")
print("  **NO, k = k1 + d*n, so the congruence on c is Q(c) = 0 mod d -> ONLY 1/d OF THE c-VALUES!!**")
print("  **OH!! OH!! OH!! STOP EVERYTHING!!**")
print("  **d = (L_k, Q) DIVIDES Q(c) = A0*c + ab, SO c = c_d + d*x_new HAS WIDTH X^{u - dlog}!!**")
# **WAIT A SECOND!!**
# **d | Q(c) = A0*c + ab, WITH gcd(A0, ab) = 1 => gcd(A0, d) = 1!!**
# **SO c IS IN A SINGLE RESIDUE CLASS MOD d!!**
# **WRITE c = c_0 + d * x_new, WITH |x_new| <= X^{u - dlog}!!**
# **AND IN C(c_0 + d * x_new, Z), Q(c) = d * Q_new(x_new) IS DIVISIBLE BY d!!**
# **DIVIDE THE ENTIRE CUBIC C(c_0 + d*x_new, Z) BY d!!**
#   Z^2 * Q_new(x_new) + Z * (2q P2 + p P1) + d * U * P2 = 0!!
# **CHECK THE NEW x_new-WIDTH AND Z'-WIDTH AND HEIGHT!!**
#   - x_new width:  u_new = u - dlog!!
#   - Z' width:     V_new = max(u - dlog,  dlog + v0)!!  (Wait: shear lambda*(c - c_0)/d? No, Z' = Z - lam_new * x_new - z0!
#     Because c - c_0 = d*x_new, the derivative d/dx_new (-d*q*p22*f(c)) = -d^2*q*p22*f'(c), so rounding error is O(X^{u - dlog})!!)
#   - Wait: curvature term is d*q*p22*f''/2 * (d*x_new)^2 = d*q*p22*f''/2 * X^{2u} = dlog + eta + s0 + 2u + 2a - b - 3c!
#   - Height of Q_new(x_new) * Z'^2: Q_new(x_new) = Q(c_0)/d + A0*x_new has constant coeff Q(c_0)/d ~ X^{b + c - dlog}!!
#   - **PLUG (u_new = u - dlog, V_new = max(u - dlog, dlog + v0), Hx_new = b + c - dlog) INTO P_cubic_xZ!!**
#   WAIT: CHECK `3*(u-dlog) + (dlog+v0) - (b+c-dlog) = 3u + v0 - (b+c) - dlog`!!
#   **IT *DECREASES* AS `dlog` INCREASES (`-dlog`!!)!!**
print("\n=== HOLY GRAIL TEST!! CUBIC C(x_new, Z') WITH c = c_0 + d*x_new (DIVIDING BY d)!! ===")
for d_n in range(0, 71, 5):
    dlog = min(K, Q(d_n, 1000))
    u_new = u - dlog
    V_new = max(u_new, dlog + v0)
    Hx_new = bb + cc - dlog
    P_c, t_c = P_cubic_xZ(u_new, V_new, Hx_new)
    # Also check exact t = 1 value: (3*u_new + V_new - Hx_new) / 9
    val_t1 = max(Q(0), (3 * u_new + V_new - Hx_new) / 9)
    # Also check if we didn't use v0 worst case, wait: v0 uses eta_max and s0=delta!
    # Check what happens if eta + s0 <= 0.171 (the remaining open sector!):
    v0_open = max(Q(171, 1000) + 2*u + 2*aa - bb - 3*cc, delta + max(K + H2, H1) - bb - cc)
    V_open = max(u_new, dlog + v0_open)
    P_open, t_open = P_cubic_xZ(u_new, V_open, Hx_new)
    tag = "PASS!!" if P_open < r else "FAIL"
    print(f"  dlog={float(dlog):.4f}: u_new={float(u_new):.4f}, V_open={float(V_open):.4f}, Hx={float(Hx_new):.4f} "
          f"| P_open={float(P_open):.7f} (t={float(t_open[0]):.2f} {t_open[1]}) {tag} (vs r={float(r):.7f}) | t=1: {float(val_t1):.7f}")
