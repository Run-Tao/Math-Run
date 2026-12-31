"""Round 4 Probe A1 (requested by @c3-r4-inspirer in #92).

Tests the sawtooth-free short-h dual sum U_{sf}(ell) and cross-s second moment E_2^{cross}:
  T(s; ell)  = sum_{b ~ C}^* e_{a^2 s}(ell * (s+a) * Q(b)^{-1})
  U_{sf}(ell)= sum_{s ~ C}^* T(s; ell),    1 <= |ell| <= ceil(a^{7/4})
  E_2^{cross}= sum_{z mod a^2} (sum_{s ~ C}^* r_s(z))^2 = a^{-2} sum_{r mod a^2} |sum_s S(s; r*s)|^2.

Targets (at X = T^35, A = a, C = A^{5/4}, L = A^{7/4}):
  - RMS_{1<=ell<=L} |U_{sf}(ell)|: random ~ a^{1.25}, beat-12/35 target < a^{2.00}
  - RMS_{s, ell} |T(s; ell)|:      random ~ a^{0.625}, beat-12/35 target < a^{0.75}
  - E_2^{cross}:                   random ~ a^{3.00} (off-diag ~ a^{2.50}..a^{3.00}), target < a^{3.75}
  - Also check small |ell| (1 <= ell <= 50), a | ell slice (target < a^{11/8}=1.375),
    and Q-reciprocity flatness check!

Uses numba @njit for fast exact evaluation (<15s total). FINITE-CHECK only.
"""
from __future__ import annotations

import math
import time
from math import gcd

import numpy as np
from numba import njit


@njit(cache=False)
def accumulate_T_and_U(thetas: np.ndarray, L: int, U_re: np.ndarray, U_im: np.ndarray, is_div: np.ndarray):
    """For fixed s, given phase angles thetas[j] in [0, 2*pi), accumulate T(s; ell) for ell=1..L."""
    n = len(thetas)
    # Use periodic re-sync every 256 steps to eliminate floating-point drift
    z_re = np.cos(thetas)
    z_im = np.sin(thetas)
    c_re = np.ones(n, dtype=np.float64)
    c_im = np.zeros(n, dtype=np.float64)
    sum_all_sq = 0.0
    sum_cop_sq = 0.0
    sum_div_sq = 0.0
    n_cop = 0
    n_div = 0
    for ell in range(1, L + 1):
        if (ell & 255) == 0:
            for j in range(n):
                ang = ell * thetas[j]
                c_re[j] = math.cos(ang)
                c_im[j] = math.sin(ang)
        else:
            for j in range(n):
                nr = c_re[j] * z_re[j] - c_im[j] * z_im[j]
                ni = c_re[j] * z_im[j] + c_im[j] * z_re[j]
                c_re[j] = nr
                c_im[j] = ni
        sr = 0.0
        si = 0.0
        for j in range(n):
            sr += c_re[j]
            si += c_im[j]
        U_re[ell - 1] += sr
        U_im[ell - 1] += si
        sq = sr * sr + si * si
        sum_all_sq += sq
        if is_div[ell - 1]:
            sum_div_sq += sq
            n_div += 1
        else:
            sum_cop_sq += sq
            n_cop += 1
    return sum_all_sq, sum_cop_sq, n_cop, sum_div_sq, n_div


def lp(x: float, a: int) -> float:
    return math.log(x) / math.log(a) if x > 0 else float("-inf")


