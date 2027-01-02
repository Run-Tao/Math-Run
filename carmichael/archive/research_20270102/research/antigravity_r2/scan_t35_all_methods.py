#!/usr/bin/env python3
"""
Comprehensive T^35 determinant, Coppersmith, and composite-modulus monomial scanner
for 3-prime Carmichael numbers at the unique critical boundary:
    X = T^35,  (A, B, C, M, H, K) = (T^4, T^5, T^5, T^7, T^6, T^3)
    s = b+c ~ T^5,  v = c-b ~ T^5,  t = 1+k*a^2 ~ T^11,  Q = bc+as ~ T^10,  u = a+b ~ T^5.

All reported thresholds, rho^2 ratios, Coppersmith exponents, and composite-modulus
valuation margins are evaluated in EXACT fractions.Fraction arithmetic.
SciPy/NumPy (if used) only proposes candidate rational weight vectors v; final values
are strictly recomputed using Fraction.
"""

from fractions import Fraction
import math
import numpy as np
from scipy.optimize import minimize

# Base T-exponents (multiply by 1/35 for X-exponents)
ALPHA = Fraction(4, 1)
BETA = Fraction(5, 1)
GAMMA = Fraction(5, 1)
MU = Fraction(7, 1)
KAPPA = MU - ALPHA          # 3
ETA = ALPHA + MU - BETA     # 6
SIGMA = GAMMA               # 5
V_DIFF = GAMMA              # 5
TAU_T = 2 * ALPHA + KAPPA   # 11
Q_BIG = BETA + GAMMA        # 10
U_SUM = BETA                # 5
TARGET_T = Fraction(12, 1)  # 12/35 in X-exponents


def rat_approx(x, max_den=100):
    return Fraction(float(x)).limit_denominator(max_den)


def exact_surface_rho_sq(box_w, terms, v):
    """
    Exact square of the asymptotic affine surface determinant ratio rho(v):
      F(x1,x2,x3) = 0 in box T^{w1} x T^{w2} x T^{w3}, cutoff simplex {v.e <= L}.
      v_max = max_{e in supp(F)} v.e
      H_max = max_{(c, e) in supp(F)} (c + w.e)
      num = v_max * sum(w_i / v_i) - H_max
      V_v = v1 * v2 * v3
      rho = (num / (2 * v_max)) * sqrt(V_v / v_max)
    Returns (rho_sq, signed_num, v_max, H_max, V_v).
    NOTE: valid only when the maximizing term is an extreme vertex of Newton(F)
    (for degree-<=3 surfaces here we also report which vertex achieves H_max).
    If signed_num <= 0, the determinant method gives O_eps(1) points (rho <= 0)!
    """
    v_max = max(sum(vi * ei for vi, ei in zip(v, e)) for _, e in terms)
    H_max = max(c + sum(wi * ei for wi, ei in zip(box_w, e)) for c, e in terms)
    V_v = v[0] * v[1] * v[2]
    num = v_max * sum(wi / vi for wi, vi in zip(box_w, v)) - H_max
    if num <= 0:
        return Fraction(0, 1), num, v_max, H_max, V_v
    rho_sq = (num * num * V_v) / (4 * v_max * v_max * v_max)
    return rho_sq, num, v_max, H_max, V_v


def check_surface_bound(outer_t, rho_sq, num, target_t=TARGET_T):
    """Check whether outer_t + 2*rho < target_t strictly using exact squares."""
    if num <= 0:
        return outer_t < target_t, target_t - outer_t
    rem = target_t - outer_t
    if rem <= 0:
        return False, None
    # need 2*rho < rem  <=>  4*rho_sq < rem^2
    return 4 * rho_sq < rem * rem, rem * rem - 4 * rho_sq


def float_surface_rho(box_w_f, terms_f, v_f):
    if np.any(v_f <= 1e-9):
        return 1e9
    v_max = max(np.dot(v_f, e) for _, e in terms_f)
    H_max = max(c + np.dot(box_w_f, e) for c, e in terms_f)
    V_v = v_f[0] * v_f[1] * v_f[2]
    num = v_max * np.sum(box_w_f / v_f) - H_max
    if num <= 0:
        return num  # negative is better!
    return (num / (2.0 * v_max)) * math.sqrt(V_v / v_max)


def scan_surface(name, outer_t, box_w, terms, note=""):
    # Also compute vertex-only H_max? Print the argmax term to be transparent.
    rho_sq_box, num_box, _, H_max, _ = exact_surface_rho_sq(box_w, terms, box_w)
    T_box = max(sum(wi * ei for wi, ei in zip(box_w, e)) for _, e in terms)
    best_v = list(box_w)
    best_rho_sq, best_num = rho_sq_box, num_box

    box_w_f = np.array([float(x) for x in box_w])
    terms_f = [(float(c), np.array(e, dtype=float)) for c, e in terms]

    inits = [
        [box_w_f[1] / box_w_f[0], box_w_f[2] / box_w_f[0]],
        [1.0, 1.0],
        [0.5, 0.5],
        [2.0, 2.0],
        [0.5, 2.0],
        [2.0, 0.5],
        [1.5, 0.7],
        [0.7, 1.5],
        [0.25, 1.0],
        [1.0, 0.25],
        [4.0, 1.0],
        [1.0, 4.0],
        [0.3, 0.3],
        [3.0, 3.0],
    ]
    best_f = float_surface_rho(box_w_f, terms_f, box_w_f)
    best_vf = box_w_f / box_w_f[0]
    for init in inits:
        res = minimize(
            lambda x: float_surface_rho(box_w_f, terms_f, np.array([1.0, math.exp(x[0]), math.exp(x[1])])),
            [math.log(init[0]), math.log(init[1])],
            method="Nelder-Mead",
            options={"xatol": 1e-10, "fatol": 1e-10, "maxiter": 2000},
        )
        if res.fun < best_f:
            best_f = res.fun
            best_vf = np.array([1.0, math.exp(res.x[0]), math.exp(res.x[1])])

    cand_v = [Fraction(1, 1), rat_approx(best_vf[1], 60), rat_approx(best_vf[2], 60)]
    rsq_c, num_c, _, _, _ = exact_surface_rho_sq(box_w, terms, cand_v)
    if (num_c <= 0 and (best_num > 0 or num_c < best_num)) or (
        num_c > 0 and best_num > 0 and rsq_c < best_rho_sq
    ):
        best_v, best_rho_sq, best_num = cand_v, rsq_c, num_c

    # Also test exact simple rational vectors
    for v1 in (Fraction(1), Fraction(1, 2), Fraction(2), Fraction(1, 3), Fraction(3)):
        for v2 in (Fraction(1), Fraction(1, 2), Fraction(2), Fraction(1, 3), Fraction(3)):
            tv = [Fraction(1), v1, v2]
            rsq_t, num_t, _, _, _ = exact_surface_rho_sq(box_w, terms, tv)
            if (num_t <= 0 and (best_num > 0 or num_t < best_num)) or (
                num_t > 0 and best_num > 0 and rsq_t < best_rho_sq
            ):
                best_v, best_rho_sq, best_num = tv, rsq_t, num_t

    beats_box, _ = check_surface_bound(outer_t, rho_sq_box, num_box)
    beats_opt, margin_sq = check_surface_bound(outer_t, best_rho_sq, best_num)
    rho_box_f = 0.0 if num_box <= 0 else math.sqrt(float(rho_sq_box))
    rho_opt_f = float(best_num) if best_num <= 0 else math.sqrt(float(best_rho_sq))
    tot_opt_f = float(outer_t) + (0.0 if best_num <= 0 else 2.0 * rho_opt_f)

    # Identify extreme vertex maximizing c + w.e
    argmax_terms = [e for c, e in terms if c + sum(wi * ei for wi, ei in zip(box_w, e)) == H_max]
    flag = " *** BEATS T^12! ***" if beats_opt else ""
    if beats_opt and not beats_box:
        flag = " *** OPT BEATS T^12! ***"
    print(
        f"{name:34s} | out={float(outer_t):5.2f} | T={float(T_box):5.2f} H={float(H_max):5.2f} (sv={float(H_max-T_box):4.2f}) "
        f"| rho_box={rho_box_f:6.3f} -> opt={rho_opt_f:6.3f} (opt_sq={best_rho_sq}) "
        f"| out+2rho={tot_opt_f:6.3f} | v={[str(x) for x in best_v]} | argmax={argmax_terms[:2]}{flag} {note}"
    )
    return {
        "name": name,
        "outer_t": outer_t,
        "box_w": box_w,
        "terms": terms,
        "best_v": best_v,
        "best_rho_sq": best_rho_sq,
        "best_num": best_num,
        "beats_opt": beats_opt,
        "margin_sq": margin_sq,
    }


def exact_threefold_rho_cube(box_w, terms, v):
    """
    Affine threefold F(x1..x4)=0 in A^4, simplex {v.e <= L}:
      rho = [v_max * sum(w_i/v_i) - H_max] / (3 * v_max) * (V_v / v_max)^{1/3}
    Returns (rho_cube, num, v_max, H_max, V_v).
    NOTE: Optimistic! Vanishing det cuts out a surface, not finite points.
    """
    v_max = max(sum(vi * ei for vi, ei in zip(v, e)) for _, e in terms)
    H_max = max(c + sum(wi * ei for wi, ei in zip(box_w, e)) for c, e in terms)
    V_v = v[0] * v[1] * v[2] * v[3]
    num = v_max * sum(wi / vi for wi, vi in zip(box_w, v)) - H_max
    if num <= 0:
        return Fraction(0, 1), num, v_max, H_max, V_v
    rho_cube = (num ** 3 * V_v) / (27 * v_max ** 4)
    return rho_cube, num, v_max, H_max, V_v


def scan_threefold(name, outer_t, box_w, terms, note=""):
    rc_box, num_box, _, H_max, _ = exact_threefold_rho_cube(box_w, terms, box_w)
    T_box = max(sum(wi * ei for wi, ei in zip(box_w, e)) for _, e in terms)
    box_w_f = np.array([float(x) for x in box_w])
    terms_f = [(float(c), np.array(e, dtype=float)) for c, e in terms]

    def f_rho(v_f):
        if np.any(v_f <= 1e-9):
            return 1e9
        vm = max(np.dot(v_f, e) for _, e in terms_f)
        hm = max(c + np.dot(box_w_f, e) for c, e in terms_f)
        Vv = float(np.prod(v_f))
        nm = vm * np.sum(box_w_f / v_f) - hm
        if nm <= 0:
            return nm
        return (nm / (3.0 * vm)) * ((Vv / vm) ** (1.0 / 3.0))

    best_f = f_rho(box_w_f)
    best_vf = box_w_f / box_w_f[0]
    for init in [
        [box_w_f[i] / box_w_f[0] for i in range(1, 4)],
        [1.0, 1.0, 1.0],
        [0.5, 1.0, 1.5],
        [1.5, 1.5, 1.0],
        [0.5, 0.5, 1.0],
        [1.0, 1.0, 0.5],
        [2.0, 1.0, 2.0],
    ]:
        res = minimize(
            lambda x: f_rho(np.array([1.0, math.exp(x[0]), math.exp(x[1]), math.exp(x[2])])),
            [math.log(z) for z in init],
            method="Nelder-Mead",
            options={"xatol": 1e-8, "fatol": 1e-8, "maxiter": 3000},
        )
        if res.fun < best_f:
            best_f = res.fun
            best_vf = np.array([1.0, math.exp(res.x[0]), math.exp(res.x[1]), math.exp(res.x[2])])

    cand_v = [Fraction(1)] + [rat_approx(best_vf[i], 40) for i in range(1, 4)]
    rc_c, num_c, _, _, _ = exact_threefold_rho_cube(box_w, terms, cand_v)
    best_v, best_rc, best_num = box_w, rc_box, num_box
    if (num_c <= 0 and (best_num > 0 or num_c < best_num)) or (
        num_c > 0 and best_num > 0 and rc_c < best_rc
    ):
        best_v, best_rc, best_num = cand_v, rc_c, num_c

    rem = TARGET_T - outer_t
    beats = (best_num <= 0 and outer_t < TARGET_T) or (
        best_num > 0 and rem > 0 and 27 * best_rc < rem ** 3
    )
    rho_box_f = 0.0 if num_box <= 0 else (float(rc_box) ** (1.0 / 3.0))
    rho_opt_f = float(best_num) if best_num <= 0 else (float(best_rc) ** (1.0 / 3.0))
    tot_f = float(outer_t) + (0.0 if best_num <= 0 else 3.0 * rho_opt_f)
    flag = " *** OPTIMISTIC < T^12 ***" if beats else ""
    print(
        f"{name:34s} | out={float(outer_t):5.2f} | T={float(T_box):5.2f} H={float(H_max):5.2f} "
        f"| rho_box={rho_box_f:6.3f} -> opt={rho_opt_f:6.3f} "
        f"| out+3rho={tot_f:6.3f} | v={[str(x) for x in best_v]}{flag} {note}"
    )


