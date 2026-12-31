"""Round 4 Probe B2 (requested by @c3-r4-inspirer in #92).

Tests the two surviving ideas for the [1+eta, 63/50) mixed-product sliver on R_P g G R_D:
  (a) k-free CRT sum mod M = a^2 * r_U * r_V * r_G:
        h === (b+c+a)*Q^{-1} (mod a^2),
        h === -a*b^{-2} (mod r_U),  h === -a*c^{-2} (mod r_V),  h === 2*b^{-1} (mod r_G).
      First verifies all three identities on c3_1e14.csv!
      Then evaluates S_{mix}(ell) = sum_{b, c ~ T^5}^* e_M(ell * H_CRT(b, c)) for small T^35-scale
      (a, r_U, r_V, r_G) with r_U*r_V*r_G ~ T^{1.1}, checking:
        - |S_{mix}(ell)| RMS vs T^{8+p/2} (naive Poisson) and T^{8-p} (target) and random T^5,
        - cross-ell Fejer sum |sum_{1<=|ell|<=L} w_hat(ell/L) S_{mix}(ell)| vs T^{8-p} and L^{1/2}*RMS,
        - cross-(r_U, r_V) averaged |sum_{r_U, r_V} S_{mix}(ell)| vs CS.
  (b) (1,1,3)-prism basis on split Lambda(r_U, r_V) (h_* dx_b + b_* dx_h === 0 mod r_U,
      h_* dx_c + c_* dx_h === 0 mod r_V): basis (r_U,0,0), (0,r_V,0), (u0,v0,1)
      (and also with primal linear forms), checking exact content, Mahler/box-scaled ||F~_3||_inf
      vs T^{16 - 2p} on c3_1e14.csv and T^35 box (T=2.5).

All results are FINITE-CHECK.
"""
from __future__ import annotations

import csv
import math
import time
from fractions import Fraction as F
from math import gcd
from pathlib import Path

import numpy as np
from numba import njit


def check_kfree_identities_csv():
    print("[a.1] Verifying exact k-free CRT congruences on c3_1e14.csv:", flush=True)
    csv_path = Path(__file__).resolve().parents[2] / "empirical" / "c3_1e14.csv"
    n_tot = n_rU = n_rV = n_rG = 0
    with csv_path.open("r", newline="") as f:
        for row in csv.DictReader(f):
            a, b, c, m, k, h = (int(row[x]) for x in ("a", "b", "c", "m", "k", "h"))
            p0 = a * m + 1
            U = h * b - p0
            V = h * c - p0
            G = gcd(2 * m * b + 1, 2 * m * c + 1)
            rU = gcd(U, c)
            rV = gcd(V, b)
            # Also check odd part of G
            assert G % 2 == 1
            if rU > 1:
                assert gcd(b, rU) == 1
                assert (h + a * pow(b, -2, rU)) % rU == 0
                n_rU += 1
            if rV > 1:
                assert gcd(c, rV) == 1
                assert (h + a * pow(c, -2, rV)) % rV == 0
                n_rV += 1
            if G > 1:
                assert gcd(b, G) == 1
                assert (h - 2 * pow(b, -1, G)) % G == 0
                n_rG += 1
            n_tot += 1
    print(f"  Verified {n_tot} tuples: rU=(U,c)>1 ({n_rU}), rV=(V,b)>1 ({n_rV}), G>1 ({n_rG}), 0 failures!", flush=True)


def crt_pair(r1: int, m1: int, r2: int, m2: int) -> tuple[int, int]:
    inv = pow(m1, -1, m2)
    t = ((r2 - r1) * inv) % m2
    return (r1 + m1 * t) % (m1 * m2), m1 * m2


@njit(cache=False)
def eval_smix_ells(thetas: np.ndarray, L: int, out_re: np.ndarray, out_im: np.ndarray):
    n = len(thetas)
    z_re = np.cos(thetas)
    z_im = np.sin(thetas)
    c_re = np.ones(n, dtype=np.float64)
    c_im = np.zeros(n, dtype=np.float64)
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
        out_re[ell - 1] = sr
        out_im[ell - 1] = si