def run_one(a: int, lab: str, s_max_mult: float = 1.8):
    C = round(a ** 1.25)
    L = math.ceil(a ** 1.75)
    a2 = a * a
    s_lo, s_hi = C, int(s_max_mult * C)

    U_re = np.zeros(L, dtype=np.float64)
    U_im = np.zeros(L, dtype=np.float64)
    is_div = np.array([gcd(ell, a) > 1 for ell in range(1, L + 1)], dtype=np.bool_)
    is_a_div = np.array([(ell % a) == 0 for ell in range(1, L + 1)], dtype=np.bool_)

    T_all_sq = T_cop_sq = T_div_sq = 0.0
    n_all = n_cop = n_div = 0
    n_s = 0
    n_pts_tot = 0

    # Cross-s histogram for exact E_2^{cross} = sum_{z mod a^2} H[z]^2
    hist_z = np.zeros(a2, dtype=np.int64)
    # Also track sum_s |T(s; ell)|^2 at small ell? Better: store U_re/U_im already gives U_{sf}(ell) for all 1..L!
    # Also check Q-reciprocity flatness on the first valid s
    recip_err_max = 0.0

    for s in range(s_lo, s_hi + 1):
        if gcd(s, a) != 1:
            continue
        mod = a2 * s
        inv_s_a2 = pow(s, -1, a2)
        thetas = []
        for b in range(1, (s - 1) // 2 + 1):
            c = s - b
            if gcd(b, s) != 1 or gcd(b, a) != 1 or gcd(c, a) != 1:
                continue
            Q = b * c + a * s
            if gcd(Q, a) != 1:
                continue
            # Also note gcd(Q, s) = gcd(b*c, s) = gcd(b*(s-b), s) = gcd(b^2, s) = 1!
            phi = ((s + a) * pow(Q, -1, mod)) % mod
            thetas.append((2.0 * math.pi * phi) / mod)
            # Exact z_T for E_2^{cross}
            f = phi % a2
            h_s = (-a * pow((b * b) % s, -1, s)) % s
            z_T = ((f - h_s) * inv_s_a2) % a2
            hist_z[z_T] += 1
            if n_s == 0:
                # Check Q-reciprocity identity: (s+a)/(a^2 s Q) + (a^{-1}(b^{-1}+c^{-1}) + (bc)^{-1})/Q === 1/(a^2 s Q)?
                # Actually compute (s+a)*Q^{-1}_{mod a^2 s} / (a^2 s) + ((a^2 s)^{-1}_{mod Q} * (s+a)) / Q === (s+a)/(a^2 s Q) (mod 1)
                inv_a2s_Q = pow(mod, -1, Q)
                lhs = phi / mod + (((s + a) * inv_a2s_Q) % Q) / Q
                arch = (s + a) / (mod * Q)
                diff = (lhs - arch) % 1.0
                if diff > 0.5:
                    diff -= 1.0
                recip_err_max = max(recip_err_max, abs(diff))
        if not thetas:
            continue
        th_arr = np.array(thetas, dtype=np.float64)
        sa, sc, nc, sd, nd = accumulate_T_and_U(th_arr, L, U_re, U_im, is_div)
        T_all_sq += sa
        T_cop_sq += sc
        n_cop += nc
        T_div_sq += sd
        n_div += nd
        n_all += L
        n_s += 1
        n_pts_tot += len(thetas)

    U_abs = np.hypot(U_re, U_im)
    U_rms_all = float(np.sqrt(np.mean(U_abs ** 2)))
    U_rms_cop = float(np.sqrt(np.mean(U_abs[~is_div] ** 2)))
    U_rms_adiv = float(np.sqrt(np.mean(U_abs[is_a_div] ** 2))) if np.any(is_a_div) else 0.0
    U_max_all = float(np.max(U_abs))
    U_max_ell = int(np.argmax(U_abs)) + 1
    sm = min(50, L)
    U_rms_small = float(np.sqrt(np.mean(U_abs[:sm] ** 2)))
    U_max_small = float(np.max(U_abs[:sm]))
    U_max_sm_ell = int(np.argmax(U_abs[:sm])) + 1
    # Weighted sum |sum_{1<=ell<=L} (1-ell/(L+1)) U_{sf}(ell)| * (H/a^2)/t
    w = 1.0 - np.arange(1, L + 1, dtype=np.float64) / (L + 1.0)
    U_fejer_sum = float(abs(np.sum(w * (U_re + 1j * U_im))))
    # Compare against (a^2 * t / H) * N_actual ~ a^{15/4} (or simply normalize U_fejer / (L * sqrt(n_pts_tot)) )
    # Check E_2^{cross} and its Fourier breakdown
    E2_cross = int(np.sum(hist_z * hist_z))
    E2_diag_r0 = (int(np.sum(hist_z)) ** 2) / a2
    fft_z = np.fft.fft(hist_z.astype(np.float64))
    sq_fft = np.abs(fft_z) ** 2
    r_idx = np.arange(a2)
    mask_cop = np.array([gcd(int(r), a) == 1 for r in range(a2)], dtype=bool)
    mask_adiv = (r_idx != 0) & ((r_idx % a) == 0)
    E2_cross_cop = float(np.sum(sq_fft[mask_cop])) / a2
    E2_cross_adiv = float(np.sum(sq_fft[mask_adiv])) / a2
    rms_cross_cop = float(np.sqrt(np.mean(sq_fft[mask_cop])))
    rms_cross_adiv = float(np.sqrt(np.mean(sq_fft[mask_adiv]))) if np.any(mask_adiv) else 0.0

    T_rms_all = math.sqrt(T_all_sq / n_all)
    T_rms_cop = math.sqrt(T_cop_sq / n_cop)
    T_rms_div = math.sqrt(T_div_sq / n_div) if n_div else 0.0
    rand_T = math.sqrt(n_pts_tot / n_s)
    rand_U = math.sqrt(n_pts_tot)

    # Check a | ell slice sum: (H/a^2) * (1/C) * sum_{|ell_1|<=a^{3/4}} |U_{sf}(a ell_1)| (ref A^{11/8}=1.375 vs A^2)
    adiv_slice = float(2.0 * np.sum(U_abs[is_a_div]) * (math.ceil(a ** 1.5) / (a2 * C))) if np.any(is_a_div) else 0.0

    print(f"  [{lab:>5s}] a={a:3d}, C={C:3d}, n_s={n_s:3d}, L={L:4d}, n_pts={n_pts_tot:6d} (recip_err={recip_err_max:.1e})", flush=True)
    print(f"    U_sf RMS: all={U_rms_all:.1f} (log_a={lp(U_rms_all,a):.3f}; rand={rand_U:.1f}/{lp(rand_U,a):.3f}; tgt<2.000), "
          f"cop={U_rms_cop:.1f} ({lp(U_rms_cop,a):.3f}), a|ell={U_rms_adiv:.1f} ({lp(U_rms_adiv,a):.3f})", flush=True)
    print(f"    U_sf spikes: max={U_max_all:.1f} (log_a={lp(U_max_all,a):.3f}) at ell={U_max_ell}, "
          f"small[1..{sm}] RMS={U_rms_small:.1f} ({lp(U_rms_small,a):.3f}), max={U_max_small:.1f} at ell={U_max_sm_ell}", flush=True)
    print(f"    T(s;ell) RMS: all={T_rms_all:.3f} ({lp(T_rms_all,a):.3f}; rand={rand_T:.3f}/{lp(rand_T,a):.3f}; tgt<0.750), "
          f"cop={T_rms_cop:.3f} ({lp(T_rms_cop,a):.3f}), div={T_rms_div:.3f} ({lp(T_rms_div,a):.3f})", flush=True)
    print(f"    a|ell Vaaler slice={adiv_slice:.2f} (log_a={lp(adiv_slice,a):.3f}; vs 1.375) | "
          f"|Fejer*U|={U_fejer_sum:.1f} ({lp(U_fejer_sum,a):.3f})", flush=True)
    print(f"    E2_cross={E2_cross} ({lp(E2_cross,a):.3f}; r=0:{E2_diag_r0:.1f}, cop:{E2_cross_cop:.1f}/{lp(E2_cross_cop,a):.3f}, "
          f"a|r:{E2_cross_adiv:.1f}/{lp(E2_cross_adiv,a):.3f}; tgt<3.750) | "
          f"RMS|sum_s S| cop={rms_cross_cop:.1f} ({lp(rms_cross_cop,a):.3f}; tgt<1.875), a|r={rms_cross_adiv:.1f} ({lp(rms_cross_adiv,a):.3f})", flush=True)


def main():
    t0 = time.time()
    print("=" * 84, flush=True)
    print("TRACK A R4 PROBE A1: Sawtooth-Free U_{sf}(ell), T(s;ell), and E_2^{cross}", flush=True)
    print("=" * 84, flush=True)
    # Warm up JIT
    dummy_t = np.array([0.1, 0.2], dtype=np.float64)
    du_r = np.zeros(4, dtype=np.float64)
    du_i = np.zeros(4, dtype=np.float64)
    dd = np.zeros(4, dtype=np.bool_)
    accumulate_T_and_U(dummy_t, 4, du_r, du_i, dd)

    for a, lab in [(37, "prime"), (53, "prime"), (71, "prime"), (101, "prime"), (131, "prime"), (151, "prime"), (35, "5*7"), (55, "5*11"), (77, "7*11")]:
        run_one(a, lab)
    print(f"\nElapsed: {time.time() - t0:.2f}s", flush=True)


if __name__ == "__main__":
    main()
