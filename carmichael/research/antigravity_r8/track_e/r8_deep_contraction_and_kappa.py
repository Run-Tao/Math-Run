#!/usr/bin/env python3
"""
Track E (Round 8): Deep Audit of:
1. Exact global kappa_*^{C29} when cutting non-persistent 2r -> kappa*r in C3-135/Codex 29
   KEEPING ALL ALREADY-PROVED CODEX 28 PERSISTENT-CURVE BOUNDS (zero new curve bounds!)
   across ALL 38 vertices of P_{411,legal}(1/3) — testing BOTH per-vertex (theta, p)
   and FIXED global (theta, p)!
2. Exact algebraic closed form of kappa_* at v0 = (1/7, 1/7, 1/7, 4/21).
3. Exact C3-563 zero-mode floor audit & why C3-562/563/566/568 cannot iterate 1/3+d -> 1/3+theta*d.
4. Exact Track D R7 quadric Q_{x,u_x} (D_p, Q_opt, Q_e3) evaluation on ALL 9 failing vertices
   of P_{411,legal}(1/3)!
5. Exact C3-450 threshold for h_min >= B_0 (where weighted kernel lattice flips sign and helps!).
6. Exact C3-448 pair saving min(sav(#D_pair), sav(BMK)) across the 9 failing vertices and
   on the 3-vertex surface-failing corner!

100% self-contained (python -I -B).
"""
from fractions import Fraction as F
from itertools import combinations
from math import lcm, sqrt
import numpy as np
import sympy as sp

assert __debug__

ZERO = F(0)
ONE = F(1)
Z13 = F(1, 3)
HUGE = 22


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
    wden = lcm(*(x.denominator if isinstance(x, F) else 1 for w, _ in rows for x in w))
    data = [(tuple(int(x * wden) for x in w), int(rhs * den * wden)) for w, rhs in rows]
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


def get_p411_legal(z=Z13):
    out = set()
    for branch in ("U", "V"):
        rows = [
            ((-1, 0, 0, 0), ZERO), ((1, -1, 0, 0), ZERO),
            ((0, 1, -1, 0), ZERO), ((0, 0, 0, -1), ZERO),
            ((1, 1, 1, 3), ONE), ((0, -1, -1, 1), ZERO),
            ((0, -1, 0, -1), -z), ((-1, 1, 0, -2), -z),
            (((-6, 0, 0, -2) if branch == "U" else (-3, -1, -1, -2)), -3 * z),
        ]
        for sign in ("F", "R"):
            d = ([((-1, 3, 2, -3), ZERO), ((0, 0, -1, -1), -z)] if sign == "F"
                 else [((1, -3, -2, 3), ZERO), ((-1, 3, -4, -9), -6 * z)])
            out.update(vertices(rows + d + [((-1, 1, 1, -1), ZERO), ((-5, 5, 0, -8), -4 * z)]))
            out.update(vertices(rows + d + [((1, -1, -1, 1), ZERO), ((-1, 1, -4, -4), -4 * z)]))
    return sorted(out)


def _build_c28(max_deg=22, p_f=43 / 25):
    I_l, J_l, R_l, S_l = [], [], [], []
    for i in range(1, max_deg):
        for j in range(2, max_deg):
            for r in range(1, min(i, j) + 1):
                for short in (range(1) if j == r else range(2)):
                    I_l.append(i); J_l.append(j); R_l.append(r); S_l.append(short)
    ia = np.array(I_l, dtype=np.float64)
    ja = np.array(J_l, dtype=np.float64)
    ra = np.array(R_l, dtype=np.float64)
    sa = np.array(S_l, dtype=np.float64)
    la = ia - ra
    fa = np.where(sa > 0.5, ra, ja)
    p2m1 = 2.0 * p_f - 1.0
    den = (la + ja * p_f) ** 2
    return (ia, ja, ra, sa, la, fa, p2m1, p_f, den, ia >= 2.0 * ra, ia > 2.0 * ra, max_deg)


_C28_MAP = {}