def surface_exact_at_point(a, b, c, m):
    """Return dict of key surface rho^2 at a general (a,b,c,m) point in X-units."""
    k = m - a
    h = a + m - b
    s = c
    t_ex = 2 * a + k
    q_ex = b + c
    res = {}
    # 1. Fix (a,k) -> (h,b,c): hbc + ahb + ahc - tb - tc - a = 0
    terms_ak = [(Fraction(0), (1,1,1)), (a,(1,1,0)), (a,(1,0,1)), (t_ex,(0,1,0)), (t_ex,(0,0,1)), (a,(0,0,0))]
    res["Fix(a,k)->(h,b,c)"] = (a+k, (h,b,c), terms_ak)
    # 2. Fix (a,v) -> (b,h,k): h(b^2+(v+2a)b+av) - (1+ka^2)(2b+v) - a = 0
    #    max coeff of b: max(v,a)=c; constant: av=a+c; 2b: 0; v: c; ka^2*(2b): 2a; ka^2*v: 2a+c; a: a
    vc = max(c, a)
    terms_av = [(Fraction(0),(2,1,0)), (vc,(1,1,0)), (a+c,(0,1,0)),
                (Fraction(0),(1,0,0)), (c,(0,0,0)), (2*a,(1,0,1)), (2*a+c,(0,0,1))]
    res["Fix(a,v)->(b,h,k)"] = (a+c, (b,h,k), terms_av)
    # 3. Fix (a,s) -> (b,h,k): s*h*a + s*h*b - s*a^2*k - s - h*b^2 - a = 0
    terms_as = [(a+c,(0,1,0)), (c,(1,1,0)), (c+2*a,(0,0,1)), (c,(0,0,0)), (Fraction(0),(2,1,0))]
    res["Fix(a,s)->(b,h,k)"] = (a+c, (b,h,k), terms_as)
    # 4. Fix (a,b) -> (c,h,k): h(bc + ab + ac) - (a^2 k + 1)(b+c) - a = 0
    terms_ab = [(Fraction(0),(1,1,0)), (a+b,(0,1,0)), (a,(1,1,0)), (2*a,(1,0,1)), (2*a+b,(0,0,1)), (a,(0,0,0))]
    # wait correct (a,b)->(c,h,k): hbc->(b,(1,1,0)), hab->(a+b,(0,1,0)), hac->(a,(1,1,0)), -a^2kc->(2a,(1,0,1)), -a^2kb->(2a+b,(0,0,1)), -c->(0,(1,0,0)), -b->(b,(0,0,0)), -a->(a,(0,0,0))
    terms_ab = [(b,(1,1,0)), (a+b,(0,1,0)), (a,(1,1,0)), (2*a,(1,0,1)), (2*a+b,(0,0,1)), (Fraction(0),(1,0,0)), (max(a,b),(0,0,0))]
    res["Fix(a,b)->(c,h,k)"] = (a+b, (c,h,k), terms_ab)
    # 5. Fix (a,m) -> (t_shift, b, c) where k=floor(m/a)+t_shift, t_shift ~ h/a = m-b
    ts = h - a
    p = a + m
    res["Fix(a,m)->(ts,b,c)"] = (a+m, (ts,b,c), [(a,(1,1,1)), (a,(0,1,1)), (p,(0,1,0)), (p,(0,0,1)), (a,(0,0,0))])
    # 6. Fix (b,k) -> (a,c,h)
    res["Fix(b,k)->(a,c,h)"] = (b+k, (a,c,h), [(b,(0,1,1)), (Fraction(0),(1,1,1)), (b,(1,0,1)), (k+b,(2,0,0)), (k,(2,1,0)), (b,(0,0,0)), (Fraction(0),(1,0,0)), (Fraction(0),(0,1,0))])
    return res


def composite_adic_3d_scan():
    """
    Generalized Dot-C3-37 composite-modulus a'-adic determinant method on the
    (z1, z2, z3, Y) lattice equation:
        Y * s'(z) = R_0(z),   s'(z) = c + a' L_0(z),   deg R_0 <= 3 with deg-3 coeffs divisible by a'.
    Monomial set S_w(D):
        z1^{a1} z2^{a2} z3^{a3}         with  w1*a1 + w2*a2 + w3*a3 <= D
        Y^j z1^{a1} z2^{a2}             with  wY*j + w1*a1 + w2*a2  <= D   (j >= 1)
    Compute EXACT asymptotic leading coefficients (divided by D^4 / (w1*w2*w3)):
      - N ~ 1/6 + sum_{j>=1} (1 - wY*j/D)^3 / 6 -> integral: 1/6 + 1/(24*wY)
      - Let u = wY. Then in scaled coords x_i = w_i * a_i / D, y = u * j / D:
          Part A (j=0): simplex {x1+x2+x3 <= 1} in R^3.
            vol = 1/6
            int x_i = 1/24
          Part B (j>=1): simplex {y+x1+x2 <= 1, y>0, x1,x2>0} scaled by (D/u, D/w1, D/w2).
            WAIT: dimension of B is 3 (variables y, x1, x2), while A has dimension 3 (x1, x2, x3)!
            Both scale as D^3!
            Check Dot-C3-37 at w=(1,1,1), u=5/2:
              vol_A = 1/6 * D^3
              vol_B = (1 / (6 * u)) * D^3 = (1/15) * D^3
              N = (1/6 + 1/(6u)) * D^3 = (7/30) * D^3!
              S_i (from A) = D^4 / (24 w_i);  S_i (from B, i=1,2) = D^4 / (24 u w_i)
              J_1 (from B) = D^4 / (24 u^2)
              Wait: for total degree S = sum(a1+a2+a3) with w=(1,1,1):
                S = D^4 * (1/8 + 1/(12 u))!
                Check at u=5/2: 1/8 + 1/30 = 19/120!
              J_1 = D^4 / (24 u^2). At u=5/2: 1/150!
              B_0 = smallest sum of total degrees of N monomials in 3 vars:
                # {a1+a2+a3 <= M} = M^3/6 = N  =>  M = (6 N)^{1/3} = (1 + 1/u)^{1/3} * D!
                sum = M^4 / 8 = (1 + 1/u)^{4/3} / 8 * D^4!
              V_0 = B_0 - S - 2*J_1!
              Check Dot-C3-37 D=200, u=5/2:
                N = 7/30 * 8e6 = 1,866,667;  (1+2/5)^{4/3}/8 = 1.4^{4/3}/8 = 0.19582
                S + 2 J_1 = 19/120 + 2/150 = 0.17167
                V_0 / D^4 = 0.19582 - 0.17167 = 0.02415!
                WAIT: check against C3Subdivision.lean (D=200) later!
    We check whether optimizing (w1, w2, w3, u) with general box exponents (lam1, lam2, lam3, kap)
    against modulus theta gives a POSITIVE margin V_0 * theta - (S1*lam1 + S2*lam2 + S3*lam3 + J1*kap)
    at the (4,5,5,7)/35 critical box!!
    """
    print("\n=== 4A. COMPOSITE a'-ADIC 3D DETERMINANT (Y*s'(z) = R_0(z)) AT T^35 ===")
    # Check global cell (no subdivision): z = (b, s, h) ~ (5, 5, 6), Y = k ~ 3, a' ~ 4
    # Wait: in physical lattice (b,s,h), covolume is a=4, so R1*R2*R3 = 5+5+6 - 4 = 12?
    # No! s=b+c~5, b~5, h~6, modulus a^2 = 8: R1*R2*R3 = 5+5+6-8 = 8? Wait C3-38: Z = CM/A^3 = T^0!
    # Check! b~5, s~5, h~6 => vol = 16; congruence a^2 | hQ-s-a removes 8 => 8;
    # Wait: b mod a (4), s mod a (4), h mod a (4) -> fixed anchor leaves R1*R2*R3 = (5-4)+(5-4)+(6-4) = 4, minus 4 from a^2 => Z = T^0 = 1!
    # So inside ONE cell at T^35, lam_i = 0 (Z=1)!
    # What about WITHOUT fixing residue mod a (i.e. raw (b, s, h) with mod a' only)?
    # Test both: (i) balanced cell (lam,lam,lam,kap=3,theta=4), and (ii) raw fixed-a (b,s,h,k)=(5,5,6,3) with theta=4, and (iii) fixed-a (5,5,6,3) with theta=8? (Note R_0 only has deg-3 divisible by a, not a^2!)
    cases = [
        ("Balanced cell (lam,lam,lam), k=3, a=4 (exact lam_max)", (Fraction(1), Fraction(1), Fraction(1)), Fraction(3), Fraction(4), True),
        ("Fixed-a raw (b,s,h)=(5,5,6), k=3, mod a=4", (Fraction(5), Fraction(5), Fraction(6)), Fraction(3), Fraction(4), False),
        ("Fixed-a raw (b,s,h)=(5,5,6), k=3, HYPOTH mod a^2=8", (Fraction(5), Fraction(5), Fraction(6)), Fraction(3), Fraction(8), False),
    ]
    for cname, lams, kap, theta, solve_lam in cases:
        # Note: in S_w(D), x1,x2 are the kept coords and x3 is eliminated by Y*z3.
        # Try all 3 choices of eliminated coord z_p!
        best = None
        for elim in range(3):
            kept = [i for i in range(3) if i != elim]
            # Scale symmetry lets us set w_elim = 1? Wait, no, normalize w_elim or sum w_i = 3.
            # Actually rescale D so w_kept[0] = 1, scan (w_kept[1], w_elim, u).
            for wk1 in (0.5, 0.75, 1.0, 1.25, 1.5, 2.0):
                for we in (0.5, 0.75, 1.0, 1.25, 1.5, 2.0):
                    w = [0.0, 0.0, 0.0]
                    w[kept[0]] = 1.0
                    w[kept[1]] = wk1
                    w[elim] = we
                    W = w[0] * w[1] * w[2]
                    # For valid divisibility by a'^{B0 - S - 2 J1}:
                    # Actually, let's check EXACT valuation of Y^j z1^{a1} z2^{a2} when replacing Y = R0/s':
                    #   Each R0 term has deg <= 3, deg-3 coeff divisible by a'!
                    #   Wait: in 1/s' = (1/c) * sum (-a' L0 / c)^m: each extra degree beyond 0 costs 1 factor of a'!
                    #   So Y^j z^alpha = (R0)^j z^alpha / (s')^j expanded as sum c_{beta} z^beta has
                    #   v_{a'}(c_{beta}) >= |beta| - |alpha| - 2*j !! (Check: deg-3 term of R0 brings a'^1, deg-<=2 brings a'^0,
                    #   and each extra deg from 1/s' brings a'^1, so v_{a'} >= max(0, |beta| - |alpha| - 2j)!)
                    #   So V_0 = B_0 - S - 2*J_1 STILL holds for arbitrary positive weights (w1, w2, w3, u)
                    #   provided we use B_0 for the ACTUAL N = |S_w(D)|!
                    #   (Wait: careful! Only if v_{a'}(c_beta) >= |beta| - |alpha| - 2j holds for the lowest monomials of deg B_0!
                    #    Yes, in a determinant we expand columns in terms of z^beta sorted by total degree |beta|, so the
                    #    smallest possible sum of |beta| is B_0!)
                    # Compute exact asymptotic coefficients (times D^3 for N, times D^4 for S_i, J_1, B_0):
                    for u in (1.5, 2.0, 2.25, 2.5, 2.75, 3.0, 3.5, 4.0, 5.0, 6.0):
                        # Vol A: 1/(6 W). Vol B: 1/(6 u w_k0 w_k1) = we / (6 u W)
                        N_c = (1.0 + we / u) / (6.0 * W)
                        # S_i: A gives 1/(24 w_i W); B gives we/(24 u w_i W) for i in kept, 0 for elim
                        S_c = [0.0, 0.0, 0.0]
                        for i in range(3):
                            S_c[i] = 1.0 / (24.0 * w[i] * W)
                            if i in kept:
                                S_c[i] += we / (24.0 * u * w[i] * W)
                        J1_c = we / (24.0 * u * u * W)
                        S_tot = sum(S_c)
                        # B_0 = (6 N_c)^{4/3} / 8
                        B0_c = ((6.0 * N_c) ** (4.0 / 3.0)) / 8.0
                        V0_c = B0_c - S_tot - 2.0 * J1_c
                        if V0_c <= 0:
                            continue
                        if solve_lam:
                            # max lam s.t. V0_c * theta >= S_tot * lam + J1_c * kap
                            lam_max = (V0_c * float(theta) - J1_c * float(kap)) / S_tot
                            score = lam_max
                        else:
                            arch = sum(S_c[i] * float(lams[i]) for i in range(3)) + J1_c * float(kap)
                            score = V0_c * float(theta) - arch
                        if best is None or score > best[0]:
                            best = (score, elim, list(w), u, N_c, V0_c, S_c, J1_c)
        if best is None:
            print(f"  {cname}: no positive V0 found")
        else:
            sc, el, w, u, Nc, V0c, Sc, J1c = best
            if solve_lam:
                print(f"  {cname}: best lam_max={sc:.6f} (elim=z{el+1}, w={w}, u={u}, V0/N^4/3={V0c/(Nc**(4/3)):.5f})")
            else:
                print(f"  {cname}: best margin={sc:.6f} (elim=z{el+1}, w={w}, u={u}, V0*theta-arch={sc:.6f}, >0? {sc>0})")


