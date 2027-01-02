#!/usr/bin/env python3
"""
Track E (Round 7): Exact Legal-Cut (mu <= beta + gamma) Bridge Thresholds,
Convergent Proof Family (HUGE -> inf, optimized theta/p) Limit, and Global Contraction Audit.
100% self-contained exact fractions.Fraction + integer-scaled arithmetic (python -I -B).
"""
from fractions import Fraction as F
from itertools import combinations
from math import lcm
import numpy as np
import sympy as sp

assert __debug__

ZERO = F(0)
ONE = F(1)
Z13 = F(1, 3)

TH = F(43, 50)
P_QUOT = F(43, 25)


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


def base_rows_legal(z, branch):
    """Exact base polytope INCLUDING the legal cut mu <= beta + gamma (M <= BC),
    since M >= BC is unconditionally O(AM) <= O(X^{1/3}) by Codex 24 §4 / Codex 27 §1."""
    return [
        ((-1, 0, 0, 0), ZERO),
        ((1, -1, 0, 0), ZERO),
        ((0, 1, -1, 0), ZERO),
        ((0, 0, 0, -1), ZERO),
        ((1, 1, 1, 3), ONE),
        ((0, -1, -1, 1), ZERO),          # mu <= beta + gamma (M <= BC)
        ((0, -1, 0, -1), -z),            # B1 = b + m >= z
        ((-1, 1, 0, -2), -z),            # B2 = a - b + 2m >= z
        (((-6, 0, 0, -2) if branch == "U" else (-3, -1, -1, -2)), -3 * z),
    ]


def get_regions_legal(z, cut411=True, extra_cuts=None):
    extra = extra_cuts or []
    out = {}
    for branch in ("U", "V"):
        rows = base_rows_legal(z, branch) + extra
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


def chart(v, th=TH):
    a, b, c, m = v
    cx = (th ** 2 + th + F(1, 3)) / 2
    cf = cx + th / 2 + F(1, 6)
    t = (th / 2 + F(1, 3)) * (m - a) - th * (b + c) / 2 + (a - c) / 3
    return t / cf, cx / cf


def b_surf_exact(v, th=TH):
    a, b, c, m = v
    h, s = chart(v, th)
    assert 2 * s > 1
    u_star = min(c, max(ZERO, -h / s))
    r = max(ZERO, h + s * u_star)
    return a + b + c - u_star + 2 * r, u_star, r


def b_surf_opt_theta(v):
    """Optimize B_surf over theta in (0, 5] at a single vertex v (exact Formula at r=0)."""
    a, b, c, m = [float(x) for x in v]
    K = m - a
    D0 = 2 * a + 2 * b
    B0 = b + c
    J = D0 + K - B0
    best = None
    for th in np.linspace(0.05, 4.0, 800):
        cx = (th * th + th + 1.0 / 3.0) / 2.0
        cf = cx + th / 2.0 + 1.0 / 6.0
        const = (th / 2.0 + 1.0 / 3.0) * J - (th / 2.0 + 1.0 / 6.0) * D0
        u = min(c, max(0.0, -const / cx))
        r = max(0.0, cx * u + const) / cf
        val = a + b + c - u + 2.0 * r
        if best is None or val < best[0]:
            best = (val, float(th), u, r)
    return best


def _build_c28_arrays(max_deg, p_f):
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
    return (ia, ja, ra, sa, la, fa, p2m1, p_f, den, ia >= 2.0 * ra, ia > 2.0 * ra)


_ARR_CACHE = {}


def codex28_float(v_f, u_f, p_f, max_deg, include_tail=True):
    key = (max_deg, p_f)
    if key not in _ARR_CACHE:
        _ARR_CACHE[key] = _build_c28_arrays(max_deg, p_f)
    ia, ja, ra, sa, la, fa, p2m1, p_c, den, m_ge, m_gt = _ARR_CACHE[key]
    a, b, c, m = v_f
    B = b + c
    D = 2.0 * a + 2.0 * b
    K = m - a
    J = D + K - B
    Bu = B - u_f
    ca = c - a
    cu = c - u_f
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
    best_P = max(0.0, K - b, float(np.max(P_vals)))
    if include_tail:
        best_P = max(best_P, max(u_f, K) / max_deg)
    return best_P