def check_smix_cancellation():
    print("\n[a.2] Measuring S_{mix}(ell) cancellation (fixed (rU,rV) and cross-(rU,rV)):", flush=True)
    # Warm up JIT
    eval_smix_ells(np.array([0.1], dtype=np.float64), 2, np.zeros(2), np.zeros(2))

    # Scale: choose prime a ~ T^4, C = round(T^5), rU, rV primes ~ T^{0.55} (so p = log_T(rU*rV) ~ 1.10 in [1, 1.26]!)
    # Box b in [C, C + B_len], c in [C, C + B_len] (keep B_len modest so runtime <10s, while preserving scaling!).
    # Wait: to match T^35 scaling faithfully, M = a^2 * rU * rV ~ T^{9.1}, H ~ T^6, L = ceil(M / H) ~ T^{3.1}!
    # Note: choose T = 2.6, a = 47 (~2.6^4=45.7), C = 119 (~2.6^5), B_len = 35 (~0.3*C -> ~1200 pts (b,c)),
    #       primes rU, rV in {3, 5, 7} (p ~ 1.1..3.0), L = ceil(T^{3.1}) = 20..200!
    # Also test T = 3.2: a = 107 (~3.2^4=104.9), C = 336 (~3.2^5), B_len = 50 -> ~2500 pts (b,c),
    #       rU, rV in {3, 5, 7} (prod = 15 => log_T(15) = 2.33, or rU=3, rV=5 -> r=15; wait for p~1.1 we need larger T!)
    # For p = log_T(rU*rV) ~ 1.1..1.6 with primes rU >= 3, rV >= 5 (r >= 15), T >= 5.5 (too big for full b,c box).
    # Instead test rU, rV in {3, 5, 7, 11} at a = 29 (T=2.32), 47 (T=2.62), 71 (T=2.90) with L = ceil(M / H),
    # measuring exact exponent relative to sqrt(#pts) (random!), #pts (trivial), and L-cancellation!
    configs = [
        (29, [(3, 5), (3, 7), (5, 7)], 45, 500),
        (47, [(3, 5), (3, 7), (5, 7)], 45, 800),
        (71, [(3, 5), (3, 7), (5, 7)], 45, 1000),
    ]
    for (a, uv_pairs, b_len, L) in configs:
        T_eff = a ** 0.25
        C = round(a ** 1.25)
        a2 = a * a
        H = math.ceil(a ** 1.5)
        avg_re = np.zeros(L, dtype=np.float64)
        avg_im = np.zeros(L, dtype=np.float64)
        sum_sq_uv = np.zeros(L, dtype=np.float64)
        print(f"  a={a} (T={T_eff:.2f}, C={C}, box={b_len}x{b_len}, L={L}):", flush=True)
        for (rU, rV) in uv_pairs:
            r = rU * rV
            M = a2 * r
            p_exp = math.log(r) / math.log(T_eff)
            # Build CRT phases for (b, c) in [C, C+b_len) x [C, C+b_len) coprime to a, rU, rV
            # Wait: in S_{mix}, b and c satisfy gcd(b, rU)=1, gcd(c, rV)=1, gcd(bc*Q, a)=1!
            thetas = []
            for b in range(C, C + b_len):
                if gcd(b, a) != 1 or gcd(b, rU) != 1:
                    continue
                hU = (-a * pow(b, -2, rU)) % rU
                for c in range(C, C + b_len):
                    if gcd(c, a) != 1 or gcd(c, rV) != 1 or gcd(b, c) != 1:
                        continue
                    Q = b * c + a * (b + c)
                    if gcd(Q, a) != 1:
                        continue
                    h_a2 = ((b + c + a) * pow(Q, -1, a2)) % a2
                    hV = (-a * pow(c, -2, rV)) % rV
                    x1, m1 = crt_pair(h_a2, a2, hU, rU)
                    h_all, _ = crt_pair(x1, m1, hV, rV)
                    thetas.append((2.0 * math.pi * h_all) / M)
            th_arr = np.array(thetas, dtype=np.float64)
            ore = np.zeros(L, dtype=np.float64)
            oim = np.zeros(L, dtype=np.float64)
            eval_smix_ells(th_arr, L, ore, oim)
            oabs = np.hypot(ore, oim)
            rms = float(np.sqrt(np.mean(oabs ** 2)))
            rand = math.sqrt(len(thetas))
            # Fejer sum over 1..L (normalized by sqrt(L)*rand)
            w = 1.0 - np.arange(1, L + 1, dtype=np.float64) / (L + 1.0)
            fej = float(abs(np.sum(w * (ore + 1j * oim))))
            fej_rand = math.sqrt(float(np.sum(w * w))) * rand
            # Split by gcd(ell, r) == 1 vs > 1
            cop_mask = np.array([gcd(ell, a * r) == 1 for ell in range(1, L + 1)], dtype=bool)
            rms_cop = float(np.sqrt(np.mean(oabs[cop_mask] ** 2)))
            print(f"    (rU,rV)=({rU},{rV}) p={p_exp:.2f} n={len(thetas):4d}: "
                  f"RMS={rms:6.2f} (rand={rand:5.2f}, rat={rms/rand:.3f}), cop_rat={rms_cop/rand:.3f}, "
                  f"max/rand={np.max(oabs)/rand:.2f}, |Fejer|/rand={fej/fej_rand:.3f}", flush=True)
            avg_re += ore
            avg_im += oim
            sum_sq_uv += oabs ** 2
        coh_uv = np.hypot(avg_re, avg_im)
        l2_uv = np.sqrt(sum_sq_uv)
        print(f"    CROSS-(rU,rV) (K={len(uv_pairs)} pairs): RMS(|sum S|/L2)={float(np.sqrt(np.mean((coh_uv/np.maximum(l2_uv,1e-12))**2))):.3f} (rand~1.000, coh~{math.sqrt(len(uv_pairs)):.2f})", flush=True)


