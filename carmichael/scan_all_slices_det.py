#!/usr/bin/env python3
"""
Systematic scan of ALL 2-variable and 1-variable slices of the 3-prime Carmichael Korselt equation:
    (ab + ac + bc) m + a + b + c = a b c k,   h = a k - m,   s = b + c,   u = a + b.
At the Heath-Brown 7/20 bottleneck:
    alpha = 0.10, beta = 0.15, gamma = 0.15, mu = 0.20, kappa = 0.10, eta = 0.15, sigma = 0.15.

For each slice (fixing 2 vars -> affine surface in A^3, or fixing 1 var -> affine threefold in A^4):
Compute the EXACT Grassmann/Salberger/Heath-Brown determinant method exponent:
  1. Optimize the monomial cutoff weight vector v = (v_1, ..., v_n) > 0 (and vertex e_0 of Newton polytope)
     for the exact ratio E_net(v, e_0) / E_padic(v)!
  2. Compare outer_exp + (n-1)*rho(v, e_0) (the local p-adic/Salberger covering bound for surfaces/threefolds)
     against the Heath-Brown barrier 0.35!
"""

import numpy as np
from scipy.optimize import minimize

def exact_surface_rho(box_w, terms, v=None):
    """
    Affine surface F(x1, x2, x3) = 0 in box x^{w1} x x^{w2} x x^{w3}.
    `terms`: list of (coeff_exp, (e1, e2, e3)) for each monomial in F.
    For a cutoff simplex {v1*i + v2*j + v3*k <= L} (as L -> inf):
      - All multiples x^u F fit inside the simplex iff v.u <= L - v_max,
        where v_max = max_{e in supp(F)} v.e.
      - Number of ALL monomials: N ~ L^3 / (6 V_v), where V_v = v1*v2*v3.
      - Number of multiples: N' ~ (L - v_max)^3 / (6 V_v).
      - Number of basis monomials: s = N - N' ~ v_max * L^2 / (2 V_v).
      - For any vertex e_0 of Newton(F) with coeff x^{c_0}, we delete I^c = {e_0 + u : v.u <= L - v_max}.
      - Sum of box weights w.e over ALL monomials in {v.e <= L}:
          integral_{v.x <= L} (w1*x1 + w2*x2 + w3*x3) dx
          = (L^4 / (24 V_v)) * (w1/v1 + w2/v2 + w3/v3) !
          (Check: integral_{x1+x2+x3 <= 1} x1 dx = 1/24; scaling xi -> L/vi gives L^4/(24 V_v) * (w1/v1+w2/v2+w3/v3).)
          Check when v = w: (w1/w1+w2/w2+w3/w3) = 3 => 3/24 = 1/8! Matches L^4/(8 W)!
      - Sum of box weights over I^c = {e_0 + u : v.u <= L - v_max}:
          (w.e_0) * N' + ((L - v_max)^4 / (24 V_v)) * sum(w_i/v_i)
          ~ (w.e_0) * L^3/(6 V_v) + (L^4 - 4*v_max*L^3)/(24 V_v) * sum(w_i/v_i).
      - Therefore sum_{e in I} w.e:
          ~ [ (4*v_max/24)*sum(w_i/v_i) - (w.e_0)/6 ] * L^3 / V_v
          = [ v_max * sum(w_i/v_i) - w.e_0 ] * L^3 / (6 V_v) !
      - Subtract height saving c_0 * N' ~ c_0 * L^3 / (6 V_v):
          E_net = [ v_max * sum(w_i/v_i) - (w.e_0 + c_0) ] * L^3 / (6 V_v) !
      - Wait: MUST check that this works ONLY when we maximize (w.e_0 + c_0) over EXTREME VERTICES e_0 of Newton(F)
        (actually even interior monomials? No, K_{I^c} is triangular iff e_0 is a vertex of Newton(F)!!).
      - p-adic exponent:
          E_padic = (2*sqrt(2)/3) * s^{3/2} = (2*sqrt(2)/3) * (v_max / (2 V_v))^{3/2} * L^3
                  = (v_max^{3/2} / (3 V_v^{3/2})) * L^3 !
      - Ratio rho = E_net / E_padic:
          rho = [ v_max * sum(w_i/v_i) - H_max ] / (2 * v_max) * sqrt(V_v / v_max) !
    """
    if v is None:
        v = np.array(box_w, dtype=float)
    v = np.array(v, dtype=float)
    w = np.array(box_w, dtype=float)
    if np.any(v <= 1e-9):
        return 1e9
    v_max = max(np.dot(v, e) for _, e in terms)
    # Note: we should only take vertices of Newton polytope, but let's check which term achieves max (w.e + c)
    H_max = max(c + np.dot(w, e) for c, e in terms)
    V_v = v[0] * v[1] * v[2]
    num = v_max * np.sum(w / v) - H_max
    rho = (num / (2.0 * v_max)) * np.sqrt(V_v / v_max)
    return rho