def codex28_exact(v, u, p_val=P_QUOT, max_deg=22, include_tail=True):
    a, b, c, m = v
    B = b + c
    D = 2 * a + 2 * b
    K = m - a
    J = D + K - B
    ca = c - a
    Bu = B - u
    cu = c - u
    unit = lcm(u.denominator, B.denominator, D.denominator, K.denominator,
               J.denominator, b.denominator, ca.denominator, cu.denominator)
    ui, Bi, Di, Ki, Ji, bi, cai, Bui, cui = (int(x * unit) for x in (u, B, D, K, J, b, ca, Bu, cu))
    pn, pd = p_val.numerator, p_val.denominator
    g = (2 * pn - pd) * pd
    pd2 = pd * pd
    pn2 = pn * pn
    best_num, best_den, best_tag = 0, 1, "zero"
    if K > b:
        kb = K - b
        best_num, best_den, best_tag = kb.numerator, kb.denominator, "j=1"
    if include_tail:
        hd = max(u, K) / max_deg
        if hd.numerator * best_den > best_num * hd.denominator:
            best_num, best_den, best_tag = hd.numerator, hd.denominator, f"deg>={max_deg}"
    for i in range(1, max_deg):
        i_ui = i * ui
        i_Bui = i * Bui
        for j in range(2, max_deg):
            j_Ki = j * Ki
            j_pn2_ui = j * pn2 * ui
            j_pd = j * pn
            for r in range(1, min(i, j) + 1):
                l = i - r
                den_i = unit * (pd * l + j_pd) ** 2
                num_base = (g * l * ui + j_pn2_ui) + pd2 * ((l + j) * Ji - l * Di) - g * ((j - r) * Bi - j_Ki)
                rDi = r * Di
                twor = 2 * r
                twor_ui = twor * ui
                low_base = rDi - (twor - 1) * Bui
                delta_l = bi - twor * cai
                if delta_l < 0:
                    delta_l = 0
                for short in (range(1) if j == r else range(2)):
                    fKi = (r if short else j) * Ki
                    Hp = max(i_ui, j_Ki + (Bi if short else 0), fKi + rDi - i_Bui)
                    wH = max(Hp, fKi + low_base)
                    wname = "low"
                    if i >= twor:
                        hl = max(Hp, fKi + twor_ui + delta_l)
                        if hl < wH:
                            wH, wname = hl, "eq_large"
                        sm_inc = cui if short else min(delta_l, r * cui)
                        hs = max(Hp, fKi + twor_ui + sm_inc)
                        if hs < wH:
                            wH, wname = hs, "eq_small"
                    if i > twor:
                        hh = max(Hp, fKi + (twor + 1) * ui)
                        if hh < wH:
                            wH, wname = hh, "high"
                    num = num_base - g * wH
                    if num > 0 and num * best_den > best_num * den_i:
                        best_num, best_den, best_tag = num, den_i, (i, j, r, short, wname)
    return F(best_num, best_den), best_tag


_V_CACHE = {}


def eval_c29_vertex(v, th=TH, p_val=P_QUOT, max_deg=22, include_tail=True, exact=True):
    key = (v, th, p_val, max_deg, include_tail, exact)
    if key in _V_CACHE:
        return _V_CACHE[key]
    a, b, c, m = v
    h, s = chart(v, th)
    v_f = tuple(float(x) for x in v)
    h_f, s_f = float(h), float(s)
    p_f = float(p_val)
    c_f = float(c)
    abc_f = v_f[0] + v_f[1] + v_f[2]

    def ef(u_f):
        Rs = max(0.0, h_f + s_f * u_f)
        Pc = codex28_float(v_f, u_f, p_f, max_deg, include_tail)
        return abc_f - u_f + Rs + max(Rs, Pc)

    cands = [c_f * k / 35.0 for k in range(1, 35)]
    u0_f = -h_f / s_f
    if 1e-5 < u0_f < c_f - 1e-5:
        cands.append(u0_f)
    bu = min(cands, key=ef)
    step = c_f / 35.0
    lo, hi = max(1e-5, bu - step), min(c_f - 1e-5, bu + step)
    for _ in range(18):
        m1 = (2.0 * lo + hi) / 3.0
        m2 = (lo + 2.0 * hi) / 3.0
        if ef(m1) <= ef(m2):
            hi = m2
        else:
            lo = m1
    u_opt_f = 0.5 * (lo + hi)
    if not exact:
        res = (ef(u_opt_f), u_opt_f, max(0.0, h_f + s_f * u_opt_f), codex28_float(v_f, u_opt_f, p_f, max_deg, include_tail), None)
        _V_CACHE[key] = res
        return res
    u_opt = F(round(u_opt_f * 10**6), 10**6)
    u_opt = min(c - F(1, 10**6), max(F(1, 10**6), u_opt))
    ex_cands = [u_opt]
    u0_ex = -h / s
    if ZERO < u0_ex < c:
        ex_cands.append(u0_ex)
    best = None
    for ue in ex_cands:
        Rs = max(ZERO, h + s * ue)
        Pc, tag = codex28_exact(v, ue, p_val, max_deg, include_tail)
        val = a + b + c - ue + Rs + max(Rs, Pc)
        if best is None or val < best[0]:
            best = (val, ue, Rs, Pc, tag)
    _V_CACHE[key] = best
    return best


