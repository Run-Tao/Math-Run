#!/usr/bin/env python3
"""
Round 07 Independent Verification Suite (Pure Python 3 stdlib, zero external deps).

Verifies:
1. Route A trivial-quotient condition (|A| = 1, H = G, S cap T = {1}) for S = {chi^j : |j| <= L}
   on cyclic groups of order d > 4L via exact integer collision-lattice Smith Normal Form.
2. Route A Exact Binomial Witness f_L(x) on BOTH multiplicative G = (Z/257Z)^* (order 256,
   Goldbach reflection x -> -x) and additive Z/257Z: exact overlap 1/C(K, K/2) and clipped
   zero-overlap L^2 projection error.
3. Route A Optimal Chebyshev Witness f_m^{Ch}(x) = Z_m^{-1} T_m(1 + 2 sin theta)^2, exact
   algebraic overlap identity E_G[f_m^{Ch}(x) f_m^{Ch}(-x)] = 1/Z_m, and clipped zero-overlap
   h_m on (Z/257Z)^* (d = 256), with direct complement-DFT L^2 error (zero cancellation) checked
   against explicit bounds 2*pi*exp(2/sqrt(3))*sqrt(K)*(1+sqrt(2))^-K (< 20*sqrt(K)*(1+sqrt(2))^-K)
   and 190*K^(3/4)*(1+sqrt(2))^-K.
4. Route B Lemma 2.1 (Linear Odd-Parity Richert Weight w_{U,V}^{lin}(n) <= 1_{Omega=1}):
   exhaustive check on real odd-Omega squarefree integers 2 <= n < N (N = 10002, 30000, 50000)
   plus 210,000 random odd-k simplex tuples.
5. Route B Proposition 3.1 (Exact Odd-Parity Divisor-Complement Identities for D >= sqrt(N)
   and D <= sqrt(n)) exhaustively on all squarefree odd-Omega integers 2 <= n <= 10,000.
6. Route B Theorem 2.3 & Proposition 3.3 (Dickman-sieve identity u(F(u)-f(u)) = 2 e^gamma rho(u-1)
   and exact-partition all-order multi-divisor LP on A^- with strong-duality assertion, verifying
   single-divisor collapse at U=0.125, alternating all-order emergence at U=0.0833, and strict
   negativity at theta_lambda = 0.50 across all regimes).
"""

import cmath
import itertools
import json
import math
import random
from collections import Counter, defaultdict
from functools import reduce


# ==============================================================================
# Exact integer Smith Normal Form (for Check 1: trivial quotient |A| = 1)
# ==============================================================================
def eye(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def mat_mul(A, B):
    m, k, n = len(A), len(B), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(n)] for i in range(m)]


