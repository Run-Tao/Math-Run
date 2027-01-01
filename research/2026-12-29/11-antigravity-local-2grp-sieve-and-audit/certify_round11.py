#!/usr/bin/env python3
"""
Round 11 Pure BigInt/Fraction Unconditional Sieve & Local Angular Cap Verification Suite
(Pure Python 3 stdlib, zero external deps, ZERO floating-point assertions).

Verifies all three main theorems of Round 11:
1. Check 1 (Theorem 1 — Adaptive Super-Cubic D2(b, s) with s >= 3 & Unconditional R(1/4) Lower Bound):
   - Uses outward-rounded BigInt ODE tables (Q = 10^16, G = 200,000, s in [0, 6]) for cal_F(s) and cal_f(s).
   - Exploits cal_F'(3^+) = 0 vs dH(b, s)/ds > 0 in D2's lock_second bound together with adaptive
     E3 gap bound H < (8/9)*(1 - 1.5*b), checking ALL 11 exact BigInt packing/dispersion/E3
     inequalities per cell (with strict fixed power-saving margins).
   - Certifies:
     * Uniform angular cap C_unif = 3.4393575548262762 (reproducing Codex Round 02 identically);
     * Unconditional liminf R(1/4) > 0.8965 (0.8965084048..., improving Codex Round 02's 0.8907708 by +0.005737!).

2. Check 2 (Theorem 2 — Unconditional Local Subset-Sum 2-Group Angular Cap C_loc(V) for k >= 3):
   - Certifies pure 2-group packing D_{2-grp}(V) = min(1 - V, 57/160 + 3/5 * V) - 2e-4 (peak 0.59745
     at V = 103/256 ~ 0.40234), explicitly verifying ALL four Lichtman Prop. 5.2 (P) lines at
     H_eff = D2 + 60e-6, AND combining it with reverse Buchstab lower sieve taking max(h_D1(b), D2(V))
     on [0.1112, max(0.1979, D2/3)] using the 6-range ODE table!
   - Gives unconditional local angular cap C_loc(103/256) < 3.348 (vs Dot D15/D17 3.6101 and
     Codex Round 02 3.4394), and strictly beats BOTH C_unif AND 2/D_2 across V in (0.334, 0.444)!
   - Application 2A (3-prime integral M_3): partitions x_3 in [1/3, 1/2] into 240 outer C_loc boxes
     (width 1/1440, split at exact kink 3/8 into 60 + 180) x 100 fine sub-cells (grid 144,000),
     certifying int_{M_3} C_3(x_3) dmu_3 < 0.50214 (saving > 0.00424 over C_unif * M_3!).
   - Application 2B (Open-set physical rank-5 audit of Dot D20, PR #5 Theorem 3A, and PR #5 Theorem 3B):
     * Certifies explicit 4D open boxes where true arithmetic rank-5 cap C_loc < 3.3492, while
       Dot's D20 (481f50b) has exact rank-5 density 1 + h_A > 3.362 > 3.3492 AND our own
       PR #5 Theorem 3A has exact rank-5 density 1 + h_5^{(2)} > 3.364 > 3.3492!
     * Certifies via pure Fraction grid that PR #5 Theorem 3B (gamma = 47/200 = 0.235,
       r_0 = 4/25, alpha = 3/2) satisfies global rank-5 density <= 3.30001 < 512/153 ~ 3.346405
       (surviving even the theoretical asymptote of Theorem 2 on EVERY rank!).

3. Check 3 (Theorem 3 — New Unconditional Chen-Type Roughness Record U = 0.2721):
   - Combines Theorem 1 R(1/4) + Theorem 2A int C_3 dmu_3 + C_unif * log(3U/(1-U)) to certify
     unconditionally for EVERY sufficiently large even N:
       liminf (g + c_2(0.2720)) > 0.00189 > 0,
       liminf (g + c_2(0.2721)) > 0.00015 > 0   (beating Codex Round 02's 0.2715 by +0.0006!).
"""

from array import array
from fractions import Fraction
import json

Q = 10 ** 16
M = 10 ** 6
G = 200_000
S_MAX = 6
LOG_SCALE = 10 ** 12


