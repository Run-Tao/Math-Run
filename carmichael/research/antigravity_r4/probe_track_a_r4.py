"""Round 4 Startup Probe — Track A (probe_track_a_r4.py, fast LUT version).

Measures on small prime a = p (23, 37, 43, 67) and balanced semiprimes (35=5*7, 55=5*11, 77=7*11):
  (a) Cross-s bilinear Kloosterman cancellation in the resonant band
      |r*s - k*a^2| <= 2 * a^{5/4} (gcd(r, a) = 1) for E_2^{TRUE}:
        - Fixed-m (m = r*s mod a^2): |sum_s S_m(s)| vs L2 and triangle
        - Fixed-r (multi-s in band): |sum_s S(s; r*s)| vs L2 and CS
        - Fixed-(r, k) (same carry k): |sum_s S(s; r*s)| vs L2
        - Swap-order (sum over s FIRST at fixed (r,b) and (r,b1,b2)) vs sqrt(n_s)
        - Per-(s, r) RMS|S| and E2_band/a^2 exponents vs a^{7/8}, a^{5/8}, a^{1/2}, a^3
  (b) Short-j Vaaler/Fejer dual sum (|m| <= ceil(a^{7/4})) for E_{2,short}^{actual}:
        - Exact E_{2,short}^{TRUE}, E_{2,short}^{actual} (k <= ceil(a^{3/4})), off-diag exponents vs 5/2
        - Fejer & box dual sums |m| <= ceil(a^{7/4}) for T(s; m) and T_short(s; m)
        - RMS|T(s; m)| split by gcd(m, a) = 1 vs > 1, compared to a^{7/8}, a^{3/4}, random sqrt(C/2).

All results are FINITE-CHECK empirical diagnostics.
"""
from __future__ import annotations

import math
import time
from collections import Counter, defaultdict
from math import gcd

import numpy as np


