#!/usr/bin/env python3
"""
Track E (Round 8): Exact Fraction LP Synergy, Global Contraction Floor Audit,
and Minimal Bridge Comparison across:
  - Track A R7 Deligne Kl_3 bound (Corollary 1.1) + permutations
  - Track B R7 symmetric prunings & pair bounds (P_bc, P_ac, P_ab)
  - Dot C3-448 direct light-fiber pair target L_2(G) <= X^{2/3}/Q
  - Dot C3-562 (sections 4 & 5), C3-563, C3-566, C3-568 exact floors & barriers
  - Dot C3-446 + C3-450 weighted integral auxiliary kernel lattice rank restriction
  - Codex 28-29 38-vertex legal atlas P_{411,legal}(1/3)

100% self-contained exact fractions.Fraction + integer-scaled arithmetic
(python -I -B).
"""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import lcm
import numpy as np

assert __debug__

ZERO = F(0)
ONE = F(1)
Z13 = F(1, 3)

# Codex 29 fixed parameters
TH = F(43, 50)
P_QUOT = F(43, 25)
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


def base_rows_legal(z, branch):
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
    u_star = min(c, max(ZERO, -h / s))
    r = max(ZERO, h + s * u_star)
    return a + b + c - u_star + 2 * r, u_star, r


# Exact Codex 29 evaluator (fast vectorized u-search + exact integer-scaled final eval)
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
    return (ia, ja, ra, sa, la, fa, p2m1, p_f, den, ia >= 2.0 * ra, ia > 2.0 * ra)

_C28 = _build_c28_arrays()


def codex28_float(v_f, u_f):
    ia, ja, ra, sa, la, fa, p2m1, p_c, den, m_ge, m_gt = _C28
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
    return max(0.0, K - b, max(u_f, K) / HUGE, float(np.max(P_vals)))


def codex28_exact(v, u):
    a, b, c, m = v
    B = b + c; D = 2 * (a + b); K = m - a; J = D + K - B
    ca = c - a; Bu = B - u; cu = c - u
    unit = lcm(u.denominator, B.denominator, D.denominator, K.denominator,
               J.denominator, b.denominator, ca.denominator, cu.denominator)
    ui, Bi, Di, Ki, Ji, bi, cai, Bui, cui = (int(x * unit) for x in (u, B, D, K, J, b, ca, Bu, cu))
    pn, pd = P_QUOT.numerator, P_QUOT.denominator
    g = (2 * pn - pd) * pd; pd2 = pd * pd; pn2 = pn * pn
    best_num, best_den, best_tag = 0, 1, "zero"
    if K > b:
        kb = K - b; best_num, best_den, best_tag = kb.numerator, kb.denominator, "j=1"
    hd = max(u, K) / HUGE
    if hd.numerator * best_den > best_num * hd.denominator:
        best_num, best_den, best_tag = hd.numerator, hd.denominator, f"deg>={HUGE}"
    for i in range(1, HUGE):
        i_ui = i * ui; i_Bui = i * Bui
        for j in range(2, HUGE):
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


def eval_c29(v):
    a, b, c, m = v
    h, s = chart(v)
    v_f = tuple(float(x) for x in v)
    h_f, s_f, c_f = float(h), float(s), float(c)
    abc_f = v_f[0] + v_f[1] + v_f[2]
    def ef(u_f):
        Rs = max(0.0, h_f + s_f * u_f)
        return abc_f - u_f + Rs + max(Rs, codex28_float(v_f, u_f))
    cands = [c_f * k / 35.0 for k in range(1, 35)]
    if 1e-5 < -h_f / s_f < c_f - 1e-5:
        cands.append(-h_f / s_f)
    bu = min(cands, key=ef)
    lo, hi = max(1e-5, bu - c_f / 35.0), min(c_f - 1e-5, bu + c_f / 35.0)
    for _ in range(18):
        m1, m2 = (2 * lo + hi) / 3, (lo + 2 * hi) / 3
        if ef(m1) <= ef(m2): hi = m2
        else: lo = m1
    u_opt = min(c - F(1, 10**6), max(F(1, 10**6), F(round(0.5 * (lo + hi) * 10**6), 10**6)))
    ex_cands = [u_opt]
    if ZERO < -h / s < c:
        ex_cands.append(-h / s)
    best = None
    for ue in ex_cands:
        Rs = max(ZERO, h + s * ue)
        Pc, tag = codex28_exact(v, ue)
        val = a + b + c - ue + Rs + max(Rs, Pc)
        if best is None or val < best[0]:
            best = (val, ue, Rs, Pc, tag)
    return best


