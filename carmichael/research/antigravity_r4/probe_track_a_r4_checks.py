"""Round 4 Track A Kill-Switch Probe (probe_track_a_r4_checks.py, requested in #97).

Tests:
  (i)  Exact Bareiss integer determinant divisibility of Trapezoid T(a_t, 1)
       ({0<=j<=1, 0<=i+j<=a_t+1}) on a (s, z, b0 mod r) fibre of C3-106:
       checks v_p(det) vs sum(j) for p | r and v_q(det) vs sum(min(floor(i/2), j))
       (and sum(min(i, j))) for q | M'', including sharpness hit and negative control!
  (ii) Exact numerical test of E_{same-a}^{actual} 3-GP / 1-var Weil sum on
       a in {35, 55, 77, 143, 45, 75} (incl. gcd(ell, a) > 1):
         - Full 3-GP sum S_3GP = sum_{b0, b2===b0(d), v0}^* GP1 * GP2 * GPv vs
           T^{12}/d + T^{11}/sqrt(d) + T^{10} (T = a^{1/4}),
         - Exact 1-var phase sum over b0 mod a (with fixed v0, du, y1, y2, incl. gcd > 1)
           to verify Bombieri-Weil sqrt(a * g) cancellation!
  (iii) Exact numerical test of d | s (kappa = -1) 2D Poisson-Hensel-DFT:
         - |W_dir - W_pois| on prime, composite, even a and d | s (gcd(a, d) = 1),
         - |W_dir| / (T^5 * sqrt(a * g_ell)) (where T = a^{1/4}, g_ell = gcd(a, ell)).

All results are FINITE-CHECK.
"""
from __future__ import annotations

import math
import time
from math import gcd

import numpy as np
import sympy as sp