def codex28_float(v_f, u_f, p_f=43 / 25, max_deg=22):
    key = (max_deg, p_f)
    if key not in _C28_MAP:
        _C28_MAP[key] = _build_c28(max_deg, p_f)
    ia, ja, ra, sa, la, fa, p2m1, p_c, den, m_ge, m_gt, md = _C28_MAP[key]
    a, b, c, m = v_f
    B = b + c; D = 2.0 * (a + b); K = m - a; J = D + K - B
    Bu = B - u_f; ca = c - a; cu = c - u_f
    num_base = (p2m1 * la + ja * (p_c ** 2)) * u_f + (la + ja) * J - la * D - p2m1 * ((ja - ra) * B - ja * K)
    H_plain = np.maximum(np.maximum(ia * u_f, ja * K + sa * B), fa * K + ra * D - ia * Bu)
    worst_H = np.maximum(H_plain, fa * K + ra * D - (2.0 * ra - 1.0) * Bu)
    delta_l = np.maximum(0.0, b - 2.0 * ra * ca)
    H_large = np.maximum(H_plain, fa * K + 2.0 * ra * u_f + delta_l)
    H_small = np.maximum(H_plain, fa * K + 2.0 * ra * u_f + np.where(sa > 0.5, cu, np.minimum(delta_l, ra * cu)))
    H_high = np.maximum(H_plain, fa * K + (2.0 * ra + 1.0) * u_f)
    worst_H = np.where(m_ge, np.minimum(worst_H, np.minimum(H_large, H_small)), worst_H)
    worst_H = np.where(m_gt, np.minimum(worst_H, H_high), worst_H)
    P_vals = (num_base - p2m1 * worst_H) / den
    return max(0.0, K - b, max(u_f, K) / md, float(np.max(P_vals)))


def codex28_exact(v, u, p_val=F(43, 25), max_deg=22):
    a, b, c, m = v
    B = b + c; D = 2 * (a + b); K = m - a; J = D + K - B
    ca = c - a; Bu = B - u; cu = c - u
    unit = lcm(u.denominator, B.denominator, D.denominator, K.denominator,
               J.denominator, b.denominator, ca.denominator, cu.denominator)
    ui, Bi, Di, Ki, Ji, bi, cai, Bui, cui = (int(x * unit) for x in (u, B, D, K, J, b, ca, Bu, cu))
    pn, pd = p_val.numerator, p_val.denominator
    g = (2 * pn - pd) * pd; pd2 = pd * pd; pn2 = pn * pn
    best_num, best_den, best_tag = 0, 1, "zero"
    if K > b:
        kb = K - b; best_num, best_den, best_tag = kb.numerator, kb.denominator, "j=1"
    hd = max(u, K) / max_deg
    if hd.numerator * best_den > best_num * hd.denominator:
        best_num, best_den, best_tag = hd.numerator, hd.denominator, f"deg>={max_deg}"
    for i in range(1, max_deg):
        i_ui = i * ui; i_Bui = i * Bui
        for j in range(2, max_deg):
            j_Ki = j * Ki; j_pn2_ui = j * pn2 * ui; j_pd = j * pn
            for r in range(1, min(i, j) + 1):
                l = i - r
                den_i = unit * (pd * l + j_pd) ** 2
                num_base = (g * l * ui + j_pn2_ui) + pd2 * ((l + j) * Ji - l * Di) - g * ((j - r) * Bi - j_Ki)
                rDi = r * Di; twor = 2 * r; twor_ui = twor * ui
                low_base = rDi - (twor - 1) * Bui
                delta_l = max(0, bi - twor * cai)
                for short in (range(1) if j == r else range(2)):
                    fKi = (r if short else j) * Ki
                    Hp = max(i_ui, j_Ki + (Bi if short else 0), fKi + rDi - i_Bui)
                    wH = max(Hp, fKi + low_base); wname = "low"
                    if i >= twor:
                        hl = max(Hp, fKi + twor_ui + delta_l)
                        if hl < wH: wH, wname = hl, "eq_large"
                        sm_inc = cui if short else min(delta_l, r * cui)
                        hs = max(Hp, fKi + twor_ui + sm_inc)
                        if hs < wH: wH, wname = hs, "eq_small"
                    if i > twor:
                        hh = max(Hp, fKi + (twor + 1) * ui)
                        if hh < wH: wH, wname = hh, "high"
                    num = num_base - g * wH
                    if num > 0 and num * best_den > best_num * den_i:
                        best_num, best_den, best_tag = num, den_i, (i, j, r, short, wname)
    return F(best_num, best_den), best_tag