def optimize_surface(name, outer_exp, box_w, terms, target_note=""):
    rho_box = exact_surface_rho(box_w, terms, box_w)
    # Optimize v over positive orthant (scale invariant so fix v[0] = 1)
    best_rho = rho_box
    best_v = np.array(box_w, dtype=float) / box_w[0]
    for init in [
        [box_w[1]/box_w[0], box_w[2]/box_w[0]],
        [1.0, 1.0],
        [0.5, 0.5],
        [2.0, 2.0],
        [0.5, 2.0],
        [2.0, 0.5],
        [1.5, 1.5],
    ]:
        res = minimize(lambda x: exact_surface_rho(box_w, terms, [1.0, np.exp(x[0]), np.exp(x[1])]),
                       np.log(init), method='Nelder-Mead', options={'xatol': 1e-9, 'fatol': 1e-9})
        if res.fun < best_rho:
            best_rho = res.fun
            best_v = np.array([1.0, np.exp(res.x[0]), np.exp(res.x[1])])
    H_max = max(c + np.dot(box_w, e) for c, e in terms)
    T_box = max(np.dot(box_w, e) for _, e in terms)
    print(f"{name:32s} | outer={outer_exp:.4f} | T={T_box:.2f}, H={H_max:.2f} (save={H_max-T_box:.2f}) "
          f"| rho_box={rho_box:.5f} -> opt_rho={best_rho:.5f} "
          f"| outer+2*rho={outer_exp + 2*best_rho:.5f} (opt_v={np.round(best_v,3)}) {target_note}")

print("=== SCAN OF 2-VARIABLE SLICES (AFFINE SURFACES IN A^3) AT BOTTLENECK (0.10,0.15,0.15,0.20) ===")
# 1. Fix (a, k): outer = 0.20. Vars (h, b, c) ~ (0.15, 0.15, 0.15).
#    hbc + ahb + ahc - Lb - Lc - a = 0  (L ~ 0.30, a ~ 0.10)
optimize_surface("Fix (a, k) -> (h, b, c)", 0.20, (0.15, 0.15, 0.15), [
    (0.00, (1, 1, 1)), (0.10, (1, 1, 0)), (0.10, (1, 0, 1)),
    (0.30, (0, 1, 0)), (0.30, (0, 0, 1)), (0.10, (0, 0, 0)),
])

# 2. Fix (k, h): outer = 0.25. Vars (a, b, c) ~ (0.10, 0.15, 0.15).
#    -k a^2 b - k a^2 c + h b c + h a b + h a c - a - b - c = 0 (k ~ 0.10, h ~ 0.15)
optimize_surface("Fix (k, h) -> (a, b, c)", 0.25, (0.10, 0.15, 0.15), [
    (0.10, (2, 1, 0)), (0.10, (2, 0, 1)), (0.15, (0, 1, 1)),
    (0.15, (1, 1, 0)), (0.15, (1, 0, 1)), (0.00, (1, 0, 0)),
    (0.00, (0, 1, 0)), (0.00, (0, 0, 1)),
])