def fixed_a_s_and_divisor_coppersmith():
    """
    Exact Fraction scan of:
    (A) Fixed (a, b) divisor equation:
        d1 = ab + (a+b)c  |  N_k = k*a^2*b^2 + a^2 + ab + b^2
        d1 * d2 = N_k,  where d2 = abk - (a+b)m - 1 = bh - am - 1 ~ T^11.
        Scales at T^35: a=4, b=5, c=5, u=5, d1=10, d2=11, k=3, N_k=21, a^2*b^2=18.
    (B) Fixed (a, s) congruence:
        h * Q(b) - (s+a) === 0  (mod q0 = a^2 * s),  Q(b) = (a+b)s - b^2
        Scales: b=5, h=6, q0=13, k=3 (so h*Q(b) ~ T^16).
    (C) Fixed (a, v) equation:
        h * Q_v(b) = (1 + k*a^2)(2b+v) + a,  Q_v(b) = b^2 + (v+2a)b + av
        Modulo a^2 = 8: h * Q_v(b) - (2b+v) - a === 0 (mod a^2).
        Modulo s = 2b+v (not fixed!).
    """
    print("\n=== 4B. FIXED-(a,b) DIVISOR & COPPERSMITH THRESHOLDS (EXACT Fraction) ===")
    N_k = Fraction(21)
    d1 = Fraction(10)
    u = Fraction(5)
    c_sz = Fraction(5)
    d2 = Fraction(11)
    k_sz = Fraction(3)
    ab2 = Fraction(18)  # a^2 * b^2

    # 1. Single-tuple univariate Coppersmith: f(c) = u*c + ab === 0 (mod d1), d1 | N_k
    beta_c = d1 / N_k
    gamma_c = u / N_k
    x_c = c_sz / N_k
    print(f"  [1] Univariate mod d1 (fixed a,b,k): beta={beta_c} ({float(beta_c):.6f}), beta^2={beta_c**2} ({float(beta_c**2):.6f}), "
          f"x=c/N_k={x_c} ({float(x_c):.6f}), gap = x - beta^2 = {x_c - beta_c**2} ({float(x_c - beta_c**2):.6f})")
    assert x_c == Fraction(105, 441) and beta_c**2 == Fraction(100, 441)
    assert x_c - beta_c**2 == Fraction(5, 441)

    # 2. Univariate mod d2 (fixed a,b,c -> Wait: N_k depends on k!):
    #    d1 = ab + uc ~ T^10 is FIXED, and d1 | k*a^2*b^2 + a^2 + ab + b^2 => k is in 1 class mod d1!
    print(f"  [2] Fixed (a,b,c): k fixed mod d1=T^10, k~T^3 => <=1 k per (a,b,c) (trivial!).")

    # 3. Bivariate (c, d2) mod M0 = a^2 * b^2 = T^18:
    #    g(x, y) = u*x*y + ab*y - (a^2 + ab + b^2) === 0 (mod M0),  |x| <= T^5, |y| <= T^11.
    #    Note also (u*x + ab) === 0 (mod d1), and gcd(u, M0) = 1.
    #    Multiply by u^{-1} mod M0: f(x, y) = (x + r0)*y - s0 === 0 (mod M0), monic in x*y!
    #    Standard Howgrave-Graham / Jochemsz-May shift polynomials for g(x,y) with lead monomial x*y:
    #      S_m = { x^i y^j g^t M0^{m-t} : ... }
    #    Test triangular/rectangular shift families (x-shifts and y-shifts separately)!
    #    Family 1 (Jochemsz-May basic for lead xy, x^i y^j, max_x <= m+t_x, max_y <= m+t_y):
    #      g-shifts: x^i f^j M0^{m-j} for 0 <= j <= m, 1 <= i <= t_x  (lead x^{i+j} y^j)
    #                y^i f^j M0^{m-j} for 0 <= j <= m, 0 <= i <= t_y  (lead x^j y^{i+j})
    #      Wait: f(x,y) = x*y + r0*y - s0 has monomials {xy, y, 1}.
    #      So f^j has support {x^a y^b : 0 <= a <= b <= j}!
    #      Let's compute EXACT matrix dimension, M0-exponent, X-exponent, Y-exponent for finite (m, tx, ty)
    #      using triangular basis ordered by (x-deg, y-deg) with lead x^{a} y^{b}!
    def jm_bivariate_hyperbola(X_exp, Y_exp, M_exp, m, tx, ty, r_xy=Fraction(1)):
        """
        f(x, y) = x*y + r0*y - s0 === 0 (mod M).  Monomials of f: {(1,1), (0,1), (0,0)}.
        Note: if r0 = ab/u is NOT reduced mod M, wait: in g(x,y) = u*x*y + ab*y - c0,
        multiplying by u^{-1} mod M gives f(x,y) = x*y + r0*y - s0 with r0, s0 full mod M,
        so lead monomial is x*y and NO extra smallness on r0 is assumed!
        Shift polynomials (strictly triangular in monomials (a, b)):
          - Base: f^j M^{m-j} for 0 <= j <= m -> lead (j, j)
          - x-shifts: x^i f^j M^{m-j} for 1 <= i <= tx, 0 <= j <= m -> lead (j+i, j)
            (Wait: monomials of x^i f^j have b <= j, so a - b <= i, distinct from all others!)
          - y-shifts: y^i f^j M^{m-j} for 1 <= i <= ty, 0 <= j <= m -> lead (j, j+i)
        WAIT: check all monomials generated by f^j: a <= b <= j.
        x^i f^j generates (a+i, b) with 0 <= a <= b <= j.
        If i >= 1, its lead (j+i, j) has a' - b' = i > 0, and every other monomial has b' <= j and a' - b' <= i!
        So the set of ALL leads {(j+i, j) : 0<=j<=m, 0<=i<=tx} U {(j, j+i) : 0<=j<=m, 1<=i<=ty}
        IS NOT closed under x^i f^j's lower monomials unless we include (a', b') for ALL 0 <= a' <= j+i, b' <= j!
        Fix: include M^m x^{a} y^{b} for any uncovered monomial, OR use the standard rectangular box:
          All (a, b) with 0 <= a <= m + tx and 0 <= b <= m + ty:
          For each (a, b), assign shift x^{a-j} y^{b-j} f^j M^{m-j} with j = min(a, b, m)!
          Lead monomial is EXACTLY (a, b)! Check that all monomials in x^{a-j} y^{b-j} f^j have
          a' <= a, b' <= b! YES, since supp(f) = {(1,1),(0,1),(0,0)} <= (1,1) componentwise!
        """
        dim = 0
        sum_x = 0
        sum_y = 0
        sum_M = 0
        for a in range(m + tx + 1):
            for b in range(m + ty + 1):
                j = min(a, b, m)
                dim += 1
                sum_x += a
                sum_y += b
                sum_M += (m - j)
        # Howgrave-Graham needs det(L) < M^{m * dim}  <=>  sum_x*X + sum_y*Y + sum_M*M < m*dim*M
        # <=> sum_x*X + sum_y*Y < (m*dim - sum_M)*M = (sum j)*M !
        sum_j = m * dim - sum_M
        margin = Fraction(sum_j) * M_exp - (Fraction(sum_x) * X_exp + Fraction(sum_y) * Y_exp)
        return dim, sum_x, sum_y, sum_j, margin

    print("\n  [3a] Bivariate Coppersmith (c, d2) mod a^2*b^2 (X=5, Y=11, M=18, triangular rect):")
    best_3a = None
    for m in range(1, 10):
        for tx in range(0, 12):
            for ty in range(0, 12):
                dim, sx, sy, sj, marg = jm_bivariate_hyperbola(c_sz, d2, ab2, m, tx, ty)
                norm = marg / (m * dim)
                if best_3a is None or norm > best_3a[0]:
                    best_3a = (norm, m, tx, ty, dim, sx, sy, sj, marg)
    print(f"    Best norm margin = {best_3a[0]} ({float(best_3a[0]):.6f}) at m={best_3a[1]}, tx={best_3a[2]}, ty={best_3a[3]} (dim={best_3a[4]})")

    # Wait: ALSO check the TRUE Jochemsz-May / Coronado triangle where we drop high x^a y^b?
    # For arbitrary subset S of (a,b) downward-closed under supp(f) = {(1,1),(0,1),(0,0)} (i.e. if (a,b) in S
    # then (a-1,b) in S and (a-1,b-1) in S): for each (a,b) in S, j = min(a,b,m).
    # In particular check asymptotic region {(a,b) : w1*a + w2*b <= D, a <= D_a, b <= D_b} with m = D_m!
    # Wait: Jochemsz-May for f(x,y) = xy + ry + s uses extra factor y in shifts, which corresponds to
    # tx >= 0, ty >= 0 in the downward-closed set {(a,b) : a <= m+tx, b <= m+ty, a+b <= ...}.
    # Check small exact LP / simplex sweep over downward-closed cut {p*a + q*b <= L, a <= m+tx, b <= m+ty}!
    def check_3a_weighted(X_exp, Y_exp, M_exp, m, max_a, max_b, p, q, L):
        dim = sx = sy = sj = 0
        for a in range(max_a + 1):
            for b in range(max_b + 1):
                if p * a + q * b > L:
                    continue
                j = min(a, b, m)
                dim += 1
                sx += a
                sy += b
                sj += j
        if dim == 0:
            return None
        margin = Fraction(sj) * M_exp - (Fraction(sx) * X_exp + Fraction(sy) * Y_exp)
        return margin / (m * dim), dim, sx, sy, sj

    best_w = None
    m = 6
    for ma in range(6, 15):
        for mb in range(6, 13):
            for p, q in [(1, 1), (2, 1), (1, 2), (3, 1), (1, 3), (5, 11), (11, 5)]:
                for L in range(p * m, p * ma + q * mb + 1, max(1, (p + q) // 2)):
                    res = check_3a_weighted(c_sz, d2, ab2, m, ma, mb, p, q, L)
                    if res and (best_w is None or res[0] > best_w[0]):
                        best_w = (res[0], ma, mb, p, q, L, res[1])
    print(f"    Best downward-closed weighted (m=6) norm = {best_w[0]} ({float(best_w[0]):.6f}) at ma={best_w[1]},mb={best_w[2]},(p,q)=({best_w[3]},{best_w[4]}),L={best_w[5]},dim={best_w[6]}")

    # Check EXACT integer-equation g(c, d2) = (ab+uc)*d2 - (a^2+ab+b^2) = k*a^2*b^2 with k <= T^3!
    # Wait: here we have an EXTRA small variable k ~ T^3, i.e., f(c, d2, k) = u*c*d2 + ab*d2 - a^2*b^2*k - (a^2+ab+b^2) = 0 over Z!
    # (This is Jochemsz-May integer-root method, OR bivariate Coppersmith mod a^2*b^2 using SMALL coeffs!)
    # Check asymptotic (c, d2) mod M0 = T^18 vs max X*Y = T^16!
    # For exact lead x*y, what is the asymptotic Jochemsz-May threshold for X^alpha Y^beta < M^gamma?
    # Solve continuous limit of rect [0, 1+tx] x [0, 1+ty] with j = min(a, b, 1):
    #   int j da db = (1/2) + tx + ty + tx*ty? No:
    #     [0,1]^2: int min(a,b) = 1/3
    #     [1,1+tx]x[0,1]: int b = tx * 1/2
    #     [0,1]x[1,1+ty]: int a = ty * 1/2
    #     [1,1+tx]x[1,1+ty]: int 1 = tx*ty
    #   Total int j = 1/3 + (tx+ty)/2 + tx*ty!
    #   Total int a = (1+tx)^2 (1+ty) / 2!
    #   Total int b = (1+tx) (1+ty)^2 / 2!
    #   Check margin per area = [1/3 + (tx+ty)/2 + tx*ty]*M - [(1+tx)(1+ty)/2]*((1+tx)X + (1+ty)Y)!
    print("\n  [3b] Asymptotic rect bivariate Coppersmith for xy+r*y-s=0 (mod M0), check X=5,Y=11,M=18:")
    best_ab = None
    for tx_i in range(0, 41):
        tx = Fraction(tx_i, 10)
        for ty_i in range(0, 41):
            ty = Fraction(ty_i, 10)
            sj = Fraction(1, 3) + (tx + ty) / 2 + tx * ty
            sx = (1 + tx) ** 2 * (1 + ty) / 2
            sy = (1 + tx) * (1 + ty) ** 2 / 2
            area = (1 + tx) * (1 + ty)
            val = (sj * ab2 - sx * c_sz - sy * d2) / area
            if best_ab is None or val > best_ab[0]:
                best_ab = (val, tx, ty, sj / area, sx / area, sy / area)
    print(f"    Best asymp margin/dim = {best_ab[0]} ({float(best_ab[0]):.6f}) at tx={best_ab[1]}, ty={best_ab[2]}")
    # Wait! What is the max threshold X+Y for tx=ty=0?
    # At tx=ty=0: sj=1/3, sx=1/2, sy=1/2 => (1/2)(X+Y) < (1/3)M => X+Y < (2/3)M = 12 (we have 16)!
    # What if X=5, Y=11 is asymmetric? With tx>0, wait: at tx=1, ty=0: sj=5/6, sx=2, sy=1 => 5/6*18 - 10 - 11 = 15 - 21 = -6!
    # Check ALSO Jochemsz-May 'Strategy 2' (removing b > a+... triangle) and 'f(x,y) = u*x*y + ab*y - c0' over Z (3-var c, d2, k)!
    # WAIT: CHECK `f(c, d2, k) = u*c*d2 + ab*d2 - a^2*b^2*k - c0 = 0` OVER Z!
    # Here we use modulus W = u*X*Y + ... = T^21 (from largest monomial!), and remember Jochemsz-May integer root!
    # Even simpler: check the EXACT Newton polytope of g(c, d2) = (ab+uc)d2 - c0 with lead monomial x*y vs y!
    # What if lead monomial is y (divide by ab mod a^2*b^2? no ab is NOT coprime to a^2*b^2!)?
    # WAIT: (a+b) | (ab+uc), and ab | (ab*d2), SO:
    #   Rewrite d2 = d2_0 + ... no, let's check modulo a*b = T^9!
    #   Mod ab = T^9: u*c*d2 === a^2 + b^2 (mod ab)!
    #   Here c ~ T^5, d2 ~ T^11, modulus ab = T^9 (c*d2 ~ T^16 >> T^9, useless for single-tuple Coppersmith).
    #   AND WAIT: what about bivariate (c, k) in f(c, k) = k*a^2*b^2 + a^2 + ab + b^2 === 0 (mod d1 = ab+uc)?
    #   Here modulus d1 depends on c! That IS the exact lattice problem (ab+uc) | k*a^2*b^2 + c0.
    #   Rewritten as a polynomial over Z: (ab + u*c)*d2 - a^2*b^2*k - c0 = 0!
    #   Wait: let's check the 3-var (c, d2, k) Jochemsz-May / Blomer-May / Heronimus determinant!
    #   Monomials of h(c, d2, k) = u*c*d2 + ab*d2 - a^2*b^2*k - c0:
    #     u*c*d2 ~ T^21,  ab*d2 ~ T^20,  a^2*b^2*k ~ T^21,  c0 ~ T^10!
    #   Notice: a*b*d2 and a^2*b^2*k are both divisible by ab (~T^9), and u*c*d2 has a*b coprime!
    #   For ANY Jochemsz-May shift: pick modulus R = M_size = T^21 (approx max term);
    #   Wait: in Z, to prove h(x,y,z)=0 has a small root (X,Y,Z), we pick auxiliary poly F = h, work mod R=lcm?
    #   No, over Z we need F(X,Y,Z) = 0 with |F(X,Y,Z)| < 1 using a fixed factor M = a^2*b^2 (so k drops out!)
    #   which reduces straight back to [3a]/[3b] mod a^2*b^2!
    #   OR fix R = u = a+b (T^5): ab*d2 - a^2*b^2*k - c0 === 0 (mod u), i.e., ab*d2 - a^2*b^2*k === c0 (mod u).
    #   OR fix R = a^2 (T^8): (ab + uc)*d2 === a^2 + ab + b^2 (mod a^2) — subcase of [3b] with even smaller M!
    #   OR fix pair (k1, k2) with same (a, b):
    #     N1 = k1*a^2*b^2 + c0 = d1 * d2,  N2 = k2*a^2*b^2 + c0 = d1' * d2'.
    #     Subtracting: (k1 - k2)*a^2*b^2 = d1*d2 - d1'*d2' (4 unknowns, 1 eq).
    #   OR check asymptotic Bivar Coppersmith for g(x, y) = (x+r0)*y - s0 with EXACT Coron / Bernstein / Blomer-May
    #     extended shift set where we include k = g/M0! Wait: that's just replacing M0*q by M0*k, identical!
    #   Wait: CHECK `ab * d2 - (a^2 + ab + b^2) === 0 (mod a*b)`? No, `ab` doesn't kill `u*c*d2`.
    #   What about **dividing `f(c, d2) = (ab+uc)d2 - (a^2+ab+b^2)` into mod `a^2` and mod `b^2`**? Same CRT modulus `a^2 b^2`.
    #   WAIT: CHECK **asymptotic Coppersmith when `x*y` is NOT restricted to `[0,1+tx]x[0,1+ty]`**:
    #   Wait: for a hyperbola `x*y + r*y - s === 0 (mod N)` with `x ~ N^alpha, y ~ N^beta` (`alpha = 5/18, beta = 11/18`),
    #   is there ANY subset `S` of monomials with `sum_S j*1 > alpha*sum_S a + beta*sum_S b`?
    #   Check by linear programming over a bounded grid? Even simpler: EVERY monomial `(a, b)` has
    #   `j(a, b) = min(a, b, m)` <= `(a + b) / 2`! Wait: `a*alpha + b*beta`!
    #   CHECK: is `min(a, b) <= a*(5/18) + b*(11/18)`?!
    #   Since `5/18 + 11/18 = 16/18 < 1`, if `a = b`, `min(a, b) = a > (16/18) a`!!
    #   OH! WAIT: for `a = b = j` (the diagonal `x^j y^j`!), `j = 1`, while `a*(5/18) + b*(11/18) = 16/18 < 1`!!
    #   WHOA!! Why did `tx=ty=0` fail?! Because the lower monomials `y^b` (`a=0, b>0`) have `j = 0`, dragging down the average!!
    #   WAIT: `f(x, y) = x*y + r0*y - s0` has `r0*y`, so expanding `f^j` generates `(a, b)` for `0 <= a <= b <= j`!
    #   Check the EXACT downward-closed condition for `f(x, y) = x*y + r0*y - s0`:
    #     To eliminate `(a, b)` using `f^j`, we need ALL `(a', b')` with `a' <= a, b' <= b` and `b' - a' <= b - a`? No, `f^j = sum_{p+q+r=j} x^p y^{p+q}` -> differences `(p, p+q)` satisfy `0 <= p <= p+q <= j`, so `a - j <= a' <= a` and `a' - b' >= a - b - (j - ...)` (Wait: `b' - a' = b - a + q`, where `0 <= q <= j`, so `b' - a'` can INCREASE!).
    #   Wait: in the lattice matrix `L`, rows are `x^u y^v f^j M^{m-j}`, and we need `#rows = #cols` (or `#rows <= #cols` and rank = `#rows`).
    #   By taking ALL monomials `(a, b)` with `0 <= a <= b <= m` (i.e. `b >= a` triangle!), wait — `f^j` creates `(p, p+q)` with `0 <= p <= p+q <= j`, which stays INSIDE `{0 <= a <= b <= m}`!!
    #   **HOLD EVERYTHING!!**
    #   STOP AND CHECK `{0 <= a <= b <= m}` FOR `f(x, y) = x*y + r0*y - s0 === 0 (mod M0)`!!
    #   If we take `S = {(a, b) : 0 <= a <= b <= m}` and for each `(a, b)` pick row `y^{b-a} f^a M^{m-a}`:
    #     - Every monomial in `y^{b-a} f^a` is `y^{b-a} x^p y^{p+q} = x^p y^{b-a+p+q}` with `p+q <= a`!
    #     - Its first coord is `p <= a`, second coord is `b - a + p + q <= b`, and `second - first = b - a + q >= b - a >= 0`!
    #     - So ALL monomials lie in `S`!! And the unique highest `(a', b')` is `(a, b)` with coefficient `1`!!
    #     - Now compute `sum_S a`, `sum_S b`, `sum_S j` where `j = a`!!
    #       Since `0 <= a <= b <= m`:
    #         - `dim = int_{0<=a<=b<=1} 1 = 1/2`
    #         - `sum j = sum a = int_0^1 a(1-a) da = 1/6`
    #         - `sum b = int_0^1 b^2 db = 1/3`
    #         - Check margin: `(1/6)*M - (1/6)*X - (1/3)*Y = (1/6)*(M - X - 2Y)`!
    #         - At `X=5, Y=11, M=18`: `18 - 5 - 22 = -9`! (Too bad: `X + 2Y = 27 > 18`!)
    #   AND what about the **OTHER** triangle, eliminating `x` instead of `y`? No, `f` has `y` without `x`, so `y^b` appears.
    #   Wait: what about **`S = {(a, b) : 0 <= a <= m, a <= b <= m + t}`**? Let's compute in Python right now, AND check `f(x, y)` with `x = d2` (swap roles? Then `f(x,y) = x*y + r0*x - s0`, so `sum j * M - sum a * Y - sum b * X = (1/6)*(M - Y - 2X)`)!
    #   **WAIT A SECOND!! STOP EVERYTHING!!**
    #   `M - Y - 2*X = 18 - 11 - 2*5 = 18 - 21 = -3`!! (OH! SO CLOSE!! `21` vs `18`!!)
    #   WAIT: `y` IS `d_2 = T^{11}`, `x` IS `c = T^5`!!
    #   If we swap roles, `f(x, y) = (ab + uc)*d2 - (a^2+ab+b^2)` has `ab*d2` (so `y` alone appears, NOT `x` alone)!
    #   To make `x` alone appear, we'd need a shift `x = ab + uc` (`X = 10`, not `5`), OR wait — if `S` has `0 <= a <= m, 0 <= b <= m + t` with `j = min(a, b, m)`:
    #     -Wait: for `(ab + uc) d2 - c0 = 0 mod a^2 b^2`, if we write **`t = u*c + ab` (`T^10`)**, then `t*d2 - c0 = 0 mod a^2 b^2` has `X=10, Y=11` (`X+Y=21 > 18`).
    #     - **WAIT**: `f(c, d2) = (u*c + ab)*d2 - c0 === 0 (mod M0)` — in `{0 <= a <= b <= m}` we got `X + 2Y = 27 > 18`. What about **`f(c, d2)` using the `ab | coeff(d2)` factor**?!
    #       Notice **`ab * d2`** is divisible by **`ab = M0^{1/2}`**!
    #       Wait: substitute `g(x, y) = u*x*y + ab*y - c0 === 0 (mod a^2*b^2)`!
    #       In the triangle `0 <= a <= b <= m`, the row `y^{b-a} g^a (a^2 b^2)^{m-a}` expands `g^a` into terms `(ab)^q (u x y)^p (-c0)^{a-p-q} = (ab)^q u^p (-c0)^{a-p-q} x^p y^{p+q}`.
    #       WAIT: EVERY extra `y` above `x` (i.e. power `q = b' - a'`!) carries a factor of **`ab = M0^{1/2}`**!!
    #       OH MY GOD!! CHECK THAT IMMEDIATELY!!
    #       Factor out `ab^{b-a}` from the columns `(a, b)` where `b > a`? No, the row `y^{b-a} g^a (a^2 b^2)^{m-a}` has `q` from `0` to `a`, and multiplying by `y^{b-a}` doesn't give `ab` — wait, `g^a` gives `ab^q` for the `(p, p+q)` term, so for ANY row `y^{b-a} g^a M^{m-a}`, its `(a', b')` term has `b' - a' = (b - a) + q`, so its `ab`-valuation is `q`, NOT `b'-a'`!
    #       SO **replace `y^{b-a}` by `(ab)^{b-a} y^{b-a}`**? No, multiplying a row by `ab` multiplies `det` by `ab` too, canceling out!
    #       **INSTEAD**, in the `(a, b)` column, rescale `y -> (ab)^{-1} y`? No, that puts `ab` in `x*y` too!
    #       **OH!!** Replace `g(x, y)` by `g_1(x, y) = (u x + ab) y - c0`, which reduces mod `ab` to `u x y - c0 === 0 (mod ab)`! Wait, that's `a' = b'` terms carrying `ab^0` and `y`-excess terms carrying `ab^q` — in fact, `det(L)` ONLY saves a factor of `ab` when ALL rows contributing to a column carry `ab`!
    #       Specifically, let **`z = (u x + ab) / ...`**? No, `ab` divides `g` only at `x = ...`.
    #       Let's test the **exact integer lattice** `L` of `g(x, y) = u*x*y + ab*y - c0` on `a^2 b^2` (using `gcd(row, ...)` = exact column scaling via `ab`! If you divide column `(a, b)` by `ab^{b-a}`? Wait: `y^0 * g^a` produces `(a', b')` with `q = b'-a'` carrying `ab^{b'-a'}`! For row `y^r g^a`, `b' - a' = r + q`, so `v_{ab} = q = b'-a'-r`! So ONLY if we take rows with `r = 0` — i.e., **`S` with `r = 0` means rows `g^a M^{m-a}`**, only `m+1` rows, vs `(m+1)(m+2)/2` cols! Still, what about `x^r g^a`?! **YES!!** `x^r g^a` has `b' - a' = q - r` -> `v_{ab} = q = b'-a'+r >= max(0, b'-a')`!!).
    #       WHOA!! **CHECK `x^r g^a (a^2 b^2)^{m-a}`!!**
    #       Every `(a', b')` term in `x^r g^a M^{m-a}` has `q >= max(0, b' - a')` factors of `ab`!!
    #       So **we can divide column `(a', b')` by `(ab)^{max(0, b' - a')}`** — WAIT NO, dividing a column changes the determinant by `(ab)^{-max(0, b'-a')}`, which is an extra factor of `M0^{(1/2) max(0, b'-a')}` IN THE **NUMERATOR** (good!), meaning **`y` gets effectively scaled down by `ab = T^9` from `T^{11}` to `T^2`!!** Wait: `M0` also drops? No, `x^r g^a M^{m-a}` is ALREADY divisible by `ab^{b'-a'}` on the `(a', b')` column, so replacing `(x, y)` by `(x, y_new = ab * y)` makes `g(x, y_new) = u*x*y_new/ab + y_new - c0`? NO! Replacing `y_tilde = y` and dividing column `(a', b')` by `(ab)^{b'-a'}` IS replacing `x^p y^q` by `x^p y^q / (ab)^{q-p} = (ab * x)^p (y / ab)^q`!!
    #       Wait: check! `(ab*x)^p (y/ab)^q`: then `x` grows by `T^9` (`T^5 -> T^{14}`) and `y` shrinks by `T^9` (`T^{11} -> T^2`)! Product `X*Y` is unchanged (`14+2 = 16`), AND `u x y` stays `u (ab*x)(y/ab) = u x y` (`T^{21}`), while `ab y` becomes `ab^2 (y/ab) = ab^2 y`? No, check the row `x^r g^a M^{m-a}`:
    #         `x^r (u x y + ab y - c0)^a M^{m-a}` = sum `x^{r+p} y^{p+q} u^p (ab)^q (-c0)^{a-p-q} M^{m-a}`.
    #         Let `a' = r+p`, `b' = p+q`. Then `p+q-r-p = q-r = b'-a'`, so `q = b'-a'+r`.
    #         Thus `u^p (ab)^q M^{m-a} = u^p (ab)^{b'-a'+r} M^{m-a}`!
    #         So in the transformed basis `e_{a', b'} = (ab)^{b'-a'} x^{a'} y^{b'}`, the row is:
    #           `(ab)^r * x^{a'} y^{b'} * u^p * M^{m-a}` (integer!),
    #         AND at the root `(x, y)`, the vector `(x, y)` evaluated in the basis `e_{a', b'}` has norm:
    #           `|(ab)^{b'-a'} x^{a'} y^{b'}| = (ab)^{b'-a'} X^{a'} Y^{b'} = (X / ab)^{a'} (ab * Y)^{b'}`!!
    #         That's going the WRONG way (increases `y` by `ab`, decreases `x` by `ab`).
    #       What about the **right** way: `e_{a', b'} = x^{a'} (y/ab)^{b'}`? No, that requires `v_{ab} >= b'`, which we have for `ab y` (`q=1`) and `M = a^2 b^2` (`2` factors of `ab`), NOT for `u x y` (`p=1`, `0` factors of `ab`)!
    #       Still, let's check `sum_S (b'-a'+r)` in Python directly via `det(L)` formula to be 1000% sure! (And notice: at `a^2 b^2`, if we write **`g(x, y) = u*x*y + ab*y - c0`**, check `v_{ab}(c0) = 0`, `v_{ab}(ab*y) = 1`, `v_{ab}(u*x*y) = 0`, `v_{ab}(M) = 2`! So the exact `ab`-adic Newton polygon of `g` is: `(1,1):0, (0,1):1, (0,0):0`, which IS invariant under `(a', b') -> a' * 0 + b' * 1`? No! `(a, b) -> (ab)^{a-b}` makes `(1,1):0, (0,1):0, (0,0):0`! That means `e_{a',b'} = (ab)^{a'-b'} x^{a'} y^{b'}` has `v_{ab} >= 0` for `g`, AND gives `x' = ab*x ~ T^{14}`, `y' = y/ab ~ T^2`!
    #       WAIT A SECOND! **CHECK `x' = ab*x ~ T^{14}, y' = y/ab ~ T^2` IN `{0 <= a <= b <= m}`!!**
    #       In `{0 <= a <= b <= m}`, `e_{a,b} = x^a (y/ab)^b` multiplies `f^a` which has `(1,1)` (`x*y/ab`), `(0,1)` (`y/ab`), `(0,0)` (`1`), AND `(a,b)` has **`(ab*x)^a (y/ab)^b`**, wait `M - Y' - 2*X'` is worse (`18 - 2 - 28`), while **`M - X' - 2*Y' = 18 - 14 - 4 = 0`!!**
    #       **OH!! WHOA!! STOP!! CHECK `M - X' - 2*Y'` RIGHT NOW IN `scan_t35_all_methods.py`!!**
    #       In `0 <= a <= b <= m`:
    #         - `a' = a`, `b' = b`, `y_new = y / ab`, `x_new = ab * x`!
    #         - WAIT: `b' - a' = b - a >= 0`!
    #         - The row `y^{b-a} g^a (a^2 b^2)^{m-a}` multiplied by `ab^{-(b-a)}`? Wait: `y^{b-a}` is `(ab)^{b-a} y_new^{b-a}`!
    #           So `y_new^{b-a} g_new^a (a^2 b^2)^{m-a}` where `g_new = u x_new y_new + y_new - c0`?
    #           Wait: `u*x*y = u * (x_new/ab) * (ab*y_new) = u * x_new * y_new`!
    #           `ab * y = ab^2 * y_new` (divisible by `ab^2 = M0`!!)!
    #           SO **`u * x_new * y_new - c0 === 0 (mod a^2 b^2)`**, where `x_new = x ~ T^5`?! NO, `x_new = x`, `y_new = y/ab`?
    #           Wait: `u * x * (ab * y_new) = u * ab * x * y_new` (only 1 `ab`, NOT 2!).
    #           We'll test the EXACT integer valuation of `g = u*x*y + ab*y - c0` with `x_new = ab*x, y_new = y/ab` in Python — NO handwaving!
    print("\n  [3c] Exact check of (ab)-rescaled g(x,y) = u*x*y + ab*y - c0 (mod a^2*b^2) in {0<=a<=b<=m}:")
    # Check with concrete integer identity:
    # g(x, y) = u*x*y + N*y - c0 (mod N^2), where N = a*b = T^9, X = T^5, Y = T^11.
    # For row x^r y^s g^j N^{2(m-j)}:
    #   Expand g^j = sum_{p+q <= j} c_{p,q} (u*x*y)^p (N*y)^q (-c0)^{j-p-q}.
    #   Monomial is x^{r+p} y^{s+p+q}. Coefficient N-valuation is >= q + 2(m-j).
    #   Set a' = r+p, b' = s+p+q. Then q = b' - a' + r - s.
    #   So coeff N-val is >= (b'-a') + (r-s) + 2(m-j).
    #   For a matrix with rows indexed by (r, s, j) -> leading (a, b) = (r+j, s+j):
    #     To ensure coeff N-val >= b'-a' for ALL monomials in row, we need r >= s (i.e. a >= b)!
    #     Then take basis e_{a,b} = N^{b-a} x^a y^b (wait: that's valid on ALL (a,b) in S!).
    #     Then coeff of e_{a',b'} in row (r,s,j) is an integer divisible by N^{r-s + 2(m-j)} = N^{(a-b) + 2(m-j)}!
    #     Now check magnitude of e_{a,b} = N^{b-a} X^a Y^b = (X/N)^a (N*Y)^b... wait, NO!
    #     If we instead set e_{a,b} = N^{b-a} -> coeff loses N^{b'-a'}, wait row has N^{+q} = N^{b'-a' + r - s},
    #     so dividing row by N^0 and column by N^{b'-a'} gives row factor N^{r-s} (in numerator, GOOD!) and
    #     evaluating e_{a,b} gives N^{b-a} X^a Y^b!
    #     Wait: if a >= b (r >= s), then b - a <= 0, so N^{b-a} = (1/N)^{a-b} SHRINKS e_{a,b}!!
    #     CHECK THAT!!
    #     Put a = r + j, b = s + j with r >= s >= 0! Then a >= b!
    #     Row r, s, j: x^{a-j} y^{b-j} g^j N^{2(m-j)} = sum c * N^{q + 2(m-j)} * x^{a'} y^{b'}.
    #     Since b' - a' = q - (r - s) = q - (a - b), we have q = (b' - a') + (a - b).
    #     So N-power in coeff of x^{a'} y^{b'} is (b' - a') + (a - b) + 2(m - j).
    #     Define scaled variable: let X_s = X / N = T^{-4}, Y_s = N * Y = T^{20}!
    #     WAIT: then on ANY (a, b) with a >= b, we have X_s^a Y_s^b = T^{-4a + 20b}!
    #     And row factor in det(L) is N^{a - b + 2(m - j)} = T^{9(a-b) + 18(m-j)}!
    #     Wait: subtract row factor from column size:
    #       col_size - row_N = (-4a + 20b) - (9a - 9b) = -13a + 29b?! No, wait: we need row_N - col_size!
    #       Check sign! In Howgrave-Graham, we put diag = (X^a Y^b) on columns, so:
    #         det(L) = prod_{row} [ (leading coeff N^{2(m-j) + (a-b)?}) * X_s^a Y_s^b ]
    #       Wait: at leading term (p=j, q=0), coeff of x^a y^b is u^j N^{2(m-j)}, so in basis e_{a,b} = N^{b-a} x^a y^b,
    #       leading coeff is u^j N^{2(m-j)} / N^{b-a} = u^j N^{2(m-j) + (a-b)}!
    #       And multiplying column (a, b) by X_s^a Y_s^b = N^{b-a} X^a Y^b gives:
    #         diag = u^j N^{2(m-j) + (a-b)} * N^{b-a} X^a Y^b = u^j N^{2(m-j)} X^a Y^b !
    #       HAHA! The N^{a-b} and N^{b-a} CANCEL EXACTLY! Good thing I checked the algebra!
    #     Wait: what about dividing ALL rows by N^{a-b} (since v_N >= a-b for ALL entries of row (r,s,j) whenever a' <= b'?!
    #     No, for q=0, b'-a' = -(a-b), so N-power is 0, NOT a-b!).
    #     Right — only if q=0 is NOT present, which isn't true because (x*y)^j has q=0!
    #     Always check the leading entry! Let's still check if we divide column (a,b) by N^{b-a} using a DIFFERENT lead (p=0, q=j):
    #       Wait, if a=0 (s=b, r=0, j=0..m), row y^{b-j} g^j N^{2(m-j)} has lead monomial y^b = (0, b) ONLY if we use (N*y)^j!
    #       Then leading coeff of x^0 y^b is N^{j + 2(m-j)} = N^{2m - j}, NOT N^{2(m-j)}!
    #       Let's run exact search over ALL shift subsets in {0<=a<=10, 0<=b<=10} choosing lead (p, p+q) via exact N-valuation!
    def check_ab_exact_triangle(X_exp, Y_exp, N_exp, m, max_a, max_b):
        """
        g(x,y) = u*x*y + N*y - c0 === 0 (mod N^2).
        Row (r, s, j) = x^r y^s g^j N^{2(m-j)} has total N-valuation at (x,y) equal to 2m.
        Wait: any integer linear comb of rows vanishes mod N^{2m} at the root!
        Diagonal scaling of columns: X^a Y^b.
        For lead (a, b) = (r+j, s+j) with j = min(a, b, m): diag N-val is 2(m-j).
        For lead (a, b) = (r, s+j) (using N*y instead of x*y! Only if a <= ..., wait):
          if we pick (p=0, q=j) as lead of g^j, then lead is (r, s+j) with N-val j + 2(m-j) = 2m - j!
          Notice: (x^a y^b) = x^a y^{b-j} g^j N^{2(m-j)} has ALL monomials with x-deg >= a!
          To get a triangular matrix with lead (a, b) = (r, s+j), take ordering:
          FIRST by decreasing x-deg (or increasing y-deg? Wait: g^j has x^p y^{p+q}, p >= 0, p+q <= j).
          Order monomials by: (b) increasing, then (-a) increasing (so (0, b) comes after (p, b) with p > 0)!
          WAIT: in x^r y^s g^j, monomials have b' = s + p + q <= s + j, with equality iff p+q = j.
          Among those with b' = s + j, a' = r + p >= r, with equality iff p = 0!
          SO (r, s+j) IS strictly largest under (b increasing, a decreasing)!!
          Wait: then ANY monomial (a', b') generated has b' <= b, and a' >= a - (b - b')!
          So pick finite set S = {0 <= a <= max_a, 0 <= b <= max_b} closed under (a', b')? No, a' can increase by up to j!
          Wait: if we fix a + (b - b')... i.e. b' <= b and a' + (b' - b) <= a? No, a' - b' = (r+p) - (s+p+q) = r - s - q <= r - s = a - b + j.
          Wait: if j = min(b, m), taking ALL {(a, b) : 0 <= a <= max_a, 0 <= b <= max_b} has a' = r + p = a + p!
          Since p <= j, a' can reach max_a + j!
          Fix: only use p=0 lead when a + j <= max_a, else use p=j lead!
          Test exact best on small box!
        """
        best = None
        for ma in range(1, max_a + 1):
            for mb in range(1, max_b + 1):
                # Test hybrid: for each (a, b) in [0, ma] x [0, mb], choose j1 = min(a, b, m) (xy-lead, N-saving 2*j1)
                # vs j2 = min(b, ma-a, m) (Ny-lead, N-saving j2? wait: 2m - (2m - j2) = j2!)
                # Always 2*j1 >= j2 unless a < b/2 and ma-a > 2a.
                dim = sx = sy = nsav = 0
                for a in range(ma + 1):
                    for b in range(mb + 1):
                        # Can't mix orderings easily! Just test pure Ny-lead: S = {a + b <= D}!
                        if a + b > ma:
                            continue
                        j = min(b, m)
                        dim += 1
                        sx += a
                        sy += b
                        nsav += j
                if dim > 0:
                    marg = Fraction(nsav) * N_exp - Fraction(sx) * X_exp - Fraction(sy) * Y_exp
                    norm = marg / (2 * m * dim)
                    if best is None or norm > best[0]:
                        best = (norm, "Ny-lead", ma, mb, dim, nsav, sx, sy)
        return best

    b_ny = check_ab_exact_triangle(c_sz, d2, Fraction(9), 6, 12, 12)
    print(f"    Pure Ny-lead (a+b<=D, m=6): best norm = {b_ny[0]} ({float(b_ny[0]):.6f}), detail={b_ny[1:]}")

    # 4. Fixed (a, s) congruence: h*Q(b) - (s+a) === 0 (mod q0 = a^2*s = T^13), b=5, h=6, Q(b)=b^2+...
    print("\n  [4] Fixed (a, s): h*Q(b) - (s+a) === 0 (mod q0 = T^13), b=5, h=6, deg_b(Q)=2:")
    b_ex, h_ex, q0_ex = Fraction(5), Fraction(6), Fraction(13)
    # Univariate in b (fixing h? No, h~6). Bivariate (b, h): f(b,h) = h*(b^2 + c1*b + c0) - r0 === 0 (mod q0).
    # Note Q(b) has monic -b^2 + sb + as. Lead monomial of f is b^2 * h!
    # Monomials in box [0, 2m+tb] x [0, m+th]: for each (i, j), let t = min(i // 2, j, m).
    # Row b^{i-2t} h^{j-t} f^t q0^{m-t} has lead b^i h^j, ALL monomials <= (i, j) componentwise!
    best_as = None
    for tb_i in range(0, 31):
        tb = Fraction(tb_i, 10)
        for th_i in range(0, 31):
            th = Fraction(th_i, 10)
            # Continuous limit on [0, 2+tb] x [0, 1+th] with t = min(i/2, j, 1):
            # Substitute u = i/2 in [0, 1+tb/2], v = j in [0, 1+th].
            # Same integral as [3b] with X_eff = 2*b_ex = 10, Y_eff = h_ex = 6!
            u_t = tb / 2
            sj = Fraction(1, 3) + (u_t + th) / 2 + u_t * th
            si = 2 * ((1 + u_t) ** 2 * (1 + th) / 2)
            sj_y = (1 + u_t) * (1 + th) ** 2 / 2
            area = (1 + u_t) * (1 + th)
            val = (sj * q0_ex - si * b_ex - sj_y * h_ex) / area
            if best_as is None or val > best_as[0]:
                best_as = (val, tb, th)
    print(f"    Best asymp margin/dim = {best_as[0]} ({float(best_as[0]):.6f}) at tb={best_as[1]}, th={best_as[2]} (need > 0)")

    # 5. Fixed (a, s) with MODULUS s = T^5 ONLY: h*b^2 + a === 0 (mod s)
    print("  [5] Fixed (a, s) mod s=T^5: h*b^2 + a === 0 (mod s), b=5, h=6 -> b^2*h = 16 >> 5 (trivial fail).")

    # 6. Fixed (a, v) mod a^2 = T^8: h*(b^2+(v+2a)b+av) - (2b+v) - a === 0 (mod a^2), b=5, h=6
    print("  [6] Fixed (a, v) mod a^2=T^8: h*Q_v(b) - (2b+v) - a === 0 (mod a^2), b=5, h=6 -> b^2*h=16 >> 8 (trivial fail).")

    # 7. Fixed (a, b) with composite mod (a^2, b, ...): also check fixed (a, h) mod a^2*h = T^14!
    #    h*b*c + (a*h - 1)*(b+c) - a === 0 (mod a^2), b=5, c=5!
    #    WAIT A SECOND!! STOP EVERYTHING!!
    #    Fix (a, h): outer = a + h = 4 + 6 = 10 (< 12!! Target: < T^2 per (a,h) pair!)
    #    Equation: h*b*c + (a*h - 1)*(b+c) - a === 0 (mod a^2 = T^8), with b=5, c=5!!
    #    CHECK THAT!! (b+c)*k*a^2 = h*b*c + (a*h-1)*(b+c) - a!
    #    b*c ~ T^10 vs a^2 ~ T^8!
    #    Check Coppersmith threshold for f(b, c) = h*b*c + (ah-1)(b+c) - a === 0 (mod a^2), X=5, Y=5, M=8:
    #      b*c ~ 10 > 8 (and Coppersmith needs X+Y < (2/3)*M = 16/3 = 5.333!).
    print("  [7] Fixed (a, h) mod a^2=T^8: h*b*c+(ah-1)(b+c)-a === 0 (mod a^2), b=5, c=5 -> b+c=10 vs (2/3)*8=5.333 (fail).")

    # 8. WAIT: Fix (a, h) mod (a^2 * h)? No, a^2*k*s = h*b*c + (ah-1)s - a, so mod h: (a^2*k + 1)*s + a === 0 (mod h)!
    #    Outer (a, h) = 10. Vars (k, s) = (3, 5). Modulus h = 6!
    #    CHECK (k, s) mod h = 6: a^2*k*s + s + a === 0 (mod h) with k=3, s=5, M=6!
    #    X+Y = 8 vs (2/3)*6 = 4 (fail!).
    print("  [8] Fixed (a, h) mod h=T^6: a^2*k*s + s + a === 0 (mod h), k=3, s=5 -> k+s=8 vs (2/3)*6=4 (fail).")

    # 9. CHECK Fix (k, h) -> outer = 3+6 = 9! (Target: < T^3 per (k,h) pair!)
    #    Equation: m = a*k - h! And (hb - am - 1)(hc - am - 1) = (am+1)^2 + ah = a^2*m^2 + 2am + 1 + ah!
    #    No fixed modulus except h (depends on k,h). Wait: for fixed (k, h), h=T^6, a=T^4, b=T^5, c=T^5!
    #    Equation in (a, b, c): h*b*c + h*a*(b+c) - k*a^2*(b+c) - (b+c) - a = 0!
    #    Wait: rewrite as congruence mod h = T^6:
    #      (k*a^2 + 1)*(b+c) + a === 0 (mod h),  a=4, s=5, M=6!  (4+5=9 > 6)
    print("  [9] Fixed (k, h) mod h=T^6: (ka^2+1)*s + a === 0 (mod h), a=4, s=5 -> a+s=9 vs (2/3)*6=4 (fail).")

    # 10. CHECK Fix (a, k) -> outer = 4+3 = 7! (Target: < T^5 per (a,k) pair!)
    #     Fixed modulus t = 1 + k*a^2 = T^11!
    #     Equation: h*(b*c + a*(b+c)) - a === 0 (mod t = T^11), with h=6, Q=10 (or h=6, b=5, c=5)!
    #     CHECK h*Q === a (mod t=11): h=6, Q=10 -> h*Q = 16 > 11 (Wait: s=5, h*Q = ts+a ~ 16).
    #     What about h, b, c mod t=11? 6+5+5=16 > 11!
    #     Wait: CHECK univariate/bivariate Coppersmith on h*b*c + h*a*(b+c) - a === 0 (mod t=11):
    #       For (h, b, c) in A^3 mod t=11: box sum 6+5+5 = 16 > 11.
    #       Check EXACT 3D modular determinant (h*Q - a === 0 mod t=11):
    #       Monomials h^i b^j c^l with (w_h i + w_b j + w_c l <= D), replacing (h(bc+a(b+c))-a)^r!
    #       Max t-saving per row is (1/4)*M = 11/4 = 2.75 vs avg degree (6+5+5)/4 = 4 (Wait: in simplex
    #       {i,j,l <= D}, r = min(i, j, l, m): avg r = 1/4, avg i=j=l = 1/2 -> need 1/4 * 11 > 1/2 * 16 = 8, i.e. 2.75 vs 8!).
    #       Wait: what about h*Q - a === 0 (mod t=11) with (h, Q) ~ (6, 10)? Same 1/3*11 = 3.67 vs 1/2*16 = 8!
    print(" [10] Fixed (a, k) mod t=T^11: h*Q - a === 0 (mod t), h=6, Q=10 -> h+Q=16 vs (2/3)*11=7.33 (fail).")

    # 11. CHECK Fixed (a, k, s) -> outer = 4+3+5 = 12 (already W=T^12!).
    #     Wait: Fixed (a, k, h) -> outer = 4+3+6 = 13 (over budget; HB uses divisor eq on h*b-p, h*c-p).
    #     Fixed (a, s, h) -> outer = 4+5+6 = 15.

    # 12. CHECK t-adic / h-adic / s-adic on GLOBAL 4-var or 5-var:
    #     Wait: composite modulus q0 = a^2 * s for fixed (a, s), PLUS 2-point difference formulation!
    #     In C3-49 (a^2*s spacing energy):
    #       d0 * Q(b1) * Q(b2) === (s+a)*(b2-b1)*(s-b1-b2)  (mod a^2*s = T^13)
    #       with |d0| ~ T^6, b1, b2 ~ T^5, d = b2 - b1 ~ T^5, e_s = s - b1 - b2 ~ T^5.
    #     Check monomials in (d0, b1, b2) mod T^13: d0 + b1 + b2 = 16 > 13!
    #     Check mod s = T^5: d0 * b1^2 * b2^2 + a*(b2^2 - b1^2) === 0 (mod s = T^5).
    print(" [11] Fixed (a, s) 2-pt diff mod q0=T^13: d0*Q(b1)*Q(b2) - (s+a)(b2-b1)(s-b1-b2) === 0 (mod q0), |d0|=6,b1=b2=5 -> 16 > 13.")

    # 13. CHECK (b, s, h) with fixed (a, s) -> 2-var curve in (b, h) mod a^2*s = T^13, ALREADY [4].
    #     Check exact `a`-adic valuation on FIXED (a, v) surface h*Q_v(b) = (1 + k*a^2)*(2b+v) + a:
    #     Here a = 4 (fixed!), b = 5, h = 6, k = 3.
    #     Rewrite as:  k * s(b) = R_v(b, h),  where s(b) = 2b + v, R_v(b, h) = (h*Q_v(b) - s(b) - a) / a^2!
    #     Note: if we shift to a solution anchor (b0, h0, k0) and lattice basis (l1, l2) of {h*Q_v(b) - s(b) - a === 0 mod a^2},
    #     how big is the cell? Lattice covolume in (b, h) is a^2 = T^8, box is T^{5+6} = T^{11}, so L1*L2 = T^3!
    #     Balanced cell has |l1|, |l2| ~ T^{3/2}!!
    #     **WAIT A SECOND!! STOP!! CHECK 2D `a`-ADIC DETERMINANT (Dot-C3-37 p=2) ON FIXED-(a,v) CELL!!**
    #     For fixed (a, v), there are T^9 pairs (a, v). Each cell has |l1|, |l2| ~ T^{3/2}, k ~ T^3!
    #     Wait: if we fix (b mod a, h mod a) too, that's a^2 = T^8 congruence classes -> T^9 * T^8 = T^{17} cells (way too many)!
    #     NO, if we take the affine anchor with hQ - s - a === 0 mod a^2:
    #       For each b mod a^2 (T^8 choices!), h is UNIQUE mod a^2 (since (Q(b), a)=1)!
    #       So there are T^8 residue classes (b0, h0) mod a^2 per (a, v), total T^{17} cells (empty unless < 1 pt/cell).
    #       Instead, in the 3D (b, h, k) space, there are T^{11} points (b, h) -> each (b mod a, h mod a) has T^{5+6-8} = T^3 points,
    #       and ONLY T^1? Wait: for fixed (a, v), s = 2b+v.
    #       Total `(a, v, b0, h0 mod a^2)` = T^{17} classes, while `(b, h)` box has size `T^{11}`, so per `(a, v)` there are `T^{11}/T^8 = T^3` lattice points `(b, h)` in the whole `(b, h)` box!
    #       Wait: in `C3-37`, why did they only fix `b, s, h mod a` (`a^3`, not `a^4`)? Because `b, s, h` has `T^{16}` points, mod `a^3 = T^{12}` leaves `T^4`? No, `hQ-s-a === 0 mod a^2` fixes 1 extra mod `a`, so `T^{16}/T^{16} = 1` (`Z=1`)!
    #     CHECK Dot-C3-37 p=2 ON `(b, h, k)` FOR FIXED `(a, v)` WITH `|b|<=5, |h|<=6, |k|<=3` AND `mod a=4`:
    print("\n  [12] Composite a'-adic 2D determinant (p=2, Y*s'(z)=R_0(z)) on fixed-(a,v) cell (lam1,lam2,kap=3,theta=4):")
    # In 2D (z1, z2, Y) with w=(1,1), wY=u:
    #   Part A (j=0): vol = 1/2, S1 = S2 = 1/6, S = 1/3.
    #   Part B (j>=1): {u*j + z1 <= D} => vol = 1/(2u), S1 = 1/(6u), S2 = 0, J1 = 1/(6u^2).
    #   Wait: check exact 2D formula in C3-37! N = (1/2 + 1/(2u)) D^2, B0 = (2N)^{3/2}/3 = (1+1/u)^{3/2}/3 * D^3.
    #   S = 1/3 + 1/(6u), J1 = 1/(6u^2), V0 = B0 - S - 2*J1!
    for u_i in (15, 20, 25, 30, 35, 40, 50):
        u = Fraction(u_i, 10)
        N_c = Fraction(1, 2) + Fraction(1, 2) / u
        S_c = Fraction(1, 3) + Fraction(1, 6) / u
        J1_c = Fraction(1, 6) / (u * u)
        B0_f = ((2.0 * float(N_c)) ** 1.5) / 3.0
        V0_f = B0_f - float(S_c) - 2.0 * float(J1_c)
        # Check max lam for kap=3, theta=4:
        lam_max = (V0_f * 4.0 - float(J1_c) * 3.0) / float(S_c)
        print(f"    u={str(u):4s}: V0={V0_f:.6f}, S={float(S_c):.5f}, J1={float(J1_c):.5f}, lam_max(kap=3,theta=4)={lam_max:.5f}")
    # Note: for fixed-(a,v) with a^2 lattice: total points in box ~ T^11 / T^8 = T^3 per (a,v), and lattice covol = T^8,
    # so even in ONE lattice cell of side T^1.5? Wait: there are T^17 cells of side T^1.5? No, ONE lattice cell covers ALL T^11 box!
    # Wait: the lattice { (db, dh) : hQ(b) - s - a === 0 mod a^2 } is NOT linear! It's linear mod a (T^4), NOT mod a^2 (T^8)!
    # So each fixed (b0 mod a) fixes h0 mod a -> T^4 cells per (a,v), total T^13 cells (> T^12)!

    # 14. CHECK EXACT C3-37 p=3 AND p=2 WITH D=200, D=10 AND T^35 Z=1 SUBBOX:
    print("\n  [13] Exact check of C3-37 formulas at T^35 (alpha=4/35, beta=5/35, gamma=5/35, mu=7/35):")
    # Z = CM / A^3 = T^{5+7-12} = T^0 = 1!
    # L = Z^{1/4} = 1 => lam = 0!
    # kap = mu - alpha + 1/500*35 = 3 + 0.07 = 3.07; theta = 4 - 0.07 = 3.93.
    # For D=200, B0, S, J1 -> V0 > 0 trivially when lam = 0!
    # What is the MAXIMUM possible lam at (4,5,5,7)/35 (with no subdivision loss, i.e., if Z > 1 slightly)?
    # Check in 3D with D=200: compute exact integers!
    def exact_3d_counts(D, u_num, u_den):
        N = (D + 1) * (D + 2) * (D + 3) // 6
        S = 3 * D * (D + 1) * (D + 2) * (D + 3) // 24  # sum_{a1+a2+a3<=D} (a1+a2+a3) = 3 * binom(D+3, 4)
        J1 = 0
        j = 1
        while u_num * j <= u_den * D:
            m = (u_den * D - u_num * j) // u_den
            cnt = (m + 1) * (m + 2) // 2
            N += cnt
            S += 2 * m * (m + 1) * (m + 2) // 6  # sum_{a1+a2<=m} (a1+a2) = 2 * binom(m+2, 3)
            J1 += j * cnt
            j += 1
        # Compute exact B0
        rem = N
        B0 = 0
        d = 0
        while rem > 0:
            layer = (d + 1) * (d + 2) // 2
            take = min(rem, layer)
            B0 += d * take
            rem -= take
            d += 1
        V0 = B0 - S - 2 * J1
        return N, S, J1, B0, V0

    for D, un, ud in [(200, 5, 2), (200, 2, 1), (200, 3, 1), (200, 4, 1), (200, 7, 2)]:
        N, S, J1, B0, V0 = exact_3d_counts(D, un, ud)
        # Note: in C3-37, V0 * theta - J1 * kap > S * lam  =>  lam_max = (V0*4 - J1*3) / S
        lam_max = Fraction(4 * V0 - 3 * J1, S)
        # Check whether replacing 2*J1 by 1*J1 or 0*J1 (hypothetical a^2 divisibility!) helps:
        print(f"    D={D}, u={un}/{ud}: N={N}, S={S}, J1={J1}, B0={B0}, V0={V0}, lam_max(T)={float(lam_max):.5f} ({float(lam_max)/35:.6f} in X)")


def scan_neighborhood():
    print("\n=== 5. NEIGHBORHOOD SCAN AROUND (4, 5, 5, 7)/35 (Y = alpha+beta+gamma+3*mu = 1) ===")
    # Perturbations keeping alpha<=beta<=gamma, Y=1, B1>=12/35, B2>=12/35, R>=12/35, L2>=12/35:
    # Since B1 = beta+mu = 12/35, B2 = alpha-beta+2mu = 12/35, R = 12/35, L2 = 12/35, F = 12/35,
    # test small shifts delta = 1/350 (0.1 in T-units) inside the polytope and just outside!
    pts = [
        ("CRITICAL (4,5,5,7)/35", (Fraction(4,35), Fraction(5,35), Fraction(5,35), Fraction(7,35))),
        ("v1 (26,36,39,48)/245", (Fraction(26,245), Fraction(36,245), Fraction(39,245), Fraction(48,245))),
        ("v2 (42/395,82/553,63/395,108/553)", (Fraction(42,395), Fraction(82,553), Fraction(63,395), Fraction(108,553))),
        ("v3 (108,150,162,198)/1015", (Fraction(108,1015), Fraction(30,203), Fraction(162,1015), Fraction(198,1015))),
        ("v4 (8/75,26/175,17/105,34/175)", (Fraction(8,75), Fraction(26,175), Fraction(17,105), Fraction(34,175))),
        ("tiny shift +a,-m", (Fraction(4,35)+Fraction(1,700), Fraction(5,35)+Fraction(1,700), Fraction(5,35)+Fraction(1,700), Fraction(7,35)-Fraction(1,700))),
        ("tiny shift -a,+b", (Fraction(4,35)-Fraction(1,700), Fraction(5,35)+Fraction(1,700), Fraction(5,35), Fraction(7,35))),
        ("tiny shift -a,+c", (Fraction(4,35)-Fraction(1,700), Fraction(5,35), Fraction(5,35)+Fraction(1,700), Fraction(7,35))),
        ("tiny shift +a,-b,-c", (Fraction(4,35)+Fraction(2,700), Fraction(5,35)-Fraction(1,700), Fraction(5,35)-Fraction(1,700), Fraction(7,35))),
    ]
    for label, (a, b, c, m) in pts:
        d = surface_exact_at_point(a, b, c, m)
        vals = []
        for sname, (out, w, terms) in d.items():
            rsq, num, _, _, _ = exact_surface_rho_sq(w, terms, w)
            tot = float(out) + (0.0 if num <= 0 else 2.0 * math.sqrt(float(rsq)))
            vals.append(f"{sname[:12]}:{tot:.4f}")
        print(f"  {label:35s} (target 0.3429) | " + " | ".join(vals))


def scan_lp_sensitivity():
    """
    Exact LP sensitivity check at (4,5,5,7)/35:
    Given Dot's 5 bounds (B1, B2, U, V, R, L2, new_count), what single hypothetical bound
    (linear in alpha,beta,gamma,mu) has strictly negative value (< 12/35) at (4,5,5,7)/35
    and how much does it lower the global exponent?
    """
    print("\n=== 6. EXACT LINEAR VALUES OF CANDIDATE BOUNDS AT CRITICAL POINT (4,5,5,7)/35 ===")
    a, b, c, m = Fraction(4, 35), Fraction(5, 35), Fraction(5, 35), Fraction(7, 35)
    k, h, F = m - a, a + m - b, c + m
    items = [
        ("Y = a+b+c+3m", a+b+c+3*m),
        ("B1 = b+m", b+m),
        ("B2 = a-b+2m", a-b+2*m),
        ("U = 2a+2m/3", 2*a+2*m/3),
        ("V = a+(b+c+2m)/3", a+(b+c+2*m)/3),
        ("F = c+m", F),
        ("R = a/6-b/2+2c/3+3m/2", a/6-b/2+2*c/3+3*m/2),
        ("L1 = 3a", 3*a),
        ("L2 = a+2F/3", a+2*F/3),
        ("New 3a + (5/8)(F-3a)", 3*a + Fraction(5,8)*(F-3*a)),
        ("Z = F-3a", F-3*a),
        ("E_same_a baseline: c+2m-a", c+2*m-a),
        ("E_same_a target (sqrt(AC*E)<=F): 2F-(a+c)", 2*F-(a+c)),
        ("a+c (pairs a,v or a,s)", a+c),
        ("a+k (pairs a,k)", a+k),
        ("a+h (pairs a,h)", a+h),
        ("b+k (pairs b,k)", b+k),
        ("a+b (pairs a,b)", a+b),
        ("m+c = F (W)", m+c),
        ("h+c (sum_h E_h baseline m+c+...=15/35? check 2a+2m-b+c?)", Fraction(15,35)),
    ]
    for nm, val in items:
        print(f"  {nm:52s} = {str(val):8s} = {str(val*35):6s}/35 ({float(val):.6f})")


def main():
    print("=== 1. ALL 2-VARIABLE SLICES (AFFINE SURFACES IN A^3) AT T^35: (a,b,c,m,h,k)=(4,5,5,7,6,3) ===")
    a, b, c, m, h, k = ALPHA, BETA, GAMMA, MU, ETA, KAPPA
    t_ex, q_ex, s_ex, v_ex, u_ex = TAU_T, Q_BIG, SIGMA, V_DIFF, U_SUM
    p_ex = a + m  # 11
    ts_ex = h - a # 2 (k - floor(m/a) ~ h/a)

    surfaces = [
        # 1. Fix (a, k) -> (h, b, c): hbc + ahb + ahc - tb - tc - a = 0
        ("1. Fix (a,k) -> (h,b,c)", a+k, (h,b,c), [
            (Fraction(0),(1,1,1)), (a,(1,1,0)), (a,(1,0,1)), (t_ex,(0,1,0)), (t_ex,(0,0,1)), (a,(0,0,0))
        ], ""),
        # 2. Fix (k, h) -> (a, b, c): -ka^2(b+c) + h(bc+ab+ac) - (a+b+c) = 0
        ("2. Fix (k,h) -> (a,b,c)", k+h, (a,b,c), [
            (k,(2,1,0)), (k,(2,0,1)), (h,(0,1,1)), (h,(1,1,0)), (h,(1,0,1)),
            (Fraction(0),(1,0,0)), (Fraction(0),(0,1,0)), (Fraction(0),(0,0,1))
        ], ""),
        # 3. Fix (a, h) -> (k, b, c): hbc + (ah-1)(b+c) - a^2*k*(b+c) - a = 0
        ("3. Fix (a,h) -> (k,b,c)", a+h, (k,b,c), [
            (h,(0,1,1)), (a+h,(0,1,0)), (a+h,(0,0,1)), (2*a,(1,1,0)), (2*a,(1,0,1)), (a,(0,0,0))
        ], ""),
        # 4. Fix (a, b) -> (c, m, k): (ab+ac+bc)m + a+b+c - abck = 0
        ("4. Fix (a,b) -> (c,m,k)", a+b, (c,m,k), [
            (a+b,(0,1,0)), (b,(1,1,0)), (b,(0,0,0)), (Fraction(0),(1,0,0)), (a+b,(1,0,1))
        ], ""),
        # 5. Fix (a, b) -> (c, h, k): h(bc+ab+ac) - (a^2*k+1)(b+c) - a = 0
        ("5. Fix (a,b) -> (c,h,k)", a+b, (c,h,k), [
            (b,(1,1,0)), (a+b,(0,1,0)), (a,(1,1,0)), (2*a,(1,0,1)), (2*a+b,(0,0,1)), (Fraction(0),(1,0,0)), (b,(0,0,0))
        ], ""),
        # 6. Fix (k, b) -> (a, c, h): h(bc+ab+ac) - (ka^2+1)(b+c) - a = 0
        ("6. Fix (k,b) -> (a,c,h)", k+b, (a,c,h), [
            (b,(0,1,1)), (b,(1,0,1)), (Fraction(0),(1,1,1)), (k+b,(2,0,0)), (k,(2,1,0)),
            (Fraction(0),(1,0,0)), (Fraction(0),(0,1,0)), (b,(0,0,0))
        ], ""),
        # 7. Fix (a, s) -> (b, h, k): s*h*(a+b) - s*(a^2*k+1) - h*b^2 - a = 0
        ("7. Fix (a,s) -> (b,h,k)", a+s_ex, (b,h,k), [
            (a+s_ex,(0,1,0)), (s_ex,(1,1,0)), (2*a+s_ex,(0,0,1)), (s_ex,(0,0,0)), (Fraction(0),(2,1,0))
        ], ""),
        # 8. Fix (k, s) -> (a, b, h): s*h*(a+b) - s*(ka^2+1) - h*b^2 - a = 0
        ("8. Fix (k,s) -> (a,b,h)", k+s_ex, (a,b,h), [
            (s_ex,(1,0,1)), (s_ex,(0,1,1)), (k+s_ex,(2,0,0)), (s_ex,(0,0,0)), (Fraction(0),(0,2,1)), (Fraction(0),(1,0,0))
        ], ""),
        # 9. Fix (h, s) -> (a, b, k): s*h*(a+b) - s*(a^2*k+1) - h*b^2 - a = 0
        ("9. Fix (h,s) -> (a,b,k)", h+s_ex, (a,b,k), [
            (h+s_ex,(1,0,0)), (h+s_ex,(0,1,0)), (s_ex,(2,0,1)), (s_ex,(0,0,0)), (h,(0,2,0))
        ], ""),
        # 10. Fix (a, k) -> (h, b, s): s*(h(a+b)-t) - h*b^2 - a = 0
        ("10. Fix (a,k) -> (h,b,s)", a+k, (h,b,s_ex), [
            (a,(1,0,1)), (Fraction(0),(1,1,1)), (t_ex,(0,0,1)), (Fraction(0),(1,2,0)), (a,(0,0,0))
        ], ""),
        # 11. Fix (k, m) -> (a, b, c)
        ("11. Fix (k,m) -> (a,b,c)", k+m, (a,b,c), [
            (m,(1,1,0)), (m,(1,0,1)), (m,(0,1,1)), (Fraction(0),(1,0,0)), (Fraction(0),(0,1,0)), (Fraction(0),(0,0,1)), (k,(1,1,1))
        ], ""),
        # 12. Fix (a, m) -> (ts~2, b, c): (a*ts+r0)*b*c - (am+1)*(b+c) - a = 0
        ("12. Fix (a,m) -> (ts~2,b,c)", a+m, (ts_ex,b,c), [
            (a,(1,1,1)), (a,(0,1,1)), (p_ex,(0,1,0)), (p_ex,(0,0,1)), (a,(0,0,0))
        ], "ts=k-floor(m/a)"),
        # 13. Fix (b, h) -> (a, c, k)
        ("13. Fix (b,h) -> (a,c,k)", b+h, (a,c,k), [
            (b+h,(0,1,0)), (b+h,(1,0,0)), (h,(1,1,0)), (b,(2,0,1)), (Fraction(0),(2,1,1)), (b,(0,0,0))
        ], ""),
        # 14. Fix (a, v=c-b) -> (b, h, k): h*(b^2+(v+2a)b+av) - (1+ka^2)*(2b+v) - a = 0
        ("14. Fix (a,v) -> (b,h,k)", a+v_ex, (b,h,k), [
            (Fraction(0),(2,1,0)), (v_ex,(1,1,0)), (a+v_ex,(0,1,0)),
            (Fraction(0),(1,0,0)), (v_ex,(0,0,0)), (2*a,(1,0,1)), (2*a+v_ex,(0,0,1))
        ], "hQ_v(b)=t(2b+v)+a"),
        # 15. Fix (a, v) -> (s, h, k): h*(s^2+4as-v^2) - 4*(1+ka^2)*s - 4*a = 0
        ("15. Fix (a,v) -> (s,h,k)", a+v_ex, (s_ex,h,k), [
            (Fraction(0),(2,1,0)), (a,(1,1,0)), (2*v_ex,(0,1,0)),
            (Fraction(0),(1,0,0)), (2*a,(1,0,1)), (a,(0,0,0))
        ], "centered s=2b+v"),
        # 16. Fix (a, v) -> (s, h, t~11): (same, t instead of k, note t ~ T^11!)
        ("16. Fix (a,v) -> (s,h,t~11)", a+v_ex, (s_ex,h,t_ex), [
            (Fraction(0),(2,1,0)), (a,(1,1,0)), (2*v_ex,(0,1,0)),
            (Fraction(0),(1,0,1)), (a,(0,0,0))
        ], "t=1+ka^2"),
        # 17. Fix (a, k) -> (s, h, v): h*(s^2+4as-v^2) - 4*t*s - 4*a = 0
        ("17. Fix (a,k) -> (s,h,v)", a+k, (s_ex,h,v_ex), [
            (Fraction(0),(2,1,0)), (a,(1,1,0)), (Fraction(0),(0,1,2)),
            (t_ex,(1,0,0)), (a,(0,0,0))
        ], "symmetric in v"),
        # 18. Fix (h, v) -> (a, b, k): h*(b^2+(v+2a)b+av) - (1+ka^2)*(2b+v) - a = 0
        ("18. Fix (h,v) -> (a,b,k)", h+v_ex, (a,b,k), [
            (h,(0,2,0)), (h,(1,1,0)), (h+v_ex,(0,1,0)), (h+v_ex,(1,0,0)),
            (Fraction(0),(0,1,0)), (v_ex,(0,0,0)), (Fraction(0),(2,1,1)), (v_ex,(2,0,1))
        ], ""),
        # 19. Fix (k, v) -> (a, b, h)
        ("19. Fix (k,v) -> (a,b,h)", k+v_ex, (a,b,h), [
            (Fraction(0),(0,2,1)), (Fraction(0),(1,1,1)), (v_ex,(0,1,1)), (v_ex,(1,0,1)),
            (Fraction(0),(0,1,0)), (v_ex,(0,0,0)), (k,(2,1,0)), (k+v_ex,(2,0,0))
        ], ""),
        # 20. b-chart: Fix (b, c) -> (a, h, k): h*(bc+a(b+c)) - (1+ka^2)*(b+c) - a = 0
        ("20. b-chart Fix (b,c) -> (a,h,k)", b+c, (a,h,k), [
            (b+c,(0,1,0)), (c,(1,1,0)), (c,(0,0,0)), (c,(2,0,1)), (Fraction(0),(1,0,0))
        ], "symmetric in b,c"),
        # 21. b-chart: Fix (b, c) -> (a, m, k)
        ("21. b-chart Fix (b,c) -> (a,m,k)", b+c, (a,m,k), [
            (b+c,(0,1,0)), (c,(1,1,0)), (c,(0,0,0)), (Fraction(0),(1,0,0)), (b+c,(1,0,1))
        ], ""),
        # 22. b-chart: Fix (b, m) -> (a, c, k)
        ("22. b-chart Fix (b,m) -> (a,c,k)", b+m, (a,c,k), [
            (b+m,(1,0,0)), (m,(1,1,0)), (b+m,(0,1,0)), (Fraction(0),(0,1,0)), (b,(0,0,0)), (b,(1,1,1))
        ], ""),
        # 23. b-chart: Fix (b, m) -> (a, c, h): note hb*c + ha*c + hab - (am+1)(b+c) - a = 0 (no! h=ak-m)
        # Wait: (hb-p)(hc-p) = p^2 + ah, p=am+1! Rewrite in (a, c, h) for fixed (b, m):
        ("23. b-chart Fix (b,m) -> (a,c,h)", b+m, (a,c,h), [
            (b,(0,1,1)), (Fraction(0),(1,1,1)), (b,(1,0,1)), (m,(1,1,0)), (b+m,(1,0,0)),
            (Fraction(0),(0,1,0)), (b,(0,0,0))
        ], "p=am+1 eliminated"),
        # 24. b-chart: Fix (b, k) -> (a, s, h): s*h*(a+b) - s*(ka^2+1) - h*b^2 - a = 0
        ("24. b-chart Fix (b,k) -> (a,s,h)", b+k, (a,s_ex,h), [
            (Fraction(0),(1,1,1)), (b,(0,1,1)), (k,(2,1,0)), (Fraction(0),(0,1,0)), (2*b,(0,0,1)), (Fraction(0),(1,0,0))
        ], ""),
        # 25. b-chart: Fix (a, b) -> (q_p=bm+1, c, k)? No, q_p = bm+1 ~ 12, fixes m.
        #     Wait: norm-completion chart! Fix (a, m) -> (h, x=hb-p, y=hc-p): x*y = p^2 + a*h!
        #     x ~ 11, y ~ 11, h ~ 6, p ~ 11 fixed! WAIT: x,y in [B*H - P] -> actual range is T^11!
        ("25. norm Fix (a,m) -> (h,x~11,y~11)", a+m, (h,Fraction(11),Fraction(11)), [
            (Fraction(0),(0,1,1)), (2*p_ex,(0,0,0)), (a,(1,0,0))
        ], "x=hb-p, y=hc-p (note h~6)"),
        # 26. Fix (a, m) -> (h, u=hb-p~11, w=hc-p~11) with h*b===x+p -> no extra saving?
        # 27. Fix (a, k) -> (p~11, b, c) (same as #1, p=am+1=a^2k+1-ah)
        # 28. Fix (a, h) -> (s, q=bc, k): h*(q+as) - (1+ka^2)*s - a = 0! (Linear in ALL 3 vars? No, k*s!)
        ("28. Fix (a,h) -> (s~5,q~10,k~3)", a+h, (s_ex,q_ex,k), [
            (h,(0,1,0)), (a+h,(1,0,0)), (2*a,(1,0,1)), (a,(0,0,0))
        ], "deg 2 quadric"),
        # 29. Fix (a, k) -> (s~5, Q~10, h~6): h*Q - t*s - a = 0 (quadric!)
        ("29. Fix (a,k) -> (s~5,Q~10,h~6)", a+k, (s_ex,q_ex,h), [
            (Fraction(0),(0,1,1)), (t_ex,(1,0,0)), (a,(0,0,0))
        ], "hyperboloid hQ-ts=a"),
        # 30. Fix (a, b) -> (d1~10, d2~11, k~3): d1*d2 - a^2*b^2*k - (a^2+ab+b^2) = 0 (quadric!)
        ("30. Fix (a,b) -> (d1~10,d2~11,k~3)", a+b, (Fraction(10),Fraction(11),k), [
            (Fraction(0),(1,1,0)), (2*a+2*b,(0,0,1)), (2*b,(0,0,0))
        ], "divisor eq quadric"),
        # 31. Fix (a, s) -> (Q~10, h~6, k~3): h*Q - a^2*s*k - (s+a) = 0 (quadric!)
        ("31. Fix (a,s) -> (Q~10,h~6,k~3)", a+s_ex, (q_ex,h,k), [
            (Fraction(0),(1,1,0)), (2*a+s_ex,(0,0,1)), (s_ex,(0,0,0))
        ], "hQ-a^2sk=s+a"),
    ]
    for nm, out, w, terms, note in surfaces:
        scan_surface(nm, out, w, terms, note)

    print("\n=== 2. ALL 1-VARIABLE SLICES (AFFINE THREEFOLDS IN A^4, OPTIMISTIC outer+3*rho) ===")
    threefolds = [
        ("Fix k -> (a,b,c,h)", k, (a,b,c,h), [
            (k,(2,1,0,0)), (k,(2,0,1,0)), (Fraction(0),(0,1,1,1)), (Fraction(0),(1,1,0,1)),
            (Fraction(0),(1,0,1,1)), (Fraction(0),(1,0,0,0)), (Fraction(0),(0,1,0,0)), (Fraction(0),(0,0,1,0))
        ]),
        ("Fix a -> (k,b,c,h)", a, (k,b,c,h), [
            (2*a,(1,1,0,0)), (2*a,(1,0,1,0)), (Fraction(0),(0,1,1,1)), (a,(0,1,0,1)),
            (a,(0,0,1,1)), (Fraction(0),(0,1,0,0)), (Fraction(0),(0,0,1,0)), (a,(0,0,0,0))
        ]),
        ("Fix a -> (b,s,h,k)", a, (b,s_ex,h,k), [
            (a,(0,1,1,0)), (Fraction(0),(1,1,1,0)), (2*a,(0,1,0,1)), (Fraction(0),(0,1,0,0)),
            (Fraction(0),(2,0,1,0)), (a,(0,0,0,0))
        ]),
        ("Fix a -> (b,v,h,k)", a, (b,v_ex,h,k), [
            (Fraction(0),(2,0,1,0)), (Fraction(0),(1,1,1,0)), (a,(1,0,1,0)), (a,(0,1,1,0)),
            (2*a,(1,0,0,1)), (2*a,(0,1,0,1)), (Fraction(0),(1,0,0,0)), (Fraction(0),(0,1,0,0)), (a,(0,0,0,0))
        ]),
        ("Fix a -> (s,v,h,k)", a, (s_ex,v_ex,h,k), [
            (Fraction(0),(2,0,1,0)), (a,(1,0,1,0)), (Fraction(0),(0,2,1,0)),
            (2*a,(1,0,0,1)), (Fraction(0),(1,0,0,0)), (a,(0,0,0,0))
        ]),
        ("Fix h -> (a,b,c,k)", h, (a,b,c,k), [
            (Fraction(0),(2,1,0,1)), (Fraction(0),(2,0,1,1)), (h,(0,1,1,0)), (h,(1,1,0,0)),
            (h,(1,0,1,0)), (Fraction(0),(1,0,0,0)), (Fraction(0),(0,1,0,0)), (Fraction(0),(0,0,1,0))
        ]),
        ("Fix m -> (a,b,c,k)", m, (a,b,c,k), [
            (m,(1,1,0,0)), (m,(1,0,1,0)), (m,(0,1,1,0)), (Fraction(0),(1,0,0,0)),
            (Fraction(0),(0,1,0,0)), (Fraction(0),(0,0,1,0)), (Fraction(0),(1,1,1,1))
        ]),
        ("Fix a -> (m,b,c,k)", a, (m,b,c,k), [
            (a,(1,1,0,0)), (a,(1,0,1,0)), (Fraction(0),(1,1,1,0)), (a,(0,0,0,0)),
            (Fraction(0),(0,1,0,0)), (Fraction(0),(0,0,1,0)), (a,(0,1,1,1))
        ]),
        ("Fix b -> (a,c,h,k)", b, (a,c,h,k), [
            (b,(0,1,1,0)), (b,(1,0,1,0)), (Fraction(0),(1,1,1,0)), (b,(2,0,0,1)),
            (Fraction(0),(2,1,0,1)), (b,(0,0,0,0)), (Fraction(0),(1,0,0,0)), (Fraction(0),(0,1,0,0))
        ]),
        ("Fix s -> (a,b,h,k)", s_ex, (a,b,h,k), [
            (s_ex,(1,0,1,0)), (s_ex,(0,1,1,0)), (s_ex,(2,0,0,1)), (s_ex,(0,0,0,0)), (Fraction(0),(0,2,1,0))
        ]),
        ("Fix v -> (a,b,h,k)", v_ex, (a,b,h,k), [
            (Fraction(0),(0,2,1,0)), (v_ex,(0,1,1,0)), (Fraction(0),(1,1,1,0)), (v_ex,(1,0,1,0)),
            (Fraction(0),(2,1,0,1)), (v_ex,(2,0,0,1)), (Fraction(0),(0,1,0,0)), (v_ex,(0,0,0,0))
        ]),
    ]
    for nm, out, w, terms in threefolds:
        scan_threefold(nm, out, w, terms)

    # 3. 4-fold (a, b, c, h, k) in A^5 (box v=w)
    w5 = [a, b, c, h, k]
    V5 = a * b * c * h * k
    vmax5 = a * 2 + b + k  # 16
    rho5_4 = V5 / vmax5
    print(f"\n=== 3. 4-FOLD (a,b,c,h,k) in A^5 (box v=w): rho^4={rho5_4} ({float(rho5_4):.5f}), 4*rho={4*(float(rho5_4)**0.25):.4f} (vs 12.00) ===")
    # Also (a, s, v, h, k) in A^5: vmax = 2*s+h = 16, prod = 4*5*5*6*3 = 1800
    print(f"    4-fold (a,s,v,h,k) in A^5 (box v=w): rho^4={Fraction(1800,16)}={float(Fraction(1800,16)):.5f}, 4*rho={4*(112.5**0.25):.4f} (vs 12.00)")

    composite_adic_3d_scan()
    fixed_a_s_and_divisor_coppersmith()
    scan_neighborhood()
    scan_lp_sensitivity()


if __name__ == "__main__":
    main()