def eval_c29_kappa(v, kappa, th_f, p_f=43 / 25, max_deg=22):
    """Evaluate min_{u in (0, c]} max(a+b+c-u + kappa*r, a+b+c-u + r + P_c^{Codex28})."""
    a, b, c, m = [float(x) for x in v]
    cx = (th_f**2 + th_f + 1/3) / 2
    cf = cx + th_f/2 + 1/6
    h_f = ((th_f/2 + 1/3)*(m - a) - th_f*(b + c)/2 + (a - c)/3) / cf
    s_f = cx / cf
    abc = a + b + c
    def ef(u_f):
        r = max(0.0, h_f + s_f * u_f)
        Pc = codex28_float((a, b, c, m), u_f, p_f, max_deg)
        return max(abc - u_f + kappa * r, abc - u_f + r + Pc), r, Pc
    us = [c * k / 40.0 for k in range(1, 41)]
    if 1e-5 < -h_f / s_f < c:
        us.append(-h_f / s_f)
    best_u = min(us, key=lambda x: ef(x)[0])
    lo, hi = max(1e-5, best_u - c / 40.0), min(c, best_u + c / 40.0)
    for _ in range(18):
        m1, m2 = (2 * lo + hi) / 3, (lo + 2 * hi) / 3
        if ef(m1)[0] <= ef(m2)[0]: hi = m2
        else: lo = m1
    u_opt = 0.5 * (lo + hi)
    val, r, Pc = ef(u_opt)
    return val, u_opt, r, Pc


