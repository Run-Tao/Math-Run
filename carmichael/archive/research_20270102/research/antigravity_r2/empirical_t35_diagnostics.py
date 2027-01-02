#!/usr/bin/env python3
"""
Empirical diagnostics at T^35-shaped boxes:
  1. Actual C_3(x) <= 10^14 dataset (c3_1e14.csv): identities, fixed-a & (a,s) collisions,
     and neighborhood occupancy around (4, 5, 5, 7)/35.
  2. Finite T^35-shaped boxes (A,B,C,M,H,K) = (T^4, T^5, T^5, T^7, T^6, T^3):
     - Fixed-a discriminant energy E_{same-a}: relaxed vs actual-square vs actual-prime.
     - Inverse-spacing energy E_{a,s} modulo a^2 * s (diag, off-diag, |ed|-product split).
  3. Prime-h trace function K_p(k; N, R) from Dot-C3-46:
     - Normalization, reality symmetry, K_p(0), pointwise bound, exceptional lines.
     - Full completed shifted correlations (with & without additive twist).
     - Incomplete short-sum cancellation sum_{k ~ p^{1/2}} K_p(k; N, R) across k, (N,R), and p.
"""

import csv
import math
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np

CSV_PATH = Path(__file__).resolve().parents[4] / "empirical" / "c3_1e14.csv"


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    if n % 3 == 0:
        return n == 3
    d = 5
    while d * d <= n:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def isqrt_exact(n: int):
    if n < 0:
        return None
    r = math.isqrt(n)
    return r if r * r == n else None