# 3. Fix (a, h): outer = 0.25. Vars (k, b, c) ~ (0.10, 0.15, 0.15).
#    hbc + ah(b+c) - a^2 k (b+c) - (b+c) - a = 0 (a ~ 0.10, h ~ 0.15, a^2 ~ 0.20)
optimize_surface("Fix (a, h) -> (k, b, c)", 0.25, (0.10, 0.15, 0.15), [
    (0.15, (0, 1, 1)), (0.25, (0, 1, 0)), (0.25, (0, 0, 1)),
    (0.20, (1, 1, 0)), (0.20, (1, 0, 1)), (0.10, (0, 0, 0)),
])

# 4. Fix (a, b): outer = 0.25. Vars (c, m, k) ~ (0.15, 0.20, 0.10).
#    (ab + ac + bc)m + a + b + c - abck = 0  (a~0.10, b~0.15, ab~0.25, a+b~0.15)
optimize_surface("Fix (a, b) -> (c, m, k)", 0.25, (0.15, 0.20, 0.10), [
    (0.25, (0, 1, 0)), (0.15, (1, 1, 0)), (0.15, (0, 0, 0)),
    (0.00, (1, 0, 0)), (0.25, (1, 0, 1)),
])

# 5. Fix (a, b): Vars (c, h, k) ~ (0.15, 0.15, 0.10) via F_{a,k}(h,b,c)=0!
#    h(bc + ab + ac) - (a^2 k + 1)(b+c) - a = 0
optimize_surface("Fix (a, b) -> (c, h, k)", 0.25, (0.15, 0.15, 0.10), [
    (0.15, (1, 1, 0)), (0.25, (0, 1, 0)), (0.20, (1, 0, 1)),
    (0.35, (0, 0, 1)), (0.00, (1, 0, 0)), (0.15, (0, 0, 0)),
])

# 6. Fix (k, b): outer = 0.25. Vars (a, c, h) ~ (0.10, 0.15, 0.15).
#    h(bc + ab + ac) - a^2 k (b+c) - (b+c) - a = 0
optimize_surface("Fix (k, b) -> (a, c, h)", 0.25, (0.10, 0.15, 0.15), [
    (0.15, (0, 1, 1)), (0.15, (1, 0, 1)), (0.00, (1, 1, 1)),
    (0.25, (2, 0, 0)), (0.10, (2, 1, 0)), (0.00, (1, 0, 0)),
    (0.00, (0, 1, 0)), (0.15, (0, 0, 0)),
])

# 7. Fix (a, s) where s = b+c! outer = 0.25. Vars (b, h, k) ~ (0.15, 0.15, 0.10).
#    (b+c)(h(a+b) - a^2 k - 1) = h b^2 + a  =>  s*h*a + s*h*b - s*a^2*k - s - h*b^2 - a = 0!
#    WAIT A SECOND!! CHECK THAT!!
optimize_surface("Fix (a, s=b+c) -> (b, h, k)", 0.25, (0.15, 0.15, 0.10), [
    (0.25, (0, 1, 0)), (0.15, (1, 1, 0)), (0.35, (0, 0, 1)),
    (0.15, (0, 0, 0)), (0.00, (2, 1, 0)),
])

# 8. Fix (k, s) where s = b+c! outer = 0.25. Vars (a, b, h) ~ (0.10, 0.15, 0.15).
#    s*h*a + s*h*b - s*k*a^2 - s - h*b^2 - a = 0!
optimize_surface("Fix (k, s=b+c) -> (a, b, h)", 0.25, (0.10, 0.15, 0.15), [
    (0.15, (1, 0, 1)), (0.15, (0, 1, 1)), (0.25, (2, 0, 0)),
    (0.15, (0, 0, 0)), (0.00, (0, 2, 1)), (0.00, (1, 0, 0)),
])

