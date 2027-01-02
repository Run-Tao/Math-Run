#!/usr/bin/env python3
"""
Track E (Round 7): Exact Floor Atlas & Minimal Bridge Thresholds across Tracks A, B, C.
100% self-contained exact fractions.Fraction script (python -I -B).

Tests:
1. Exact Codex 29 (integral curve quotient, C3-Codex-28/29) evaluation at z = 1/3
   across ALL 19 vertices of P_legacy(1/3) and ALL 36 vertices of P_411(1/3),
   separating:
     (a) Surface-only failures (B_surf > 1/3 even with P_c = 0),
     (b) Curve-only failures (B_surf <= 1/3, but some bounded-degree curve type fails at z=1/3),
     (c) Vertices ALREADY CLOSED at z = 1/3 unconditionally by Codex 29 (e.g. HB? v78?!)!
2. Exact Hybrid Bridge Threshold (Track A Dispersion / Dot-C3-25 + Codex 29):
   Minimum eta > 0 in J = F - eta*alpha (and alternatives B1 - eta*alpha, R - eta*alpha)
   to close ALL of P_411(1/3) when paired with:
     (a) C3-135 surface budget (assuming P_c = 0),
     (b) FULL UNCONDITIONAL Codex 29 (surface + all curve types)!
3. Exact Hybrid Bridge Threshold (Track B Full-Equation / Codex 26 + Codex 29):
   Exact max of G, (BMK^2)/(X/Q^2), and (A^3)/(X/Q^2) restricted to the Codex 29 failing zone!
4. Exact Hybrid Bridge Threshold (Track C Algebraic Geometry):
   Exact required arithmetic divisor boost Delta_D0 in C3-135 to clear v0 at z = 1/3,
   and exact degree-d convergent-family test (varying HUGE -> infinity) on all vertices.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm
import numpy as np
import sympy as sp

assert __debug__

ZERO = F(0)
ONE = F(1)
Z13 = F(1, 3)

# Codex 29 parameters
TH = F(43, 50)
P_QUOT = F(43, 25)
CX = (TH ** 2 + TH + F(1, 3)) / 2
CF = CX + TH / 2 + F(1, 6)
HUGE = 22

# Precompute numpy arrays for all 6,370 Codex 28 curve types (i, j, r, short) for instant vectorized eval!
def _build_c28_arrays(max_deg=22, p_f=float(P_QUOT)):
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
    mask_ge2r = ia >= 2.0 * ra
    mask_gt2r = ia > 2.0 * ra
    return (ia, ja, ra, sa, la, fa, p2m1, p_f, den, mask_ge2r, mask_gt2r)

_C28_CACHE = _build_c28_arrays()
_VERTEX_CACHE = {}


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


def get_regions(z, cut411=False, extra_cuts=None):
    """Return dict of region_name -> vertices, with optional extra affine cuts (w, rhs) meaning w.v <= rhs."""
    extra = extra_cuts or []
    out = {}
    for branch in ("U", "V"):
        rows = base_rows(z, branch) + extra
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
    """Exact minimum of B_surf = a+b+c-u + 2*max(0, h + s*u) over u in [0, c]."""
    a, b, c, m = v
    h, s = chart(v, th)
    assert 2 * s > 1
    u_star = min(c, max(ZERO, -h / s))
    r = max(ZERO, h + s * u_star)
    return a + b + c - u_star + 2 * r, u_star, r


def codex28_curve_bound_pointwise(v, u, p_val=P_QUOT, huge=HUGE):
    """EXACT integer-scaled (100% exact rational) Codex 28/29 persistent curve worst-case exponent P_c(v, u)."""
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
    ui, Bi, Di, Ki, Ji, bi, cai, Bui, cui = (
        int(x * unit) for x in (u, B, D, K, J, b, ca, Bu, cu)
    )
    pn, pd = p_val.numerator, p_val.denominator
    g = (2 * pn - pd) * pd
    pd2 = pd * pd
    pn2 = pn * pn

    # Start with j=1 and deg>=huge
    best_num, best_den, best_tag = 0, 1, "zero"
    def upd(num, den, tag):
        nonlocal best_num, best_den, best_tag
        if num > 0 and num * best_den > best_num * den:
            best_num, best_den, best_tag = num, den, tag

    if K > b:
        kb = K - b
        upd(kb.numerator, kb.denominator, "j=1")
    if huge is not None:
        hd = max(u, K) / huge
        upd(hd.numerator, hd.denominator, f"deg>={huge}")

    max_deg = huge if huge is not None else 22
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
                    Hp = i_ui
                    t2 = j_Ki + (Bi if short else 0)
                    if t2 > Hp:
                        Hp = t2
                    t3 = fKi + rDi - i_Bui
                    if t3 > Hp:
                        Hp = t3
                    # Partition by n0
                    wH = Hp if Hp > fKi + low_base else fKi + low_base
                    wname = "low"
                    if i >= twor:
                        hl = fKi + twor_ui + delta_l
                        if hl < Hp:
                            hl = Hp
                        if hl < wH:
                            wH, wname = hl, "eq_large"
                        sm_inc = cui if short else (delta_l if delta_l < r * cui else r * cui)
                        hs = fKi + twor_ui + sm_inc
                        if hs < Hp:
                            hs = Hp
                        if hs < wH:
                            wH, wname = hs, "eq_small"
                    if i > twor:
                        hh = fKi + (twor + 1) * ui
                        if hh < Hp:
                            hh = Hp
                        if hh < wH:
                            wH, wname = hh, "high"
                    num = num_base - g * wH
                    if num > 0 and num * best_den > best_num * den_i:
                        best_num, best_den, best_tag = num, den_i, (i, j, r, short, wname)
    return F(best_num, best_den), best_tag, []


def codex28_curve_bound_float(v_f, u_f, p_f=float(P_QUOT), huge=HUGE):
    """Vectorized numpy float version ONLY for coarse u-search; final eval is exact Fraction."""
    ia, ja, ra, sa, la, fa, p2m1, p_cached, den, mask_ge2r, mask_gt2r = _C28_CACHE
    a, b, c, m = v_f
    B = b + c
    D = 2.0 * a + 2.0 * b
    K = m - a
    J = D + K - B
    Bu = B - u_f
    ca = c - a
    cu = c - u_f
    num_base = (p2m1 * la + ja * (p_cached ** 2)) * u_f + (la + ja) * J - la * D - p2m1 * ((ja - ra) * B - ja * K)
    H_plain = np.maximum(np.maximum(ia * u_f, ja * K + sa * B), fa * K + ra * D - ia * Bu)
    worst_H = np.maximum(H_plain, fa * K + ra * D - (2.0 * ra - 1.0) * Bu)
    delta_l = np.maximum(0.0, b - 2.0 * ra * ca)
    H_large = np.maximum(H_plain, fa * K + 2.0 * ra * u_f + delta_l)
    H_small = np.maximum(H_plain, fa * K + 2.0 * ra * u_f + np.where(sa > 0.5, cu, np.minimum(delta_l, ra * cu)))
    H_high = np.maximum(H_plain, fa * K + (2.0 * ra + 1.0) * u_f)
    worst_H = np.where(mask_ge2r, np.minimum(worst_H, np.minimum(H_large, H_small)), worst_H)
    worst_H = np.where(mask_gt2r, np.minimum(worst_H, H_high), worst_H)
    P_vals = (num_base - p2m1 * worst_H) / den
    best_P = max(0.0, K - b, float(np.max(P_vals)))
    if huge is not None:
        best_P = max(best_P, max(u_f, K) / huge)
    return best_P


def codex29_best_exponent_at_vertex(v, th=TH, p_val=P_QUOT, huge=HUGE):
    """Find optimal rational u in (0, c) via vectorized float search,
    then evaluate EXACT fractions.Fraction bound at that rational u."""
    key = (v, th, p_val, huge)
    if key in _VERTEX_CACHE:
        return _VERTEX_CACHE[key]
    a, b, c, m = v
    h, s = chart(v, th)
    v_f = tuple(float(x) for x in v)
    h_f, s_f = float(h), float(s)
    p_f = float(p_val)
    c_f = float(c)
    abc_f = v_f[0] + v_f[1] + v_f[2]

    def eval_f(u_f):
        Rs = max(0.0, h_f + s_f * u_f)
        Pc = codex28_curve_bound_float(v_f, u_f, p_f, huge)
        return abc_f - u_f + Rs + max(Rs, Pc)

    # Coarse grid + kink u0 = -h/s
    cands = [c_f * k / 40.0 for k in range(1, 40)]
    u0_f = -h_f / s_f
    if 1e-5 < u0_f < c_f - 1e-5:
        cands.append(u0_f)
    best_u_f = min(cands, key=eval_f)
    step = c_f / 40.0
    lo = max(1e-5, best_u_f - step)
    hi = min(c_f - 1e-5, best_u_f + step)
    for _ in range(20):
        m1 = (2.0 * lo + hi) / 3.0
        m2 = (lo + 2.0 * hi) / 3.0
        if eval_f(m1) <= eval_f(m2):
            hi = m2
        else:
            lo = m1
    u_opt = F(round(0.5 * (lo + hi) * 10**6), 10**6)
    if u_opt <= ZERO:
        u_opt = F(1, 10**6)
    if u_opt >= c:
        u_opt = c - F(1, 10**6)
    candidates_exact = [u_opt]
    u0_ex = -h / s
    if ZERO < u0_ex < c:
        candidates_exact.append(u0_ex)
    best = None
    for ue in candidates_exact:
        Rs = max(ZERO, h + s * ue)
        Pc, tag, _ = codex28_curve_bound_pointwise(v, ue, p_val=p_val, huge=huge)
        val = a + b + c - ue + Rs + max(Rs, Pc)
        if best is None or val < best[0]:
            best = (val, ue, Rs, Pc, tag)
    _VERTEX_CACHE[key] = best
    return best


def main():
    print("=" * 80)
    print("1. EXACT CODEX 29 AUDIT AT z = 1/3 ACROSS ALL VERTICES OF P_legacy(1/3) & P_411(1/3)")
    print("=" * 80)

    # First check landmark vertices: HB, v78, v0, max-G!
    landmarks = {
        "v0 (equilateral)": (F(1, 7), F(1, 7), F(1, 7), F(4, 21)),
        "HB":               (F(1, 10), F(3, 20), F(3, 20), F(1, 5)),
        "v78":              (F(5, 51), F(8, 51), F(8, 51), F(10, 51)),
        "max-G (Codex26)":  (F(13, 99), F(15, 99), F(17, 99), F(18, 99)),
        "v_5_39":           (F(5, 39), F(2, 13), F(7, 39), F(7, 39)),
        "v_2_15":           (F(2, 15), F(3, 20), F(1, 6), F(11, 60)),
        "v_3_26":           (F(3, 26), F(2, 13), F(2, 13), F(5, 26)),
        "v_1_9":            (F(1, 9), F(1, 9), F(1, 9), F(2, 9)),
    }
    print("\n--- Landmark vertices under Codex 29 (th=43/50, p=43/25, HUGE=22) ---")
    for name, v in landmarks.items():
        bs, us, rs = b_surf_exact(v)
        val, uo, Ro, Po, tag = codex29_best_exponent_at_vertex(v)
        status = "CLOSED (<=1/3)" if val <= Z13 else f"FAILS (+{float(val - Z13):.6f})"
        print(f"  {name:18s}: B_surf={float(bs):.6f} | C29={float(val):.6f} [{status}] | u={float(uo):.5f} R={float(Ro):.5f} P={float(Po):.5f} active={tag}")

    # Full scan of all 36 vertices of P_411(1/3) and all 19 vertices of P_legacy(1/3)!
    for label, cut in [("P_legacy(1/3) [19 verts]", False), ("P_411(1/3) [36 verts]", True)]:
        regs = get_regions(Z13, cut411=cut)
        all_v = sorted({v for vs in regs.values() for v in vs})
        surf_fail = []
        curve_fail = []
        closed = []
        for v in all_v:
            bs, _, _ = b_surf_exact(v)
            val, uo, Ro, Po, tag = codex29_best_exponent_at_vertex(v)
            if val <= Z13:
                closed.append((val, bs, v, tag))
            elif bs > Z13:
                surf_fail.append((val, bs, v, tag, uo, Ro, Po))
            else:
                curve_fail.append((val, bs, v, tag, uo, Ro, Po))
        surf_fail.sort(reverse=True)
        curve_fail.sort(reverse=True)
        print(f"\n--- {label}: CLOSED={len(closed)}, SURF_FAIL={len(surf_fail)}, CURVE_ONLY_FAIL={len(curve_fail)} ---")
        print("  SURFACE-FAILING vertices (B_surf > 1/3 even if P_c = 0):")
        for val, bs, v, tag, uo, Ro, Po in surf_fail:
            a, b, c, m = v
            F_v = c + m
            eta_F = (F_v - Z13) / a
            print(f"    C29={float(val):.6f} Bsurf={float(bs):.6f} | eta_F(J<=1/3)={float(eta_F):.5f} | active={tag} | v={v}")
        print("  CURVE-ONLY-FAILING vertices (B_surf <= 1/3, but C29 curve bound > 1/3):")
        for val, bs, v, tag, uo, Ro, Po in curve_fail:
            a, b, c, m = v
            F_v = c + m
            eta_F = (F_v - Z13) / a
            print(f"    C29={float(val):.6f} Bsurf={float(bs):.6f} | eta_F(J<=1/3)={float(eta_F):.5f} | active={tag} | v={v}")

    print("\n" + "=" * 80)
    print("2. EXACT HYBRID BRIDGE THRESHOLD: Dot-C3-25 (J = F - eta*alpha) + CODEX 29!!")
    print("=" * 80)
    # Test adding the single affine cut J = c + m - eta*a >= 1/3 (i.e. eta*a - c - m <= -1/3)
    # to P_411(1/3) (and P_legacy(1/3))!
    # Wait: remember at v0 = (1/7, 1/7, 1/7, 4/21), F = c + m = 1/3 ALREADY!
    # So ANY eta > 0 cuts off v0!
    # Let's scan eta from 1/100 to 1/2 and check:
    #   (A) max B_surf over all vertices of P_411(1/3) \cap {F - eta*a >= 1/3}!
    #   (B) max Codex 29 over all vertices of P_411(1/3) \cap {F - eta*a >= 1/3}!
    # Wait: REMEMBER CONVEXITY! For fixed theta, B_surf(v, u) is convex in (v, u), so if at EVERY vertex v
    # of a polytope there is a valid u_v with B_surf(v, u_v) <= 1/3, convex interpolation of u_v proves
    # B_surf <= 1/3 EVERYWHERE on the polytope!
    # Let's check exact rational values of eta!
    for cut in (False, True):
        print(f"\n--- Hybrid J = F - eta*alpha >= 1/3 + Codex 29 (cut411={cut}) ---")
        for eta in [F(1, 50), F(1, 20), F(1, 15), F(1, 12), F(1, 10), F(1, 9), F(1, 8), F(1, 7), F(1, 6), F(1, 5), F(1, 4)]:
            extra = [((eta, ZERO, -ONE, -ONE), -Z13)]
            regs = get_regions(Z13, cut411=cut, extra_cuts=extra)
            all_v = sorted({v for vs in regs.values() for v in vs})
            if not all_v:
                print(f"  eta={str(eta):5s} ({float(eta):.4f}): EMPTY POLYTOPE (J alone closes 1/3!)")
                continue
            max_bs = max((b_surf_exact(v)[0], v) for v in all_v)
            max_c29 = max((codex29_best_exponent_at_vertex(v)[0], v) for v in all_v)
            bs_tag = "PASS" if max_bs[0] <= Z13 else f"+{float(max_bs[0]-Z13):.6f}"
            c29_tag = "PASS" if max_c29[0] <= Z13 else f"+{float(max_c29[0]-Z13):.6f}"
            print(f"  eta={str(eta):5s} ({float(eta):.4f}): {len(all_v):2d} verts | max B_surf={float(max_bs[0]):.6f} [{bs_tag:10s}] | max C29={float(max_c29[0]):.6f} [{c29_tag:10s}] | worst={max_c29[1]}")

    print("\n" + "=" * 80)
    print("3. EXACT HYBRID BRIDGE: ALSO CHECK B1 - eta*a >= 1/3 AND R - eta*a >= 1/3!!")
    print("=" * 80)
    for cname, make_row in [
        ("B1 - eta*a >= 1/3 (saving on BM)", lambda e: ((e, -ONE, ZERO, -ONE), -Z13)),
        ("R - eta*a >= 1/3  (saving on sq-sieve)", lambda e: ((e - F(1, 6), F(1, 2), -F(2, 3), -F(3, 2)), -Z13)),
    ]:
        print(f"\n--- {cname} (with cut411=True) ---")
        for eta in [F(1, 20), F(1, 12), F(1, 10), F(1, 8), F(1, 6), F(1, 5)]:
            extra = [make_row(eta)]
            regs = get_regions(Z13, cut411=True, extra_cuts=extra)
            all_v = sorted({v for vs in regs.values() for v in vs})
            if not all_v:
                print(f"  eta={str(eta):5s}: EMPTY!")
                continue
            max_bs = max((b_surf_exact(v)[0], v) for v in all_v)
            max_c29 = max((codex29_best_exponent_at_vertex(v)[0], v) for v in all_v)
            print(f"  eta={str(eta):5s} ({float(eta):.4f}): {len(all_v):2d} verts | max B_surf={float(max_bs[0]):.6f} (gap {float(max_bs[0]-Z13):+.6f}) | max C29={float(max_c29[0]):.6f} (gap {float(max_c29[0]-Z13):+.6f})")

    print("\n" + "=" * 80)
    print("4. TRACK B / CODEX 26 PARAMETERS ON THE CODEX-29 FAILING ZONE")
    print("=" * 80)
    # Check Track B's parameters G, BMK^2/(X/Q^2), A^3/(X/Q^2) on every failing vertex of P_411(1/3)!
    regs411 = get_regions(Z13, cut411=True)
    all_v411 = sorted({v for vs in regs411.values() for v in vs})
    print("  Failing vertices of P_411(1/3) with Codex 26 G, BMK^2 excess, A^3 excess:")
    for v in all_v411:
        val, uo, Ro, Po, tag = codex29_best_exponent_at_vertex(v)
        if val > Z13:
            a, b, c, m = v
            q = b + c
            K = m - a
            G2 = a + (m + q) / 2 - Z13
            G3 = max(2 * a + F(2, 3) * m - Z13, F(3, 2) * (a + q / 3 + F(2, 3) * m - Z13))
            G_val = max(ZERO, min(G2, G3))
            bmk2_exc = (b + m + 2 * K) - (ONE - 2 * q)
            a3_exc = 3 * a - (ONE - 2 * q)
            bs = b_surf_exact(v)[0]
            print(f"    C29={float(val):.6f} Bsurf={float(bs):.6f} | G={float(G_val):.5f} (5/99=.0505) | BMK2_exc={float(bmk2_exc):+.5f} | A3_exc={float(a3_exc):+.5f} | v={v}")

    print("\n" + "=" * 80)
    print("5. TRACK C: REQUIRED ARITHMETIC DIVISOR BOOST Delta_D0 AT v0")
    print("=" * 80)
    # At v0 = (1/7, 1/7, 1/7, 4/21), D0 = 4/7, J = 1/3, a+b+c = 3/7.
    # For B_surf <= 1/3 (at r=0, u = 2/21), we need:
    #   min_th [ cx(th)*(2/21) + (th/2 + 1/3)*(1/3) - (th/2 + 1/6)*(4/7 + dD) ] <= 0!
    th_s, dD_s = sp.symbols("th dD", positive=True)
    E_boost = (th_s**2 + th_s + sp.Rational(1, 3)) / 2 * sp.Rational(2, 21) + (th_s / 2 + sp.Rational(1, 3)) * sp.Rational(1, 3) - (th_s / 2 + sp.Rational(1, 6)) * (sp.Rational(4, 7) + dD_s)
    dD_of_th = sp.simplify(sp.solve(E_boost, dD_s)[0])
    crit_th = [s for s in sp.solve(sp.diff(dD_of_th, th_s), th_s) if s.is_real and s > 0]
    print(f"  Required dD(th) = {dD_of_th}")
    for ct in crit_th:
        dD_min = sp.simplify(dD_of_th.subs(th_s, ct))
        print(f"  EXACT MIN REQUIRED ARITHMETIC DIVISOR BOOST at v0:")
        print(f"    th* = {ct} = {float(ct):.10f}")
        print(f"    dD_min = {dD_min} = {float(dD_min):.10f}  (relative boost dD/D0 = {float(dD_min / sp.Rational(4,7)):.4%})")


if __name__ == "__main__":
    main()