def part1_csv_diagnostics():
    print("=== 1. ACTUAL C_3(x) <= 10^14 CSV DIAGNOSTICS ===")
    rows = []
    with CSV_PATH.open("r", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            row = {k: int(v) for k, v in r.items()}
            a, b, c, m, k, h = row["a"], row["b"], row["c"], row["m"], row["k"], row["h"]
            s = b + c
            t = 1 + k * a * a
            Q = b * c + a * s
            assert h * Q == t * s + a, f"Identity failed for {row}"
            Delta = s * s + 4 * a * s - 4 * Q
            assert Delta == (c - b) ** 2, f"Delta failed for {row}"
            row["s"] = s
            row["v"] = c - b
            row["Delta"] = Delta
            rows.append(row)

    print(f"Loaded & identity-verified {len(rows)} tuples from {CSV_PATH.name}.")
    cnt_aD = Counter((r["a"], r["Delta"]) for r in rows)
    cnt_aD_gt1 = Counter((r["a"], r["Delta"]) for r in rows if r["a"] > 1)
    cnt_as = Counter((r["a"], r["s"]) for r in rows)
    cnt_as_gt1 = Counter((r["a"], r["s"]) for r in rows if r["a"] > 1)

    E_aD = sum(v * v for v in cnt_aD.values())
    E_aD_gt1 = sum(v * v for v in cnt_aD_gt1.values())
    E_as = sum(v * v for v in cnt_as.values())
    E_as_gt1 = sum(v * v for v in cnt_as_gt1.values())

    print(f"  All tuples (N={len(rows)}): E_same_a={E_aD} (diag={len(rows)}, off={E_aD-len(rows)}, max={max(cnt_aD.values())})")
    print(f"  a>1 tuples (N={sum(cnt_aD_gt1.values())}): E_same_a={E_aD_gt1} (off={E_aD_gt1-sum(cnt_aD_gt1.values())}, max={max(cnt_aD_gt1.values())})")
    print(f"  All tuples: E_{{a,s}}={E_as} (off={E_as-len(rows)}, max={max(cnt_as.values())})")
    print(f"  a>1 tuples: E_{{a,s}}={E_as_gt1} (off={E_as_gt1-sum(cnt_as_gt1.values())}, max={max(cnt_as_gt1.values())})")

    # Top collisions for a>1
    top_aD = cnt_aD_gt1.most_common(5)
    print(f"  Top (a,Delta) collisions (a>1): {[(k, v, math.isqrt(k[1])) for k, v in top_aD]}")

    # Neighborhood around (4, 5, 5, 7)/35 = (0.1143, 0.1429, 0.1429, 0.2000)
    target = (4.0 / 35.0, 5.0 / 35.0, 5.0 / 35.0, 7.0 / 35.0)
    dists = []
    for r in rows:
        ln = math.log(r["n"])
        pt = (math.log(r["a"]) / ln, math.log(r["b"]) / ln, math.log(r["c"]) / ln, math.log(r["m"]) / ln)
        d = math.sqrt(sum((pt[i] - target[i]) ** 2 for i in range(4)))
        dists.append((d, r, pt))
    dists.sort(key=lambda x: x[0])
    for rad in (0.03, 0.05, 0.08):
        sub = [x for x in dists if x[0] <= rad]
        c_sub = Counter((x[1]["a"], x[1]["Delta"]) for x in sub)
        e_sub = sum(v * v for v in c_sub.values())
        print(f"  Near (4,5,5,7)/35 (L2<={rad:.2f}): count={len(sub)}, E_same_a={e_sub} (off={e_sub-len(sub)})")
    print("  Closest 3 tuples to (4,5,5,7)/35:")
    for d, r, pt in dists[:3]:
        print(f"    n={r['n']} dist={d:.4f} (a,b,c,m,k,h)=({r['a']},{r['b']},{r['c']},{r['m']},{r['k']},{r['h']}) log_n={[round(x,3) for x in pt]}")


def box_relaxed_and_square_energy(T):
    """
    Enumerate relaxed Dot-C3-50 candidates in a T^35-shaped box:
      a in [A, 2A),  k in [K, 2K),  s in [2B, 4B),  h in [H, 2H),
      h | t*s + a  (t = 1 + k*a^2),  Q = (t*s+a)/h,  q = Q - a*s,  Delta = s^2 - 4*q > 0,
      gcd(q, a*s) == 1,  real roots (s +/- sqrt(Delta))/2 in [B, 2B).
    Wait: since we fix a, k, s and factor L = t*s + a (<= ~2^4 * T^16),
    use trial division or factor only divisors in [H, 2H)!
    Wait: for h in [H, 2H) (~T^6), iterating h directly takes A*K*H ~ T^13;
    for s in [2B, 4B), wait: t*s + a === 0 mod h fixes s mod h (since gcd(t, h)=1)!
    For each (a, k, h) in [A,2A)*[K,2K)*[H,2H):
      If gcd(t, h) == 1, s === -a * inv(t, h) (mod h) -> O(1 + 2B/H) = O(1) values of s!!
    WHOA! That enumerates the ENTIRE box in O(A*K*H) = O(T^13) — super fast up to T=2.6+!
    """
    A = max(2, int(round(T ** 4)))
    B = max(3, int(round(T ** 5)))
    C = B
    M = max(4, int(round(T ** 7)))
    H = max(2, int(round(T ** 6)))
    K = max(2, int(round(T ** 3)))
    # Consistent dilate: a in [A,2A), k in [K,2K), h in [H,2H), s in [2B,4B), roots in [B,2B).
    # Also note for actual tuples we need m = a*k - h in [M, 2M) — wait:
    #   a*k in [AK, 4AK) = [M, 4M), h in [H, 2H), so m = ak-h > 0 automatically when M >> H (true for T >= 2.5;
    #   for small T we check m > 0 and relax to ak - h > 0).
    cnt_rel = Counter()
    cnt_sq = Counter()
    cnt_sq_cop = Counter()
    cnt_prime = Counter()
    n_rel = 0
    n_sq = 0
    n_sq_cop = 0
    n_prime = 0
    s_lo, s_hi = 2 * B, 4 * B
    b_lo, b_hi = B, 2 * B
    gcd = math.gcd
    isqrt = math.isqrt

    for a in range(A, 2 * A):
        a2 = a * a
        for k in range(K, 2 * K):
            t = 1 + k * a2
            ak = a * k
            for h in range(H, 2 * H):
                m = ak - h
                if m <= 0:
                    continue
                if gcd(t, h) != 1:
                    continue
                inv_t = pow(t, -1, h)
                s0 = (-a * inv_t) % h
                # smallest s >= s_lo with s === s0 (mod h)
                rem = (s0 - s_lo) % h
                s = s_lo + rem
                while s < s_hi:
                    L = t * s + a
                    Q = L // h
                    q = Q - a * s
                    if q > 0:
                        Delta = s * s - 4 * q
                        if Delta > 0:
                            r = isqrt(Delta)
                            # real roots (s - sqrt(Delta))/2 >= b_lo and (s + sqrt(Delta))/2 < b_hi
                            # equivalent to: sqrt(Delta) <= s - 2*b_lo AND sqrt(Delta) < 2*b_hi - s
                            lim1 = s - 2 * b_lo
                            lim2 = 2 * b_hi - s
                            if lim1 >= 0 and lim2 > 0:
                                lim = lim1 if lim1 < lim2 else lim2 - 1
                                # need Delta <= lim^2 and strictly < (2*b_hi-s)^2
                                ok_root = (Delta <= lim1 * lim1) and (Delta < lim2 * lim2)
                                if ok_root and gcd(q, a * s) == 1:
                                    n_rel += 1
                                    cnt_rel[(a, Delta)] += 1
                                    if r * r == Delta and ((s - r) & 1) == 0:
                                        b = (s - r) // 2
                                        c = (s + r) // 2
                                        if b_lo <= b < c < b_hi:
                                            n_sq += 1
                                            cnt_sq[(a, Delta)] += 1
                                            if gcd(a, b) == 1 and gcd(a, c) == 1 and gcd(b, c) == 1:
                                                n_sq_cop += 1
                                                cnt_sq_cop[(a, Delta)] += 1
                                                if is_prime(a * m + 1) and is_prime(b * m + 1) and is_prime(c * m + 1):
                                                    n_prime += 1
                                                    cnt_prime[(a, Delta)] += 1
                    s += h

    E_rel = sum(v * v for v in cnt_rel.values())
    E_sq = sum(v * v for v in cnt_sq.values())
    E_sq_cop = sum(v * v for v in cnt_sq_cop.values())
    E_prime = sum(v * v for v in cnt_prime.values())
    MC = M * C
    MCK = M * C * K
    AC = A * C
    max_rel = max(cnt_rel.values()) if cnt_rel else 0
    max_sq = max(cnt_sq.values()) if cnt_sq else 0
    # Also compute Cauchy bound sqrt(AC * E_rel)
    return {
        "T": T, "A": A, "B": B, "M": M, "H": H, "K": K,
        "W_rel": n_rel, "E_rel": E_rel, "E_rel_off": E_rel - n_rel, "max_rel": max_rel,
        "E_rel/MC": E_rel / MC, "E_rel/MCK": E_rel / MCK,
        "W_sq": n_sq, "E_sq": E_sq, "E_sq_off": E_sq - n_sq, "max_sq": max_sq,
        "W_sq_cop": n_sq_cop, "E_sq_cop": E_sq_cop, "E_sq_cop_off": E_sq_cop - n_sq_cop,
        "W_prime": n_prime, "E_prime": E_prime,
        "AC": AC, "MC": MC, "MCK": MCK,
        "cauchy_rel": math.sqrt(AC * E_rel),
    }


def box_as_spacing_energy(T):
    """
    Inverse-spacing energy E_{a,s} modulo q0 = a^2 * s (Dot-C3-34 / Dot-C3-49):
      a in [A, 2A),  s in [2B, 4B),  b in [B, 2B) with c = s - b in [B, 2B),
      gcd(Q(b), q0) == 1 where Q(b) = (a+b)*s - b^2,  gcd(a, b) = gcd(a, c) = gcd(b, c) = 1.
      f(b) = (s + a) * inv(Q(b), q0) mod q0.
      Count ordered pairs (b1, b2) with centered |f(b1) - f(b2) mod q0| <= H_win (H_win = H = T^6),
      and ALSO actual-h restricted energy (f(b) in [H, 2H), |f(b1)-f(b2)| <= H).
    """
    A = max(2, int(round(T ** 4)))
    B = max(3, int(round(T ** 5)))
    H = max(2, int(round(T ** 6)))
    K = max(2, int(round(T ** 3)))
    L_prod = B * H  # T^11
    gcd = math.gcd

    V_diag = 0
    V_off = 0
    V_off_small_ed = 0
    V_off_mid_ed = 0
    V_off_large_ed = 0
    L_t3 = T ** 3   # ABL = T^12
    L_t6 = T ** 6   # ABL = T^15 (C3-49 threshold)
    V_actual_pairs = 0
    V_actual_diag = 0
    total_pts = 0
    s_lo, s_hi = 2 * B, 4 * B
    b_lo, b_hi = B, 2 * B

    for a in range(A, 2 * A):
        a2 = a * a
        for s in range(s_lo, s_hi):
            q0 = a2 * s
            # restrict b so both b, c=s-b lie in [B, 2B)
            lo = max(b_lo, s - b_hi + 1)
            hi = min(b_hi - 1, s - b_lo)
            if lo > hi:
                continue
            vals = []
            act_vals = []
            for b in range(lo, hi + 1):
                c = s - b
                if b >= c:  # symmetry: impose b < c for actual order (or keep both -> factor 4)
                    continue
                if gcd(b, c) != 1 or gcd(a, b) != 1 or gcd(a, c) != 1:
                    continue
                Qb = (a + b) * s - b * b
                if gcd(Qb, q0) != 1:
                    continue
                fb = ((s + a) * pow(Qb, -1, q0)) % q0
                vals.append((fb, b))
                if H <= fb < 2 * H:
                    act_vals.append((fb, b))
            m = len(vals)
            total_pts += m
            V_diag += m
            if m > 1:
                vals.sort()
                # circular two-pointer window of width H mod q0
                ext = vals + [(fb + q0, b) for fb, b in vals]
                j = 0
                for i in range(m):
                    f1, b1 = ext[i]
                    if j < i + 1:
                        j = i + 1
                    while j < i + m and ext[j][0] - f1 <= H:
                        e = ext[j][0] - f1
                        d = abs(ext[j][1] - b1)
                        # ordered pair count: (b1, b2) and (b2, b1) -> +2
                        V_off += 2
                        if e * d <= L_t3:
                            V_off_small_ed += 2
                        elif e * d <= L_t6:
                            V_off_mid_ed += 2
                        else:
                            V_off_large_ed += 2
                        j += 1
            ma = len(act_vals)
            V_actual_diag += ma
            if ma > 1:
                # since all act_vals in [H, 2H), any two satisfy |f1-f2| < H (and dk = (h1Q1-h2Q2)/q0)
                V_actual_pairs += ma * ma - ma

    # Note: compare against T^12 and T^15 (C3-49 needs sum V << T^15)
    return {
        "T": T, "A": A, "B": B, "H": H, "K": K, "q0~": A * A * 3 * B,
        "pts": total_pts, "V_diag": V_diag, "V_off": V_off,
        "V_tot": V_diag + V_off,
        "V_off_small_ed": V_off_small_ed, "V_off_mid_ed": V_off_mid_ed, "V_off_large_ed": V_off_large_ed,
        "V_act_diag": V_actual_diag, "V_act_off": V_actual_pairs,
        "T12": T ** 12, "T15": T ** 15,
        "ratio_Voff_T12": V_off / (T ** 12),
        "ratio_Vtot_T15": (V_diag + V_off) / (T ** 15),
    }


def part2_finite_boxes():
    print("\n=== 2A. FIXED-a DISCRIMINANT ENERGY E_{same-a} AT T^35-SHAPED BOXES ===")
    res_list = []
    # Note: A*K*H = T^13: T=2.7 -> 405k, T=3.0 -> 1.59M
    for T in (1.7, 1.9, 2.1, 2.3, 2.5, 2.7, 3.0):
        r = box_relaxed_and_square_energy(T)
        res_list.append(r)
        print(
            f"  T={T:.1f} (A,B,M,H,K)=({r['A']},{r['B']},{r['M']},{r['H']},{r['K']}) | "
            f"W_rel={r['W_rel']:6d} E_rel={r['E_rel']:7d} (off={r['E_rel_off']:5d}, max={r['max_rel']:2d}) "
            f"E/MC={r['E_rel/MC']:.3f} E/MCK={r['E_rel/MCK']:.4f} | "
            f"W_sq={r['W_sq']:4d} E_sq={r['E_sq']:4d} (off={r['E_sq_off']:2d}, cop_off={r['E_sq_cop_off']:2d}) W_p={r['W_prime']:2d}"
        )
    # Fit log-log slopes on T >= 1.9 (or last 4 points)
    sub = [r for r in res_list if r["W_rel"] > 0 and r["E_rel_off"] > 0]
    if len(sub) >= 3:
        xs = np.array([math.log(r["T"]) for r in sub])
        for key in ("W_rel", "E_rel", "E_rel_off", "W_sq", "E_sq", "cauchy_rel"):
            vals = [r[key] for r in sub]
            if all(v > 0 for v in vals):
                ys = np.array([math.log(v) for v in vals])
                slope = float(np.polyfit(xs, ys, 1)[0])
                print(f"  log_T slope [{key:10s}] = {slope:.3f}")

    print("\n=== 2B. INVERSE-SPACING ENERGY E_{a,s} mod a^2*s AT T^35-SHAPED BOXES ===")
    as_list = []
    # Note: pts ~ A*B*C = T^14: T=1.7 -> 1684, T=1.9 -> 7990, T=2.1 -> 32400, T=2.3 -> 115k, T=2.5 -> 381k
    for T in (1.7, 1.9, 2.1, 2.3, 2.5, 2.7):
        r = box_as_spacing_energy(T)
        as_list.append(r)
        print(
            f"  T={T:.1f} (A,B,H,K)=({r['A']},{r['B']},{r['H']},{r['K']}) | "
            f"pts={r['pts']:6d} V_off={r['V_off']:6d} (ed<=T3:{r['V_off_small_ed']:4d}, T3<ed<=T6:{r['V_off_mid_ed']:4d}, ed>T6:{r['V_off_large_ed']:5d}) | "
            f"V_act_diag={r['V_act_diag']:4d} V_act_off={r['V_act_off']:3d} | "
            f"V_off/T^12={r['ratio_Voff_T12']:.3f} V_tot/T^15={r['ratio_Vtot_T15']:.4f}"
        )
    sub2 = [r for r in as_list if r["V_off"] > 0]
    if len(sub2) >= 3:
        xs = np.array([math.log(r["T"]) for r in sub2])
        for key in ("pts", "V_off", "V_off_small_ed", "V_off_large_ed", "V_tot"):
            vals = [r[key] for r in sub2]
            if all(v > 0 for v in vals):
                ys = np.array([math.log(v) for v in vals])
                slope = float(np.polyfit(xs, ys, 1)[0])
                print(f"  log_T slope [{key:14s}] = {slope:.3f}")


def compute_Kp_vec(p: int, ks: np.ndarray, N: int, R: int) -> np.ndarray:
    """
    Exact Dot-C3-46 normalization:
      K_p(k; N, R) = p^{-1/2} * sum_{x mod p, 1 + k x^2 != 0} e_p(N x / (1 + k x^2) + R x).
    Vectorized over k array using precomputed x^2 and table of cos/sin(2*pi*m/p).
    Note: substitute x -> -x shows K_p is strictly real-valued! We still verify Im ~ 0.
    """
    x = np.arange(p, dtype=np.int64)
    x2 = (x * x) % p
    cos_tab = np.cos(2.0 * np.pi * np.arange(p, dtype=np.float64) / p)
    sin_tab = np.sin(2.0 * np.pi * np.arange(p, dtype=np.float64) / p)
    # Modular inverse table inv[u] = u^{p-2} mod p for u in 1..p-1
    inv_tab = np.zeros(p, dtype=np.int64)
    for u in range(1, p):
        inv_tab[u] = pow(u, p - 2, p)
    # Faster: vectorize? p <= 8009 -> loop over u is ~3 ms total.
    Rx = (R * x) % p
    Nx = (N * x) % p
    out_re = np.empty(len(ks), dtype=np.float64)
    out_im = np.empty(len(ks), dtype=np.float64)
    inv_sqrt_p = 1.0 / math.sqrt(p)
    for idx, k in enumerate(ks):
        d = (1 + int(k) * x2) % p
        mask = d != 0
        arg = (Nx[mask] * inv_tab[d[mask]] + Rx[mask]) % p
        out_re[idx] = cos_tab[arg].sum() * inv_sqrt_p
        out_im[idx] = sin_tab[arg].sum() * inv_sqrt_p
    return out_re + 1j * out_im


def part3_Kp_diagnostics():
    print("\n=== 3. PRIME-h TRACE FUNCTION K_p(k; N, R) DIAGNOSTICS (Dot-C3-46) ===")

    # 3A. Normalization, reality, K_p(0), pointwise bound, completed shifted correlation
    p_chk = 251
    all_k = np.arange(p_chk, dtype=np.int64)
    print(f"  [3A] Full spectrum & completed correlation checks at p={p_chk}:")
    test_pairs = [
        ("generic (1,1)", 1, 1),
        ("generic (2,3)", 2, 3),
        ("generic (1,5)", 1, 5),
        ("generic (7,-3)", 7, (p_chk - 3) % p_chk),
        ("exc R=0 (1,0)", 1, 0),
        ("exc N+R=0 (1,-1)", 1, p_chk - 1),
        ("exc N-8R=0 (8,1)", 8, 1),
        ("zero (0,0)", 0, 0),
    ]
    for label, N, R in test_pairs:
        vals = compute_Kp_vec(p_chk, all_k, N, R)
        max_im = float(np.max(np.abs(vals.imag)))
        max_abs = float(np.max(np.abs(vals[1:])))
        rms = float(np.sqrt(np.mean(np.abs(vals[1:]) ** 2)))
        k0 = abs(vals[0])
        # Completed shifted correlation C(d, c) = sum_k K_p(k) conj(K_p(k+d)) e_p(c*k)
        # Check max over d=1..30 and c=0,1,2,7 (normalized by sqrt(p))
        max_corr = 0.0
        for d in range(1, 26):
            prod = vals * np.conj(np.roll(vals, -d))
            for c in (0, 1, 2, 7):
                tw = np.exp(2j * np.pi * ((c * all_k) % p_chk) / p_chk)
                val = abs(np.sum(prod * tw)) / math.sqrt(p_chk)
                if val > max_corr:
                    max_corr = val
        # Also check exact Parseval / mean at d=0
        c0 = float(np.sum(np.abs(vals) ** 2)) / p_chk
        print(
            f"    {label:18s}: K_p(0)={k0:6.3f}, max_im={max_im:.1e}, max|K|={max_abs:5.3f}, "
            f"rms={rms:5.3f}, mean|K|^2={c0:5.3f}, max|C(d,c)|/sqrt(p)={max_corr:5.3f}"
        )

    # 3B. Incomplete short-sum cancellation: sum_{k in [K0, 2*K0)} K_p(k; N, R), K0 = round(sqrt(p))
    print("\n  [3B] Short-sum cancellation sum_{k in [K0, 2*K0)} K_p(k; N, R), K0 = round(sqrt(p)):")
    rng = np.random.default_rng(20261230)
    primes = [101, 251, 503, 1009, 2003, 4001, 8009]
    summary_rows = []
    for p in primes:
        K0 = max(5, int(round(math.sqrt(p))))
        ks = np.arange(K0, 2 * K0, dtype=np.int64)
        # Pick 24 generic (N, R) pairs (including fixed small pairs + random)
        pairs = []
        for N, R in [(1, 1), (1, 2), (2, 1), (2, 3), (3, 5), (1, 4), (5, 2), (3, 1)]:
            if (N * R * (N + R) * (N - 8 * R)) % p != 0:
                pairs.append((N, R))
        while len(pairs) < 24:
            N = int(rng.integers(1, p))
            R = int(rng.integers(1, p))
            if (N * R * (N + R) * (N - 8 * R)) % p != 0:
                pairs.append((N, R))

        sums = []
        abs_norm = []
        rms_K = []
        lag1_list = []
        means_K = []
        for N, R in pairs:
            kv = compute_Kp_vec(p, ks, N, R).real
            S = float(np.sum(kv))
            sums.append(S)
            abs_norm.append(abs(S) / math.sqrt(K0))
            rms_K.append(float(np.sqrt(np.mean(kv * kv))))
            means_K.append(float(np.mean(kv)))
            if len(kv) > 2:
                denom = float(np.sum(kv[:-1] * kv[:-1]))
                if denom > 0:
                    lag1_list.append(float(np.sum(kv[:-1] * kv[1:]) / denom))

        # Check cancellation across (N, R) too: signed mean of S / sqrt(K0)
        signed_mean_norm = float(np.mean(sums)) / math.sqrt(K0)
        rms_S_norm = float(np.sqrt(np.mean(np.array(sums) ** 2))) / math.sqrt(K0)
        max_S_norm = float(np.max(abs_norm))
        mean_rms_K = float(np.mean(rms_K))
        mean_lag1 = float(np.mean(lag1_list))
        # Also test one exceptional pair (1, 0) and (8, 1) and (1, p-1)
        exc_vals = []
        for N, R in [(1, 0), (1, p - 1), (8, 1)]:
            kv = compute_Kp_vec(p, ks, N, R).real
            exc_vals.append(round(abs(float(np.sum(kv))) / math.sqrt(K0), 3))

        summary_rows.append((p, K0, rms_S_norm, max_S_norm, signed_mean_norm, mean_rms_K, mean_lag1))
        print(
            f"    p={p:5d} K0={K0:3d} (24 gen (N,R)): rms(|S|/sqrt(K0))={rms_S_norm:.3f}, "
            f"max={max_S_norm:.3f}, mean(S/sqrt(K0))={signed_mean_norm:+.3f}, "
            f"rms(K_p)={mean_rms_K:.3f}, lag1={mean_lag1:+.3f} | exc[R=0,N+R=0,N-8R=0]={exc_vals}"
        )

    # 3C. Cross-(N, R) and cross-prime p cancellation at fixed small (N, R) = (1, 1), (1, 2), (2, 3)
    print("\n  [3C] Cross-prime signed cancellation for fixed small (N, R) over primes p in [100, 4000]:")
    # collect all primes in [100, 2000] (subset of 40 primes)
    small_primes = [p for p in range(101, 2000) if is_prime(p)]
    step = max(1, len(small_primes) // 35)
    sample_p = small_primes[::step]
    for N, R in [(1, 1), (1, 2), (2, 3), (3, 7)]:
        norm_S = []
        for p in sample_p:
            if (N * R * (N + R) * (N - 8 * R)) % p == 0:
                continue
            K0 = max(5, int(round(math.sqrt(p))))
            ks = np.arange(K0, 2 * K0, dtype=np.int64)
            kv = compute_Kp_vec(p, ks, N, R).real
            norm_S.append(float(np.sum(kv)) / math.sqrt(K0))
        arr = np.array(norm_S)
        t_stat = float(np.mean(arr) / (np.std(arr) / math.sqrt(len(arr))))
        print(
            f"    (N,R)=({N},{R}) over {len(arr)} primes: mean(S/sqrt(K0))={np.mean(arr):+.3f}, "
            f"std={np.std(arr):.3f}, t-stat={t_stat:+.2f}, max|S|/sqrt(K0)={np.max(np.abs(arr)):.3f}"
        )

    # 3D. Check distribution of |K_p(k)|^2 (is K_p Sato-Tate / O(1) variance ~ 1 or ~ 2?)
    p_dist = 2003
    ks_full = np.arange(1, p_dist, dtype=np.int64)
    kv_full = compute_Kp_vec(p_dist, ks_full, 2, 3).real
    # Check moments: E[K_p], E[K_p^2], E[K_p^4] (for rank-2 real sheaf, Sato-Tate / USp(2)=SU(2) gives E[K^2]=1, E[K^4]=2; O(2) gives E[K^2]=1, E[K^4]=3)
    m1 = float(np.mean(kv_full))
    m2 = float(np.mean(kv_full ** 2))
    m4 = float(np.mean(kv_full ** 4))
    max_k = float(np.max(np.abs(kv_full)))
    print(f"\n  [3D] Moments of real-valued K_{p_dist}(k; 2, 3) over k=1..{p_dist-1}:")
    print(f"    E[K]={m1:+.5f}, E[K^2]={m2:.5f}, E[K^4]={m4:.5f}, max|K|={max_k:.4f}")


def main():
    part1_csv_diagnostics()
    part2_finite_boxes()
    part3_Kp_diagnostics()


if __name__ == "__main__":
    main()