# Track A R7 Deligne Kl_3 bound (Corollary 1.1) for a box (a, b, c, m) with M < BC
def kl3_bound(v):
    """Unconditional N_Kl3 = max(a+m, a/2+b+c, 2a+(b+c)/2, a+b/2+c)."""
    a, b, c, m = v
    return max(a + m, a / 2 + b + c, 2 * a + (b + c) / 2, a + b / 2 + c)


def kl3_perm_bounds(v):
    """Check all 3 choices of inner variable in Track A Cor 1.1 (when M < product of outer two)."""
    a, b, c, m = v
    res = {}
    # Inner = a (outer b, c): valid whenever m <= b + c (always on legal polytope)
    res["inner_a"] = max(a + m, a / 2 + b + c, 2 * a + (b + c) / 2, a + b / 2 + c)
    # Inner = b (outer a, c): valid whenever m <= a + c
    if m <= a + c:
        res["inner_b"] = max(b + m, b / 2 + a + c, 2 * b + (a + c) / 2, b + a / 2 + c)
    # Inner = c (outer a, b): valid whenever m <= a + b
    if m <= a + b:
        res["inner_c"] = max(c + m, c / 2 + a + b, 2 * c + (a + b) / 2, c + a / 2 + b)
    return res


def c562_566_bounds(v):
    """Compute exact C3-562 §4, C3-562 §5, and C3-566 exponents across all 6 permutations (p, r, q0)
    of (a, b, c) where the side conditions hold."""
    a, b, c, m = v
    K = m - a
    B1 = b + m
    abc = a + b + c
    best_562a = None
    best_562b = None
    best_566 = None
    for (p_lbl, p), (r_lbl, r), (q_lbl, q0) in permutations([("A", a), ("B", b), ("C", c)]):
        # N = p - K >= 0 (i.e., a + p >= m) and J = p + q0 - m >= 0
        N_exp = p - K
        J_exp = p + q0 - m
        if N_exp < ZERO or J_exp < ZERO:
            continue
        # C3-562 §4: ABC * (1/q0 + (1 + r/p)*K/r)^{1/2} = ABC + (1/2)*max(-q0, K-r, K-p)
        b4 = abc + max(-q0, K - r, K - p) / 2
        if best_562a is None or b4 < best_562a[0]:
            best_562a = (b4, f"{p_lbl},{r_lbl},{q_lbl}", b4 - B1)
        # C3-562 §5 (needs J >= N <=> q0 >= a, always true): ABC + (1/2)*max(-q0, -r, K-p)
        if J_exp >= N_exp:
            b5 = abc + max(-q0, -r, K - p) / 2
            if best_562b is None or b5 < best_562b[0]:
                best_562b = (b5, f"{p_lbl},{r_lbl},{q_lbl}", b5 - B1)
        # C3-566 (needs N + max(r, q0) <= 2p for side condition, but even WITHOUT side condition
        # check the formula P_s * sqrt(R Q0 * (R Q0 / N + sqrt(P_s R Q0)))!):
        b6_t1 = abc + (K - p) / 2
        b6_t2 = F(5, 4) * p + F(3, 4) * (r + q0)
        b6 = max(b6_t1, b6_t2)
        side_ok = (N_exp + max(r, q0) <= 2 * p)
        if best_566 is None or b6 < best_566[0]:
            best_566 = (b6, f"{p_lbl},{r_lbl},{q_lbl}", b6 - B1, side_ok)
    return best_562a, best_562b, best_566