# 9. Fix (h, s) where s = b+c! outer = 0.30. Vars (a, b, k) ~ (0.10, 0.15, 0.10).
#    s*h*a + s*h*b - s*a^2*k - s - h*b^2 - a = 0!
optimize_surface("Fix (h, s=b+c) -> (a, b, k)", 0.30, (0.10, 0.15, 0.10), [
    (0.30, (1, 0, 0)), (0.30, (0, 1, 0)), (0.15, (2, 0, 1)),
    (0.15, (0, 0, 0)), (0.15, (0, 2, 0)),
])

# 10. Fix (a, k) with (h, b, s=b+c)! Vars (h, b, s) ~ (0.15, 0.15, 0.15).
#     s*(h*(a+b) - L) - h*b^2 - a = 0
optimize_surface("Fix (a, k) -> (h, b, s)", 0.20, (0.15, 0.15, 0.15), [
    (0.10, (1, 0, 1)), (0.00, (1, 1, 1)), (0.30, (0, 0, 1)),
    (0.00, (1, 2, 0)), (0.10, (0, 0, 0)),
])

# 11. Fix (k, m): outer = 0.30? Wait: m = ak - h, so fixing (k, m) gives (a, b, c) ~ (0.10, 0.15, 0.15)
#     (ab+ac+bc)m + a+b+c - abck = 0
optimize_surface("Fix (k, m) -> (a, b, c)", 0.30, (0.10, 0.15, 0.15), [
    (0.20, (1, 1, 0)), (0.20, (1, 0, 1)), (0.20, (0, 1, 1)),
    (0.00, (1, 0, 0)), (0.00, (0, 1, 0)), (0.00, (0, 0, 1)),
    (0.10, (1, 1, 1)),
])

# 12. Fix (a, m): outer = 0.30. Vars (b, c, h) ~ (0.15, 0.15, 0.15) [NOTE: also h == -m (mod a) so h' ~ 0.05!!]
#     Wait! Substitute h = a*k - m! Then outer (a, m) = 0.30, vars (b, c, k) ~ (0.15, 0.15, 0.10)?
#     WAIT: k has ONLY H/a = M/B = 0.05 range around m/a!!
#     Let k = floor(m/a) + t where t ~ x^{0.05}!!
#     OH!! CHECK THAT!! h = a*t + r0 (where r0 = a*floor(m/a) - m, |r0| < a)!
#     (a*t + r0)*b*c - p*(b+c) - a = 0! (p = a*m + 1 ~ 0.30, a ~ 0.10, r0 ~ 0.10, t ~ 0.05, b ~ 0.15, c ~ 0.15)
optimize_surface("Fix (a, m) -> (t~0.05, b, c)", 0.30, (0.05, 0.15, 0.15), [
    (0.10, (1, 1, 1)), (0.10, (0, 1, 1)), (0.30, (0, 1, 0)),
    (0.30, (0, 0, 1)), (0.10, (0, 0, 0)),
])

# 13. Fix (b, h): outer = 0.30. Vars (a, c, k) ~ (0.10, 0.15, 0.10).
optimize_surface("Fix (b, h) -> (a, c, k)", 0.30, (0.10, 0.15, 0.10), [
    (0.30, (0, 1, 0)), (0.30, (1, 0, 0)), (0.15, (1, 1, 0)),
    (0.15, (2, 0, 1)), (0.00, (2, 1, 1)), (0.15, (0, 0, 0)),
])

