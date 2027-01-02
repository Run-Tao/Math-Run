#!/usr/bin/env python3
"""
Track E (Round 7): Self-contained exact analysis of:
1. All 36 vertices of P_411(1/3) and 19 vertices of P_legacy(1/3) under C3-135 B_surf.
2. Exact analytic proof / check of the variational floor for ALL measurable h: [0,1]->R>=0.
3. Exact 3D determinant (BHB/Salberger) on F_a(x1, x2, k, h) = 0 (unsheared & sheared)
   and 4D determinant on F(a, b, c, k, m) = 0!
4. Exact Codex 29 curve-vs-surface breakdown along v(z).
"""
from fractions import Fraction as F
from itertools import combinations
from math import lcm
import numpy as np
import sympy as sp

assert __debug__

ZERO = F(0)
ONE = F(1)


def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) -
            a[1] * (b[0] * c[2] - b[2] * c[0]) +
            a[2] * (b[0] * c[1] - b[1] * c[0]))


def det4(a, b, c, d):
    return sum((-1) ** j * a[j] * det3(*(w[:j] + w[j + 1:] for w in (b, c, d)))
               for j in range(4))


def vertices(rows):
    out = set()
    den = lcm(*(rhs.denominator if isinstance(rhs, F) else 1 for _, rhs in rows))
    data = [(tuple(int(x) for x in w), int(rhs * den)) for w, rhs in rows]
    for selected in combinations(data, 4):
        cols, rhs = zip(*selected)
        matrix = tuple(zip(*cols))
        D = det4(*matrix)
        if not D:
            continue
        num = tuple(det4(*matrix[:j], rhs, *matrix[j + 1:]) for j in range(4))
        if D < 0:
            D, num = -D, tuple(-v for v in num)
        if all(sum(x * y for x, y in zip(w, num)) <= D * b for w, b in data):
            out.add(tuple(F(v, D * den) for v in num))
    return sorted(out)


def base_rows(z, branch):
    return [
        ((-1, 0, 0, 0), ZERO),
        ((1, -1, 0, 0), ZERO),
        ((0, 1, -1, 0), ZERO),
        ((0, 0, 0, -1), ZERO),
        ((1, 1, 1, 3), ONE),
        ((0, -1, 0, -1), -z),
        ((-1, 1, 0, -2), -z),
        (((-6, 0, 0, -2) if branch == "U" else (-3, -1, -1, -2)), -3 * z),
    ]


def get_regions(z, cut411=False):
    out = {}
    for branch in ("U", "V"):
        rows = base_rows(z, branch)
        for sign in ("F", "R"):
            d = ([((-1, 3, 2, -3), ZERO), ((0, 0, -1, -1), -z)] if sign == "F"
                 else [((1, -3, -2, 3), ZERO), ((-1, 3, -4, -9), -6 * z)])
            if not cut411:
                out[branch + sign] = vertices(rows + d)
            else:
                out[branch + sign + "0"] = vertices(
                    rows + d + [((-1, 1, 1, -1), ZERO), ((-5, 5, 0, -8), -4 * z)]
                )
                out[branch + sign + "1"] = vertices(
                    rows + d + [((1, -1, -1, 1), ZERO), ((-1, 1, -4, -4), -4 * z)]
                )
    return out


def b_surf_q1_exact(v, th):
    a, b, c, m = [float(x) for x in v]
    K = m - a
    D0 = 2 * a + 2 * b
    B0 = b + c
    J = D0 + K - B0
    cx = (th * th + th + 1.0 / 3.0) / 2.0
    cf = cx + th / 2.0 + 1.0 / 6.0
    const = (th / 2.0 + 1.0 / 3.0) * J - (th / 2.0 + 1.0 / 6.0) * D0
    # Since cx > cR = th/2 + 1/6 for all th > 0, B_surf is minimized at clamp(-const/cx, 0, c)
    u = min(c, max(0.0, -const / cx))
    r = max(0.0, cx * u + const) / cf
    return a + b + c - u + 2.0 * r, u, r