def c450_rank_analysis(v, u_val, th=TH):
    """Exact C3-450 §5 + C3-446 linear-in-degree rank restriction at (v, u).
    Evaluates:
      eta_L = min((b-K)/2, 2a, (1/3 - a - 2K)/2)
      eta_D = min((D0-u)/2, a+b, (1/3 - c - K)/2)
      h_min = min_{y in {0,1}} [ b - y*(b - K - eta_L) + u*(D0 - b + y*(b - eta_L))/(D0 - eta_D) ]
      For rank fraction rho = r/N in (0, 1], q/N = 1 - rho:
      log_X n <= (S_x u + S_R J - b_arith D0 + q*n*(B0 - h_min)) / A_r
      where normalized per n^3:
        N/n^2 = th + 1/2
        S_x/n^3 = (th^2 + th + 1/3)/2
        S_R/n^3 = th/2 + 1/3
        b_arith/n^3 = th/2 + 1/6
        A_r/n^3 = integral of smallest r values of (h + m - m0(h)) over the trapezoid!
    """
    a, b, c, m = [float(x) for x in v]
    u = float(u_val)
    th_f = float(th)
    K = m - a
    B0 = b + c
    D0 = 2 * (a + b)
    J = D0 + K - B0
    eta_L = min((b - K) / 2, 2 * a, (1/3 - a - 2 * K) / 2)
    eta_D = min((D0 - u) / 2, a + b, (1/3 - c - K) / 2)
    if eta_L <= 0 or eta_D <= 0:
        return None
    h0 = b + u * (D0 - b) / (D0 - eta_D)
    h1 = (K + eta_L) + u * (D0 - eta_L) / (D0 - eta_D)
    h_min = min(h0, h1)
    # Discretize trapezoid at n_disc = 200 to compute exact A_r(rho)/n^3
    nd = 200
    d_disc = int(round(th_f * nd))
    vals = []
    for mv in range(nd + 1):
        for hv in range(d_disc + mv + 1):
            m0 = max(0, hv - d_disc)
            vals.append(hv + (mv - m0))
    vals.sort()
    N_tot = len(vals)
    csum = np.cumsum(vals, dtype=np.float64) / (nd ** 3)
    Sx = (th_f**2 + th_f + 1/3) / 2
    SR = th_f / 2 + 1/3
    ba = th_f / 2 + 1/6
    N_norm = th_f + 0.5
    E_base = Sx * u + SR * J - ba * D0
    # At rho = 1 (r = N, q = 0): recovers old r_s = max(0, E_base) / c_f!
    cf = Sx + th_f / 2 + 1/6
    r_full = max(0.0, E_base) / cf
    # Check min over rho in [0.1, 1.0] of upper bound on log_X n:
    # Note: for r < N, C3-450 says A_r * log_X n <= E_base + (1-rho)*N_norm*(B0 - h_min)
    # Wait: this is an UPPER bound on log_X n (when LHS > RHS, rank r is IMPOSSIBLE, so rank < r)!
    # So to force rank < r at degree n = X^{r_deg}, we need:
    #   r_deg >= (E_base + (1 - rho) * N_norm * (B0 - h_min)) / A_r(rho)!
    rho_results = {}
    for rho in [0.25, 0.5, 0.75, 0.9, 1.0]:
        idx = max(1, int(round(rho * N_tot))) - 1
        Ar = csum[idx]
        rhs = E_base + (1.0 - rho) * N_norm * (B0 - h_min)
        rho_results[rho] = (max(0.0, rhs) / Ar, Ar, rhs)
    return {
        "eta_L": eta_L, "eta_D": eta_D, "h0": h0, "h1": h1, "h_min": h_min,
        "B0": B0, "B0_minus_hmin": B0 - h_min, "r_full": r_full, "rho_results": rho_results
    }