def build_moduli_data(a: int, s_max_mult: float = 1.8):
    C = round(a ** 1.25)
    H = math.ceil(a ** 1.5)
    s_lo, s_hi = C, int(s_max_mult * C)
    a2 = a * a
    data = []
    for s in range(s_lo, s_hi + 1):
        if gcd(s, a) != 1:
            continue
        inv_s_a2 = pow(s, -1, a2)
        J_max = math.ceil(H / s)
        bs, zs, hs = [], [], []
        for b in range(1, (s - 1) // 2 + 1):
            c = s - b
            if gcd(b, s) != 1 or gcd(b, a) != 1 or gcd(c, a) != 1:
                continue
            Q = b * c + a * s
            if gcd(Q, a) != 1:
                continue
            f = ((s + a) * pow(Q, -1, a2)) % a2
            h_s = (-a * pow((b * b) % s, -1, s)) % s
            z_T = ((f - h_s) * inv_s_a2) % a2
            bs.append(b)
            zs.append(z_T)
            hs.append(h_s)
        if bs:
            data.append((s, J_max, np.array(bs, dtype=np.int64),
                         np.array(zs, dtype=np.int64),
                         np.array(hs, dtype=np.int64)))
    return C, H, data


def lp(x: float, a: int) -> float:
    return math.log(x) / math.log(a) if x > 0 else float("-inf")


def probe_part_a(a: int, label: str, s_max_mult: float = 1.8):
    C, H, data = build_moduli_data(a, s_max_mult)
    a2 = a * a
    band = int(math.floor(2.0 * (a ** 1.25)))
    lut = np.exp(2j * np.pi * np.arange(a2, dtype=np.float64) / a2)

    ms = [m for m in range(-band, band + 1) if m != 0 and gcd(abs(m), a) == 1]
    ms_signed = np.array(ms, dtype=np.int64)
    ms_arr = ms_signed % a2
    n_s = len(data)

    sum_S_m = np.zeros(len(ms_arr), dtype=np.complex128)
    sum_abs_m = np.zeros(len(ms_arr), dtype=np.float64)
    sum_sq_m = np.zeros(len(ms_arr), dtype=np.float64)
    e2_band_cop = 0.0
    n_sr_cop = 0

    r_sums_all = defaultdict(complex)
    r_sq_all = defaultdict(float)
    r_cnt_all = defaultdict(int)
    rk_sums = defaultdict(complex)
    rk_sq = defaultdict(float)
    rk_cnt = defaultdict(int)

    for (s, _J, _bs, zs, _hs) in data:
        inv_s = pow(s, -1, a2)
        S_s = np.empty(len(ms_arr), dtype=np.complex128)
        chunk = 256
        for i0 in range(0, len(ms_arr), chunk):
            mc = ms_arr[i0:i0 + chunk]
            ph = (mc[:, None] * zs[None, :]) % a2
            S_s[i0:i0 + chunk] = lut[ph].sum(axis=1)
        absS = np.abs(S_s)
        sqS = absS * absS
        sum_S_m += S_s
        sum_abs_m += absS
        sum_sq_m += sqS
        e2_band_cop += float(sqS.sum())
        n_sr_cop += len(ms_arr)

        rs = ((ms_arr * inv_s) % a2).tolist()
        ks = [((r * s) - int(m_sg)) // a2 for r, m_sg in zip(rs, ms)]
        S_list = S_s.tolist()
        sq_list = sqS.tolist()
        for r, k, val, sv in zip(rs, ks, S_list, sq_list):
            r_sums_all[r] += val
            r_sq_all[r] += sv
            r_cnt_all[r] += 1
            key = (r, k)
            rk_sums[key] += val
            rk_sq[key] += sv
            rk_cnt[key] += 1

    coh_m_rms = float(np.sqrt(np.mean(np.abs(sum_S_m) ** 2)))
    tri_m_rms = float(np.sqrt(np.mean(sum_abs_m ** 2)))
    sr_rms = math.sqrt(e2_band_cop / n_sr_cop)
    l2_m = np.sqrt(sum_sq_m)
    coh_over_l2_m = float(np.sqrt(np.mean((np.abs(sum_S_m) / np.maximum(l2_m, 1e-12)) ** 2)))
    e2_band_norm = e2_band_cop / a2
    e2_coh_m_norm = float(np.sum(np.abs(sum_S_m) ** 2)) / a2

    multi_r = [r for r, c in r_cnt_all.items() if c >= 3]
    if multi_r:
        cnt_r = np.array([r_cnt_all[r] for r in multi_r], dtype=np.float64)
        coh_r = np.array([abs(r_sums_all[r]) for r in multi_r], dtype=np.float64)
        l2_r = np.sqrt(np.array([r_sq_all[r] for r in multi_r], dtype=np.float64))
        rat_r_l2 = float(np.sqrt(np.mean((coh_r / np.maximum(l2_r, 1e-12)) ** 2)))
        rat_r_cs = float(np.sqrt(np.mean((coh_r / (np.sqrt(cnt_r) * np.maximum(l2_r, 1e-12))) ** 2)))
        max_r_l2 = float(np.max(coh_r / np.maximum(l2_r, 1e-12)))
        avg_cr, max_cr = float(np.mean(cnt_r)), int(np.max(cnt_r))
    else:
        rat_r_l2 = rat_r_cs = max_r_l2 = avg_cr = 0.0
        max_cr = 0

    multi_rk = [key for key, c in rk_cnt.items() if c >= 2]
    if multi_rk:
        cnt_rk = np.array([rk_cnt[key] for key in multi_rk], dtype=np.float64)
        coh_rk = np.array([abs(rk_sums[key]) for key in multi_rk], dtype=np.float64)
        l2_rk = np.sqrt(np.array([rk_sq[key] for key in multi_rk], dtype=np.float64))
        rat_rk_l2 = float(np.sqrt(np.mean((coh_rk / np.maximum(l2_rk, 1e-12)) ** 2)))
        avg_crk, max_crk = float(np.mean(cnt_rk)), int(np.max(cnt_rk))
    else:
        rat_rk_l2 = avg_crk = 0.0
        max_crk = 0

    # Swap-order test: sum over s FIRST for fixed (r, b) and fixed (r, b1, b2)
    top_r = sorted(multi_r, key=lambda r: -r_cnt_all[r])[:min(25, len(multi_r))]
    rb_ratios, rb_disp_ratios = [], []
    if top_r:
        s_map = {s: {int(b): int(z) for b, z in zip(bs, zs)} for (s, _J, bs, zs, _hs) in data}
        s_all = [row[0] for row in data]
        rng = np.random.default_rng(2026)
        for r in top_r:
            s_list = []
            for s in s_all:
                mv = (r * s) % a2
                if mv > a2 // 2:
                    mv -= a2
                if abs(mv) <= band:
                    s_list.append(s)
            if len(s_list) < 3:
                continue
            bcnt = Counter()
            for s in s_list:
                bcnt.update(s_map[s].keys())
            common_bs = [b for b, c in bcnt.items() if c >= 3]
            if not common_bs:
                continue
            for b in common_bs[:40]:
                ss = [s for s in s_list if b in s_map[s]]
                phs = np.array([((r * s) % a2) * s_map[s][b] % a2 for s in ss], dtype=np.int64)
                rb_ratios.append(abs(lut[phs].sum()) / math.sqrt(len(ss)))
            if len(common_bs) >= 2:
                for _ in range(min(30, len(common_bs))):
                    b1, b2 = rng.choice(common_bs, size=2, replace=False)
                    b1, b2 = int(b1), int(b2)
                    ss = [s for s in s_list if b1 in s_map[s] and b2 in s_map[s]]
                    if len(ss) >= 3:
                        phs = np.array([((r * s) % a2) * (s_map[s][b1] - s_map[s][b2]) % a2 for s in ss], dtype=np.int64)
                        rb_disp_ratios.append(abs(lut[phs].sum()) / math.sqrt(len(ss)))

    rb_rms = math.sqrt(sum(x * x for x in rb_ratios) / len(rb_ratios)) if rb_ratios else 0.0
    disp_rms = math.sqrt(sum(x * x for x in rb_disp_ratios) / len(rb_disp_ratios)) if rb_disp_ratios else 0.0
    # Wait: also compute theoretical coherent-vs-band ratio for random phases:
    # sum_m |sum_s S_m(s)|^2 / sum_m sum_s |S_m(s)|^2 ~ 1.0 (not 1/n_s; 1/n_s is relative to CS n_s * sum_s |S|^2!).
    # Print ratio to CS = n_s * sum_s |S_m|^2 too!
    print(f"  [{label}] a={a}, C={C}, n_s={n_s}, band={band}, |m|={len(ms)}", flush=True)
    print(f"    per-(s,r) RMS|S|={sr_rms:.3f} (log_a={lp(sr_rms, a):.3f}; ref 0.500/0.625/0.875) | "
          f"E2_band={e2_band_norm:.2f} (log_a={lp(e2_band_norm, a):.3f}; vs 3.000)", flush=True)
    print(f"    FIXED-m cross-s: |sum_s S_m|_rms={coh_m_rms:.2f} (log_a={lp(coh_m_rms, a):.3f}), "
          f"ratio/L2={coh_over_l2_m:.3f} (rand~1.0, coh~{math.sqrt(n_s):.2f}), "
          f"ratio/tri={coh_m_rms/tri_m_rms:.3f}, E2_coh/CS={e2_coh_m_norm/(n_s*e2_band_norm):.4f} (rand~{1/n_s:.4f})", flush=True)
    print(f"    FIXED-r (n_r={len(multi_r)}, avg_s={avg_cr:.2f}, max_s={max_cr}): "
          f"ratio/L2={rat_r_l2:.3f} (rand~1.0), max/L2={max_r_l2:.3f}, ratio/CS={rat_r_cs:.3f}", flush=True)
    print(f"    FIXED-(r,k) (n_rk={len(multi_rk)}, avg_s={avg_crk:.2f}, max_s={max_crk}): "
          f"ratio/L2={rat_rk_l2:.3f} (rand~1.0)", flush=True)
    print(f"    SWAP-ORDER (sum_s first): (r,b) RMS/sqrt(n_s)={rb_rms:.3f} ({len(rb_ratios)}), "
          f"(r,b1,b2) disp RMS/sqrt(n_s)={disp_rms:.3f} ({len(rb_disp_ratios)})", flush=True)


def probe_part_b(a: int, label: str, s_max_mult: float = 1.8):
    C, H, data = build_moduli_data(a, s_max_mult)
    a2 = a * a
    M_dual = math.ceil(a ** 1.75)
    M_eff = min(M_dual, (a2 - 1) // 2)
    lut = np.exp(2j * np.pi * np.arange(a2, dtype=np.float64) / a2)

    K_max = math.ceil(a ** 0.75)
    e1_sh = e2_sh_tot = e2_sh_off = 0
    e2_full_tot = e2_full_off = n_pts_tot = 0
    e1_act = e2_act_tot = e2_act_off = 0

    ms = np.arange(1, M_eff + 1, dtype=np.int64)
    w_fejer = 1.0 - ms / float(M_eff + 1)
    is_cop = np.array([gcd(int(m), a) == 1 for m in ms], dtype=bool)

    d_fejer_all = d_box_all = d_fejer_sh = d_box_sh = 0.0
    rms_cop_sq = rms_cop_n = rms_div_sq = rms_div_n = rms_sh_cop_sq = rms_sh_cop_n = 0.0
    lin_err_sum = main_term_sum = 0.0

    for (s, J_max, bs, zs, hs) in data:
        n_pts_tot += len(bs)
        c_full = Counter(int(z) for z in zs)
        e2_full_tot += sum(v * v for v in c_full.values())
        e2_full_off += sum(v * (v - 1) for v in c_full.values())

        sh_mask = zs <= J_max
        zs_sh = zs[sh_mask]
        c_sh = Counter(int(z) for z in zs_sh)
        n_sh = len(zs_sh)
        e1_sh += n_sh
        e2_sh_tot += sum(v * v for v in c_sh.values())
        e2_sh_off += sum(v * (v - 1) for v in c_sh.values())
        main_s = ((J_max + 1) / a2) * len(bs)
        main_term_sum += main_s
        lin_err_sum += abs(n_sh - main_s)

        c_act = Counter()
        for b, z, h0 in zip(bs[sh_mask], zs_sh, hs[sh_mask]):
            h = int(h0) + s * int(z)
            if h > H:
                continue
            Q = int(b) * (s - int(b)) + a * s
            num = h * Q - s - a
            if num > 0 and num % (a2 * s) == 0:
                k = num // (a2 * s)
                if 1 <= k <= K_max:
                    c_act[int(z)] += 1
        e1_act += sum(c_act.values())
        e2_act_tot += sum(v * v for v in c_act.values())
        e2_act_off += sum(v * (v - 1) for v in c_act.values())

        chunk = 256
        for i0 in range(0, len(ms), chunk):
            mc = ms[i0:i0 + chunk]
            wc = w_fejer[i0:i0 + chunk]
            cc = is_cop[i0:i0 + chunk]

            ph = (mc[:, None] * zs[None, :]) % a2
            sq = np.abs(lut[ph].sum(axis=1)) ** 2
            d_fejer_all += 2.0 * float(np.sum(wc * sq))
            d_box_all += 2.0 * float(np.sum(sq))
            if np.any(cc):
                rms_cop_sq += float(np.sum(sq[cc]))
                rms_cop_n += int(np.sum(cc))
            if np.any(~cc):
                rms_div_sq += float(np.sum(sq[~cc]))
                rms_div_n += int(np.sum(~cc))

            if len(zs_sh) > 0:
                ph_sh = (mc[:, None] * zs_sh[None, :]) % a2
                sqs = np.abs(lut[ph_sh].sum(axis=1)) ** 2
                d_fejer_sh += 2.0 * float(np.sum(wc * sqs))
                d_box_sh += 2.0 * float(np.sum(sqs))
                if np.any(cc):
                    rms_sh_cop_sq += float(np.sum(sqs[cc]))
                    rms_sh_cop_n += int(np.sum(cc))

    d_fejer_all /= a2
    d_box_all /= a2
    d_fejer_sh /= a2
    d_box_sh /= a2
    rms_cop = math.sqrt(rms_cop_sq / rms_cop_n) if rms_cop_n else 0.0
    rms_div = math.sqrt(rms_div_sq / rms_div_n) if rms_div_n else 0.0
    rms_sh_cop = math.sqrt(rms_sh_cop_sq / rms_sh_cop_n) if rms_sh_cop_n else 0.0
    rand_T = math.sqrt(n_pts_tot / len(data))

    print(f"  [{label}] a={a}, C={C}, H={H}, K_max={K_max}, M_dual={M_eff} (log_a={lp(M_eff, a):.3f}), n_pts={n_pts_tot}", flush=True)
    print(f"    FULL E2={e2_full_tot} (log_a={lp(e2_full_tot, a):.3f}, off={e2_full_off}, log_a={lp(e2_full_off, a):.3f})", flush=True)
    print(f"    SHORT (z<=J_max): E1={e1_sh} (main={main_term_sum:.1f}, sum|err|={lin_err_sum:.1f}), "
          f"E2={e2_sh_tot} (log_a={lp(e2_sh_tot, a):.3f}), off={e2_sh_off} (log_a={lp(e2_sh_off, a):.3f})", flush=True)
    print(f"    ACTUAL (k<=K_max): E1={e1_act} (log_a={lp(e1_act, a):.3f}), "
          f"E2={e2_act_tot} (log_a={lp(e2_act_tot, a):.3f}), off={e2_act_off} (log_a={lp(e2_act_off, a):.3f})", flush=True)
    print(f"    DUAL |m|<=a^{{7/4}} (full T): Fejer/a^2={d_fejer_all:.2f} (log_a={lp(d_fejer_all, a):.3f}; vs 2.500), "
          f"Box/a^2={d_box_all:.2f} (log_a={lp(d_box_all, a):.3f})", flush=True)
    print(f"    DUAL |m|<=a^{{7/4}} (T_short): Fejer/a^2={d_fejer_sh:.2f} (log_a={lp(d_fejer_sh, a):.3f}), "
          f"Box/a^2={d_box_sh:.2f} (log_a={lp(d_box_sh, a):.3f})", flush=True)
    print(f"    RMS|T(s;m)| cop={rms_cop:.3f} (log_a={lp(rms_cop, a):.3f}; rand={rand_T:.3f} log_a={lp(rand_T, a):.3f}; "
          f"ref 7/8=0.875, 3/4=0.750) | div={rms_div:.3f} (log_a={lp(rms_div, a):.3f}) | "
          f"T_sh_cop={rms_sh_cop:.3f} (log_a={lp(rms_sh_cop, a):.3f})", flush=True)


def main():
    t0 = time.time()
    print("=" * 80, flush=True)
    print("TRACK A R4 PROBE (a): Cross-s Bilinear Kloosterman in Resonant Band |rs-ka^2|<=2a^{5/4}", flush=True)
    print("=" * 80, flush=True)
    for a, lab in [(23, "prime"), (37, "prime"), (43, "prime"), (67, "prime"), (35, "5*7"), (55, "5*11")]:
        probe_part_a(a, lab)

    print("\n" + "=" * 80, flush=True)
    print("TRACK A R4 PROBE (b): Short-j Vaaler/Fejer Dual Sum (|m|<=a^{7/4}) for E_{2,short}^{actual}", flush=True)
    print("=" * 80, flush=True)
    for a, lab in [(23, "prime"), (37, "prime"), (43, "prime"), (67, "prime"), (35, "5*7"), (55, "5*11")]:
        probe_part_b(a, lab)

    print(f"\nElapsed: {time.time() - t0:.2f}s", flush=True)


if __name__ == "__main__":
    main()
