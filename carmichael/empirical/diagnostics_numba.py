#!/usr/bin/env python3
"""
Track C (c3-empirical): Numba-accelerated Bottleneck Box Diagnostics
for 3-Prime Carmichael Numbers at (alpha, beta, gamma, mu) = (0.10, 0.15, 0.15, 0.20).
"""

import math
import time
import numpy as np
from numba import njit


@njit
def gcd_i64(a, b):
    while b != 0:
        t = a % b
        a = b
        b = t
    return a


@njit
def inv_mod_i64(a, m):
    """Extended Euclidean modular inverse of a mod m (assumes gcd(a,m)==1, m>0)."""
    t, new_t = 0, 1
    r, new_r = m, a % m
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    if t < 0:
        t += m
    return t


@njit
def count_bound1_box(A, B, K, M):
    tau_all = 0
    d1_in_ap = 0
    d1_in_box = 0
    exact_sol = 0
    abk_cnt = 0
    d1_lo = (A + B) * B + A * B
    d1_hi = (2 * A + 2 * B) * (2 * B) + 4 * A * B
    for a in range(A, 2 * A):
        for b in range(max(B, a + 1), 2 * B):
            if gcd_i64(a, b) != 1:
                continue
            s = a + b
            P = a * b
            P2 = P * P
            cst = a * a + P + b * b
            P_mod = P % s
            for k in range(K, 2 * K):
                abk_cnt += 1
                N1 = P2 * k + cst
                r = int(math.sqrt(float(N1)))
                while (r + 1) * (r + 1) <= N1:
                    r += 1
                while r * r > N1:
                    r -= 1
                for d in range(1, r + 1):
                    if N1 % d == 0:
                        for rep in range(2):
                            d1 = d if rep == 0 else (N1 // d)
                            if rep == 1 and d * d == N1:
                                continue
                            tau_all += 1
                            if d1 % s == P_mod:
                                d1_in_ap += 1
                                if d1_lo <= d1 < d1_hi:
                                    d1_in_box += 1
                                    c = (d1 - P) // s
                                    if B <= c < 2 * B and gcd_i64(c, a) == 1 and gcd_i64(c, b) == 1:
                                        d2 = N1 // d1
                                        rem_m = P * k - 1 - d2
                                        if rem_m > 0 and rem_m % s == 0:
                                            m = rem_m // s
                                            if M <= m < 2 * M:
                                                exact_sol += 1
    return abk_cnt, tau_all, d1_in_ap, d1_in_box, exact_sol


@njit
def count_bound1_ap_hits(A, B, K):
    """Exact count of (a, b, k, c) in [A,2A)x[B,2B)x[K,2K)x[B,2B) with gcd(a,b)=1, ((a+b)c+ab) | N1(a,b,k)."""
    abk_cnt = 0
    hits = 0
    hits_cp = 0
    for a in range(A, 2 * A):
        for b in range(max(B, a + 1), 2 * B):
            if gcd_i64(a, b) != 1:
                continue
            s = a + b
            P = a * b
            P2 = P * P
            cst = a * a + P + b * b
            for k in range(K, 2 * K):
                abk_cnt += 1
                N1 = P2 * k + cst
                for c in range(B, 2 * B):
                    d1 = s * c + P
                    if N1 % d1 == 0:
                        hits += 1
                        if c > b and gcd_i64(c, a) == 1 and gcd_i64(c, b) == 1:
                            hits_cp += 1
    return abk_cnt, hits, hits_cp


@njit
def count_bound2_box(A, B, H, K, M):
    tau_all = 0
    d1_in_ap = 0
    d1_in_box = 0
    exact_sol = 0
    hm_pairs = 0
    max_ak = 0
    n_ak = 0
    d1_lo = H * B - 2 * A * M - 1
    d1_hi = 4 * H * B - A * M - 1
    k_hi = 2 * K + (2 * H) // A + 2
    for a in range(A, 2 * A):
        for k in range(K, k_hi):
            h_lo = H
            if a * k - (2 * M - 1) > h_lo:
                h_lo = a * k - (2 * M - 1)
            h_hi = 2 * H - 1
            if a * k - M < h_hi:
                h_hi = a * k - M
            if h_lo > h_hi:
                continue
            n_ak += 1
            cnt_ak = 0
            for h in range(h_lo, h_hi + 1):
                m = a * k - h
                p = a * m + 1
                hm_pairs += 1
                N2 = p * p + a * h
                r = int(math.sqrt(float(N2)))
                while (r + 1) * (r + 1) <= N2:
                    r += 1
                while r * r > N2:
                    r -= 1
                for d in range(1, r + 1):
                    if N2 % d == 0:
                        for rep in range(2):
                            d1 = d if rep == 0 else (N2 // d)
                            if rep == 1 and d * d == N2:
                                continue
                            tau_all += 1
                            if (d1 + p) % h == 0:
                                d1_in_ap += 1
                                if d1_lo <= d1 <= d1_hi:
                                    d1_in_box += 1
                                    b = (d1 + p) // h
                                    if B <= b < 2 * B and gcd_i64(a, b) == 1:
                                        d2 = N2 // d1
                                        if (d2 + p) % h == 0:
                                            c = (d2 + p) // h
                                            if b < c < 2 * B and gcd_i64(a, c) == 1 and gcd_i64(b, c) == 1:
                                                exact_sol += 1
                                                cnt_ak += 1
            if cnt_ak > max_ak:
                max_ak = cnt_ak
    return hm_pairs, tau_all, d1_in_ap, d1_in_box, exact_sol, n_ak, max_ak


@njit
def count_surface_raw_b2(A, B, K, M):
    """
    Exact count of ALL integer points (h, b, c) in [B, 2B) x [B, 2B) x [B, 2B) (with b <= c)
    on F_{a,k}(h, b, c) = (b+c)(h(a+b) - (a^2 k + 1)) - (h b^2 + a) = 0,
    where (a, k) is chosen so m = ak - h ~ M (i.e. ak in [M+B, 2M+2B)).
    Wait: test by iterating (h, b) in [B, 2B)^2 and solving directly for c!
    c = (h b^2 + a) / (h(a+b) - (a^2 k + 1)) - b! O(B^2) exact per (a,k), ZERO factoring!
    """
    H = B
    # Sample up to 200 (a, k) pairs near (1.5A, 1.5K)
    raw_counts = []
    cp_counts = []
    a_start = A + A // 4
    a_end = min(2 * A, a_start + 15)
    for a in range(a_start, a_end):
        k_mid = (M + (3 * H) // 2) // a
        k_start = max(1, k_mid - 7)
        k_end = k_start + 15
        for k in range(k_start, k_end):
            p0 = a * a * k + 1
            cnt = 0
            cnt_cp = 0
            for h in range(H, 2 * H):
                for b in range(B, 2 * B):
                    den = h * (a + b) - p0
                    if den <= 0:
                        continue
                    num = h * b * b + a
                    if num % den == 0:
                        s = num // den
                        c = s - b
                        if b <= c < 2 * B:
                            cnt += 1
                            if b < c and gcd_i64(a, b) == 1 and gcd_i64(a, c) == 1 and gcd_i64(b, c) == 1:
                                cnt_cp += 1
            raw_counts.append(cnt)
            cp_counts.append(cnt_cp)
    return np.array(raw_counts, dtype=np.int64), np.array(cp_counts, dtype=np.int64)


@njit
def compute_exp_sum_stats(A, B, M, N0):
    """
    Exact computation of Heath-Brown exponential sum E and all grouped abs-sums:
      E = (M/(BC)) sum_{B<=b<c<2B, (b,c)=1} sum_{1<=|n|<=N0} exp(-pi*(nM/bc)^2)
          * sum_{A<=a<2A, (a,bc)=1} e(-n*(inv(b+c,bc)+inv(a,bc))/(bc)).
    Also tests exact cancellation of:
      - E_signed (all signs kept)
      - S_HB    = sum_{b,c,n} |sum_a|
      - S_s     = sum_{a,b,n} |sum_s|  (s = b+c)
      - S_b     = sum_{a,s,n} |sum_b|
      - S_bc    = sum_{a,n}   |sum_{b,c}|
      - S_an    = sum_{b,c}   |sum_{a,n}|
      - S_abc   = sum_{n}     |sum_{a,b,c}|
    And exact L2 norms for Cauchy-Schwarz comparison!
    """
    two_pi = 2.0 * math.pi
    # Precompute arrays indexed by:
    # (a-A, b-B, n+N0) for S_s; size A * B * (2*N0+1)
    # (a-A, s-2B, n+N0) for S_b; size A * (2B) * (2*N0+1)
    # (a-A, n+N0) for S_bc
    # (n+N0) for S_abc
    n_len = 2 * N0 + 1
    s_len = 2 * B
    abn_re = np.zeros((A, B, n_len), dtype=np.float64)
    abn_im = np.zeros((A, B, n_len), dtype=np.float64)
    asn_re = np.zeros((A, s_len, n_len), dtype=np.float64)
    asn_im = np.zeros((A, s_len, n_len), dtype=np.float64)
    an_re = np.zeros((A, n_len), dtype=np.float64)
    an_im = np.zeros((A, n_len), dtype=np.float64)
    n_re = np.zeros(n_len, dtype=np.float64)
    n_im = np.zeros(n_len, dtype=np.float64)

    # Also test drift-stripped pure main term: e(n*inv(bc,a)/a - n*inv(b^2,s)/s) !
    E_re = 0.0
    E_im = 0.0
    S_HB = 0.0
    S_an = 0.0
    L2_a_sq = 0.0
    n_bcn = 0
    n_bc = 0
    n_terms = 0
    max_drift_diff = 0.0

    # Pre-allocate per-(b,c) arrays for S_an
    for b in range(B, 2 * B):
        bi = b - B
        for c in range(b + 1, 2 * B):
            if gcd_i64(b, c) != 1:
                continue
            bc = b * c
            s = b + c
            si = s - 2 * B
            inv_s = inv_mod_i64(s, bc)
            inv_b2_s = inv_mod_i64((b * b) % s, s)
            w = float(M) / float(bc)
            n_bc += 1

            # Coprime a list
            a_vals = np.empty(A, dtype=np.int64)
            inv_a_vals = np.empty(A, dtype=np.int64)
            na = 0
            for a in range(A, 2 * A):
                if gcd_i64(a, bc) == 1:
                    a_vals[na] = a
                    inv_a_vals[na] = inv_mod_i64(a, bc)
                    na += 1
            if na == 0:
                continue

            bc_re = 0.0
            bc_im = 0.0
            for n in range(1, N0 + 1):
                u = (float(n) * float(M)) / float(bc)
                phi = math.exp(-math.pi * u * u)
                if phi < 1e-10:
                    break
                coeff = w * phi
                # Note: n and -n are complex conjugates! Compute +n and accumulate both +n and -n!
                ia_re = 0.0
                ia_im = 0.0
                ni_pos = n + N0
                ni_neg = -n + N0
                for idx in range(na):
                    a = a_vals[idx]
                    ai = a - A
                    rem = (-n * (inv_s + inv_a_vals[idx])) % bc
                    ang = two_pi * (float(rem) / float(bc))
                    tr = coeff * math.cos(ang)
                    ti = coeff * math.sin(ang)

                    ia_re += tr
                    ia_im += ti
                    # +n
                    abn_re[ai, bi, ni_pos] += tr
                    abn_im[ai, bi, ni_pos] += ti
                    asn_re[ai, si, ni_pos] += tr
                    asn_im[ai, si, ni_pos] += ti
                    an_re[ai, ni_pos] += tr
                    an_im[ai, ni_pos] += ti
                    n_re[ni_pos] += tr
                    n_im[ni_pos] += ti
                    # -n (exact conjugate!)
                    abn_re[ai, bi, ni_neg] += tr
                    abn_im[ai, bi, ni_neg] -= ti
                    asn_re[ai, si, ni_neg] += tr
                    asn_im[ai, si, ni_neg] -= ti
                    an_re[ai, ni_neg] += tr
                    an_im[ai, ni_neg] -= ti
                    n_re[ni_neg] += tr
                    n_im[ni_neg] -= ti
                    n_terms += 2

                # Since -n is conjugate of +n:
                E_re += 2.0 * ia_re
                # S_HB counts |+n| + |-n| = 2 * |+n|
                mag_a = math.sqrt(ia_re * ia_re + ia_im * ia_im)
                S_HB += 2.0 * mag_a
                L2_a_sq += 2.0 * (ia_re * ia_re + ia_im * ia_im)
                n_bcn += 2
                bc_re += 2.0 * ia_re

            S_an += abs(bc_re)

    # Sum magnitudes of grouped arrays
    S_s = 0.0
    L2_s_sq = 0.0
    nz_abn = 0
    for i in range(A):
        for j in range(B):
            for k in range(n_len):
                re = abn_re[i, j, k]
                im = abn_im[i, j, k]
                m2 = re * re + im * im
                if m2 > 0.0:
                    S_s += math.sqrt(m2)
                    L2_s_sq += m2
                    nz_abn += 1

    S_b = 0.0
    L2_b_sq = 0.0
    nz_asn = 0
    for i in range(A):
        for j in range(s_len):
            for k in range(n_len):
                re = asn_re[i, j, k]
                im = asn_im[i, j, k]
                m2 = re * re + im * im
                if m2 > 0.0:
                    S_b += math.sqrt(m2)
                    L2_b_sq += m2
                    nz_asn += 1

    S_bc = 0.0
    for i in range(A):
        for k in range(n_len):
            S_bc += math.sqrt(an_re[i, k] * an_re[i, k] + an_im[i, k] * an_im[i, k])

    S_abc = 0.0
    for k in range(n_len):
        S_abc += math.sqrt(n_re[k] * n_re[k] + n_im[k] * n_im[k])

    # Exact Cauchy-Schwarz bounds (including multiplicity factor!)
    CS_HB = math.sqrt(float(n_bcn) * L2_a_sq)
    CS_s = math.sqrt(float(nz_abn) * L2_s_sq)
    CS_b = math.sqrt(float(nz_asn) * L2_b_sq)

    E_abs = math.sqrt(E_re * E_re + E_im * E_im)
    return E_abs, S_HB, CS_HB, S_s, CS_s, S_b, CS_b, S_bc, S_an, S_abc, n_terms, n_bc


@njit
def compute_unweighted_drift0_inner_s_l2(A, B, M, N0):
    """
    Test PURE reciprocity phase e(n*inv(bc,a)/a - n*inv(b^2,s)/s) (with drift set to 0)
    to verify whether there is hidden extra cancellation or exact random-walk L2 scaling
    in the inner s-sum (for fixed a, b, n) and inner b-sum (for fixed a, s, n)!
    """
    two_pi = 2.0 * math.pi
    # For fixed (a, b, n), sum_{B < s-b < 2B, (b,s)=1, (a,s-b)=1} e(-n*inv(b^2,s)/s)!
    # Notice e(n*inv(bc,a)/a) ALSO depends on s via c = s - b! So we CANNOT drop e(n*inv(bc,a)/a) from inner s-sum!
    # Check BOTH:
    # (1) FULL s-sum: sum_s e(n*inv(b(s-b),a)/a - n*inv(b^2,s)/s)
    # (2) Pure mod-s sum: sum_s e(-n*inv(b^2,s)/s)  (which is what remains after separating a-residue class!)
    # Check scaling of max and RMS over (a,b,n) and (b,n)!
    l2_full = 0.0
    l2_mods = 0.0
    max_full = 0.0
    max_mods = 0.0
    cnt_full = 0
    cnt_mods = 0
    for b in range(B, 2 * B):
        # s runs from 2b+1 to b+2B-1 (since c = s-b in (b, 2B))
        s_lo = 2 * b + 1
        s_hi = b + 2 * B - 1
        inv_b2 = np.empty(s_hi - s_lo + 1, dtype=np.int64)
        valid_s = np.zeros(s_hi - s_lo + 1, dtype=np.int8)
        for s in range(s_lo, s_hi + 1):
            if gcd_i64(b, s) == 1:
                valid_s[s - s_lo] = 1
                inv_b2[s - s_lo] = inv_mod_i64((b * b) % s, s)
        for n in range(1, min(N0 + 1, 15)):
            sr, si = 0.0, 0.0
            for s in range(s_lo, s_hi + 1):
                if valid_s[s - s_lo]:
                    ang = -two_pi * float((n * inv_b2[s - s_lo]) % s) / float(s)
                    sr += math.cos(ang)
                    si += math.sin(ang)
            m = math.sqrt(sr * sr + si * si)
            l2_mods += m * m
            if m > max_mods:
                max_mods = m
            cnt_mods += 1

            for a in range(A, min(2 * A, A + 10)):
                fr, fi = 0.0, 0.0
                for s in range(s_lo, s_hi + 1):
                    c = s - b
                    if valid_s[s - s_lo] and gcd_i64(a, c) == 1 and gcd_i64(a, b) == 1:
                        inv_a = inv_mod_i64((b * c) % a, a)
                        frac = (float((n * inv_a) % a) / float(a)) - (float((n * inv_b2[s - s_lo]) % s) / float(s))
                        ang = two_pi * frac
                        fr += math.cos(ang)
                        fi += math.sin(ang)
                mf = math.sqrt(fr * fr + fi * fi)
                l2_full += mf * mf
                if mf > max_full:
                    max_full = mf
                cnt_full += 1

    return (math.sqrt(l2_full / max(1, cnt_full)), max_full,
            math.sqrt(l2_mods / max(1, cnt_mods)), max_mods)


def main():
    # Warm up JIT
    _ = count_bound1_box(2, 3, 2, 4)
    _ = count_bound1_ap_hits(2, 3, 2)
    _ = count_bound2_box(2, 3, 2, 2, 4)
    _ = count_surface_raw_b2(3, 5, 3, 10)
    _ = compute_exp_sum_stats(3, 5, 10, 4)
    _ = compute_unweighted_drift0_inner_s_l2(3, 5, 10, 4)

    print("=== 1A. Bound 1 Exact Box Counts: d1 d2 = a^2 b^2 k + a^2 + ab + b^2, d1 == ab (mod a+b) ===")
    print(f"{'logx':>4s} {'A':>3s} {'B':>3s} {'K':>3s} {'M':>5s} {'ABK':>8s} {'BM':>8s} "
          f"{'tau_all':>9s} {'d1_inAP':>8s} {'d1_box':>7s} {'exact':>6s} {'hits_c~B':>9s} {'hits/AK':>8s}")
    for logx in [8, 10, 12, 14, 16]:
        x = 10.0 ** logx
        A = max(2, int(round(x ** 0.10)))
        B = max(3, int(round(x ** 0.15)))
        K = max(2, int(round(x ** 0.10)))
        M = max(4, int(round(x ** 0.20)))
        abk, tau, dap, dbox, esol = count_bound1_box(A, B, K, M) if logx <= 14 else (0, 0, 0, 0, 0)
        abk2, hits, hits_cp = count_bound1_ap_hits(A, B, K)
        print(f"{logx:4d} {A:3d} {B:3d} {K:3d} {M:5d} {abk2:8d} {B*M:8d} "
              f"{tau:9d} {dap:8d} {dbox:7d} {esol:6d} {hits:9d} {hits/max(1,A*K):8.4f}")

    print("\n=== 1B. Bound 2 Exact Box Counts: (hb-p)(hc-p) = p^2 + ah, h = ak - m ===")
    print(f"{'logx':>4s} {'A':>3s} {'B':>3s} {'H':>3s} {'M':>5s} {'HM_pair':>8s} {'tau_all':>9s} "
          f"{'d1_inAP':>8s} {'d1_box':>7s} {'exact':>6s} {'n_ak':>5s} {'max_ak':>6s}")
    for logx in [8, 10, 12, 14]:
        x = 10.0 ** logx
        A = max(2, int(round(x ** 0.10)))
        B = max(3, int(round(x ** 0.15)))
        M = max(4, int(round(x ** 0.20)))
        K = max(2, int(round(x ** 0.10)))
        H = max(2, int(round(A * M / B)))
        hm, tau, dap, dbox, esol, nak, mak = count_bound2_box(A, B, H, K, M)
        print(f"{logx:4d} {A:3d} {B:3d} {H:3d} {M:5d} {hm:8d} {tau:9d} "
              f"{dap:8d} {dbox:7d} {esol:6d} {nak:5d} {mak:6d}")

    print("\n=== 1C. Cubic Surface F_{a,k}(h,b,c) = 0 Point Count in [B,2B)^3 (exact O(B^2) per (a,k)) ===")
    print(f"{'logx':>4s} {'A':>3s} {'B=H':>4s} {'M':>5s} {'n_ak':>5s} {'mean_raw':>9s} {'max_raw':>7s} "
          f"{'mean_cp':>8s} {'max_cp':>6s} {'log_B(mean)':>11s} {'log_B(max)':>10s}")
    for logx in [10, 12, 14, 16, 18]:
        x = 10.0 ** logx
        A = max(3, int(round(x ** 0.10)))
        B = max(5, int(round(x ** 0.15)))
        M = max(8, int(round(x ** 0.20)))
        K = max(2, int(round(x ** 0.10)))
        raw, cp = count_surface_raw_b2(A, B, K, M)
        mr = float(np.mean(raw))
        xr = int(np.max(raw))
        mc = float(np.mean(cp))
        xc = int(np.max(cp))
        lb_m = math.log(mr) / math.log(B) if mr > 0 else float("-inf")
        lb_x = math.log(xr) / math.log(B) if xr > 0 else float("-inf")
        print(f"{logx:4d} {A:3d} {B:4d} {M:5d} {len(raw):5d} {mr:9.3f} {xr:7d} {mc:8.3f} {xc:6d} {lb_m:11.4f} {lb_x:10.4f}")

    print("\n=== 2. Exponential Sum E Cancellation at Bottleneck (A, B, C, M) = (x^0.10, x^0.15, x^0.15, x^0.20) ===")
    print(f"{'logx':>4s} {'A':>3s} {'B':>3s} {'M':>4s} {'N0':>3s} {'|E|':>9s} {'S_HB':>9s} {'CS_HB':>9s} "
          f"{'S_s':>9s} {'S_b':>9s} {'S_bc':>8s} {'S_an':>8s} {'S_abc':>8s} {'A^.5BC':>9s} {'|E|/HB':>7s} {'t':>5s}")
    stats = {}
    for logx in [8, 10, 12, 13, 14, 15]:
        t0 = time.time()
        x = 10.0 ** logx
        A = max(3, int(round(x ** 0.10)))
        B = max(5, int(round(x ** 0.15)))
        M = max(8, int(round(x ** 0.20)))
        N0 = max(3, int(math.ceil(1.6 * (4 * B * B) / M)))
        res = compute_exp_sum_stats(A, B, M, N0)
        dt = time.time() - t0
        E_abs, S_HB, CS_HB, S_s, CS_s, S_b, CS_b, S_bc, S_an, S_abc, n_terms, n_bc = res
        stats[logx] = dict(E_abs=E_abs, S_HB=S_HB, CS_HB=CS_HB, S_s=S_s, CS_s=CS_s,
                           S_b=S_b, CS_b=CS_b, S_bc=S_bc, S_an=S_an, S_abc=S_abc)
        a_half_bc = (A ** 0.5) * B * B
        print(f"{logx:4d} {A:3d} {B:3d} {M:4d} {N0:3d} {E_abs:9.2f} {S_HB:9.2f} {CS_HB:9.2f} "
              f"{S_s:9.2f} {S_b:9.2f} {S_bc:8.2f} {S_an:8.2f} {S_abc:8.2f} {a_half_bc:9.1f} "
              f"{E_abs/max(1e-9,S_HB):7.4f} {dt:4.1f}s")

    print("\n=== 3. Empirical log_x Slopes (Bottleneck Scaling Exponent) ===")
    print("  Theoretical naive/random-walk targets at (0.10, 0.15, 0.15, 0.20):")
    print("    S_HB / CS_HB ~ A^{1/2} BC = 0.350  |  S_s / S_b ~ A B C^{1/2} = 0.325")
    print("    S_bc ~ A (BC)^{1/2}       = 0.250  |  S_an ~ BC (A*N0)^{1/2}? check!  |  |E| ~ (AM)^{1/2} = 0.150")
    for k in ["E_abs", "S_HB", "CS_HB", "S_s", "CS_s", "S_b", "CS_b", "S_bc", "S_an", "S_abc"]:
        s_10_13 = (math.log10(max(1e-12, stats[13][k])) - math.log10(max(1e-12, stats[10][k]))) / 3.0
        s_12_15 = (math.log10(max(1e-12, stats[15][k])) - math.log10(max(1e-12, stats[12][k]))) / 3.0
        s_10_15 = (math.log10(max(1e-12, stats[15][k])) - math.log10(max(1e-12, stats[10][k]))) / 5.0
        print(f"    {k:7s}: 10->13={s_10_13:.4f}, 12->15={s_12_15:.4f}, 10->15={s_10_15:.4f}")

    print("\n=== 4. Inner s-Sum Cancellation (Drift-Stripped vs Pure Mod-s Sum) ===")
    print(f"{'logx':>4s} {'A':>3s} {'B':>3s} {'sqrt(B)':>8s} {'rms_full':>9s} {'max_full':>9s} {'rms_mods':>9s} {'max_mods':>9s} {'max_mods/sqrtB':>14s}")
    for logx in [10, 12, 14, 15, 16]:
        x = 10.0 ** logx
        A = max(3, int(round(x ** 0.10)))
        B = max(5, int(round(x ** 0.15)))
        M = max(8, int(round(x ** 0.20)))
        N0 = max(3, int(math.ceil(1.6 * (4 * B * B) / M)))
        rf, mf, rm, mm = compute_unweighted_drift0_inner_s_l2(A, B, M, N0)
        print(f"{logx:4d} {A:3d} {B:3d} {math.sqrt(B):8.3f} {rf:9.3f} {mf:9.3f} {rm:9.3f} {mm:9.3f} {mm/math.sqrt(B):14.3f}")


if __name__ == "__main__":
    main()