def main():
    all_v = get_p411_legal(Z13)
    print(f"Loaded {len(all_v)} distinct vertices of P_{{411,legal}}(1/3).")

    print("\n" + "=" * 84)
    print("1. EXACT ALGEBRAIC CLOSED FORM OF kappa_* AT v0 = (1/7, 1/7, 1/7, 4/21)")
    print("=" * 84)
    th = sp.Symbol("th", positive=True)
    # At v0, u = 1/7: a+b+c-u = 2/7, budget = 1/3 - 2/7 = 1/21.
    # E(1/7) = cx*(1/7) + (th/2 + 1/3)*(1/3) - (th/2 + 1/6)*(4/7)
    cx = (th**2 + th + sp.Rational(1, 3)) / 2
    cf = cx + th/2 + sp.Rational(1, 6)
    E_full = sp.simplify(cx * sp.Rational(1, 7) + (th/2 + sp.Rational(1, 3))*sp.Rational(1, 3) - (th/2 + sp.Rational(1, 6))*sp.Rational(4, 7))
    r_full = sp.simplify(E_full / cf)
    kap_expr = sp.simplify(sp.Rational(1, 21) / r_full)
    dk = sp.simplify(sp.diff(kap_expr, th))
    crit = [s for s in sp.solve(dk, th) if s.is_real and s > 0]
    print(f"  r(v0, u=1/7, th)     = {r_full}")
    print(f"  kappa(v0, u=1/7, th) = {kap_expr}")
    for s in crit:
        kv = sp.simplify(kap_expr.subs(th, s))
        rv = sp.simplify(r_full.subs(th, s))
        print(f"  EXACT th*    = {s} = {float(s):.12f}")
        print(f"  EXACT r*     = {rv} = {float(rv):.12f}")
        print(f"  EXACT kappa* = {kv} = {float(kv):.12f}")

    print("\n" + "=" * 84)
    print("2. STUNNING TEST: DOES CUTTING 2r -> kappa*r CLOSE ALL 38 VERTICES WITH ONLY EXISTING CODEX-28 CURVES?!")
    print("=" * 84)
    # Precompute Pc(v, u) on a 50-point grid in (0, c] ONCE per (p_f, md) — 100x faster!
    def precompute_pc(p_f, md):
        grid = {}
        for v in all_v:
            v_f = tuple(float(x) for x in v)
            c_f = v_f[2]
            us = np.array([c_f * k / 50.0 for k in range(1, 51)], dtype=np.float64)
            pcs = np.array([codex28_float(v_f, float(u_v), p_f, md) for u_v in us], dtype=np.float64)
            grid[v] = (v_f, us, pcs)
        return grid

    def eval_kappa_fast(grid, kap, th_list):
        worst = None
        n_fail = 0
        for v, (v_f, us, pcs) in grid.items():
            a, b, c, m = v_f
            abc = a + b + c
            bv = None
            for th_f in th_list:
                cx = (th_f**2 + th_f + 1/3) / 2
                cf = cx + th_f/2 + 1/6
                h_f = ((th_f/2 + 1/3)*(m - a) - th_f*(b + c)/2 + (a - c)/3) / cf
                s_f = cx / cf
                rs = np.maximum(0.0, h_f + s_f * us)
                vals = np.maximum(abc - us + kap * rs, abc - us + rs + pcs)
                idx = int(np.argmin(vals))
                cand = (float(vals[idx]), float(us[idx]), float(rs[idx]), float(pcs[idx]), th_f)
                if bv is None or cand[0] < bv[0]:
                    bv = cand
            if bv[0] > 1/3 + 1e-9:
                n_fail += 1
            if worst is None or bv[0] > worst[0]:
                worst = bv + (v,)
        return n_fail, worst

    g_43_22 = precompute_pc(43/25, 22)
    g_43_40 = precompute_pc(43/25, 40)
    g_18_40 = precompute_pc(1.80, 40)
    for label, grid, th_list in [
        ("FIXED th=0.72, p=43/25, HUGE=22",        g_43_22, [0.72]),
        ("FIXED th=0.72, p=43/25, HUGE=40",        g_43_40, [0.72]),
        ("FIXED th=0.75, p=1.80,  HUGE=40",        g_18_40, [0.75]),
        ("PER-VERTEX opt th in [.5,1.2], HUGE=22", g_43_22, [0.5 + 0.05*k for k in range(15)]),
        ("PER-VERTEX opt th in [.5,1.2], HUGE=40", g_43_40, [0.5 + 0.05*k for k in range(15)]),
    ]:
        print(f"\n--- {label} ---")
        for kap in [2.0, 1.6, 1.5, 1.4732, 1.45, 1.40, 1.30, 1.00]:
            n_fail, worst = eval_kappa_fast(grid, kap, th_list)
            val, uo, ro, Po, tho, vw = worst
            status = "ALL 38 CLOSED!!" if n_fail == 0 else f"{n_fail:2d}/38 fail"
            print(f"  kappa={kap:6.4f}: {status:16s} | peak={val:.6f} ({val-1/3:+.6f}) at u={uo:.5f}, r={ro:.5f}, P={Po:.5f}, th={tho:.2f} | worst={vw}")

    # EXACT rational verification at kappa = 73/50 = 1.46 (and 147/100 = 1.47) for fixed th=18/25, p=43/25, HUGE=22!
    print("\n  [EXACT Fraction verification at kappa = 147/100 = 1.47, th = 18/25 = 0.72, p = 43/25, HUGE = 22]:")
    kap_ex = F(147, 100)
    th_ex = F(18, 25)
    cx_e = (th_ex**2 + th_ex + F(1, 3)) / 2
    cf_e = cx_e + th_ex / 2 + F(1, 6)
    worst_ex = None
    fail_ex = 0
    for v in all_v:
        a, b, c, m = v
        # Choose optimal rational u via float search, then evaluate EXACTLY!
        _, uo_f, _, _ = eval_c29_kappa(v, float(kap_ex), float(th_ex), 43/25, 22)
        u_rat = min(c, max(F(1, 10**6), F(round(uo_f * 10**5), 10**5)))
        # Also test exact u = c!
        best_v = None
        for uc in (u_rat, c):
            h_e = ((th_ex / 2 + F(1, 3)) * (m - a) - th_ex * (b + c) / 2 + (a - c) / 3) / cf_e
            s_e = cx_e / cf_e
            r_e = max(ZERO, h_e + s_e * uc)
            Pc_e, tag_e = codex28_exact(v, uc, F(43, 25), 22)
            surf_e = a + b + c - uc + kap_ex * r_e
            curv_e = a + b + c - uc + r_e + Pc_e
            tot_e = max(surf_e, curv_e)
            if best_v is None or tot_e < best_v[0]:
                best_v = (tot_e, surf_e, curv_e, uc, r_e, Pc_e, tag_e)
        if best_v[0] > Z13:
            fail_ex += 1
        if worst_ex is None or best_v[0] > worst_ex[0]:
            worst_ex = best_v + (v,)
    print(f"    EXACT Fraction check (kappa=147/100, th=18/25, p=43/25, HUGE=22): {len(all_v)-fail_ex}/{len(all_v)} CLOSED!")
    print(f"    Peak = {float(worst_ex[0]):.8f} (gap {float(worst_ex[0]-Z13):+.8f}) | surf={float(worst_ex[1]):.6f}, curv={float(worst_ex[2]):.6f}, u={float(worst_ex[3]):.5f}, r={float(worst_ex[4]):.5f}, P={float(worst_ex[5]):.5f}, active={worst_ex[6]}")
    print(f"    Worst vertex = {worst_ex[7]}")

    print("\n" + "=" * 84)
    print("3. TRACK D R7 CLEAN-ROOM QUADRIC Q_{x, u_x} ON THE 9 CODEX-29 FAILING VERTICES")
    print("=" * 84)
    failing9 = [
        (F(1, 7), F(1, 7), F(1, 7), F(4, 21)),
        (F(5, 39), F(2, 13), F(7, 39), F(7, 39)),
        (F(2, 15), F(3, 20), F(1, 6), F(11, 60)),
        (F(3, 26), F(2, 13), F(2, 13), F(5, 26)),
        (F(2, 19), F(3, 19), F(3, 19), F(11, 57)),
        (F(11, 108), F(17, 108), F(17, 108), F(7, 36)),
        (F(5, 51), F(8, 51), F(8, 51), F(10, 51)),
        (F(5, 48), F(7, 48), F(3, 16), F(3, 16)),
        (F(19, 186), F(29, 186), F(29, 186), F(6, 31)),
    ]
    for v in failing9:
        a, b, c, m = [float(x) for x in v]
        # Track D coords: (th_g, th_x, th_y, th_z) = (m, a, b, c)
        Dp = m + 2*a - b
        w1, w2, w3 = b, c, m - a
        W = w1 * w2 * w3
        wQ = max(w1 + w2, w2 + w3)
        hQ = m + a + c
        log_kQ = max(0.0, (3*wQ - hQ)*sqrt(W) / (2 * (wQ**1.5)))
        Q_opt = Dp + log_kQ
        Q_e3 = Q_opt + max(w1, w2, w3) / 3.0
        tag_opt = "PASS" if Q_opt <= 1/3 + 1e-9 else f"+{Q_opt-1/3:.5f}"
        tag_e3  = "PASS" if Q_e3  <= 1/3 + 1e-9 else f"+{Q_e3-1/3:.5f}"
        print(f"  v={str(v):54s} | Dp={Dp:.5f} kQ={log_kQ:.5f} | Q_opt={Q_opt:.5f}[{tag_opt:8s}] | Q_e3={Q_e3:.5f}[{tag_e3:8s}]")

    print("\n" + "=" * 84)
    print("4. EXACT C3-563 ZERO-MODE FLOOR AUDIT & C3-450 h_min >= B0 REQUIREMENT")
    print("=" * 84)
    # In C3-563 §4: D_P << BC/N + sqrt(P BC) P^{-eta'}, where at max-G (P=13/99, B=15/99, C=17/99, N=10/99):
    # Summing over P gives P*BC/N = (13+15+17-10)/99 = 35/99 (fixed floor +2/99 above 1/3 = 33/99!).
    # Wait: in general, what is N = P^2/H? At max-G, P^2 = 26/99, N = 10/99 => H = 16/99 = B+C-M? No: 32-18=14/99;
    # 16/99 = M - 2/99 or P + K? Actually N = P/K = 8/99 or P^2/H = 10/99 (H = 16/99 = A + 3/99).
    # In C3-563 §4: "At critical box P~Z13, B=Z15, C=Z17, N=Z10":
    z_563_zero = F(13 + 15 + 17 - 10, 99)
    z_563_diag = F(13, 99) + F(13 + 15 + 17, 198)
    print(f"  C3-563 at max-G (Z^99): zero-mode floor P*BC/N = {z_563_zero} ({float(z_563_zero):.6f}, gap {float(z_563_zero - Z13):+.6f} = +2/99!)")
    print(f"  C3-563 at max-G (Z^99): uncontracted Weil term P*sqrt(PBC) = {z_563_diag} ({float(z_563_diag):.6f}, needs eta' >= 5/26 = {5/26:.4f} just to tie 1/3, STILL blocked by zero-mode 35/99!)")
    # C3-450 h_min >= B0 check at v0:
    # At v0, u = 1/7: h0 = 1/7 + (1/7)*(3/7)/(4/7 - eta_D), h1 = (1/21 + eta_L) + (1/7)*(4/7 - eta_L)/(4/7 - eta_D)
    # To make h_min >= B0 = 2/7 at u = 1/7:
    # h0 >= 2/7 <=> (3/49)/(4/7 - eta_D) >= 1/7 <=> 3/7 >= 4/7 - eta_D <=> eta_D >= 1/7 (which is 2x the C3-446 max 1/14!!).
    eta_D_req_h0 = F(1, 7)
    # At eta_D = 1/14 (C3-446 max), h0 = 1/7 + 6/49 = 13/49 < 14/49 = 2/7 (deficit 1/49 = 0.02041!).
    # What about h1 >= 2/7 at eta_D = 1/14?
    # 1/21 + eta_L + (2/7)*(4/7 - eta_L) >= 2/7 <=> 1/21 + 8/49 + (5/7)*eta_L >= 2/7 <=> (5/7)*eta_L >= (42 - 7 - 24)/147 = 11/147 <=> eta_L >= 11/105 = 0.10476 (2.2x C3-446 max 1/21 = 5/105!!).
    print(f"  C3-450 at v0 (u=1/7): h_min >= B0=2/7 requires BOTH eta_D >= {eta_D_req_h0} (2.0x C3-446 cap 1/14!) AND eta_L >= 11/105={11/105:.5f} (2.2x C3-446 cap 1/21!)")

    print("\n" + "=" * 84)
    print("5. EXACT MINIMAX C3-448 PAIR SAVING ON THE 9 FAILING VERTICES vs 3 SURFACE-FAILING VERTICES")
    print("=" * 84)
    # Notice: at EVERY vertex v, L_2(G) <= min(#D_pair, BMK)!
    # So the actual gap from ALREADY-PROVED upper bounds to C3-448's target X^{2/3}/Q is:
    #   gap_448(v) = min(2a+b+c+m - 2/3, -a+2b+c+2m - 2/3) (and 0 if G == 0!)
    gaps9 = []
    for v in failing9:
        a, b, c, m = v; q = b + c
        G2 = a + (m + q) / 2 - Z13
        G3 = max(2 * a + F(2, 3) * m - Z13, F(3, 2) * (a + q / 3 + F(2, 3) * m - Z13))
        G_val = max(ZERO, min(G2, G3))
        sD = (2 * a + q + m) - F(2, 3)
        sB = (-a + 2 * b + c + 2 * m) - F(2, 3)
        gap = ZERO if G_val == ZERO else min(sD, sB)
        gaps9.append((gap, sD, sB, G_val, v))
        print(f"  v={str(v):54s} | G={float(G_val):.5f} | sav(#D)={float(sD):.5f} sav(BMK)={float(sB):.5f} => min_gap={float(gap):.5f}")
    max_gap9 = max(gaps9)
    max_gap3_surf = max(gaps9[0], gaps9[2], gaps9[3])
    print(f"  MAX C3-448 gap min(sav(#D), sav(BMK)) on ALL 9 failing verts: {max_gap9[0]} ({float(max_gap9[0]):.6f}) at {max_gap9[4]}")
    print(f"  MAX C3-448 gap on the 3 surface-failing corner verts:         {max_gap3_surf[0]} ({float(max_gap3_surf[0]):.6f}) at {max_gap3_surf[4]}")


if __name__ == "__main__":
    main()