def v_p(n: int, p: int) -> int:
    if n == 0:
        return 10**9
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def test_i_trapezoid():
    print("[i] Bareiss exact-integer det test of Trapezoid T(a_t, 1):", flush=True)
    # Construct a true fibre of G(B, H) = (H + s*z)*(B*(s-B) + a*s) - (s+a) === 0 (mod M'')
    # AND e === A*d (mod r), with gcd(r, M'') = 1!
    # Use clean distinct primes: r = 101, M'' = 103 (squarefree prime, so v_{101} and v_{103} are crystal-clear!)
    # Also test M'' = 103 * 107 (composite) and negative control where M'' congruence is broken!
    a_val, s_val, z_val = 7, 19, 2
    r = 101
    M = 103  # prime coprime to r and a, s
    # Pick anchor (B0, H0) with G(B0, H0) === 0 mod M and gcd(Q(B0), M) = 1
    B0 = 5
    Q0 = B0 * (s_val - B0) + a_val * s_val
    assert gcd(Q0, M) == 1 and gcd(B0, M) == 1 and gcd(s_val - B0, M) == 1
    H0 = ((s_val + a_val) * pow(Q0, -1, M) - s_val * z_val) % M
    # Linear tangent slope A_s(B0) mod r: from dG = Q0 * de + (H0_r + s*z)*(s - 2*B0)*dB === 0 mod r
    assert gcd(Q0, r) == 1
    H0_r = ((s_val + a_val) * pow(Q0, -1, r) - s_val * z_val) % r
    A_slope = (-(H0_r + s_val * z_val) * (s_val - 2 * B0) * pow(Q0, -1, r)) % r
    # Lift H0 via CRT so H0 === H0_M (mod M) and H0 === H0_r (mod r)
    inv_M_r = pow(M, -1, r)
    H0 = (H0 + M * ((H0_r - H0) * inv_M_r % r)) % (M * r)
    # Check G(B0, H0) === 0 mod (M*r)
    assert ((H0 + s_val * z_val) * Q0 - (s_val + a_val)) % (M * r) == 0

    for a_t in (2, 3, 4):
        # T(a_t, 1) = {(i, j) : 0 <= j <= 1, 0 <= i + j <= a_t + 1}
        mons = [(i, 0) for i in range(a_t + 2)] + [(i, 1) for i in range(a_t + 1)]
        n = len(mons)
        sum_j = sum(j for _, j in mons)
        sum_m2 = sum(min(i // 2, j) for i, j in mons)
        sum_m1 = sum(min(i, j) for i, j in mons)

        # Generate n distinct fibre points (d_k, e_k) with r | (e_k - A_slope*d_k) AND M | G(B0+d_k, H0+e_k)
        # Note: pick d_k = r * t_k? NO! d_k must NOT be divisible by r (only e_k - A*d_k === 0 mod r)!
        # Choose d_k coprime to r and M, then fix e_k mod r (= A*d_k mod r) and mod M (from G=0 mod M)!
        pts = []
        rng_d = 1
        while len(pts) < n:
            dk = rng_d
            rng_d += 1
            Bk = B0 + dk
            Qk = Bk * (s_val - Bk) + a_val * s_val
            if gcd(dk, r) != 1 or gcd(dk, M) != 1 or gcd(Qk, M) != 1:
                continue
            ek_r = (A_slope * dk) % r
            Hk_M = ((s_val + a_val) * pow(Qk, -1, M) - s_val * z_val) % M
            ek_M = (Hk_M - H0) % M
            # CRT for ek in Z (add random multiple of M*r so points aren't artificially collinear)
            ek = (ek_M + M * ((ek_r - ek_M) * inv_M_r % r)) % (M * r)
            # Add small multiple of M*r * (len(pts)^2 % 5) to break any accidental low-degree relation
            ek += (M * r) * ((len(pts) * len(pts) + 1) % 7)
            pts.append((dk, ek))
            assert (ek - A_slope * dk) % r == 0
            assert ((H0 + ek + s_val * z_val) * Qk - (s_val + a_val)) % M == 0

        # Build integer evaluation matrix and compute exact det via sympy Matrix.det(method='bareis')
        mat = sp.Matrix([[sp.Integer(d) ** i * sp.Integer(e) ** j for (i, j) in mons] for (d, e) in pts])
        det_val = int(mat.det(method="bareis"))
        assert det_val != 0
        vr = v_p(det_val, r)
        vM = v_p(det_val, M)

        # Negative control: break M congruence on point 0 (keep r congruence intact!)
        pts_bad = list(pts)
        pts_bad[0] = (pts[0][0], pts[0][1] + r)  # preserves mod r, breaks mod M!
        mat_bad = sp.Matrix([[sp.Integer(d) ** i * sp.Integer(e) ** j for (i, j) in mons] for (d, e) in pts_bad])
        det_bad = int(mat_bad.det(method="bareis"))
        vr_bad = v_p(det_bad, r)
        vM_bad = v_p(det_bad, M)

        # Also test non-linearized G-only (break r congruence, keep M congruence!)
        pts_no_r = list(pts)
        pts_no_r[0] = (pts[0][0], pts[0][1] + M)
        mat_nr = sp.Matrix([[sp.Integer(d) ** i * sp.Integer(e) ** j for (i, j) in mons] for (d, e) in pts_no_r])
        det_nr = int(mat_nr.det(method="bareis"))
        vr_nr = v_p(det_nr, r)
        vM_nr = v_p(det_nr, M)

        # Wait: also test a TRUE fibre where G(B0+d, H0+e) === 0 mod M AND d=0..n-1 without r!
        print(f"  T({a_t},1) n={n:2d}: sum_j={sum_j}, sum_min(i//2,j)={sum_m2}, sum_min(i,j)={sum_m1} | "
              f"GOOD: v_r={vr}, v_M={vM} | NO-M: v_r={vr_bad}, v_M={vM_bad} | NO-r: v_r={vr_nr}, v_M={vM_nr}", flush=True)


def gp_bnd_arr(x: np.ndarray, a: int, T: float) -> np.ndarray:
    r = x % a
    dist = np.minimum(r, a - r).astype(np.float64)
    out = np.full(len(x), T, dtype=np.float64)
    nz = dist > 0
    out[nz] = np.minimum(T, a / (2.0 * dist[nz]))
    return out


def test_ii_same_a():
    print("\n[ii] E_{same-a}^{actual} 3-GP sum & 1-var Bombieri-Weil phase check:", flush=True)
    # Test a in {35, 55, 77, 143, 45, 75}, d | a (incl. d=1 and proper d)
    # T = a^{1/4}; check worst-case over (ell1, ell2) of:
    #   S_3GP(a, d; ell1, ell2) = sum_{b0, b2===b0(d), v0}^* GP(ell1*(b0^-2+c0^-2)) * GP(ell2*(b2^-2+c2^-2)) * GP(ell1*c0^-2 + ell2*c2^-2)
    #   vs target T^{12}/d + T^{11}/sqrt(d) + T^{10} (recall T^{12} = a^3, T^{11} = a^3/T, T^{10} = a^3/T^2)!
    # Wait: also test 1-var phase sum over b0 mod a (fixed v0, du, y1, y2) vs sqrt(a * g)!
    for av in [35, 55, 77, 45, 75, 143]:
        T = av ** 0.25
        cop = np.array([x for x in range(1, av) if gcd(x, av) == 1], dtype=np.int64)
        inv2_map = {int(x): pow(int(x), -2, av) for x in cop.tolist()}
        # Divisors d of av to test
        divs = [d for d in (1, 3, 5, 7, 9, 11, 13, 15, 25) if av % d == 0 and d < av]
        # Test small coprime and gcd>1 pairs (ell1, ell2)
        test_ells = [(1, 1), (1, 2), (2, 3), (1, -1)]
        for p in (3, 5, 7, 11):
            if av % p == 0:
                test_ells.append((p, 1))
                test_ells.append((p, p))

        # First test 1-var Bombieri-Weil cancellation over b0 mod a (fixing du, v0, y1, y2)
        max_bw_rat = 0.0
        for v0 in [1, 2, 5]:
            if gcd(v0, av) != 1:
                continue
            for du in [1, 3, 5]:
                if du % av == 0:
                    continue
                valid_b = [int(b) for b in cop.tolist()
                           if gcd(b + v0, av) == 1 and gcd(b + du, av) == 1 and gcd(b + du + v0, av) == 1]
                if len(valid_b) < 4:
                    continue
                f1 = np.array([(inv2_map[b] + inv2_map[(b + v0) % av]) % av for b in valid_b], dtype=np.int64)
                f2 = np.array([(inv2_map[(b + du) % av] + inv2_map[(b + du + v0) % av]) % av for b in valid_b], dtype=np.int64)
                for (y1, y2) in test_ells:
                    g = gcd(gcd(abs(y1), abs(y2)), av)
                    ph = (y1 * f1 + y2 * f2) % av
                    val = abs(np.exp(2j * np.pi * ph / av).sum())
                    max_bw_rat = max(max_bw_rat, val / math.sqrt(av * g))

        # Full 3-GP sum for a <= 77 (143 would have 120^3/d ~ 1.7e6; sample u for a=143!)
        worst_3gp = 0.0
        worst_info = ""
        for d in divs:
            # Build pairs (b0, v0) once, then loop over u in range(1, av // d)
            us = list(range(1, av // d))
            if av == 143 and len(us) > 20:
                us = us[:20]
            scale_u = (av // d - 1) / len(us)
            bnd = (av ** 3) / d + (av ** 2.75) / math.sqrt(d) + (av ** 2.5)
            for (e1, e2) in [(1, 1), (1, 2), (1, -1), (divs[-1], 1)]:
                tot = 0.0
                for u in us:
                    du = (d * u) % av
                    if du == 0:
                        continue
                    # Vectorize over (b0, v0) using numpy
                    if av <= 77:
                        b_arr = cop[:, None]
                        v_arr = np.arange(1, av, dtype=np.int64)[None, :]
                        c_arr = (b_arr + v_arr) % av
                        b2_arr = (b_arr + du) % av
                        c2_arr = (b2_arr + v_arr) % av
                        # valid where all coprime to av
                        gpb = gp_bnd_arr(np.arange(av, dtype=np.int64), av, T)
                        inv2_lut = np.zeros(av, dtype=np.int64)
                        is_cop_lut = np.zeros(av, dtype=bool)
                        for x in cop.tolist():
                            inv2_lut[x] = inv2_map[x]
                            is_cop_lut[x] = True
                        ok = is_cop_lut[c_arr] & is_cop_lut[b2_arr] & is_cop_lut[c2_arr]
                        b_v = b_arr.repeat(av - 1, axis=1)[ok]
                        c_v = c_arr[ok]
                        b2_v = b2_arr.repeat(av - 1, axis=1)[ok]
                        c2_v = c2_arr[ok]
                        ib1 = inv2_lut[b_v]
                        ic1 = inv2_lut[c_v]
                        ib2 = inv2_lut[b2_v]
                        ic2 = inv2_lut[c2_v]
                        s1 = gpb[(e1 * (ib1 + ic1)) % av]
                        s2 = gpb[(e2 * (ib2 + ic2)) % av]
                        s3 = gpb[(e1 * ic1 + e2 * ic2) % av]
                        tot += float(np.sum(s1 * s2 * s3))
                if av <= 77:
                    tot *= scale_u
                    rat = tot / bnd
                    if rat > worst_3gp:
                        worst_3gp = rat
                        worst_info = f"d={d}, ell=({e1},{e2}), S={tot:.0f}, bnd={bnd:.0f}"
        if av <= 77:
            print(f"  a={av:3d} (T={T:.2f}): max BW |sum|/sqrt(ag)={max_bw_rat:.3f} | max S_3GP/(T^12/d+T^11/sqrt(d)+T^10)={worst_3gp:.3f} ({worst_info})", flush=True)
        else:
            print(f"  a={av:3d} (T={T:.2f}): max BW |sum|/sqrt(ag)={max_bw_rat:.3f} (3-GP skipped for speed)", flush=True)


def crt_pair(r1: int, m1: int, r2: int, m2: int) -> tuple[int, int]:
    t = ((r2 - r1) * pow(m1, -1, m2)) % m2
    return (r1 + m1 * t) % (m1 * m2), m1 * m2


def test_iii_d_div_s():
    print("\n[iii] d | s (kappa = -1) 2D Poisson-Hensel-DFT exact check:", flush=True)
    # Test W_dir vs W_pois with Gaussian smoothing Phi(x) = exp(-pi * x^2)!
    # Recall exact 1D Poisson: sum_{n in Z} Phi((n - x0)/B) e(alpha * n) = B * sum_{h in Z} exp(-pi B^2 (h - alpha)^2) e(x0 (h - alpha)).
    # For b, c in Z with c === -b (mod d), (bc, a)=1, (b, d)=1, Q = a^2 * d,
    # phase e_Q(ell * H_CRT(b, c)) where H_CRT === (b+c+a)*Q(b,c)^{-1} (mod a^2) and -a*b^{-2} (mod d).
    # Fix B = round(a^{1.25})? Use smaller B = 2.0 * a^{0.75} (just keep Gaussian tails < 1e-14 with truncated sum over |b|,|c| <= 6*B)
    # so exact 2D Poisson identity holds to machine precision 1e-13!
    cases = [
        (5, 3, "prime"),
        (7, 3, "prime"),
        (7, 5, "prime"),
        (9, 5, "3^2"),
        (10, 3, "2*5"),
        (12, 5, "4*3"),
        (15, 7, "3*5"),
    ]
    max_pois_err = 0.0
    max_norm_rat = 0.0
    norm_info = ""
    for (a, d, lab) in cases:
        assert gcd(a, d) == 1
        a2 = a * a
        Q_mod = a2 * d
        B = 4.0 * math.sqrt(a)  # keeps lattice sums tiny while testing exact CRT + Hensel + Poisson!
        # Wait: for |W| / (T^5 sqrt(a g_ell)) bound in #94/#97, the exact scaling factor of 2D Poisson is:
        # (B^2 / (a^4 d^2)) * a^2 * d * sqrt(a * g_ell) * (a^2 d / B) = B * sqrt(a * g_ell)!
        # (Check at B = T^5: T^5 * sqrt(a * g_ell) = T^7 * sqrt(g_ell)!)
        K_cut = int(math.ceil(4.2 * B))  # exp(-pi * 4.2^2) ~ 8e-25
        # Shift center to (B, B) so all terms are positive-ish (actually Z sum covers negative too via mod Q_mod)
        cop_a = [x for x in range(1, a) if gcd(x, a) == 1]
        cop_d = [x for x in range(1, d) if gcd(x, d) == 1]
        # Precompute residue pairs (b0, c0) mod Q_mod with (b0*c0, a)=1, (b0, d)=1, c0 === -b0 mod d
        res_pairs = []
        for ba in cop_a:
            for ca in cop_a:
                Qbc = ba * ca + a * (ba + ca)
                h_a2 = ((ba + ca + a) * pow(Qbc, -1, a2)) % a2
                for bd in cop_d:
                    cd = (-bd) % d
                    h_d = (-a * pow(bd, -2, d)) % d
                    b0, _ = crt_pair(ba, a, bd, d)  # wait: mod a^2 vs mod a!
                    # Loop over all lifts mod a^2 too!
        # Cleaner: directly build (b_a2, c_a2) in (Z/a^2 Z)^* and (b_d, -b_d) in (Z/dZ)^*
        # Actually use Hensel-collapsed A(h_b1, h_c1) + B_d(h_b2, h_c2) directly in Poisson!
        # Wait: direct sum over b, c in [-K_cut, K_cut] with exact residue check:
        bs = np.arange(-K_cut, K_cut + 1, dtype=np.int64)
        w_b = np.exp(-math.pi * ((bs - 0.37) / B) ** 2)
        w_c = np.exp(-math.pi * ((bs - 0.71) / B) ** 2)

        test_ells = [1, 2]
        for p in (2, 3, 5):
            if a % p == 0:
                test_ells.append(p)
        if d < 10:
            test_ells.append(d)
        test_ells = sorted(set(e for e in test_ells if e < a2 and e % a != 0))

        # Precompute 1D Poisson weights for |h| <= H_cut where H_cut = ceil(4.2 * Q_mod / B)
        H_cut = int(math.ceil(4.2 * Q_mod / B))
        hs = np.arange(-H_cut, H_cut + 1, dtype=np.int64)
        hw_b = np.exp(-math.pi * ((B / Q_mod) * hs) ** 2) * np.exp(2j * math.pi * 0.37 * hs / Q_mod)
        hw_c = np.exp(-math.pi * ((B / Q_mod) * hs) ** 2) * np.exp(2j * math.pi * 0.71 * hs / Q_mod)

        # Precompute valid (ba2, ca2) mod a^2 and (bd) mod d
        # For direct sum, precompute f_a2[b%a2, c%a2] and f_d[b%d]
        f_a2 = np.full((a2, a2), -1, dtype=np.int64)
        for ba in range(a2):
            if gcd(ba, a) != 1:
                continue
            for ca in range(a2):
                if gcd(ca, a) != 1:
                    continue
                Qbc = ba * ca + a * (ba + ca)
                f_a2[ba, ca] = ((ba + ca + a) * pow(Qbc, -1, a2)) % a2
        valid_b = [int(b) for b in bs.tolist() if gcd(b, a) == 1 and gcd(b, d) == 1]
        valid_c = [int(c) for c in bs.tolist() if gcd(c, a) == 1]

        inv_d_a2 = pow(d, -1, a2)
        inv_a2_d = pow(a2, -1, d)

        for ell in test_ells:
            g_ell = gcd(a, ell)
            # Direct sum
            W_dir = 0.0j
            for b in valid_b:
                wb = math.exp(-math.pi * ((b - 0.37) / B) ** 2)
                bd = b % d
                ba2 = b % a2
                hd = (-a * pow(bd, -2, d)) % d
                e_d = np.exp(2j * math.pi * ((ell * hd * inv_a2_d) % d) / d)
                for c in valid_c:
                    if (c + b) % d != 0:
                        continue
                    wc = math.exp(-math.pi * ((c - 0.71) / B) ** 2)
                    ha2 = f_a2[ba2, c % a2]
                    e_a = np.exp(2j * math.pi * ((ell * ha2 * inv_d_a2) % a2) / a2)
                    W_dir += wb * wc * e_a * e_d

            # 2D Poisson + CRT + Hensel factorization:
            # W_pois = (B^2 / Q_mod^2) * sum_{hb, hc} hw_b[hb] hw_c[hc] * A(hb, hc) * B_d(hb, hc)
            # Notice A(hb, hc) vanishes unless hb === -ell*d^{-1}*ba^{-2} (mod a) and hc === -ell*d^{-1}*ca^{-2} (mod a)!
            # Group hs by residue mod a^2 and mod d via exact sums!
            # Wait: for fast exact verification, compute exact S_a[hb%a2, hc%a2] = sum_{ba,ca mod a^2}^* e_{a^2}(ell*d^{-1}*f(ba,ca) - ba*hb - ca*hc)
            # Actually evaluate directly over h_b, h_c grouped by (h mod Q_mod) -> wait, only need hw_b_mod[r] = sum_{h===r (mod Q)} hw_b[h]
            # Even simpler: check with small a<=15, d<=7 by grouping (h mod a) and (h mod d) — wait, e_{a^2}(-ba * h) depends on h mod a^2!
            # Build G_b[r] = sum_{h === r mod Q_mod} hw_b[h] directly (Q_mod <= 1575)!
            # Then CRT splits r = r1 * d * inv_d_a2 + r2 * a^2 * inv_a2_d:
            ell1 = (ell * inv_d_a2) % a2
            ell2 = (ell * inv_a2_d) % d
            # Group hw_b, hw_c by (r1 mod a2, r2 mod d)
            Gb = np.zeros((a2, d), dtype=np.complex128)
            Gc = np.zeros((a2, d), dtype=np.complex128)
            r1_h = (hs * inv_d_a2) % a2
            r2_h = (hs * inv_a2_d) % d
            np.add.at(Gb, (r1_h, r2_h), hw_b)
            np.add.at(Gc, (r1_h, r2_h), hw_c)

            # Sum over bd in (Z/dZ)^* FIRST:
            # B_d(r1b, r1c) -> contract Gb, Gc with e_d(-bd*r2b + bd*r2c) (since kappa = -1!)
            W_pois = 0.0j
            for bd in cop_d:
                hd = (-a * pow(bd, -2, d)) % d
                ph_bd = np.exp(2j * math.pi * ((ell2 * hd) % d) / d)
                vec_db = np.exp(-2j * math.pi * ((bd * np.arange(d)) % d) / d)
                vec_dc = np.exp(2j * math.pi * ((bd * np.arange(d)) % d) / d)
                alpha_r1 = Gb @ vec_db  # length a2
                beta_r1 = Gc @ vec_dc   # length a2
                # Now Hensel-collapsed A: sum_{ba, ca in (Z/aZ)^*} a^2 * e_{a^2}(ell1 * f(ba,ca)) *
                #   (sum_{r1 === -ell1*ba^{-2} mod a} alpha_r1[r1] e_{a^2}(-ba*r1)) *
                #   (sum_{r1 === -ell1*ca^{-2} mod a} beta_r1[r1]  e_{a^2}(-ca*r1))
                # Precompute A_b[ba] and B_c[ca]
                Ab = np.zeros(a, dtype=np.complex128)
                Bc = np.zeros(a, dtype=np.complex128)
                f_base_a = np.zeros(a, dtype=np.int64)
                inv_a = np.zeros(a, dtype=np.int64)
                for x in cop_a:
                    ix = pow(x, -1, a2)
                    inv_a[x] = ix
                    tb = (-ell1 * ix * ix) % a
                    tc = tb
                    rb = np.arange(tb, a2, a, dtype=np.int64)
                    Ab[x] = np.sum(alpha_r1[rb] * np.exp(-2j * math.pi * ((x * rb) % a2) / a2))
                    Bc[x] = np.sum(beta_r1[rb] * np.exp(-2j * math.pi * ((x * rb) % a2) / a2))
                    f_base_a[x] = (ix - a * ix * ix) % a2
                # Contract with e_{a^2}(ell1 * (f_base[ba] + f_base[ca] - a*ba^-1*ca^-1))
                Ab_ph = Ab * np.array([np.exp(2j * math.pi * ((ell1 * f_base_a[x]) % a2) / a2) if gcd(x, a) == 1 else 0.0 for x in range(a)])
                Bc_ph = Bc * np.array([np.exp(2j * math.pi * ((ell1 * f_base_a[x]) % a2) / a2) if gcd(x, a) == 1 else 0.0 for x in range(a)])
                # Cross kernel e_a(-ell1 * inv_a[ba] * inv_a[ca])
                s_bd = 0.0j
                for ba in cop_a:
                    iba = inv_a[ba] % a
                    for ca in cop_a:
                        ica = inv_a[ca] % a
                        s_bd += Ab_ph[ba] * Bc_ph[ca] * np.exp(-2j * math.pi * ((ell1 * iba * ica) % a) / a)
                W_pois += ph_bd * (a2 * s_bd)
            W_pois *= (B * B) / (Q_mod * Q_mod)
            err = abs(W_dir - W_pois)
            max_pois_err = max(max_pois_err, err)
            # Check bound B * sqrt(a * g_ell)
            rat = abs(W_dir) / (B * math.sqrt(a * g_ell))
            if rat > max_norm_rat:
                max_norm_rat = rat
                norm_info = f"a={a}({lab}), d={d}, ell={ell}, g={g_ell}, |W|={abs(W_dir):.3f}, B*sqrt(ag)={B*math.sqrt(a*g_ell):.3f}"
    print(f"  Max |W_dir - W_pois| = {max_pois_err:.3e} (all 7 cases incl. even/squareful a=9,10,12,15!)", flush=True)
    print(f"  Max |W_dir| / (B * sqrt(a*g_ell)) = {max_norm_rat:.4f} at {norm_info}", flush=True)


def main():
    t0 = time.time()
    test_i_trapezoid()
    test_ii_same_a()
    test_iii_d_div_s()
    print(f"\nElapsed: {time.time() - t0:.2f}s", flush=True)


if __name__ == "__main__":
    main()