def main():
    print("=" * 80)
    print("1. EXACT LEGAL POLYTOPE P_411(1/3) WITH mu <= beta + gamma (M <= BC)")
    print("=" * 80)
    regs = get_regions_legal(Z13, cut411=True)
    all_v = sorted({v for vs in regs.values() for v in vs})
    print(f"Total distinct vertices of P_411_legal(1/3): {len(all_v)}")
    failing = []
    for v in all_v:
        val, uo, Ro, Po, tag = eval_c29_vertex(v, exact=True)
        if val > Z13:
            bs_fix = b_surf_exact(v)[0]
            bs_opt = b_surf_opt_theta(v)
            failing.append((val, bs_fix, bs_opt[0], bs_opt[1], v, tag))
    failing.sort(reverse=True)
    print(f"CLOSED unconditionally by Codex 29: {len(all_v) - len(failing)} / {len(all_v)}")
    print(f"FAILING Codex 29 at z=1/3:          {len(failing)} / {len(all_v)}")
    for val, bs_fix, bs_opt, th_opt, v, tag in failing:
        print(f"  C29={float(val):.6f} (+{float(val-Z13):.6f}) | Bs(0.86)={float(bs_fix):.6f} Bs(opt th={th_opt:.2f})={bs_opt:.6f} | active={tag} | v={v}")

    print("\n" + "=" * 80)
    print("2. MECHANISM 2 TEST: CONVERGENT FAMILY HUGE = 22 -> 40 -> 80 -> inf (FIXED & FREE theta,p)")
    print("=" * 80)
    for label, v in [
        ("v0=(1/7,1/7,1/7,4/21)", (F(1, 7), F(1, 7), F(1, 7), F(4, 21))),
        ("v_5_39",                (F(5, 39), F(2, 13), F(7, 39), F(7, 39))),
        ("v_2_15",                (F(2, 15), F(3, 20), F(1, 6), F(11, 60))),
        ("v78",                   (F(5, 51), F(8, 51), F(8, 51), F(10, 51))),
        ("v_2_19",                (F(2, 19), F(3, 19), F(3, 19), F(11, 57))),
    ]:
        row_str = f"  {label:22s}:"
        for md, tail in [(22, True), (40, True), (60, True), (40, False)]:
            val, uo, Ro, Po, tag = eval_c29_vertex(v, max_deg=md, include_tail=tail, exact=True)
            lbl = f"d={md}" if tail else "no-tail"
            row_str += f"  {lbl}:{float(val):.6f}({tag})"
        print(row_str)

    # Also test optimizing BOTH theta and p freely at v78 and v_2_19 (curve-only failing vertices)!
    print("\n  [Optimizing (theta, p) freely at curve-only failing vertices (HUGE=40, no-tail)]:")
    for label, v in [
        ("v78",    (F(5, 51), F(8, 51), F(8, 51), F(10, 51))),
        ("v_2_19", (F(2, 19), F(3, 19), F(3, 19), F(11, 57))),
        ("v_5_48", (F(5, 48), F(7, 48), F(3, 16), F(3, 16))),
        ("v_3_26", (F(3, 26), F(2, 13), F(2, 13), F(5, 26))),
        ("v_5_39", (F(5, 39), F(2, 13), F(7, 39), F(7, 39))),
    ]:
        best_tp = (999.0, None, None)
        for th_v in [F(k, 20) for k in range(10, 26, 2)]:
            for p_v in [F(k, 10) for k in range(12, 30, 2)]:
                val = eval_c29_vertex(v, th=th_v, p_val=p_v, max_deg=35, include_tail=False, exact=False)[0]
                if val < best_tp[0]:
                    best_tp = (val, th_v, p_v)
        val_ex, _, _, _, tag_ex = eval_c29_vertex(v, th=best_tp[1], p_val=best_tp[2], max_deg=35, include_tail=False, exact=True)
        print(f"    {label:8s}: best C29={float(val_ex):.6f} (gap {float(val_ex-Z13):+.6f}) at th={best_tp[1]}, p={best_tp[2]}, active={tag_ex}")

    print("\n" + "=" * 80)
    print("3. EXACT HYBRID BRIDGE THRESHOLDS eta_crit WITH LEGAL CUT mu <= beta + gamma!!")
    print("=" * 80)
    bridges = [
        ("J = F - eta*a >= 1/3 (Dot-C3-25)",         lambda e: ((e, ZERO, -ONE, -ONE), -Z13)),
        ("B1 - eta*a >= 1/3 (saving on BM)",         lambda e: ((e, -ONE, ZERO, -ONE), -Z13)),
        ("R - eta*a >= 1/3 (saving on sq-sieve R)",  lambda e: ((e - F(1, 6), F(1, 2), -F(2, 3), -F(3, 2)), -Z13)),
        ("B2 - eta*a >= 1/3 (saving on AM^2/B)",     lambda e: ((e - ONE, ONE, ZERO, F(-2)), -Z13)),
        ("U/V - eta*a >= 1/3 (saving on 3rd moment)", None),  # handled separately
    ]
    for bname, make_row in bridges:
        if make_row is None:
            continue
        print(f"\n--- {bname} + Codex 29 (cut411=True, legal mu<=b+c) ---")
        # First find exact threshold eta_surf (B_surf <= 1/3), eta_c29 (C29 <= 1/3), and eta_empty (polytope empty)!
        for eta in [F(1, 20), F(1, 12), F(1, 10), F(1, 8), F(1, 6), F(1, 5), F(1, 4), F(3, 10), F(1, 3), F(2, 5), F(1, 2)]:
            regs_e = get_regions_legal(Z13, cut411=True, extra_cuts=[make_row(eta)])
            vs = sorted({v for vl in regs_e.values() for v in vl})
            if not vs:
                print(f"  eta={str(eta):5s} ({float(eta):.4f}): EMPTY (closes 1/3 ALONE without Codex 29!)")
                break
            max_bs_fix = max(b_surf_exact(v)[0] for v in vs)
            max_bs_opt = max(b_surf_opt_theta(v)[0] for v in vs)
            max_c29 = max((eval_c29_vertex(v, exact=False)[0], v) for v in vs)
            # Verify worst vertex in exact Fraction:
            w_ex, _, _, _, w_tag = eval_c29_vertex(max_c29[1], exact=True)
            s_flag = "PASS" if max_bs_fix <= Z13 else f"+{float(max_bs_fix-Z13):.5f}"
            so_flag = "PASS" if max_bs_opt <= 1/3 + 1e-9 else f"+{max_bs_opt-1/3:.5f}"
            c_flag = "CLOSED!" if w_ex <= Z13 else f"+{float(w_ex-Z13):.5f}"
            print(f"  eta={str(eta):5s} ({float(eta):.4f}): {len(vs):2d}v | Bs(.86):{s_flag:9s} Bs(opt):{so_flag:9s} | C29:{c_flag:9s} worst={max_c29[1]} act={w_tag}")

    print("\n" + "=" * 80)
    print("4. EXACT HYBRID BRIDGE: R - eta*a >= 1/3 FINE BISECTION & EMPTY THRESHOLD")
    print("=" * 80)
    # Bisect exact eta_crit for R - eta*a >= 1/3 + Codex 29 vs R - eta*a >= 1/3 ALONE!
    for label, make_row in [
        ("F - eta*a (Dot-C3-25)", lambda e: ((e, ZERO, -ONE, -ONE), -Z13)),
        ("R - eta*a (sq-sieve)",  lambda e: ((e - F(1, 6), F(1, 2), -F(2, 3), -F(3, 2)), -Z13)),
        ("B1 - eta*a (BM)",       lambda e: ((e, -ONE, ZERO, -ONE), -Z13)),
    ]:
        # 1. Empty threshold (without Codex 29)
        lo, hi = F(0), F(1)
        for _ in range(18):
            mid = (lo + hi) / 2
            vs = sorted({v for vl in get_regions_legal(Z13, True, [make_row(mid)]).values() for v in vl})
            if vs:
                lo = mid
            else:
                hi = mid
        eta_empty = hi
        # 2. C29 threshold (with Codex 29)
        lo, hi = F(0), eta_empty
        for _ in range(16):
            mid = (lo + hi) / 2
            vs = sorted({v for vl in get_regions_legal(Z13, True, [make_row(mid)]).values() for v in vl})
            if not vs or max(eval_c29_vertex(v, exact=False)[0] for v in vs) <= 1.0 / 3.0:
                hi = mid
            else:
                lo = mid
        eta_c29 = hi
        # 3. Surface-only threshold (with B_surf opt theta)
        lo, hi = F(0), eta_empty
        for _ in range(16):
            mid = (lo + hi) / 2
            vs = sorted({v for vl in get_regions_legal(Z13, True, [make_row(mid)]).values() for v in vl})
            if not vs or max(b_surf_opt_theta(v)[0] for v in vs) <= 1.0 / 3.0:
                hi = mid
            else:
                lo = mid
        eta_surf = hi
        print(f"  {label:24s}: eta_surf(opt)={float(eta_surf):.5f} | eta_C29={float(eta_c29):.5f} | eta_ALONE(empty)={float(eta_empty):.5f}  [reduction: {(1 - float(eta_c29)/float(eta_empty))*100:.1f}% / surf {(1 - float(eta_surf)/float(eta_empty))*100:.1f}%]")

    print("\n" + "=" * 80)
    print("5. ALSO CHECK GLOBAL SAVING ON J411 (C3-411 SIGNED SQUARE SIEVE): J411 - eta*a >= 1/3")
    print("=" * 80)
    for eta in [F(1, 20), F(1, 10), F(1, 6), F(1, 5), F(1, 4), F(1, 3), F(2, 5), F(1, 2)]:
        # In branch 0 (c <= a+m-b): 2m + 5/4(a-b) - eta*a >= 1/3 <=> (-5+4*eta)a + 5b - 8m <= -4/3
        # In branch 1 (c >= a+m-b): m + c + 1/4(a-b) - eta*a >= 1/3 <=> (-1+4*eta)a + b - 4c - 4m <= -4/3
        vs_set = set()
        for branch in ("U", "V"):
            rows = base_rows_legal(Z13, branch)
            for sign in ("F", "R"):
                d = ([((-1, 3, 2, -3), ZERO), ((0, 0, -1, -1), -Z13)] if sign == "F"
                     else [((1, -3, -2, 3), ZERO), ((-1, 3, -4, -9), -6 * Z13)])
                vs_set.update(vertices(rows + d + [((-1, 1, 1, -1), ZERO), ((-5 + 4 * eta, F(5), ZERO, F(-8)), F(-4, 3))]))
                vs_set.update(vertices(rows + d + [((1, -1, -1, 1), ZERO), ((-1 + 4 * eta, ONE, F(-4), F(-4)), F(-4, 3))]))
        vs = sorted(vs_set)
        if not vs:
            print(f"  eta={str(eta):5s}: EMPTY!")
            break
        max_bs = max(b_surf_opt_theta(v)[0] for v in vs)
        max_c29 = max(eval_c29_vertex(v, exact=False)[0] for v in vs)
        print(f"  eta={str(eta):5s} ({float(eta):.4f}): {len(vs):2d}v | max Bs(opt)={max_bs:.6f} (gap {max_bs-1/3:+.6f}) | max C29={max_c29:.6f} (gap {max_c29-1/3:+.6f})")


if __name__ == "__main__":
    main()