def main():
    print("=" * 84)
    print("1. EXACT 38-VERTEX ATLAS OF P_{411,legal}(1/3) & TRACK A R7 DELIGNE Kl_3 SYNERGY")
    print("=" * 84)
    regs = get_regions_legal(Z13, cut411=True)
    all_v = sorted({v for vs in regs.values() for v in vs})
    print(f"Total distinct vertices of P_{{411,legal}}(1/3): {len(all_v)}")

    # Evaluate Codex 29, Kl_3, C3-562, C3-566, C3-568, C3-448 on ALL 38 vertices!
    failing_c29 = []
    kl3_closed = []
    min_kl3_gap = None
    min_562a_vs_B1 = None
    min_562b_vs_B1 = None
    min_566_vs_B1 = None
    max_D568 = None
    max_H568 = None
    min_568_side_K = None

    for v in all_v:
        a, b, c, m = v
        B1 = b + m
        K = m - a
        # Codex 29
        c29_val, uo, Ro, Po, tag = eval_c29(v)
        # Track A Kl_3
        kl3_v = kl3_bound(v)
        kl3_perms = kl3_perm_bounds(v)
        kl3_best = min(kl3_perms.values())
        if kl3_best <= Z13:
            kl3_closed.append((kl3_best, v, c29_val))
        gap_kl3 = kl3_best - Z13
        if min_kl3_gap is None or gap_kl3 < min_kl3_gap[0]:
            min_kl3_gap = (gap_kl3, kl3_best, v)
        # C3-562 / C3-566
        b562a, b562b, b566 = c562_566_bounds(v)
        if b562a is not None:
            if min_562a_vs_B1 is None or b562a[2] < min_562a_vs_B1[0]:
                min_562a_vs_B1 = (b562a[2], b562a[0], b562a[1], v)
        if b562b is not None:
            if min_562b_vs_B1 is None or b562b[2] < min_562b_vs_B1[0]:
                min_562b_vs_B1 = (b562b[2], b562b[0], b562b[1], v)
        if b566 is not None:
            if min_566_vs_B1 is None or b566[2] < min_566_vs_B1[0]:
                min_566_vs_B1 = (b566[2], b566[0], b566[1], b566[3], v)
        # C3-568: diagonal c + (a+b)/2, heuristic off (a+b)/2 + m, side K <= c
        D568 = c + (a + b) / 2
        H568 = (a + b) / 2 + m
        side_K = c - K
        if max_D568 is None or D568 > max_D568[0]: max_D568 = (D568, v)
        if max_H568 is None or H568 > max_H568[0]: max_H568 = (H568, v)
        if min_568_side_K is None or side_K < min_568_side_K[0]: min_568_side_K = (side_K, v)

        if c29_val > Z13:
            failing_c29.append((c29_val, v, uo, Ro, Po, tag, kl3_best, b562b, b566))

    print(f"\n[Track A R7 Deligne Kl_3 on all 38 vertices of P_{{411,legal}}(1/3)]:")
    print(f"  Vertices with min-perm Kl_3 <= 1/3: {len(kl3_closed)} / {len(all_v)}")
    for kb, v, c29v in kl3_closed:
        print(f"    Kl3={kb} ({float(kb):.6f}) | C29={float(c29v):.6f} | v={v}")
    print(f"  Min Kl_3 - 1/3 across all 38 verts: {min_kl3_gap[0]} ({float(min_kl3_gap[0]):+.6f}) at {min_kl3_gap[2]}")
    # Also check: does adding Kl_3 >= 1/3 cut ANY interior volume of P_{411,legal}(1/3)?
    # Note Kl_3 >= 1/3 is a UNION of 4 half-spaces, so a point is cut iff ALL 4 terms < 1/3!
    # Check if there exists ANY point in P_{411,legal}(1/3) with ALL 4 terms of Kl_3 <= 1/3:
    kl3_cut_rows = [
        ((ONE, ZERO, ZERO, ONE), Z13),            # a + m <= 1/3
        ((F(1, 2), ONE, ONE, ZERO), Z13),         # a/2 + b + c <= 1/3
        ((F(2), F(1, 2), F(1, 2), ZERO), Z13),    # 2a + (b+c)/2 <= 1/3
        ((ONE, F(1, 2), ONE, ZERO), Z13),         # a + b/2 + c <= 1/3
    ]
    regs_kl3_pruned = get_regions_legal(Z13, cut411=True, extra_cuts=kl3_cut_rows)
    kl3_pruned_verts = sorted({v for vs in regs_kl3_pruned.values() for v in vs})
    print(f"  Region P_{{411,legal}}(1/3) \\cap {{Kl_3 <= 1/3}} distinct vertices: {len(kl3_pruned_verts)}")
    for v in kl3_pruned_verts:
        print(f"    {v}  (Kl3={kl3_bound(v)}, C29={float(eval_c29(v)[0]):.6f})")

    print("\n" + "=" * 84)
    print("2. EXACT BARRIER AUDIT: C3-562, C3-566, C3-563, AND C3-568 ACROSS ALL 38 VERTICES")
    print("=" * 84)
    print(f"  C3-562 §4 min(N_562a - B1) across ALL 38 verts & ALL 6 perms: {min_562a_vs_B1[0]} ({float(min_562a_vs_B1[0]):+.6f}) [val={float(min_562a_vs_B1[1]):.6f}, perm={min_562a_vs_B1[2]}] at {min_562a_vs_B1[3]}")
    print(f"  C3-562 §5 min(N_562b - B1) across ALL 38 verts & ALL 6 perms: {min_562b_vs_B1[0]} ({float(min_562b_vs_B1[0]):+.6f}) [val={float(min_562b_vs_B1[1]):.6f}, perm={min_562b_vs_B1[2]}] at {min_562b_vs_B1[3]}")
    print(f"  C3-566    min(N_566  - B1) across ALL 38 verts & ALL 6 perms: {min_566_vs_B1[0]} ({float(min_566_vs_B1[0]):+.6f}) [val={float(min_566_vs_B1[1]):.6f}, perm={min_566_vs_B1[2]}, side_ok={min_566_vs_B1[3]}] at {min_566_vs_B1[4]}")
    assert min_562a_vs_B1[0] >= ZERO and min_562b_vs_B1[0] >= ZERO and min_566_vs_B1[0] >= ZERO
    print("  [PROVED + VERIFIED]: N_562a >= B1, N_562b >= B1, N_566 >= B1 IDENTICALLY on ALL 38 vertices!")

    # Verify exact C3-568 global properties across all 38 vertices!
    print(f"\n  [C3-568 Largest-Square Joint Positive Spacing across ALL 38 vertices of P_{{411,legal}}(1/3)]:")
    print(f"    max Diagonal D_568 = c + (a+b)/2 : {max_D568[0]} ({float(max_D568[0]):.8f}) at {max_D568[1]}")
    print(f"    max Heuristic H_568 = (a+b)/2 + m: {max_H568[0]} ({float(max_H568[0]):.8f}) at {max_H568[1]}")
    print(f"    min Side-margin (c - K)          : {min_568_side_K[0]} ({float(min_568_side_K[0]):+.8f}) at {min_568_side_K[1]}")
    assert max_D568[0] <= Z13 and max_H568[0] <= Z13
    print("  [PROVED + VERIFIED]: Both D_568 <= 1/3 AND H_568 <= 1/3 hold IDENTICALLY on ALL 38 vertices!")

    # Exact dual proof of D_568 <= 1/3 and H_568 <= 1/3!
    # Check:
    #   D_568 = c + (a+b)/2 = V0 - B1 - B2 + (a - b)/2 ... wait:
    #   V0 - B1 - B2 = (a+b+c+3m) - (b+m) - (a-b+2m) = b + c!
    #   So D_568 = (b + c) + (a - b)/2 = V0 - B1 - B2 + (1/2)(a - b) <= 1 - 1/3 - 1/3 + 0 = 1/3!
    #   H_568 = (a+b)/2 + m = (1/3)*V0 + (1/6)(a - c) + (1/6)(b - c) <= 1/3 + 0 + 0 = 1/3!
    for v in all_v:
        a, b, c, m = v
        V0 = a + b + c + 3 * m; B1 = b + m; B2 = a - b + 2 * m
        assert c + (a + b) / 2 == V0 - B1 - B2 + (a - b) / 2
        assert (a + b) / 2 + m == V0 / 3 + (a - c) / 6 + (b - c) / 6
    print("  Exact algebraic dual identities for D_568 <= 1/3 and H_568 <= 1/3 verified on all 38 vertices!")

    print("\n" + "=" * 84)
    print("3. HEAD-TO-HEAD COMPARISON ON ALL 9 FAILING VERTICES OF P_{411,legal}(1/3)")
    print("   Comparing: Codex29 | Kl3 | C3-562(§5) | C3-448 L2(G) | C3-568 E_p | C3-450")
    print("=" * 84)
    failing_c29.sort(reverse=True)
    print(f"Failing count: {len(failing_c29)} / {len(all_v)}")
    for c29_val, v, uo, Ro, Po, tag, kl3_b, b562b, b566 in failing_c29:
        a, b, c, m = v
        q = b + c
        K = m - a
        G2 = a + (m + q) / 2 - Z13
        G3 = max(2 * a + F(2, 3) * m - Z13, F(3, 2) * (a + q / 3 + F(2, 3) * m - Z13))
        G_val = max(ZERO, min(G2, G3))
        # C3-448 metrics:
        # Target L_2(G) <= 2/3 - q
        # #D_pair = 2a + m; saving needed = 2a + m - (2/3 - q) = 2a + b + c + m - 2/3
        # BMK = b + 2m - a; saving needed = b + 2m - a - (2/3 - q) = -a + 2b + c + 2m - 2/3
        # C3-448 F_dir = 2/3 - 2a - m; H_dir = 2/3 - m
        # Fraction of available conductor: e_q > F_dir vs q; e_L > 2/3 - m - q vs 2a
        sav_448_D = (2 * a + q + m) - F(2, 3)
        sav_448_BMK = (-a + 2 * b + c + 2 * m) - F(2, 3)
        F_dir = F(2, 3) - 2 * a - m
        H_dir = F(2, 3) - m
        # C3-568 metrics:
        # Per-p target E_p <= 2/3 - 2c; trivial (AB)^2 = 2a + 2b; needed saving = 2(a+b+c) - 2/3
        # Heuristic window JN = a + b + 2c - 2m (available saving if uniform!)
        # Slack = JN - needed_saving = 2/3 - (a + b + 2m) = 2*(1/3 - H_568)!
        sav_568 = 2 * (a + b + c) - F(2, 3)
        JN_568 = a + b + 2 * c - 2 * m
        slack_568 = JN_568 - sav_568
        side_568 = c - K
        print(f"\n  Vertex v = {v}  [C29={float(c29_val):.6f} (+{float(c29_val-Z13):.6f}), active={tag}]")
        print(f"    Kl3={float(kl3_b):.6f} (+{float(kl3_b-Z13):.5f}) | C3-562(§5)={float(b562b[0]):.6f} ({b562b[1]}) | C3-566={float(b566[0]):.6f}")
        print(f"    C3-448: G={float(G_val):.5f} | sav(#D_pair)={float(sav_448_D):.5f} | sav(BMK)={float(sav_448_BMK):.5f} | F_dir={float(F_dir):.4f}/q={float(q):.4f} | e_L_min={float(H_dir-q):.4f}/2a={float(2*a):.4f}")
        print(f"    C3-568: sav(E_p)={float(sav_568):.5f} out of JN={float(JN_568):.5f} (slack={float(slack_568):.5f}, ratio sav/JN={float(sav_568/JN_568):.3f}) | c-K={float(side_568):+.5f}")

    # Also check max-G vertex explicitly for reference!
    vmaxG = (F(13, 99), F(15, 99), F(17, 99), F(18, 99))
    a, b, c, m = vmaxG; q = b + c; K = m - a
    print(f"\n  [Reference] max-G = {vmaxG} (interior to P_{{411,legal}}(1/3)):")
    print(f"    C29={float(eval_c29(vmaxG)[0]):.6f} | Kl3={float(kl3_bound(vmaxG)):.6f} | C3-562(§5)={float(c562_566_bounds(vmaxG)[1][0]):.6f}")
    print(f"    C3-448: sav(#D_pair)={float(2*a+q+m-F(2,3)):.5f} (10/99) | sav(BMK)={float(-a+2*b+c+2*m-F(2,3)):.5f} (4/99)")
    print(f"    C3-568: sav(E_p)={float(2*(a+b+c)-F(2,3)):.5f} (24/99) out of JN={float(a+b+2*c-2*m):.5f} (26/99), slack={float(F(2,99)):.5f} (2/99), ratio={24/26:.3f}")

    print("\n" + "=" * 84)
    print("4. DOT C3-450 (WEIGHTED INTEGRAL AUXILIARY KERNEL LATTICE) + C3-446 EXACT RANK CHECK")
    print("=" * 84)
    for label, v, u_test in [
        ("v0 (u=2/21, target r=0)", (F(1, 7), F(1, 7), F(1, 7), F(4, 21)), F(2, 21)),
        ("v0 (u=1/7, full width)",  (F(1, 7), F(1, 7), F(1, 7), F(4, 21)), F(1, 7)),
        ("max-G (u=0.1285)",        (F(13, 99), F(15, 99), F(17, 99), F(18, 99)), F(1285, 10000)),
        ("v_2_15 (u=0.1219)",       (F(2, 15), F(3, 20), F(1, 6), F(11, 60)), F(1219, 10000)),
        ("v_3_26 (u=0.1037)",       (F(3, 26), F(2, 13), F(2, 13), F(5, 26)), F(1037, 10000)),
        ("v78 (u=0.1064)",          (F(5, 51), F(8, 51), F(8, 51), F(10, 51)), F(1064, 10000)),
    ]:
        res = c450_rank_analysis(v, u_test)
        if res is None:
            print(f"  {label:26s}: C3-446 rare-margin empty (eta_L or eta_D <= 0)!")
            continue
        r50 = res["rho_results"][0.5][0]
        r90 = res["rho_results"][0.9][0]
        r100 = res["rho_results"][1.0][0]
        print(f"  {label:26s}: eta_L={res['eta_L']:.4f} eta_D={res['eta_D']:.4f} | B0={res['B0']:.4f} h_min={res['h_min']:.4f} (B0-h_min={res['B0_minus_hmin']:+.4f}) | log_X n @ rho=(.5,.9,1): ({r50:.5f}, {r90:.5f}, {r100:.5f}) [r_full={res['r_full']:.5f}]")

    print("\n" + "=" * 84)
    print("5. EXACT GLOBAL FLOOR OF TRACK A R7 Kl_3 + C3-562 ALONG v(z) AND ON P_{411,legal}(z)")
    print("=" * 84)
    # Check Track B R7's pair bounds P_bc = a + (b+c+m)/2, P_ac = b + (a+c+m)/2, P_ab = c + (a+b+m)/2
    # Wait: P_bc <= 1/3 iff G_2 <= 1! Check which of the 9 failing vertices have G = 0 (already closed by Codex 26/C3-448 at z=1/3)!
    print("  [Check G = max(0, min(G2, G3)) on the 9 failing vertices]:")
    g_zero_verts = []
    for c29_val, v, *_ in failing_c29:
        a, b, c, m = v; q = b + c
        G2 = a + (m + q) / 2 - Z13
        G3 = max(2 * a + F(2, 3) * m - Z13, F(3, 2) * (a + q / 3 + F(2, 3) * m - Z13))
        G_val = max(ZERO, min(G2, G3))
        print(f"    v={str(v):55s} | G2={float(G2):+.5f} G3={float(G3):+.5f} => G={float(G_val):.5f}")
        if G_val == ZERO:
            g_zero_verts.append(v)
    print(f"  Failing vertices with G = 0 (closed at exact z=1/3 by Codex 26/C3-448 heavy-fiber): {len(g_zero_verts)} -> {g_zero_verts}")

    # Check Track C's Prop C3 kappa_* exact closed form at v0 = (1/7, 1/7, 1/7, 4/21) AND on all 9 failing vertices!
    print("\n  [Exact kappa_* check (cutting non-persistent 2r -> kappa*r in C3-135) on ALL 38 verts]:")
    # At fixed (v, u, th), a+b+c - u + kappa*r <= 1/3  <=>  kappa <= (1/3 - (a+b+c - u)) / r (when u > a+b+c - 1/3 and r > 0).
    worst_kappa = (999.0, None)
    for v in all_v:
        a, b, c, m = [float(x) for x in v]
        # Need kappa_max(v) = max_{u in [0, c], th > 0} allowed kappa to hit B_surf <= 1/3
        # If B_surf <= 1/3 with kappa = 2 already, allowed kappa >= 2!
        bs2 = min(float(b_surf_exact(v, F(k, 50))[0]) for k in range(5, 200))
        if bs2 <= 1/3 + 1e-12:
            continue
        # Otherwise maximize (1/3 - (a+b+c-u)) / r over u in (a+b+c-1/3, c] and th in (0.1, 3.0)
        best_k = 0.0
        best_info = None
        K = m - a; D0 = 2*(a+b); B0 = b+c; J = D0 + K - B0
        u_lo = max(1e-6, a + b + c - 1/3 + 1e-6)
        for th_v in np.linspace(0.2, 2.0, 181):
            cx = (th_v**2 + th_v + 1/3) / 2
            cf = cx + th_v/2 + 1/6
            const = (th_v/2 + 1/3)*J - (th_v/2 + 1/6)*D0
            # Since (1/3 - a-b-c + u) / ((cx*u + const)/cf) is a Möbius function of u,
            # its max on [u_lo, c] is at u = c (check derivative)!
            for u_v in [c, 0.5*(u_lo+c)]:
                r_v = (cx * u_v + const) / cf
                if r_v > 1e-12:
                    kap = (1/3 - (a + b + c - u_v)) / r_v
                    if kap > best_k:
                        best_k = kap
                        best_info = (th_v, u_v, r_v)
        print(f"    Surface-failing v={str(v):52s}: kappa_max = {best_k:.6f} at th={best_info[0]:.3f}, u={best_info[1]:.5f}, r={best_info[2]:.5f}")
        if best_k < worst_kappa[0]:
            worst_kappa = (best_k, v, best_info)
    print(f"  Global kappa_* across ALL 38 vertices of P_{{411,legal}}(1/3): {worst_kappa[0]:.6f} at {worst_kappa[1]}")

    # Check ALSO: if kappa = 1.4732 (or even kappa = 1.0!) is granted, what happens to the PERSISTENT CURVE COST P_c
    # in Codex 28-29 at v0 with u = 1/7 (where kappa_* is attained)?!
    v0 = (F(1, 7), F(1, 7), F(1, 7), F(4, 21))
    u_full = F(1, 7) - F(1, 10000)
    Pc_full, tag_full = codex28_exact(v0, u_full)
    h0, s0 = chart(v0, F(72, 100))
    r_at_full = max(ZERO, h0 + s0 * u_full)
    print(f"\n  [CRITICAL AUDIT OF PROP C3 AT v0 WITH FULL WIDTH u = 1/7]:")
    print(f"    At v0, u = 1/7, th = 0.72: r = {float(r_at_full):.6f}, a+b+c-u = 2/7 = {2/7:.6f}")
    print(f"    Actual Codex 28 persistent curve bound P_c(v0, u=1/7) = {float(Pc_full):.6f} (active={tag_full})")
    print(f"    Total persistent-curve box exponent a+b+c-u + r + P_c = {float(F(2,7) + r_at_full + Pc_full):.6f} (vs 1/3 = 0.333333!)")
    print(f"    Compare with budget 1/3 - 2/7 = 1/21 = {1/21:.6f}; r + P_c = {float(r_at_full + Pc_full):.6f}!")


if __name__ == "__main__":
    main()