def smith_normal_form_exact(M):
    m, n = len(M), len(M[0])
    D = [row[:] for row in M]
    S, T, T_inv = eye(m), eye(n), eye(n)

    def swap_rows(i, j):
        D[i], D[j] = D[j], D[i]
        S[i], S[j] = S[j], S[i]

    def swap_cols(i, j):
        for r in range(m):
            D[r][i], D[r][j] = D[r][j], D[r][i]
        for r in range(n):
            T[r][i], T[r][j] = T[r][j], T[r][i]
        T_inv[i], T_inv[j] = T_inv[j], T_inv[i]

    def add_row(dst, src, q):
        for c in range(n):
            D[dst][c] += q * D[src][c]
        for c in range(m):
            S[dst][c] += q * S[src][c]

    def add_col(dst, src, q):
        for r in range(m):
            D[r][dst] += q * D[r][src]
        for r in range(n):
            T[r][dst] += q * T[r][src]
        for c in range(n):
            T_inv[src][c] -= q * T_inv[dst][c]

    def neg_row(i):
        for c in range(n):
            D[i][c] = -D[i][c]
        for c in range(m):
            S[i][c] = -S[i][c]

    k = 0
    while k < min(m, n):
        best = None
        for i in range(k, m):
            for j in range(k, n):
                v = abs(D[i][j])
                if v > 0 and (best is None or v < best[0]):
                    best = (v, i, j)
        if best is None:
            break
        _, pi, pj = best
        if pi != k:
            swap_rows(k, pi)
        if pj != k:
            swap_cols(k, pj)
        if D[k][k] < 0:
            neg_row(k)
        while True:
            changed = False
            for i in range(k + 1, m):
                if D[i][k] != 0:
                    q = D[i][k] // D[k][k]
                    add_row(i, k, -q)
                    if D[i][k] != 0:
                        swap_rows(k, i)
                        if D[k][k] < 0:
                            neg_row(k)
                        changed = True
                        break
            if changed:
                continue
            for j in range(k + 1, n):
                if D[k][j] != 0:
                    q = D[k][j] // D[k][k]
                    add_col(j, k, -q)
                    if D[k][j] != 0:
                        swap_cols(k, j)
                        if D[k][k] < 0:
                            neg_row(k)
                        changed = True
                        break
            if changed:
                continue
            bad = None
            for i in range(k + 1, m):
                for j in range(k + 1, n):
                    if D[i][j] % D[k][k] != 0:
                        bad = (i, j)
                        break
                if bad:
                    break
            if bad:
                add_row(k, bad[0], 1)
                continue
            break
        k += 1
    assert mat_mul(mat_mul(S, M), T) == D
    assert mat_mul(T, T_inv) == eye(n)
    return D, S, T, T_inv


def rank_exact(rows):
    if not rows:
        return 0
    D, _, _, _ = smith_normal_form_exact(rows)
    return sum(1 for i in range(min(len(D), len(D[0]))) if D[i][i] != 0)


def check1_routeA_trivial_quotient() -> dict:
    """Verify |A| = 1 and saturation index 1 for S = {0, +-1, ..., +-L} in Z/dZ whenever d > 4L."""
    results = []
    for d, L in ((101, 1), (101, 2), (101, 3), (256, 2), (256, 3), (256, 4)):
        assert d > 4 * L
        freq = [0] + [j % d for j in range(1, L + 1)] + [(-j) % d for j in range(1, L + 1)]
        k = len(freq) - 1
        es = [(0,) * k] + [tuple(int(j == i) for j in range(k)) for i in range(k)]
        bins = defaultdict(list)
        for i, j in itertools.combinations_with_replacement(range(k + 1), 2):
            bins[(freq[i] + freq[j]) % d].append(tuple(a + b for a, b in zip(es[i], es[j])))
        rows = sorted({
            tuple(a - b for a, b in zip(w, v[0]))
            for v in bins.values()
            for w in v[1:]
            if any(a - b for a, b in zip(w, v[0]))
        })
        A = []
        for row in rows:
            if rank_exact(A + [list(row)]) > len(A):
                A.append(list(row))
        D, _, _, T_inv = smith_normal_form_exact(A)
        r = len(A)
        sat_index = math.prod(D[i][i] for i in range(r))
        B = [T_inv[i] for i in range(r)]
        newd = reduce(math.gcd, [d] + [sum(a * u for a, u in zip(v, freq[1:])) % d for v in B])
        assert sat_index == 1 and newd == d and r == k - 1
        results.append({
            "d": d, "L": L, "K": 2 * L, "collision_rank": r,
            "saturation_index": sat_index, "quotient_order": d // newd
        })
    return {"cases": results, "all_trivial_quotient": True}


def direct_dft_complement_l2(vals: list[float], max_freq: int) -> float:
    """
    Exact L^2 norm of h - Proj_S(h) where S = {-max_freq, ..., max_freq} on Z/dZ,
    computed DIRECTLY on the complement frequencies j not in S (zero cancellation error!).
    """
    d = len(vals)
    keep = {j % d for j in range(-max_freq, max_freq + 1)}
    err_sq = 0.0
    for j in range(d):
        if j in keep:
            continue
        ang_step = -2.0 * math.pi * j / d
        c_re = 0.0
        c_im = 0.0
        for k, v in enumerate(vals):
            if v != 0.0:
                a = ang_step * k
                c_re += v * math.cos(a)
                c_im += v * math.sin(a)
        err_sq += (c_re * c_re + c_im * c_im) / (d * d)
    return math.sqrt(err_sq)