print("\n=== SCAN OF 1-VARIABLE SLICES (AFFINE THREEFOLDS IN A^4) AT BOTTLENECK ===")
def exact_threefold_rho(box_w, terms, v=None):
    """
    Affine threefold F(x1,x2,x3,x4) = 0 in box x^{w1} x ... x x^{w4}.
    Simplex {v.x <= L} in R^4:
      - N ~ L^4 / (24 V_v), V_v = v1*v2*v3*v4
      - N' ~ (L - v_max)^4 / (24 V_v)
      - s = N - N' ~ v_max * L^3 / (6 V_v)
      - Sum of box weights over {v.x <= L}: (L^5 / (120 V_v)) * sum(w_i / v_i)
      - Sum over I^c = {e_0 + u : v.u <= L - v_max}:
          (w.e_0) * L^4/(24 V_v) + ((L - v_max)^5 / (120 V_v)) * sum(w_i/v_i)
      - Diff minus c_0 * N':
          E_net = [ v_max * sum(w_i/v_i) - (w.e_0 + c_0) ] * L^4 / (24 V_v)
      - On a smooth 3-fold mod p, number of Taylor monomials of order <= R is binom(R+3, 3) ~ R^3 / 6 = s
        => R ~ (6 s)^{1/3}.
      - Sum of orders: sum_{r=0}^R r * binom(r+2, 2) ~ R^4 / 8 = (6 s)^{4/3} / 8 = (6^{4/3}/8) * s^{4/3}!
        Wait: check! binom(r+2, 2) ~ r^2 / 2, integral_0^R r * (r^2/2) dr = R^4 / 8!
        Plug s = v_max * L^3 / (6 V_v) => 6 s = v_max * L^3 / V_v => R = (v_max / V_v)^{1/3} * L!
        So E_padic = R^4 / 8 = (v_max / V_v)^{4/3} * L^4 / 8!
      - Ratio rho = E_net / E_padic:
          rho = [ v_max * sum(w_i/v_i) - H_max ] / (3 * v_max) * (V_v / v_max)^{1/3} !
      - Note: for a threefold mod p, there are p^3 points mod p => outer_exp + 3 * rho!
    """
    if v is None:
        v = np.array(box_w, dtype=float)
    v = np.array(v, dtype=float)
    w = np.array(box_w, dtype=float)
    if np.any(v <= 1e-9):
        return 1e9
    v_max = max(np.dot(v, e) for _, e in terms)
    H_max = max(c + np.dot(w, e) for c, e in terms)
    V_v = np.prod(v)
    num = v_max * np.sum(w / v) - H_max
    rho = (num / (3.0 * v_max)) * ((V_v / v_max) ** (1.0 / 3.0))
    return rho

def optimize_threefold(name, outer_exp, box_w, terms):
    rho_box = exact_threefold_rho(box_w, terms, box_w)
    best_rho = rho_box
    best_v = np.array(box_w, dtype=float) / box_w[0]
    for init in [[box_w[i]/box_w[0] for i in range(1,4)], [1.0,1.0,1.0], [0.5,1.0,1.5], [1.5,1.5,1.0]]:
        res = minimize(lambda x: exact_threefold_rho(box_w, terms, [1.0, np.exp(x[0]), np.exp(x[1]), np.exp(x[2])]),
                       np.log(init), method='Nelder-Mead', options={'xatol': 1e-8, 'fatol': 1e-8})
        if res.fun < best_rho:
            best_rho = res.fun
            best_v = np.array([1.0, np.exp(res.x[0]), np.exp(res.x[1]), np.exp(res.x[2])])
    H_max = max(c + np.dot(box_w, e) for c, e in terms)
    T_box = max(np.dot(box_w, e) for _, e in terms)
    print(f"{name:32s} | outer={outer_exp:.4f} | T={T_box:.2f}, H={H_max:.2f} "
          f"| rho_box={rho_box:.5f} -> opt_rho={best_rho:.5f} "
          f"| outer+3*rho={outer_exp + 3*best_rho:.5f}")