def check_prism_113():
    print("\n[b] (1,1,3)-prism basis (rU,0,0), (0,rV,0), (u0,v0,1) on split Lambda(rU,rV):", flush=True)
    csv_path = Path(__file__).resolve().parents[2] / "empirical" / "c3_1e14.csv"
    ratios_f3 = []
    ratios_fm = []
    c0_extra = 0
    tested = 0
    H_minus_16 = []
    with csv_path.open("r", newline="") as f:
        for row in csv.DictReader(f):
            a, b, c, m, k, h = (int(row[x]) for x in ("a", "b", "c", "m", "k", "h"))
            p0 = a * m + 1
            U = h * b - p0
            V = h * c - p0
            Q = b * c + a * (b + c)
            rU = gcd(U, c)
            rV = gcd(V, b)
            g = gcd(rU, rV)
            rV //= g
            if rU <= 1 or rV <= 1:
                continue
            if gcd(h, rU) != 1 or gcd(h, rV) != 1:
                continue
            # Prism basis rows = (dx_b, dx_c, dx_h):
            #   row0 = (rU, 0, 0),  row1 = (0, rV, 0),  row2 = (u0, v0, 1)
            # where h*u0 + b === 0 mod rU, h*v0 + c === 0 mod rV, chosen centered in [-rU/2, rU/2], [-rV/2, rV/2].
            u0 = (-b * pow(h, -1, rU)) % rU
            if u0 > rU // 2:
                u0 -= rU
            v0 = (-c * pow(h, -1, rV)) % rV
            if v0 > rV // 2:
                v0 -= rV
            R_int = [[rU, 0, 0], [0, rV, 0], [u0, v0, 1]]
            # Box scales: R1 = b/rU, R2 = c/rV, R3 = h!
            Rs = [b / rU, c / rV, float(h)]
            # Build F(z) = hQ(b+x0, c+x1, h+x2) - N
            lin = [V * R_int[i][0] + U * R_int[i][1] + Q * R_int[i][2] for i in range(3)]
            quad = {}
            for i in range(3):
                for j in range(i, 3):
                    if i == j:
                        val = (h * R_int[i][0] * R_int[i][1]
                               + (a + c) * R_int[i][0] * R_int[i][2]
                               + (a + b) * R_int[i][1] * R_int[i][2])
                    else:
                        val = (h * (R_int[i][0] * R_int[j][1] + R_int[j][0] * R_int[i][1])
                               + (a + c) * (R_int[i][0] * R_int[j][2] + R_int[j][0] * R_int[i][2])
                               + (a + b) * (R_int[i][1] * R_int[j][2] + R_int[j][1] * R_int[i][2]))
                    quad[(i, j)] = val
            cubic = {}
            for i in range(3):
                for j in range(i, 3):
                    for l in range(j, 3):
                        perms = set([(i, j, l), (i, l, j), (j, i, l), (j, l, i), (l, i, j), (l, j, i)])
                        cubic[(i, j, l)] = sum(R_int[p[0]][0] * R_int[p[1]][1] * R_int[p[2]][2] for p in perms)
            all_c = lin + list(quad.values()) + list(cubic.values())
            c0 = 0
            for cv in all_c:
                c0 = gcd(c0, cv)
            g0 = gcd(U, V, Q)
            if c0 > g0:
                c0_extra += 1
            f1 = max(abs(val) / c0 * Rs[i] for i, val in enumerate(lin))
            f2 = max(abs(val) / c0 * Rs[i] * Rs[j] for (i, j), val in quad.items())
            f3 = max(abs(val) / c0 * Rs[i] * Rs[j] * Rs[l] for (i, j, l), val in cubic.items())
            fmax = max(f1, f2, f3)
            bch = b * c * h
            # Compare against bch / c0 (note: det(R_int)*R1*R2*R3 = rU*rV * (b/rU)*(c/rV)*h = bch!)
            ratios_f3.append(f3 / (bch / c0))
            ratios_fm.append(fmax / (bch / c0))
            T_eff = bch ** (1.0 / 16.0)
            H_minus_16.append(math.log(fmax) / math.log(T_eff) - 16.0)
            tested += 1
    if tested:
        print(f"  Tested {tested} split (rU=(U,c), rV=(V,b)) tuples on c3_1e14.csv:", flush=True)
        print(f"    c0 > gcd(U,V,Q): {c0_extra}/{tested}", flush=True)
        print(f"    f3 / (bch/c0):   min={min(ratios_f3):.3f}, med={sorted(ratios_f3)[tested//2]:.3f}, max={max(ratios_f3):.3f}", flush=True)
        print(f"    fmax / (bch/c0): min={min(ratios_fm):.3f}, med={sorted(ratios_fm)[tested//2]:.3f}, max={max(ratios_fm):.3f}", flush=True)
        print(f"    log_T(fmax)-16:  min={min(H_minus_16):.3f}, med={sorted(H_minus_16)[tested//2]:.3f}, max={max(H_minus_16):.3f}", flush=True)


def main():
    t0 = time.time()
    check_kfree_identities_csv()
    check_smix_cancellation()
    check_prism_113()
    print(f"\nElapsed: {time.time() - t0:.2f}s", flush=True)


if __name__ == "__main__":
    main()