def check2_and_3_routeA_witnesses() -> dict:
    """
    Verify Binomial (Theorem 1.2) and Chebyshev (Theorem 1.3) witnesses on
    G = (Z/257Z)^* (order d = 256, exact multiplicative reflection x -> -x via k -> k + 128)
    and also verify additive reflection x -> -x (k -> -k mod d).
    """
    q = 257
    d = q - 1  # 256, primitive root g = 3 has g^128 = -1 mod 257
    assert pow(3, 128, 257) == 256 and pow(3, 64, 257) != 1

    binom_rows = []
    for L in (2, 4, 6, 8, 12, 16, 20):
        K = 2 * L
        assert d > 2 * K
        cL = (4 ** L) / math.comb(2 * L, L)
        f = [cL * ((1.0 + math.sin(2.0 * math.pi * k / d)) / 2.0) ** L for k in range(d)]
        mean_f = sum(f) / d
        assert abs(mean_f - 1.0) < 1e-13 and min(f) >= -1e-15
        ov_mul = sum(f[k] * f[(k + d // 2) % d] for k in range(d)) / d
        ov_add = sum(f[k] * f[(-k) % d] for k in range(d)) / d
        exact = 1.0 / math.comb(2 * L, L)
        assert abs(ov_mul - exact) < 1e-14 and abs(ov_add - exact) < 1e-14
        out_s_f = direct_dft_complement_l2(f, L)
        assert out_s_f < 1e-12

        # Clipped zero-overlap witness h
        raw_h = [f[k] if math.sin(2.0 * math.pi * k / d) > 1e-12 else 0.0 for k in range(d)]
        zh = sum(raw_h) / d
        h = [v / zh for v in raw_h]
        h_ov_mul = sum(h[k] * h[(k + d // 2) % d] for k in range(d)) / d
        h_ov_add = sum(h[k] * h[(-k) % d] for k in range(d)) / d
        assert h_ov_mul == 0.0 and h_ov_add == 0.0
        eps_proj = direct_dft_complement_l2(h, L)
        eps_vs_f = math.sqrt(sum((h[k] - f[k]) ** 2 for k in range(d)) / d)
        assert eps_proj <= eps_vs_f + 1e-15
        binom_rows.append({
            "K": K, "L": L,
            "exact_1_over_binom": exact,
            "overlap_mul_Z257star": ov_mul,
            "overlap_add": ov_add,
            "abs_err_vs_exact": abs(ov_mul - exact),
            "f_out_of_S_L2": out_s_f,
            "clipped_overlap_mul": h_ov_mul,
            "clipped_eps_proj_L2": eps_proj,
            "clipped_dist_to_f_L2": eps_vs_f,
            "ratio_eps_to_2_minus_K_half": eps_proj / (2.0 ** (-K / 2.0)),
        })

    def cheb_T(m, x):
        if m == 0:
            return 1.0
        if m == 1:
            return x
        a, b = 1.0, x
        for _ in range(2, m + 1):
            a, b = b, 2.0 * x * b - a
        return b

    cheb_rows = []
    base = 1.0 + math.sqrt(2.0)
    for m in (1, 2, 3, 4, 5, 6, 8, 10):
        K = 4 * m
        assert d > 2 * K
        raw = [cheb_T(m, 1.0 + 2.0 * math.sin(2.0 * math.pi * k / d)) ** 2 for k in range(d)]
        Zm = sum(raw) / d
        f = [v / Zm for v in raw]
        assert abs(sum(f) / d - 1.0) < 1e-13 and min(f) >= 0.0
        ov_mul = sum(f[k] * f[(k + d // 2) % d] for k in range(d)) / d
        ov_add = sum(f[k] * f[(-k) % d] for k in range(d)) / d
        assert abs(ov_mul - ov_add) < 1e-15
        out_s_f = direct_dft_complement_l2(f, 2 * m)
        assert out_s_f < 1e-11
        # Exact algebraic identity: E_G[f_m^{Ch}(x) f_m^{Ch}(-x)] == 1 / Z_m!
        assert abs(ov_mul - 1.0 / Zm) < 1e-15
        bound_ov = 2.0 * math.pi * math.exp(2.0 / math.sqrt(3.0)) * math.sqrt(K) * (base ** (-K))
        assert ov_mul <= bound_ov

        raw_h = [f[k] if math.sin(2.0 * math.pi * k / d) > 1e-12 else 0.0 for k in range(d)]
        zh = sum(raw_h) / d
        h = [v / zh for v in raw_h]
        h_ov_mul = sum(h[k] * h[(k + d // 2) % d] for k in range(d)) / d
        assert h_ov_mul == 0.0
        # Since f in span(S), complement Fourier coefficients of h equal those of (h - f) (avoids float64 floor at 1e-14).
        diff_hf = [h[k] - f[k] for k in range(d)]
        eps_proj = direct_dft_complement_l2(diff_hf, 2 * m)
        eps_vs_f = math.sqrt(sum(v * v for v in diff_hf) / d)
        bound_eps = 190.0 * (K ** 0.75) * (base ** (-K))
        assert eps_proj <= eps_vs_f + 1e-15 and eps_vs_f <= bound_eps
        cheb_rows.append({
            "K": K, "m": m, "Z_m": Zm,
            "overlap_mul_Z257star": ov_mul,
            "exact_1_over_Zm": 1.0 / Zm,
            "abs_err_vs_1_over_Zm": abs(ov_mul - 1.0 / Zm),
            "explicit_upper_bound_ov": bound_ov,
            "ratio_ov_to_base_minus_K": ov_mul / (base ** (-K)),
            "clipped_overlap_mul": h_ov_mul,
            "clipped_eps_proj_L2": eps_proj,
            "clipped_dist_to_f_L2": eps_vs_f,
            "explicit_upper_bound_eps": bound_eps,
            "ratio_eps_to_base_minus_K": eps_proj / (base ** (-K)),
        })

    return {"group": "(Z/257Z)^* (d=256, g=3)", "binomial_witnesses": binom_rows, "chebyshev_witnesses": cheb_rows}


def spf_sieve(limit: int) -> list[int]:
    s = list(range(limit + 1))
    for i in range(2, int(limit ** 0.5) + 1):
        if s[i] == i:
            for j in range(i * i, limit + 1, i):
                if s[j] == j:
                    s[j] = i
    return s


def factorize(n: int, spf: list[int]) -> list[int]:
    fs = []
    while n > 1:
        p = spf[n]
        fs.append(p)
        n //= p
    return fs


def check4_linear_odd_weight() -> dict:
    """Exhaustive check of Lemma 2.1: w_{U,V}^{lin}(n) <= 1_{Omega=1} (strict < 0 for odd Omega >= 3)."""
    spf = spf_sieve(50_000)
    int_checks = 0
    max_comp_val = -1e9
    for N in (10_002, 30_000, 50_000):
        lN = math.log(N)
        for U, V in ((0.11, 0.50), (0.11, 0.501), (0.08, 0.38), (0.10, 0.537)):
            tU = U * lN
            denom = 3.0 * V - 1.0
            for n in range(2, N):
                if math.gcd(n, N) != 1:
                    continue
                fs = factorize(n, spf)
                m = len(fs)
                if m % 2 == 0 or len(set(fs)) != m:
                    continue
                if math.log(fs[0]) < tU:
                    continue
                int_checks += 1
                s_val = sum((V - math.log(p) / lN) for p in fs if math.log(p) < V * lN)
                w = 1.0 - s_val / denom
                if m == 1:
                    assert w <= 1.0 + 1e-12
                    if math.log(fs[0]) >= V * lN:
                        assert abs(w - 1.0) < 1e-12
                else:
                    assert w < 0.0, f"Composite violation: N={N}, n={n}, fs={fs}, V={V}, w={w}"
                    if w > max_comp_val:
                        max_comp_val = w

    rng = random.Random(20261231)
    simplex_checks = 0
    max_simplex_comp = -1e9
    for U, V in ((0.11, 0.50), (0.08, 0.36), (0.10, 0.537)):
        denom = 3.0 * V - 1.0
        for _ in range(70_000):
            m = rng.choice((1, 3, 5, 7, 9))
            rem = 1.0 - U * m
            if rem <= 1e-9:
                continue
            raw = [-math.log(rng.random() + 1e-15) for _ in range(m)]
            sr = sum(raw)
            frac = rng.random() if (simplex_checks % 3 == 0) else 0.999999
            t = sorted(U + frac * rem * (x / sr) for x in raw)
            w = 1.0 - sum((V - x) for x in t if x < V) / denom
            if m == 1:
                assert w <= 1.0 + 1e-12
            else:
                assert w < 1e-12
                if w > max_simplex_comp:
                    max_simplex_comp = w
            simplex_checks += 1

    return {
        "integer_checks": int_checks,
        "simplex_checks": simplex_checks,
        "max_composite_integer_weight": max_comp_val,
        "max_composite_simplex_weight": max_simplex_comp,
        "violations": 0,
    }


def check5_divisor_complement_identities() -> dict:
    """Exhaustively verify Proposition 3.1 identities (D >= sqrt(N) and D <= sqrt(n)) for all sqfree odd-Omega n <= 10,000."""
    N = 10_000
    spf = spf_sieve(N)
    checked = 0
    max_err_super = 0.0
    max_err_sub = 0.0
    D_super = 120.0  # > sqrt(10000) = 100
    for n in range(2, N + 1):
        fs = factorize(n, spf)
        m = len(fs)
        if m % 2 == 0 or len(set(fs)) != m:
            continue
        checked += 1
        lam_true = math.log(n) if m == 1 else 0.0
        # Generate all squarefree divisors of n with mu(d)
        divs = [(1, 1)]
        for p in fs:
            divs += [(d * p, -mu) for d, mu in divs]

        # Identity (a): D >= sqrt(N)
        rhs_super = (
            sum(mu * math.log(D_super / d) for d, mu in divs if d <= D_super)
            + sum(mu * math.log((n / D_super) / e) for e, mu in divs if e < n / D_super)
        )
        max_err_super = max(max_err_super, abs(lam_true - rhs_super))

        # Identity (b): D <= sqrt(n) (take D = 0.7 * sqrt(n))
        D_sub = 0.7 * math.sqrt(n)
        rhs_sub = (
            2.0 * sum(mu * math.log(D_sub / d) for d, mu in divs if d <= D_sub)
            + math.log(n / (D_sub * D_sub)) * sum(mu for e, mu in divs if e <= D_sub)
            - sum(mu * math.log(d / D_sub) for d, mu in divs if D_sub < d < n / D_sub)
        )
        max_err_sub = max(max_err_sub, abs(lam_true - rhs_sub))

    assert max_err_super < 1e-11 and max_err_sub < 1e-11
    return {
        "N": N,
        "odd_sqfree_integers_checked": checked,
        "max_err_super_sqrt_identity": max_err_super,
        "max_err_sub_sqrt_identity": max_err_sub,
    }


# ==============================================================================
# Check 6: Exact-Partition All-Order Multi-Divisor LP on A^- (Proposition 3.3)
# ==============================================================================
def check6_all_order_lp() -> dict:
    EG = math.exp(0.57721566490153286060651209)
    DS = 0.001
    NMAX = 20000
    F_tab = [0.0] * (NMAX + 1)
    f_tab = [0.0] * (NMAX + 1)
    rho_tab = [0.0] * (NMAX + 1)
    for i in range(1, 2001):
        F_tab[i] = 2.0 * EG / (i * DS)
        f_tab[i] = 0.0
    for i in range(2001, NMAX + 1):
        s, sp = i * DS, (i - 1) * DS
        j1 = i - 1000
        F_tab[i] = (sp * F_tab[i - 1] + 0.5 * DS * (f_tab[j1 - 1] + f_tab[j1])) / s
        f_tab[i] = (sp * f_tab[i - 1] + 0.5 * DS * (F_tab[j1 - 1] + F_tab[j1])) / s

    # Verify exact Dickman identity: u * (F(u) - f(u)) == 2 * e^gamma * rho(u - 1) for all u >= 1
    for i in range(0, 1001):
        rho_tab[i] = 1.0
    for i in range(1001, NMAX + 1):
        v = i * DS
        j1 = i - 1000
        rp_prev = -rho_tab[j1 - 1] / ((i - 1) * DS) if i - 1 > 1000 else -1.0
        rp_cur = -rho_tab[j1] / v
        rho_tab[i] = rho_tab[i - 1] + 0.5 * DS * (rp_prev + rp_cur)
    max_dickman_id_err = 0.0
    for i in range(1000, 15001, 50):
        u = i * DS
        lhs = u * (F_tab[i] - f_tab[i])
        rhs = 2.0 * EG * rho_tab[i - 1000]
        max_dickman_id_err = max(max_dickman_id_err, abs(lhs - rhs))
    assert max_dickman_id_err < 1e-4

    def get_F(s):
        if s <= 1e-9:
            return 1e9
        if s <= 2.0:
            return 2.0 * EG / s
        i = int(s / DS + 0.5)
        return F_tab[i] if i <= NMAX else 1.0

    def get_f(s):
        if s <= 2.0:
            return 0.0
        i = int(s / DS + 0.5)
        return f_tab[i] if i <= NMAX else 1.0

    def gen_multisets_range(max_sum, min_e, max_len=9):
        res = []
        def bt(start, cur_sum, cur):
            if cur:
                res.append(cur)
            if len(cur) == max_len:
                return
            for x in range(start, max_sum - cur_sum + 1):
                bt(x, cur_sum + x, cur + (x,))
        bt(min_e, 0, ())
        return res

    def mult_choose(I, S):
        cI, cS = Counter(I), Counter(S)
        ans = 1
        for k, v in cI.items():
            if cS[k] < v:
                return 0
            ans *= math.comb(cS[k], v)
        return ans

    def solve_lp_max(c_obj, A_le, b_le, A_ge, b_ge):
        n, m_le, m_ge = len(c_obj), len(b_le), len(b_ge)
        m = m_le + m_ge
        n_sl, n_su, cols = n + m_le, n + m, n + m + m_ge
        tab = [[0.0] * (cols + 1) for _ in range(m + 1)]
        basis = [0] * m
        for i in range(m_le):
            for j in range(n):
                tab[i][j] = A_le[i][j]
            tab[i][n + i] = 1.0
            tab[i][cols] = b_le[i]
            basis[i] = n + i
        for i in range(m_ge):
            r = m_le + i
            for j in range(n):
                tab[r][j] = A_ge[i][j]
            tab[r][n_sl + i] = -1.0
            tab[r][n_su + i] = 1.0
            tab[r][cols] = b_ge[i]
            basis[r] = n_su + i

        def pivot(r, col):
            inv = 1.0 / tab[r][col]
            row_r = tab[r]
            for j in range(cols + 1):
                row_r[j] *= inv
            for i in range(m + 1):
                if i != r:
                    f = tab[i][col]
                    if abs(f) > 1e-15:
                        row_i = tab[i]
                        for j in range(cols + 1):
                            row_i[j] -= f * row_r[j]
            basis[r] = col

        def run_simplex(max_col):
            for _ in range(200000):
                enter, best = -1, 1e-9
                obj_row = tab[m]
                for j in range(max_col):
                    if obj_row[j] > best:
                        best, enter = obj_row[j], j
                if enter == -1:
                    return "OPT"
                leave, best_rat = -1, 1e300
                for i in range(m):
                    a = tab[i][enter]
                    if a > 1e-11:
                        rat = tab[i][cols] / a
                        if rat < best_rat - 1e-12:
                            best_rat, leave = rat, i
                if leave == -1:
                    return "UNBOUNDED"
                pivot(leave, enter)
            return "ITER_LIMIT"

        if m_ge > 0:
            for i in range(m_ge):
                r = m_le + i
                for j in range(n_su):
                    tab[m][j] += tab[r][j]
                tab[m][cols] += tab[r][cols]
            run_simplex(cols)
            if tab[m][cols] > 1e-6:
                return "INFEASIBLE", None, None, None
            for i in range(m):
                if basis[i] >= n_su:
                    for j in range(n_su):
                        if abs(tab[i][j]) > 1e-10:
                            pivot(i, j)
                            break

        for j in range(cols + 1):
            tab[m][j] = 0.0
        for j in range(n):
            tab[m][j] = c_obj[j]
        for i in range(m):
            if basis[i] < n:
                f = tab[m][basis[i]]
                if abs(f) > 1e-15:
                    for j in range(cols + 1):
                        tab[m][j] -= f * tab[i][j]
        st = run_simplex(n_su)
        if st != "OPT":
            return st, None, None, None
        opt = -tab[m][cols]
        dual_le = [-tab[m][n + i] for i in range(m_le)]
        dual_ge = [-tab[m][n_sl + i] for i in range(m_ge)]
        # Strong duality verification: dual_le . b_le - dual_ge . b_ge == opt
        dual_obj = (
            sum(dual_le[i] * b_le[i] for i in range(m_le))
            - sum(dual_ge[i] * b_ge[i] for i in range(m_ge))
        )
        assert abs(dual_obj - opt) < 1e-6
        return "OPT", opt, dual_le, dual_ge

    def run_exact_partition(M, min_j, th_lam, th_1, th_sw, max_div_len, use_sw=True):
        """
        Bins are [(j-1)/M, j/M] for j >= min_j, so U = (min_j - 1)/M.
        Include ALL odd-length k-tuples S whose box intersects sum(t_i) = 1, i.e., M < sum(S) < M + k.
        This partitions 100% of the continuous P_3 simplex (zero missing volume).
        """
        U = (min_j - 1) / M
        all_ms = gen_multisets_range(M + 9, min_j, max_len=9)
        comp = [S for S in all_ms if len(S) >= 3 and len(S) % 2 == 1 and M < sum(S) < M + len(S)]

        def w_div(I):
            cI = Counter(I)
            w = 1.0
            for j, cnt in cI.items():
                w *= (math.log(j / (j - 1)) ** cnt) / math.factorial(cnt)
            return w

        def p3_box(S):
            j1, j2, j3 = S
            lo1, hi1 = (j1 - 1) / M, j1 / M
            lo2, hi2 = (j2 - 1) / M, j2 / M
            lo3, hi3 = (j3 - 1) / M, j3 / M
            K = 10
            d1, d2 = (hi1 - lo1) / K, (hi2 - lo2) / K
            acc = 0.0
            for a in range(K):
                t1 = lo1 + (a + 0.5) * d1
                for b in range(K):
                    t2 = lo2 + (b + 0.5) * d2
                    t3 = 1.0 - t1 - t2
                    if lo3 <= t3 < hi3:
                        acc += d1 * d2 / (t1 * t2 * t3)
            sym = math.prod(math.factorial(cnt) for cnt in Counter(S).values())
            return acc / sym

        T1 = get_f(th_lam / U) / (EG * U)
        divs = [
            I for I in gen_multisets_range(int(th_lam * M) + 5, min_j, max_len=max_div_len)
            if 1 <= len(I) <= max_div_len
        ]
        A_le, b_le, A_ge, b_ge = [], [], [], []
        n_p3 = 0
        if use_sw:
            for idx, S in enumerate(comp):
                if len(S) == 3:
                    row = [0.0] * len(comp)
                    row[idx] = 1.0
                    A_le.append(row)
                    b_le.append((4.0 / th_sw) * p3_box(S))
                    n_p3 += 1
        le_divs, ge_divs = [], []
        for I in divs:
            sI = sum(j - 0.5 for j in I) / M
            if sI >= th_lam - 0.005:
                continue
            wI = w_div(I)
            u_lam, u_1 = (th_lam - sI) / U, (th_1 - sI) / U
            b1 = get_F(u_lam) if u_lam > 1e-6 else 1e9
            b2 = 2.0 * get_F(u_1) if u_1 > 1e-6 else 1e9
            b3 = (2.0 * get_F(u_1) - get_f(u_lam)) if (u_1 > 1e-6 and u_lam > 2.0) else 1e9
            ub_f = min(b1, b2, b3)
            if ub_f < 1e8:
                row = [float(mult_choose(I, S)) for S in comp]
                if any(row):
                    A_le.append(row)
                    b_le.append(ub_f / (EG * U) * wI)
                    le_divs.append(I)
            if u_lam > 2.0:
                lb_f = get_f(u_lam)
                if lb_f > 1e-9:
                    row = [float(mult_choose(I, S)) for S in comp]
                    if any(row):
                        A_ge.append(row)
                        b_ge.append(lb_f / (EG * U) * wI)
                        ge_divs.append(I)
        st, max_y, d_le, d_ge = solve_lp_max([1.0] * len(comp), A_le, b_le, A_ge, b_ge)
        assert st == "OPT"
        hi_ge = [ge_divs[i] for i in range(len(ge_divs)) if d_ge[i] > 1e-6 and len(ge_divs[i]) >= 2]
        hi_le = [le_divs[i] for i in range(len(le_divs)) if d_le[n_p3 + i] > 1e-6 and len(le_divs[i]) >= 2]
        return T1 - max_y, len(hi_ge), len(hi_le)

    rows = []
    for M, min_j in ((16, 3), (20, 3), (24, 3)):
        U = (min_j - 1) / M
        for cname, th1, thsw, sw, th_list in (
            ("BV_0.50", 0.50, 0.50, True, (0.52, 0.50)),
            ("Lichtman_0.5969", 66.0 / 107.0, 0.5969, True, (0.52, 0.50)),
            ("NoSwitch_PureA-", 0.50, 0.50, False, (0.54,)),
        ):
            for thl in th_list:
                v1, _, _ = run_exact_partition(M, min_j, thl, th1, thsw, 1, use_sw=sw)
                v2, _, _ = run_exact_partition(M, min_j, thl, th1, thsw, 2, use_sw=sw)
                v5, n_ge, n_le = run_exact_partition(M, min_j, thl, th1, thsw, 5, use_sw=sw)
                if thl == 0.50:
                    assert v5 < 0.0  # Strictly negative parity wall at theta_lambda = 0.50!
                if M == 16:
                    assert abs(v1 - v5) < 1e-8 and n_ge == 0 and n_le == 0
                rows.append({
                    "M": M, "U": U, "regime": cname, "theta_lambda": thl,
                    "singles_opt": v1, "pairs_opt": v2, "all_order_opt": v5,
                    "active_even_higher_ge": n_ge, "active_odd_higher_le": n_le,
                })
    return {
        "max_dickman_sieve_identity_err": max_dickman_id_err,
        "exact_partition_lp_checks": rows,
        "all_theta_050_strictly_negative": True,
    }


def main():
    out = {
        "check1_routeA_trivial_quotient": check1_routeA_trivial_quotient(),
        "check2_3_routeA_binomial_and_chebyshev": check2_and_3_routeA_witnesses(),
        "check4_routeB_linear_odd_weight": check4_linear_odd_weight(),
        "check5_routeB_divisor_complement_identities": check5_divisor_complement_identities(),
        "check6_routeB_all_order_lp": check6_all_order_lp(),
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