# Fix k ~ 0.10 -> (a, b, c, h) ~ (0.10, 0.15, 0.15, 0.15)
optimize_threefold("Fix k -> (a, b, c, h)", 0.10, (0.10, 0.15, 0.15, 0.15), [
    (0.10, (2, 1, 0, 0)), (0.10, (2, 0, 1, 0)), (0.00, (0, 1, 1, 1)),
    (0.00, (1, 1, 0, 1)), (0.00, (1, 0, 1, 1)), (0.00, (1, 0, 0, 0)),
    (0.00, (0, 1, 0, 0)), (0.00, (0, 0, 1, 0)),
])
# Fix a ~ 0.10 -> (k, b, c, h) ~ (0.10, 0.15, 0.15, 0.15)
optimize_threefold("Fix a -> (k, b, c, h)", 0.10, (0.10, 0.15, 0.15, 0.15), [
    (0.20, (1, 1, 0, 0)), (0.20, (1, 0, 1, 0)), (0.00, (0, 1, 1, 1)),
    (0.10, (0, 1, 0, 1)), (0.10, (0, 0, 1, 1)), (0.00, (0, 1, 0, 0)),
    (0.00, (0, 0, 1, 0)), (0.10, (0, 0, 0, 0)),
])
# Fix h ~ 0.15 -> (a, b, c, k) ~ (0.10, 0.15, 0.15, 0.10)
optimize_threefold("Fix h -> (a, b, c, k)", 0.15, (0.10, 0.15, 0.15, 0.10), [
    (0.00, (2, 1, 0, 1)), (0.00, (2, 0, 1, 1)), (0.15, (0, 1, 1, 0)),
    (0.15, (1, 1, 0, 0)), (0.15, (1, 0, 1, 0)), (0.00, (1, 0, 0, 0)),
    (0.00, (0, 1, 0, 0)), (0.00, (0, 0, 1, 0)),
])
# Fix m ~ 0.20 -> (a, b, c, k) ~ (0.10, 0.15, 0.15, 0.10)
optimize_threefold("Fix m -> (a, b, c, k)", 0.20, (0.10, 0.15, 0.15, 0.10), [
    (0.20, (1, 1, 0, 0)), (0.20, (1, 0, 1, 0)), (0.20, (0, 1, 1, 0)),
    (0.00, (1, 0, 0, 0)), (0.00, (0, 1, 0, 0)), (0.00, (0, 0, 1, 0)),
    (0.00, (1, 1, 1, 1)),
])
# Fix a ~ 0.10 -> (m, b, c, k) ~ (0.20, 0.15, 0.15, 0.10)
optimize_threefold("Fix a -> (m, b, c, k)", 0.10, (0.20, 0.15, 0.15, 0.10), [
    (0.10, (1, 1, 0, 0)), (0.10, (1, 0, 1, 0)), (0.00, (1, 1, 1, 0)),
    (0.10, (0, 0, 0, 0)), (0.00, (0, 1, 0, 0)), (0.00, (0, 0, 1, 0)),
    (0.10, (0, 1, 1, 1)),
])
# Fix (a, m) -> wait, also check Fix nothing -> 4-fold in A^5! (a, b, c, h, k) ~ (0.10, 0.15, 0.15, 0.15, 0.10)
# Check 4-fold:
w5 = np.array([0.10, 0.15, 0.15, 0.15, 0.10])
terms5 = [(0.0,(2,1,0,0,1)), (0.0,(2,0,1,0,1)), (0.0,(0,1,1,1,0)),
          (0.0,(1,1,0,1,0)), (0.0,(1,0,1,1,0)), (0.0,(1,0,0,0,0)), (0.0,(0,1,0,0,0)), (0.0,(0,0,1,0,0))]
# For 4-fold (n=5 vars, d_dim=4):
# N ~ L^5 / (120 V), s ~ v_max * L^4 / (24 V), R = (24 s)^{1/4} = (v_max/V)^{1/4} L
# E_padic ~ R^5 / 30? Wait: binom(r+3, 3) ~ r^3/6, int_0^R r * r^3/6 = R^5 / 30.
# E_net = [v_max * sum(w_i/v_i) - H_max] * L^5 / (120 V).
# rho = [v_max * sum(w_i/v_i) - H_max] / (4 * v_max) * (V / v_max)^{1/4}.
# At v = w: v_max = H_max = 0.45, sum(w/v) = 5 => (5 - 1)/4 = 1 => rho = (prod(w)/0.45)^{1/4}.
V5 = np.prod(w5)
rho5 = (V5 / 0.45) ** 0.25
print(f"\n4-fold (a,b,c,h,k) in A^5 (box v=w): rho = {rho5:.5f}, 4*rho = {4*rho5:.5f}")