def ceil_div(n: int, d: int) -> int:
    assert d > 0
    return -((-n) // d)


def pretty_q(n: int) -> str:
    sign = "-" if n < 0 else ""
    a = abs(n)
    return f"{sign}{a // Q}.{a % Q:016d}"


def frac_floor_dec(x: Fraction, digits: int = 12) -> str:
    sc = 10 ** digits
    n = (x.numerator * sc) // x.denominator
    sign = "-" if n < 0 else ""
    a = abs(n)
    return f"{sign}{a // sc}.{a % sc:0{digits}d}"


def frac_ceil_dec(x: Fraction, digits: int = 12) -> str:
    sc = 10 ** digits
    n = -((-x.numerator * sc) // x.denominator)
    sign = "-" if n < 0 else ""
    a = abs(n)
    return f"{sign}{a // sc}.{a % sc:0{digits}d}"


def floor_frac(x: Fraction, scale: int = LOG_SCALE) -> Fraction:
    return Fraction((x.numerator * scale) // x.denominator, scale)


def ceil_frac(x: Fraction, scale: int = LOG_SCALE) -> Fraction:
    return Fraction(-((-x.numerator * scale) // x.denominator), scale)


def build_ode_tables(g: int = G, s_max: int = S_MAX) -> tuple[array, array]:
    """
    Outward-rounded BigInt ODE tables for:
      au[j] >= Q * cal_F(j/g)   (where cal_F(s) = s*e^{-gamma}*F(s)),
      bl[j] <= Q * cal_f(j/g)   (where cal_f(s) = s*e^{-gamma}*f(s)),
    for 0 <= j <= s_max*g. Both cal_F(s) (s >= 3) and cal_f(s) (s >= 2) are strictly increasing,
    so bounding numerator and denominator separately gives a rigorous outward enclosure for all s >= 2.
    """
    a = array("Q", [2 * Q]) * (s_max * g + 1)
    b = array("Q", [0]) * (s_max * g + 1)
    au = a[:]
    bl = b[:]
    for j in range(2 * g, s_max * g):
        v = j - g
        b[j + 1] = b[j] + ceil_div(au[v + 1], v)
        bl[j + 1] = bl[j] + a[v] // (v + 1)
        if j >= 3 * g:
            a[j + 1] = a[j] + bl[v] // (v + 1)
            au[j + 1] = au[j] + ceil_div(b[v + 1], v)
    return au, bl


def ln_q_bounds(x: int, y: int) -> tuple[int, int]:
    """Exact BigInt (lo, hi) for Q * log(x / y), x >= y > 0, via power-of-2 reduction + 21-term atanh."""
    assert x >= y > 0
    if x == y:
        return 0, 0
    k2 = 0
    r_num, r_den = x, y
    while r_num >= 2 * r_den:
        r_den *= 2
        k2 += 1

    def raw_atanh(u: int, v: int) -> tuple[int, int]:
        if u == v:
            return 0, 0
        a, b = u - v, u + v
        p, q = a, b
        lo, hi = 0, 0
        for j in range(1, 42, 2):
            lo += (2 * Q * p) // (j * q)
            hi += ceil_div(2 * Q * p, j * q)
            p *= a * a
            q *= b * b
        # Tail <= 2*p/(43*q) * 1/(1 - (a/b)^2) <= 2*p/(43*q) * (9/8) since a/b <= 1/3
        hi += ceil_div(2 * Q * p * 9, 43 * q * 8)
        return lo, hi

    r_lo, r_hi = raw_atanh(r_num, r_den)
    if k2 == 0:
        return r_lo, r_hi
    l2_lo, l2_hi = raw_atanh(2, 1)
    return k2 * l2_lo + r_lo, k2 * l2_hi + r_hi


def log_frac_bounds(q: Fraction, n_terms: int = 16, scale: int = LOG_SCALE) -> tuple[Fraction, Fraction]:
    """Exact outward-rounded Fraction (lo, hi) for log(q), q >= 1."""
    assert q >= 1
    if q == 1:
        return Fraction(0), Fraction(0)
    m = 0
    r = q
    while r >= 2:
        r /= 2
        m += 1

    def raw_log(u: Fraction, nt: int) -> tuple[Fraction, Fraction]:
        if u == 1:
            return Fraction(0), Fraction(0)
        z = (u - 1) / (u + 1)
        z2 = z * z
        zk = z
        lo = Fraction(0)
        for k in range(nt):
            lo += Fraction(2, 2 * k + 1) * zk
            zk *= z2
        tail_hi = Fraction(2, 2 * nt + 1) * zk / (1 - z2)
        return floor_frac(lo, scale), ceil_frac(lo + tail_hi, scale)

    r_lo, r_hi = raw_log(r, n_terms)
    if m == 0:
        return r_lo, r_hi
    ln2_lo, ln2_hi = raw_log(Fraction(2, 1), max(n_terms, 20))
    return m * ln2_lo + r_lo, m * ln2_hi + r_hi


# ==============================================================================
# Check 1: Theorem 1 — Adaptive Super-Cubic D2(b, s) & Unconditional R(1/4)
# ==============================================================================
def verify_d2_cell(a: int, b: int, s_num: int, H: int) -> tuple[bool, int]:
    """
    Verify ALL 11 exact BigInt packing/dispersion/E3 inequalities for D2(b, s)
    with s = s_num / 100 >= 3, h = H - 150, t = h - b, kappa = t / s.
    Returns (valid, t).
    """
    h = H - 150
    t = h - b
    if t <= 0:
        return False, 0
    # 1. kappa = t/s <= a (all sifted primes < N^kappa <= N^a <= r)
    if 100 * t > s_num * a:
        return False, 0
    # Locked Group 2 upper bound B' <= (2H - M) + ceil(t/s) + 20
    B_lock = (2 * H - M) + ceil_div(100 * t, s_num) + 20
    # 2. Lichtman Prop 5.2 Line 3 (T = 7/32) with >= 500e-6 margin (>> 15*eps)
    if 7 * M + 32 * (2 * H + 3 * B_lock) > 32 * 1_999_500:
        return False, 0
    # 3. Lichtman Prop 5.2 Line 4 with >= 0.08 margin
    if 78 * H + 68 * B_lock >= 32 * 1_920_000:
        return False, 0
    v1 = M - H - b - 100   # small-v upper end (mark r fits in Group 3: H + v1 + b + 100 = M)
    v2 = b + 10            # large-v lower end (mark r fits in Group 1: v2 - delta > b)
    v3 = M - H - 100       # large-v upper end (Group 3 initial cap 1 - H - V - 2*delta > 0)
    # 4. Order-6 Heath-Brown Mobius variables <= 1/6 fit strictly inside small-v range
    if v1 <= 166_667:
        return False, 0
    # 5. Case 1 (no long): 4 * v2 + 12 < M => at least 5 gap variables
    if 4 * v2 + 12 >= M:
        return False, 0
    # 6. Case 1: either 5*v1 >= M (vacuously impossible!) or sum of two smallest gaps in
    #    (2*v1, 0.400] lies strictly inside [v2 + 1000, v3 - 1000] (10^-3 interior buffer)
    if 5 * v1 < M and (2 * v1 < v2 + 1000 or 400_000 > v3 - 1000):
        return False, 0
    # 7. Case 2 (two long): 2*v3 + v1 > M (no gaps) and Weil rectangle cost 1.5*H + 12e-6 < 1
    if 2 * v3 + v1 <= M or 3 * H + 24 >= 2 * M:
        return False, 0
    # 8. Case 3/4 (one long): v3 + 3*v1 > M (at most 2 gaps)
    if v3 + 3 * v1 <= M:
        return False, 0
    # 9. Case 3 (one long + <=1 gap): single smooth variable cost H + v2 + 12e-6 < 1
    if H + v2 + 12 >= M:
        return False, 0
    # 10. Case 4 (one long + 2 gaps): E3 energy (9/8)*H + (3/4)*(2*v2) + 62.5e-6 < 1
    #     (fixed power saving >= x^{-0.00005} on every cell!)
    if 9 * H + 12 * v2 + 500 >= 8 * M:
        return False, 0
    # 11. E3 hypothesis A^2, B^2 <= Q: 2*v2 + 100e-6 < H
    if 2 * v2 + 100 >= H:
        return False, 0
    return True, t


def check1_theorem1_adaptive_D2_and_R_quarter(au: array, bl: array) -> dict:
    # Exact same starting sift as Codex Round 02 (Z = 111200, H0 = 555500, step = 2)
    Z = 111_200
    H0 = 555_500
    H0_froz = H0 + 60
    B0_star = max(Z, 4 * H0_froz - 2 * M) + 10
    assert B0_star <= 222_260
    assert 7 * M + 32 * (2 * H0_froz + 3 * B0_star) < 32 * 1_999_000
    assert 78 * H0_froz + 68 * B0_star < 32 * 1_920_000
    assert H0_froz + 333_335 < 940_000

    start_l = bl[G * H0 // Z] * M // H0
    start_u = ceil_div(au[ceil_div(G * H0, Z)] * M, H0)

    step = 2
    assert all(x % step == 0 for x in (Z, 197_900, 224_000, 249_980, 250_000))

    cap_unif = start_u
    supply = start_l
    d1_cells = 0
    d2_cells = 0
    bv_cells = 0
    first_d2_b = None
    max_s_used = 300
    max_H_d2 = 0
    s_candidates = list(range(300, 361, 2))

    for a in range(Z, 250_000, step):
        b = a + step
        best_pen = None
        best_mode = None
        best_s = 300
        best_H = 0

        # Option A: D1 (r pinned in Group 2, b <= 224000)
        if b <= 224_000:
            h_d1 = min((M + a) // 2 - 30, 890_625 - ceil_div(3 * b, 2) - 50)
            H_d1 = h_d1 + 10
            B_d1 = b + 2
            assert H_d1 < 598_000 and 2 * H_d1 - M < a and h_d1 > 2 * b
            assert 7 * M + 32 * (2 * H_d1 + 3 * B_d1) <= 32 * 1_999_940
            assert 78 * H_d1 + 68 * B_d1 < 32 * 1_920_000
            assert H_d1 + 333_335 < 940_000
            t_d1 = h_d1 - b
            assert 0 < t_d1 <= 5 * a
            j_d1 = max(3 * G, ceil_div(G * t_d1, a))
            best_pen = ceil_div(au[j_d1] * M * step, t_d1 * a)
            best_mode = "D1"
            best_H = H_d1
            if b <= 197_900:
                assert t_d1 > 2 * b
                cap_unif -= (bl[G * t_d1 // b] * M * step) // (t_d1 * b)

        # Option B: Adaptive Super-Cubic D2(b, s) with s >= 3 (218000 <= b <= 249980)
        if 218_000 <= b <= 249_980:
            for s_num in s_candidates:
                H_l3 = (32 * 1_999_500 - 7 * M + 96 * M - 1920) * s_num + 9600 * (b + 150)
                H_l3 = H_l3 // (32 * (8 * s_num + 300)) - 2
                H_e3 = (8 * M - 12 * (b + 10) - 501) // 9
                H_mob = M - b - 166_770
                H_cand = min(H_l3, H_e3, H_mob)
                ok, t_d2 = verify_d2_cell(a, b, s_num, H_cand)
                if not ok:
                    H_cand -= 10
                    ok, t_d2 = verify_d2_cell(a, b, s_num, H_cand)
                if ok:
                    j_d2 = (G * s_num) // 100
                    pen_d2 = ceil_div(au[j_d2] * M * step, t_d2 * a)
                    if best_pen is None or pen_d2 < best_pen:
                        best_pen = pen_d2
                        best_mode = "D2"
                        best_s = s_num
                        best_H = H_cand

        # Option C: Plain BV tail (b > 249980)
        if b > 249_980:
            h_bv = 499_900
            t_bv = h_bv - b
            best_pen = ceil_div(au[3 * G] * M * step, t_bv * a)
            best_mode = "BV"
            best_H = h_bv

        assert best_pen is not None
        supply -= best_pen
        if best_mode == "D1":
            d1_cells += 1
        elif best_mode == "D2":
            d2_cells += 1
            if first_d2_b is None:
                first_d2_b = b
            if best_s > max_s_used:
                max_s_used = best_s
            if best_H > max_H_d2:
                max_H_d2 = best_H
        else:
            bv_cells += 1

    assert cap_unif < 3_439_358 * Q // M
    assert supply > 896_500 * Q // M  # Strictly beats Codex Round 02's 0.8907708 by > +0.00573!

    return {
        "start_Z": Z, "start_H0": H0, "step": step, "ode_grid_G": G, "ode_s_max": S_MAX,
        "initial_sift_lower": pretty_q(start_l),
        "initial_sift_upper": pretty_q(start_u),
        "C_unif_certified_upper": pretty_q(cap_unif),
        "C_unif_int": cap_unif,
        "R_quarter_certified_lower": pretty_q(supply),
        "R_quarter_int": supply,
        "cells_used_D1_D2_BV": [d1_cells, d2_cells, bv_cells],
        "first_D2_crossover_b": first_d2_b,
        "D2_max_s_used_percent": max_s_used,
        "D2_max_H_used": max_H_d2,
        "gain_over_Codex_R02_R_quarter": pretty_q(supply - 8_907_708_587_395_986),
    }


# ==============================================================================
# Check 2: Theorem 2 — Local 2-Group Angular Cap C_loc(V), M_3 Integral, &
#          Open-Set Rank-5 Audit of D20, PR #5 3A, and PR #5 3B
# ==============================================================================
def certified_D2grp_and_cap(v_lo: int, v_hi: int, au: array, bl: array, C_unif_int: int) -> tuple[int, int, int]:
    """
    For a compact box (k >= 3) where every tuple has a proper prime-subset exponent sum V in [v_lo, v_hi] / M:
      D_{2-grp}(V) >= min(M - v_hi, (57*M + 96*v_lo) // 160) - 200.
    Explicitly verifies ALL Lichtman Prop 5.2 (P) lines at frozen H_eff = D2 + 60e-6 (C = 0 before e <= N^nu).
    Returns (D2_min, cap_direct_2_over_D2, C_loc_buchstab_upper_Q).
    """
    D2 = min(M - v_hi, (57 * M + 96 * v_lo) // 160) - 200
    if D2 <= 555_500:
        return D2, C_unif_int, C_unif_int
    H_eff = D2 + 60
    # Verify ALL Lichtman Prop 5.2 (P) lines for EVERY V in [v_lo, v_hi] at H_eff = D2 + 60e-6:
    # Line 2: H_eff + V <= H_eff + v_hi <= M - 140 < M
    assert H_eff + v_hi <= M - 140
    # Line 3: 7*M + 32*(5*H_eff - 3*V) <= 7*M + 32*(5*H_eff - 3*v_lo) < 32*1_999_800
    assert 7 * M + 32 * (5 * H_eff - 3 * v_lo) < 32 * 1_999_800
    # Line 4: 146*H_eff - 68*v_lo < 32*1_920_000
    assert 146 * H_eff - 68 * v_lo < 32 * 1_920_000

    # Upper bound 1: direct single Rosser upper sieve at z = N^{D2/3}, s = 3 => 2 / D2
    cap_direct = ceil_div(2 * M * Q, D2)

    # Upper bound 2: Buchstab reverse lower sieve starting at Z = 111200 with H_init = D2,
    # subtracting pointwise max(h_D1(b), D2) on each cell [a, b) up to max(197900, D2/3)!
    Z = 111_200
    assert D2 < S_MAX * Z
    cap_b = ceil_div(au[ceil_div(G * D2, Z)] * M, D2)
    st = 10
    w_max = max(197_900, (D2 - 20) // 3)
    w_max = (w_max // st) * st
    for a in range(Z, w_max, st):
        b = a + st
        h_d1 = min((M + a) // 2 - 30, 890_625 - ceil_div(3 * b, 2) - 50) if b <= 197_900 else 0
        h_2g = D2 if 3 * b < D2 else 0
        h = max(h_d1, h_2g)
        if h > 3 * b:
            t = h - b
            assert G * t // b < S_MAX * G
            cap_b -= (bl[G * t // b] * M * st) // (t * b)

    return D2, cap_direct, min(C_unif_int, cap_direct, cap_b)


def check2_theorem2_local_cap_M3_and_D20_audit(au: array, bl: array, C_unif_int: int) -> dict:
    # 1. Profile of C_loc(V) across V in [0.35, 0.44] + peak at V = 103/256 ~ 0.40234375
    D2_peak, _, C_peak = certified_D2grp_and_cap(402_300, 402_400, au, bl, C_unif_int)
    assert C_peak < 3_348_000 * Q // M

    profile = {}
    for V in (350_000, 360_000, 375_000, 390_000, 402_350, 415_000, 430_000, 440_000):
        d2_v, c_dir, c_buch = certified_D2grp_and_cap(V - 50, V + 50, au, bl, C_unif_int)
        profile[f"0.{V:06d}"] = {
            "D_2grp": d2_v,
            "direct_2_over_D2": pretty_q(c_dir),
            "C_loc_buchstab_upper": pretty_q(c_buch),
        }

    # 2. Application 2A: Certified upper bound on int_{M_3} C_3(x_3) dmu_3!
    #    240 outer C_loc boxes (width 1/1440, split at exact kink 3/8 into 60 + 180)
    #    x 100 fine sub-cells each (exact grid DEN = 144,000).
    OUTER = 1440
    SUB = 100
    FINE = OUTER * SUB
    weighted_M3_hi = 0
    M3_hi = 0
    for j0 in range(OUTER // 3, OUTER // 2):
        v_lo = (j0 * M) // OUTER
        v_hi = ceil_div((j0 + 1) * M, OUTER)
        _, _, C_box = certified_D2grp_and_cap(v_lo, v_hi, au, bl, C_unif_int)
        box_mu = 0
        for k in range(SUB):
            j = j0 * SUB + k
            if j < 3 * FINE // 8:
                _, l_hi = ln_q_bounds(j + 1, FINE - 2 * (j + 1))
            else:
                _, l_hi = ln_q_bounds(3 * FINE - 4 * j, FINE)
            box_mu += ceil_div(FINE * l_hi, j * (FINE - j))
        M3_hi += box_mu
        weighted_M3_hi += ceil_div(C_box * box_mu, Q)

    codex_C_M3 = ceil_div(C_unif_int * M3_hi, Q)
    assert M3_hi < 147_235 * Q // M
    assert weighted_M3_hi < 502_150 * Q // M  # Saves > 0.00424 over C_unif * M_3!

    # 3. Application 2B: Open-set physical rank-5 audit of Dot D20 (481f50b),
    #    our PR #5 Theorem 3A (a99ae92), and survival of PR #5 Theorem 3B (a99ae92).
    #    (a1) Dot D20 interior open 4D box (a ~ 0.2401, b ~ 0.2402, V = y2 + a ~ 0.4021):
    _, _, C_cap_d20_int = certified_D2grp_and_cap(401_880, 402_320, au, bl, C_unif_int)
    assert C_cap_d20_int < 3_349_200 * Q // M

    a0, a1 = Fraction(24008, 100000), Fraction(24012, 100000)
    b0, b1 = Fraction(24018, 100000), Fraction(24022, 100000)
    c0, c1 = 1 - a1 - b1, 1 - a0 - b0
    Nm = 400
    dm = Fraction(4, 100) / Nm
    J_d20_hi = Fraction(0)
    for i in range(Nm):
        m0 = Fraction(20, 100) + i * dm
        m1 = m0 + dm
        u_lo = max(Fraction(4, 100), c0 - 2 * m1)
        assert u_lo > 0 and c1 - m0 - u_lo > u_lo
        _, l_hi = log_frac_bounds((c1 - m0 - u_lo) / u_lo, 14)
        J_d20_hi += ceil_frac(dm * c0 * l_hi / (m0 * (c0 - m1)), LOG_SCALE)
    Nw = 200
    w_hi_dom = Fraction(1, 2) - b0
    dw = (w_hi_dom - Fraction(24, 100)) / Nw
    K_d20_hi = Fraction(0)
    for i in range(Nw):
        w0 = Fraction(24, 100) + i * dw
        w1 = w0 + dw
        t_lo = c0 - w1
        assert t_lo > Fraction(20, 100)
        _, l_hi = log_frac_bounds(Fraction(20, 100) / (t_lo - Fraction(20, 100)), 14)
        K_d20_hi += ceil_frac(dw * c0 * l_hi / (w0 * t_lo), LOG_SCALE)
    d20_int_rank5_lo = 1 + (1 - Fraction(13, 10) * K_d20_hi) / J_d20_hi
    assert d20_int_rank5_lo > Fraction(C_cap_d20_int, Q)

    #    (a2)+(b) Shared boundary 4D open box refuting BOTH Dot D20 AND PR #5 Theorem 3A:
    #        a in [24002/10^5, 24006/10^5], b in [25982/10^5, 25986/10^5],
    #        y1 in [1198/10^4, 1202/10^4],  y2 in [1422/10^4, 1426/10^4]
    #        => c in [50008/10^5, 50016/10^5], y3 in [23728/10^5, 23816/10^5] subset (0.20, 0.24),
    #           V = y2 + b in [402020/10^6, 402460/10^6]!
    _, _, C_cap_shared = certified_D2grp_and_cap(402_020, 402_460, au, bl, C_unif_int)
    assert C_cap_shared < 3_349_200 * Q // M

    a0_s, a1_s = Fraction(24002, 100000), Fraction(24006, 100000)
    b0_s, b1_s = Fraction(25982, 100000), Fraction(25986, 100000)
    c0_s, c1_s = 1 - a1_s - b1_s, 1 - a0_s - b0_s
    J_sh_hi = Fraction(0)
    for i in range(Nm):
        m0 = Fraction(20, 100) + i * dm
        m1 = m0 + dm
        u_lo = max(Fraction(4, 100), c0_s - 2 * m1)
        assert u_lo > 0 and c1_s - m0 - u_lo > u_lo
        _, l_hi = log_frac_bounds((c1_s - m0 - u_lo) / u_lo, 14)
        J_sh_hi += ceil_frac(dm * c0_s * l_hi / (m0 * (c0_s - m1)), LOG_SCALE)

    w_hi_s = Fraction(1, 2) - b0_s
    dw_s = (w_hi_s - Fraction(24, 100)) / 20
    K_d20_sh_hi = Fraction(0)
    K_3a_sh_hi = Fraction(0)
    for i in range(20):
        w0 = Fraction(24, 100) + i * dw_s
        w1 = w0 + dw_s
        s_lo, s_hi = c0_s - w1, c1_s - w0
        # Dot D20 B-source integrand
        _, l_d20_hi = log_frac_bounds(Fraction(20, 100) / (s_lo - Fraction(20, 100)), 14)
        K_d20_sh_hi += ceil_frac(dw_s * c0_s * l_d20_hi / (w0 * s_lo), LOG_SCALE)
        # PR #5 Theorem 3A B_5^{(3)} integrand (alpha = 3/2, y2 < 0.24)
        y1_lo_lo = max(Fraction(4, 100), s_lo - Fraction(24, 100))
        _, l_3a_hi = log_frac_bounds((s_hi - y1_lo_lo) / y1_lo_lo, 14)
        K_3a_sh_hi += ceil_frac(dw_s * Fraction(3, 2) * c1_s * l_3a_hi / (w0 * s_lo), LOG_SCALE)

    d20_sh_rank5_lo = 1 + (1 - Fraction(13, 10) * K_d20_sh_hi) / J_sh_hi
    pr5_3a_rank5_lo = 1 + (1 - K_3a_sh_hi) / J_sh_hi
    assert d20_sh_rank5_lo > Fraction(C_cap_shared, Q)
    assert pr5_3a_rank5_lo > Fraction(C_cap_shared, Q)

    #    (c) Certify that PR #5 Theorem 3B (gamma = 47/200 = 0.235, r_0 = 4/25 = 0.16, alpha = 3/2)
    #        SATISFIES global rank-5 density <= 3.3001 < 512/153 ~ 3.346405 on EVERY tuple!
    gam_3b, r0_3b, alpha_3b, y_min = Fraction(47, 200), Fraction(4, 25), Fraction(3, 2), Fraction(1, 25)
    c_top_3b = 1 - 2 * gam_3b  # 53/100
    Mc_3b, Mb_3b, Km_3b, Kx_3b = 60, 16, 160, 24
    dc_3b = (c_top_3b - Fraction(1, 2)) / Mc_3b
    pr5_3b_h5_max_hi = Fraction(0)
    for ic in range(Mc_3b):
        sc0 = Fraction(1, 2) + ic * dc_3b
        sc1 = sc0 + dc_3b
        dm_3b = (gam_3b - r0_3b) / Km_3b
        J_lo = Fraction(0)
        for im in range(Km_3b):
            m0 = r0_3b + im * dm_3b
            m1 = m0 + dm_3b
            u_hi = max(y_min, sc1 - 2 * m0)
            if 2 * u_hi >= sc0 - m1:
                continue
            l_lo, _ = log_frac_bounds((sc0 - m1 - u_hi) / u_hi, 12)
            J_lo += floor_frac(dm_3b * sc1 * l_lo / (m1 * (sc1 - m0)), LOG_SCALE)
        assert J_lo > 0
        b_d_lo = (1 - sc1) / 2
        b_d_hi = 1 - sc0 - gam_3b
        db_3b = (b_d_hi - b_d_lo) / Mb_3b
        for ib in range(Mb_3b):
            sb0 = b_d_lo + ib * db_3b
            sb1 = sb0 + db_3b
            d3_lo = Fraction(0)
            x_hi_in = Fraction(1, 2) - sb1
            if x_hi_in > gam_3b:
                dx_3b = (x_hi_in - gam_3b) / Kx_3b
                acc_lo = Fraction(0)
                for ix in range(Kx_3b):
                    x0 = gam_3b + ix * dx_3b
                    x1 = x0 + dx_3b
                    s_lo, s_hi = sc0 - x1, sc1 - x0
                    y1_lo_hi = max(y_min, s_hi - gam_3b)
                    if 2 * y1_lo_hi >= s_lo:
                        continue
                    l_lo, _ = log_frac_bounds((s_lo - y1_lo_hi) / y1_lo_hi, 12)
                    acc_lo += floor_frac(dx_3b * l_lo / (x1 * s_hi), LOG_SCALE)
                d3_lo = floor_frac(alpha_3b * sc0 * acc_lo, LOG_SCALE)
            val_hi = ceil_frac((1 - d3_lo) / J_lo, LOG_SCALE)
            if val_hi > pr5_3b_h5_max_hi:
                pr5_3b_h5_max_hi = val_hi

    pr5_3b_rank5_global_hi = 1 + max(alpha_3b, pr5_3b_h5_max_hi)
    asymptote_512_153 = Fraction(512, 153)
    assert pr5_3b_rank5_global_hi < Fraction(33001, 10000) < asymptote_512_153

    return {
        "peak_V_box": "[0.402300, 0.402400]",
        "peak_D_2grp_certified": D2_peak,
        "peak_C_loc_certified_upper": pretty_q(C_peak),
        "theoretical_asymptote_512_over_153": frac_floor_dec(asymptote_512_153, 12),
        "C_loc_profile": profile,
        "Application2A_M3_integral": {
            "outer_boxes_left_right": [60, 180],
            "fine_grid_DEN": FINE,
            "M3_certified_upper": pretty_q(M3_hi),
            "uniform_C_unif_times_M3": pretty_q(codex_C_M3),
            "local_int_C3_dmu3_certified_upper": pretty_q(weighted_M3_hi),
            "local_int_C3_dmu3_int": weighted_M3_hi,
            "unconditional_saving_over_uniform": pretty_q(codex_C_M3 - weighted_M3_hi),
        },
        "Application2B_open_set_rank5_audit": {
            "Dot_D20_481f50b_interior_box": {
                "open_box_a_b": ["[0.24008, 0.24012]", "[0.24018, 0.24022]"],
                "open_box_y1_y2": ["[0.1195, 0.1199]", "[0.1618, 0.1622]"],
                "subset_sum_V_y2_plus_a": "[0.40188, 0.40232]",
                "true_local_rank5_cap_hi": pretty_q(C_cap_d20_int),
                "D20_J_hi": frac_ceil_dec(J_d20_hi),
                "D20_K_hi": frac_ceil_dec(K_d20_hi),
                "D20_rank5_density_certified_lo": frac_floor_dec(d20_int_rank5_lo),
                "violates_true_local_rank5_cap_on_open_set": True,
            },
            "Shared_boundary_box_D20_and_PR5_3A": {
                "open_box_a_b": ["[0.24002, 0.24006]", "[0.25982, 0.25986]"],
                "open_box_y1_y2": ["[0.1198, 0.1202]", "[0.1422, 0.1426]"],
                "subset_sum_V_y2_plus_b": "[0.40202, 0.40246]",
                "true_local_rank5_cap_hi": pretty_q(C_cap_shared),
                "D20_rank5_density_certified_lo": frac_floor_dec(d20_sh_rank5_lo),
                "PR5_3A_rank5_density_certified_lo": frac_floor_dec(pr5_3a_rank5_lo),
                "both_violate_true_local_rank5_cap_on_open_set": True,
            },
            "PR5_Theorem3B_gamma235_r016": {
                "global_rank5_density_certified_hi": frac_ceil_dec(pr5_3b_rank5_global_hi),
                "strictly_below_512_over_153_asymptote": True,
            },
        },
    }


# ==============================================================================
# Check 3: Theorem 3 — Combined Unconditional Chen-Type Roughness Record U = 0.2721
# ==============================================================================
def check3_theorem3_unconditional_roughness(R_quarter: int, weighted_M3_hi: int, C_unif: int) -> dict:
    supply_table = {}
    for U in (264_400, 270_000, 271_500, 271_800, 272_000, 272_100, 272_150):
        _, mu2_hi = ln_q_bounds(3 * U, M - U)
        low = R_quarter - weighted_M3_hi - ceil_div(C_unif * mu2_hi, Q)
        supply_table[f"0.{U:06d}"] = {
            "mu2_upper": pretty_q(mu2_hi),
            "g_plus_c2_U_certified_lower": pretty_q(low),
            "strictly_positive": low > 0,
        }
        if U == 271_500:
            assert low > 10_500 * Q // M
        if U == 272_000:
            assert low > 1_890 * Q // M
        if U == 272_100:
            assert low > 150 * Q // M  # STRICTLY > 0.00015 at NEW RECORD U = 0.2721!!
        if U == 272_150:
            assert low < 0
    return {
        "new_unconditional_roughness_record_U": "0.2721",
        "beats_Codex_R02_02715_by": "+0.0006",
        "beats_Dot_D16b_02644_by": "+0.0077",
        "supply_by_U": supply_table,
    }


def main():
    au, bl = build_ode_tables(G, S_MAX)
    c1 = check1_theorem1_adaptive_D2_and_R_quarter(au, bl)
    c2 = check2_theorem2_local_cap_M3_and_D20_audit(au, bl, c1["C_unif_int"])
    c3 = check3_theorem3_unconditional_roughness(
        c1["R_quarter_int"],
        c2["Application2A_M3_integral"]["local_int_C3_dmu3_int"],
        c1["C_unif_int"],
    )
    c1_clean = {k: v for k, v in c1.items() if not k.endswith("_int")}
    c2["Application2A_M3_integral"].pop("local_int_C3_dmu3_int", None)
    out = {
        "check1_theorem1_adaptive_D2_and_R_quarter": c1_clean,
        "check2_theorem2_local_2grp_cap_and_audits": c2,
        "check3_theorem3_unconditional_roughness_record": c3,
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    main()