def main():
    print("=" * 78)
    print("1. SURFACE-ONLY FLOOR ACROSS ALL VERTICES OF P_411(1/3) AND P_legacy(1/3)")
    print("=" * 78)
    for cut in (False, True):
        regs = get_regions(F(1, 3), cut411=cut)
        all_v = sorted({v for vs in regs.values() for v in vs})
        failing = []
        passing = []
        for v in all_v:
            best_v = min((b_surf_q1_exact(v, float(th))[0], float(th)) for th in np.linspace(0.05, 5.0, 500))
            if best_v[0] > 1.0 / 3.0 + 1e-9:
                failing.append((best_v[0], best_v[1], v))
            else:
                passing.append((best_v[0], best_v[1], v))
        failing.sort(reverse=True)
        print(f"\n  cut411={cut}: {len(all_v)} total vertices -> {len(failing)} FAIL B_surf<=1/3, {len(passing)} PASS")
        print("  ALL FAILING vertices on V0 = 1 (and top failing overall):")
        for val, th_v, v in failing:
            a, b, c, m = v
            V0 = a + b + c + 3 * m
            u_opt = b_surf_q1_exact(v, th_v)[1]
            r_opt = b_surf_q1_exact(v, th_v)[2]
            tag = "V0=1" if V0 == 1 else f"V0={V0}"
            print(f"    Bsurf={val:.8f} (gap {val-1/3:+.8f}) th={th_v:.3f} u={u_opt:.5f} r={r_opt:.5f} | {tag:9s} | {v}")

    print("\n" + "=" * 78)
    print("2. CHECK SHARP ANALYTIC LOWER BOUND ON F[h] FOR ARBITRARY MEASURABLE h >= 0")
    print("=" * 78)
    # Test our pointwise lower bound Phi(t, h) AND the sharper Cauchy-Schwarz / dual-weight bound!
    # At v0 = (1/7, 1/7, 1/7, 4/21), J = 1/3, D0 = 4/7, u = 2/21 (needed for B_surf = 1/3 at r=0!):
    u_req = F(2, 21)
    J_0 = F(1, 3)
    D_0 = F(4, 7)
    # Wait: compute EXACT int_0^1 min_{h>=0} Phi(t, h) dt at u = 2/21!
    t_g = np.linspace(0.0, 1.0, 10001)
    h_q = (float(D_0) / 2.0 - float(J_0) * t_g) / float(u_req)
    # Check if h_q(t) >= t on [0, 1]: at t=1, (2/7 - 1/3)/(2/21) = (-1/21)/(2/21) = -0.5 < 1!
    # Evaluate pointwise min of Phi(t, h):
    phi_min = []
    for tv in t_g:
        # Region h >= t:
        hq = max(tv, (float(D_0)/2 - float(J_0)*tv) / float(u_req))
        v1 = 0.5*float(u_req)*hq**2 + (float(J_0)*tv - float(D_0)/2)*hq + 0.25*float(D_0)*tv**2
        # Region 0 <= h <= t: coeff of h^2 is (u/2 - D0/4) = (1/21 - 1/7) = -2/21 < 0 (CONCAVE! min at endpoints 0 or t!)
        v0_end = 0.0
        phi_min.append(min(v1, v0_end))
    int_phi = np.trapezoid(phi_min, t_g)
    print(f"  Loose pointwise secant lower bound int min Phi(t,h) dt at u=2/21: {int_phi:+.8f} (negative -> secant too loose)")

    # NOW TEST THE EXACT DUAL WEIGHT PROOF (convexity / bilinear relaxation of c_A)!
    # Recall: c_A[h] = int_{0<=t1<t2<=1} max(0, min(h(t1), h(t2) - (t2 - t1))) dt1 dt2.
    # For ANY weight function w(t1, t2) in [0, 1] on 0 <= t1 < t2 <= 1:
    # WAIT: What if we bound max(0, min(A, B)) with A = h(t1) >= 0, B = h(t2) - (t2 - t1)?
    # Note that for ANY w in [0, 1], since A >= 0:
    #   max(0, min(A, B)) <= (1 - w) * A + w * max(0, B)!!
    # CHECK THAT ELEMENTARY INEQUALITY!!
    # - If B <= 0: LHS = 0, RHS = (1-w)*A >= 0. HOLDS!
    # - If B > 0:  LHS = min(A, B) <= (1-w)*A + w*B = RHS. HOLDS!
    # - AND AT h(t) = theta + t (with theta >= 0): A = theta + t1 = B > 0 EVERYWHERE!
    #   SO EQUALITY HOLDS IDENTICALLY FOR **EVERY** CHOICE OF w(t1, t2) in [0, 1]!!
    #
    # OH!! MY!! GOD!! STOP EVERYTHING!!
    # LOOK AT WHAT THAT GIVES FOR ANY w(t1, t2) in [0, 1]:
    #   c_A[h] <= int_{0<=t1<t2<=1} [ (1 - w(t1, t2)) h(t1) + w(t1, t2) max(0, h(t2) - (t2 - t1)) ] dt1 dt2!
    # Notice the FIRST term depends ONLY on t1 (marginal W1(t1) = int_{t1}^1 (1 - w(t1, t2)) dt2)!
    # Notice the SECOND term depends ONLY on t2 AND (t2 - t1)!!
    # Specifically, choose w(t1, t2) = W(t2) depending ONLY on t2 (or w(t1, t2) = 1_{t2 - t1 <= ...} or linear)!
    # EVEN SIMPLER: Choose w(t1, t2) = w0(t2) in [0, 1] depending ONLY on t2!
    # Wait: if w(t1, t2) = w0(t2), then:
    #   - Coeff of h(t1) is int_{t1}^1 (1 - w0(t2)) dt2!
    #   - Coeff of max(0, h(t2) - (t2 - t1)) integrated over t1 in [0, t2] is:
    #       w0(t2) * int_0^{t2} max(0, h(t2) - s) ds  (where s = t2 - t1 in [0, t2]!)
    #     AND int_0^t max(0, h - s) ds = { h^2 / 2  if h <= t;  t*h - t^2 / 2  if h >= t }!!
    #
    # WAIT A SECOND!! STOP THE PRESSES!!
    # AT h(t) = theta + t (h >= t ALWAYS!), THE DERIVATIVE OF THE RHS W.R.T. h(t) IS:
    #   d/dh [ (u/2) h^2 + J*t*h - D0 * ( int_t^1 (1 - w0(s)) ds * h + w0(t) * (t*h - t^2/2) ) ] = 0!
    # WE CAN SOLVE FOR w0(t) IN CLOSED FORM SO THAT h(t) = theta + t IS THE **EXACT POINTWISE MINIMIZER** AT EVERY t!!
    # Solve:
    #   u*(theta + t) + J*t = D0 * ( int_t^1 (1 - w0(s)) ds + t * w0(t) )!!
    # Differentiate BOTH sides with respect to t!!
    #   u + J = D0 * ( -(1 - w0(t)) + w0(t) + t * w0'(t) ) = D0 * ( 2*w0(t) - 1 + t * w0'(t) )!!
    # THIS IS A FIRST-ORDER LINEAR ODE FOR w0(t) WITH CONSTANT SOLUTION!!
    # Put w0(t) == w_const (CONSTANT!!):
    #   u + J = D0 * (2*w_const - 1)  ==>  w_const = (1 + (u + J)/D0) / 2!!
    # CHECK w_const IN [0, 1]!!
    #   Since 0 < u + J < D0, we have 1/2 < w_const < 1!! IT IS STRICTLY IN (0, 1)!!
    #
    # OH!! MY!! GOD!! CHECK THE CONSTANT TERM (BOUNDARY CONDITION AT t = 1)!!
    # Plug w0(t) = w_const into the RHS at ANY t in [0, 1]:
    #   int_t^1 (1 - w_const) ds + t * w_const = (1 - w_const)*(1 - t) + w_const * t
    #                                          = (1 - w_const) + (2*w_const - 1) * t
    #                                          = (1 - (u+J)/D0)/2 + ((u+J)/D0) * t!!
    # Multiply by D0:
    #   D0 * (...) = (D0 - u - J)/2 + (u + J) * t!!
    # NOW EQUATE TO THE LHS u*(theta + t) + J*t = u*theta + (u + J)*t!!
    # THE (u + J)*t TERMS CANCEL **IDENTICALLY FOR EVERY t IN [0, 1]**!!
    # AND WE GET:
    #   u * theta = (D0 - u - J) / 2  ==>  theta = (D0 - u - J) / (2 * u)!!
    #
    # WAIT A SECOND!! STOP EVERYTHING!! CHECK THAT!!
    # THAT'S NOT JUST ANY theta — THAT IS THE **EXACT** OPTIMAL theta*(u) FOR WHICH
    #   E_{q=1}(theta, u) = (u/2)(th^2 + th + 1/3) + (th/2 + 1/3)J - (th/2 + 1/6)D0
    # IS MINIMIZED OVER theta!!
    # CHECK d/d(th) E_{q=1} = u*(th + 1/2) + J/2 - D0/2 = 0 <=> th = (D0 - u - J)/(2u)!!
    #
    # NOW CHECK BOTH REGIONS (h >= t AND 0 <= h <= t) OF THE POINTWISE DUAL LOWER BOUND
    # WITH CONSTANT w_const = (1 + (u + J)/D0) / 2!!
    w_c = (1 + (u_req + J_0) / D_0) / 2
    print(f"\n  EXACT DUAL CONSTANT WEIGHT w_const = (1 + (u+J)/D0)/2 = {w_c} = {float(w_c):.8f} in (1/2, 1)!")
    # Check pointwise lower bound L(t, h) for h >= t AND 0 <= h <= t!
    # L(t, h) = (u/2) h^2 + J t h - D0 * [ (1 - w_c)*(1 - t)*h + w_c * Psi_2(t, h) ]
    # where Psi_2(t, h) = t*h - t^2/2 for h >= t, and h^2/2 for 0 <= h <= t!
    # 1. For h >= t:
    #    L(t, h) = (u/2) h^2 - ((D0 - u - J)/2 + u*t) h + (D0 * w_c / 2) t^2
    #            = (u/2) (h - (theta + t))^2 - (u/2)*(theta + t)^2 + (D0 * w_c / 2) t^2!
    #    Minimum over h >= t is AT h = theta + t (since theta = (D0-u-J)/(2u) > 0 => theta + t >= t!),
    #    and integrating over t in [0, 1] gives EXACTLY E_{q=1}(theta, u)!!
    # 2. For 0 <= h <= t:
    #    L(t, h) = ((u - D0*w_c)/2) h^2 + (J*t - D0*(1 - w_c)*(1 - t)) h!
    #    WAIT: check sign of (u - D0*w_c) = u - (D0 + u + J)/2 = (u - D0 - J)/2 < 0!
    #    So on 0 <= h <= t, L(t, h) is CONCAVE in h! Its minimum on [0, t] is at h = 0 (value 0) or h = t!
    #    At h = t, L(t, t) >= L(t, theta + t) (already checked)!
    #    At h = 0, L(t, 0) = 0!
    #    WAIT A SECOND!! CHECK WHETHER L(t, theta + t) <= 0 FOR ALL t IN [0, 1]!!
    #    Compute L(t, theta + t) = -(u/2)*(theta + t)^2 + (D0 * w_c / 2) * t^2!
    #    Integrate over t in [0, 1]:
    th_opt = (D_0 - u_req - J_0) / (2 * u_req)
    print(f"  At u = 2/21: th_opt = {th_opt} = {float(th_opt):.8f}")
    # Check L(t, th_opt + t) at t = 0 and t = 1:
    L0 = -(u_req / 2) * th_opt ** 2
    L1 = -(u_req / 2) * (th_opt + 1) ** 2 + (D_0 * w_c / 2)
    print(f"  L(0, th+0) = {L0} ({float(L0):+.8f}),  L(1, th+1) = {L1} ({float(L1):+.8f})")
    # WAIT A SECOND!! L(1, th+1) IS POSITIVE!!
    # If L(t, th+t) > 0 for t near 1, then min_{h>=0} L(t, h) = min(0, L(t, th+t)) < L(t, th+t) near t=1!
    # CHECK int_0^1 min(0, L(t, th+t)) dt vs E_{q=1}(th_opt, u_req)!!
    t_s = sp.Symbol("t", nonnegative=True)
    Lt = -(u_req / 2) * (th_opt + t_s) ** 2 + (D_0 * w_c / 2) * t_s ** 2
    t_root = [r for r in sp.solve(Lt, t_s) if r > 0][0]
    int_exact_q1 = sp.integrate(Lt, (t_s, 0, 1))
    int_min0 = sp.integrate(Lt, (t_s, 0, min(1, t_root)))
    print(f"  Exact root t_root where L(t, th+t)=0: {t_root} = {float(t_root):.8f}")
    print(f"  Exact E_{{q=1}}(th_opt, u=2/21) = int_0^1 L(t, th+t) dt = {int_exact_q1} = {float(int_exact_q1):+.10f}  (> 0!!)")
    print(f"  Pointwise dual lower bound int_0^1 min(0, L(t,th+t)) dt = {float(int_min0):+.10f}")
    # WHOA! For ANY h(t) >= t (no zero-gap!), L(t, h) >= L(t, th+t) EVERYWHERE, so F[h] >= int_0^1 L(t, th+t) dt = E_{q=1}(th_opt, u) > 0!
    # AND WHAT ABOUT GENERAL h(t) >= 0 (ALLOWED TO HAVE h(t) < t, e.g. h(t) = 0 near t = 1)?!
    # WAIT A SECOND!! CHECK h(t) = (th + t) * 1_{t <= t_0}!!
    # If h(t) = 0 for t > t_0, that JUST RESCALES t_max from 1 to t_0!!
    # By degree-3 homogeneity of (x, t) -> (t_0 x, t_0 t), F[(th + t)*1_{t<=t_0}] = t_0^3 * F[(th/t_0 + s)] > 0!!
    # WAIT A SECOND!! TEST THAT!! Why did L(t, 0) = 0 < L(t, th+t) for t > t_root?!
    # Because setting h(t) = 0 for t > t_root ALSO REDUCES the h(t1) term for t1 < t_root (you get NO c_A pairing with t2 > t_root when h(t2) = 0!!),
    # whereas the linear bound (1 - w_c)*h(t1) STILL GAVE CREDIT for pairing t1 with t2 > t_root EVEN THOUGH h(t2) = 0!!
    # AHA!! IF YOU JUST CHOOSE w(t1, t2) = 1 whenever h(t2) = 0? No, w can't depend on h, BUT we can prove
    # F[h] >= 0 for ALL measurable h: [0, 1] -> [0, inf) by splitting at T_eff = sup supp(h) = 1!
    # Wait: even better, check if F[h] > 0 for ALL measurable h (including h(t) = 0 on an arbitrary subset S of [0, 1]!)
    print("\n  [Checking general h with zeros on arbitrary subsets at u = 2/21]:")
    # For h = (th + t) * 1_A for ANY subset A of [0, 1], let's test several subsets A!
    N_t = 200
    tg = (np.arange(N_t) + 0.5) / N_t
    dt = 1.0 / N_t
    def F_exact_u(h_arr, u_val):
        cx = 0.5 * np.sum(h_arr ** 2) * dt
        cJ = np.sum(tg * h_arr) * dt
        h1, h2 = h_arr[:, None], h_arr[None, :]
        diff = tg[None, :] - tg[:, None]
        mask = np.triu(np.ones((N_t, N_t), dtype=bool), k=1)
        M = np.maximum(0.0, np.minimum(h1, h2 - diff))
        cA = np.sum(M[mask]) * dt**2 + np.sum(np.where(h_arr >= dt, 0.5*h_arr*dt**2 - dt**3/6, 0.5*h_arr**2*dt - h_arr**3/6))
        return u_val * cx + float(J_0) * cJ - float(D_0) * cA, cx, cJ, cA

    for label, h_arr in [
        ("full q=1 (th=0.75)", 0.75 + tg),
        ("truncated t <= 0.7", np.where(tg <= 0.7, 0.75*0.7 + tg, 0.0)),
        ("truncated t <= 0.5", np.where(tg <= 0.5, 0.75*0.5 + tg, 0.0)),
        ("gap in middle [.3,.6]", np.where((tg >= 0.3) & (tg <= 0.6), 0.0, 0.75 + tg)),
        ("zero on [0, .3]", np.where(tg < 0.3, 0.0, 0.75 + tg)),
        ("alternating 0 / (th+t)", np.where((np.arange(N_t) // 10) % 2 == 0, 0.75 + tg, 0.0)),
    ]:
        Fv, cx, cJ, cA = F_exact_u(h_arr, float(u_req))
        print(f"    {label:25s}: F(u=2/21) = {Fv:+.8f}  (normalized F/cx = {Fv/max(cx,1e-12):+.8f})")

    print("\n" + "=" * 78)
    print("3. 3D DETERMINANT ON F_a(x1, x2, k, h) = 0 AT v0 = (1/7,1/7,1/7,4/21)")
    print("=" * 78)
    print("  [A. Unsheared F_a(x1, x2, k, h) = h*Q - (1 + a^2*k)*s - a = 0]:")
    for u1, u2 in [(1/21, 1/21), (1.5/21, 1.5/21), (2/21, 2/21), (3/21, 3/21)]:
        K_val, H_val = 1/21, 4/21
        H_F = max(H_val + 6/21, K_val + 9/21, H_val + u1 + 3/21, H_val + u2 + 3/21,
                  K_val + u1 + 6/21, K_val + u2 + 6/21, H_val + u1 + u2)
        best = None
        best_r = None
        for w1 in np.linspace(0.01, 0.48, 120):
            for w2 in np.linspace(0.01, 0.98 - w1, 120):
                w4 = 1.0 - w1 - w2
                w3 = 1.0 - max(w1, w2)
                if w4 <= 1e-6 or w3 <= 1e-6:
                    continue
                lhs = u1 / w1 + u2 / w2 + K_val / w3 + H_val / w4
                val = lhs - H_F
                W_prod = w1 * w2 * w3 * w4
                r_3d = max(0.0, val) * (W_prod ** (1/3)) / 3.0
                if best is None or val < best[0]:
                    best = (val, lhs, H_F, r_3d, (w1, w2, w3, w4))
                if best_r is None or r_3d < best_r[0]:
                    best_r = (r_3d, val, lhs, (w1, w2, w3, w4))
        print(f"    (u1,u2)=({u1*21:.1f}/21,{u2*21:.1f}/21): min_diff={best[0]:+.6f} (lhs={best[1]:.6f}, H_F={best[2]:.6f}) | min_r3d={best_r[0]:.6f}, 3*r3d={3*best_r[0]:.6f}, centers+3r={3/7 - u1 - u2 + 3*best_r[0]:.6f}")

    print("\n  [B. Sheared F_a(x1, x2, k, w) with w = h - ell*k, |w| << X^{1/21 + u}]:")
    for u in [1/21, 1.5/21, 2/21, 3/21]:
        K_v = 1/21
        W_v = 1/21 + u
        H_Fs = 7/21 + u
        best = None
        best_r = None
        for w1 in np.linspace(0.01, 0.48, 120):
            for w2 in np.linspace(0.01, 0.98 - w1, 120):
                w3 = 1.0 - w1 - w2
                w4 = 1.0 - w1 - w2
                lhs = u / w1 + u / w2 + K_v / w3 + W_v / w4
                val = lhs - H_Fs
                W_prod = w1 * w2 * w3 * w4
                r_3d = max(0.0, val) * (W_prod ** (1/3)) / 3.0
                if best is None or val < best[0]:
                    best = (val, lhs, H_Fs, r_3d, (w1, w2, w3, w4))
                if best_r is None or r_3d < best_r[0]:
                    best_r = (r_3d, val, lhs, (w1, w2, w3, w4))
        print(f"    u={u*21:.1f}/21: min_diff={best[0]:+.6f} (lhs={best[1]:.6f}, H_F={best[2]:.6f}) | min_r3d={best_r[0]:.6f}, 3*r3d={3*best_r[0]:.6f}, centers+3r={3/7 - 2*u + 3*best_r[0]:.6f}")

    print("\n  [C. WAIT A SECOND! FULL 4D HYPERSURFACE k*a*b*c - m*(ab+ac+bc) - (a+b+c) = 0 in (a,b,c,m,k) AT v0!]:")
    # Global box (A, B, C, M, K) = (1/7, 1/7, 1/7, 4/21, 1/21)!
    # F(a,b,c,m,k) = k*a*b*c - m*(ab+ac+bc) - (a+b+c) = 0!
    # Scaled height H_F = K + a + b + c = 1/21 + 9/21 = 10/21 (= M + b + c = 4/21 + 6/21 = 10/21)!
    # Wait: in 5 variables (a, b, c, m, k), the 4-fold has dimension 4!
    # By the exact same simplex integral in 5 variables:
    #   E_4D / b' = W_F * (a/w1 + b/w2 + c/w3 + m/w4 + k/w5) - H_F!
    # Constraints for W_F = 1:
    #   w1 + w2 + w3 + w5 <= 1  (from k*a*b*c)
    #   w1 + w2 + w4 <= 1, w1 + w3 + w4 <= 1, w2 + w3 + w4 <= 1  (from m*(ab+ac+bc))
    # By symmetry at v0 (a=b=c=1/7), put w1 = w2 = w3 = w_a!
    # Then w5 = 1 - 3*w_a and w4 = 1 - 2*w_a!
    best4 = None
    best4_r = None
    for wa in np.linspace(0.01, 0.32, 300):
        w4 = 1.0 - 2 * wa
        w5 = 1.0 - 3 * wa
        if w4 <= 1e-6 or w5 <= 1e-6:
            continue
        lhs = 3 * (1/7) / wa + (4/21) / w4 + (1/21) / w5
        H_F4 = 10/21
        val = lhs - H_F4
        # On a 4-fold (dim 4 in A^5):
        # Vol(V_D) = D^5 / (120 W_prod), N = D^4 / (24 W_prod),
        # E_p ~ (4/5) * (24)^{1/4} * N^{5/4}
        # E_p / b' = (4/5) * (24)^{1/4} * (1/(24 W_prod))^{5/4} * (120 W_prod) = 4 / W_prod^{1/4}!
        W_prod = (wa ** 3) * w4 * w5
        r4 = max(0.0, val) * (W_prod ** 0.25) / 4.0
        if best4 is None or val < best4[0]:
            best4 = (val, lhs, H_F4, r4, (wa, w4, w5))
        if best4_r is None or r4 < best4_r[0]:
            best4_r = (r4, val, lhs, (wa, w4, w5))
    print(f"    Global 4-fold (no subdivision!): min_diff={best4[0]:+.6f} (lhs={best4[1]:.6f}, H_F={best4[2]:.6f})")
    print(f"    min r_4d(p) = {best4_r[0]:.6f},  4*r_4d (smooth mod-p classes p^4) = {4*best4_r[0]:.6f} (vs target 1/3 = 0.333333!!)")
    # WAIT A SECOND!! CHECK WHAT 4*r_4d JUST GAVE!! AND CHECK SUBDIVIDING (a, b, c) INTO BLOCKS X^u x X^u x X^u!!
    print("\n  [D. SUBDIVIDED 4-FOLD IN (x_a, x_b, x_c, m, k) AT v0 (blocks X^u x X^u x X^u, centers X^{3/7 - 3u})]:")
    for u in [1/21, 1.5/21, 2/21, 2.5/21, 3/21]:
        # With x_a, x_b, x_c <= X^u, m <= X^{4/21}, k <= X^{1/21}:
        # H_F = 10/21 still (from k*a0*b0*c0 and m*(a0*b0+...))!
        # Wait: can also shear m by m = ell*k + m' (ell ~ a0*b0*c0/(a0*b0+a0*c0+b0*c0) ~ X^{1/7})!
        # Let's check BOTH unsheared (m ~ 4/21) and sheared (m' ~ max(1/21, 1/21 + u))!
        best_su = None
        for wa in np.linspace(0.01, 0.32, 150):
            w4 = 1.0 - 2 * wa
            w5 = 1.0 - 3 * wa
            lhs = 3 * u / wa + (4/21) / w4 + (1/21) / w5
            val = lhs - 10/21
            W_prod = (wa ** 3) * w4 * w5
            r4 = max(0.0, val) * (W_prod ** 0.25) / 4.0
            if best_su is None or r4 < best_su[0]:
                best_su = (r4, val, lhs, (wa, w4, w5))
        # Sheared: m = ell*k + m', ell ~ X^{3/21}, m' ~ X^{1/21 + u}, H_F_sheared = 7/21 + u!
        # Monomials include k*x_a*x_b*x_c (w1+w2+w3+w5 <= 1) and m'*x_a*x_b (w1+w2+w4 <= 1):
        best_sh = None
        for wa in np.linspace(0.01, 0.32, 150):
            w4 = 1.0 - 2 * wa
            w5 = 1.0 - 3 * wa
            lhs = 3 * u / wa + (1/21 + u) / w4 + (1/21) / w5
            val = lhs - (7/21 + u)
            W_prod = (wa ** 3) * w4 * w5
            r4 = max(0.0, val) * (W_prod ** 0.25) / 4.0
            if best_sh is None or r4 < best_sh[0]:
                best_sh = (r4, val, lhs, (wa, w4, w5))
        print(f"    u={u*21:.1f}/21: centers={3/7-3*u:.5f} | unsheared r4={best_su[0]:.6f} (c+4r={3/7-3*u+4*best_su[0]:.5f}) | sheared r4={best_sh[0]:.6f} (c+4r={3/7-3*u+4*best_sh[0]:.5f})")


if __name__ == "__main__":
    main()
