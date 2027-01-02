"""Comprehensive, self-contained verification script for Round 6 Track B:
  Antigravity-R6-TrackB-BilinearHB.md

All exact exponent identities are verified in `fractions.Fraction`.
All modular / algebraic identities are verified exhaustively on finite ranges.
Prime-power exponential sum bounds, exact Gauss-sum constants, SVD spectra,
and Front 1 barrier/fiber checks are reproduced deterministically.
"""
import math
from fractions import Fraction as F
from math import gcd
import numpy as np

assert __debug__, "Must run without -O so all assertions execute."


def section_1_exact_exponents():
    print("=== SECTION 1: EXACT FRACTION EXPONENT IDENTITIES ===")
    # Benchmark parameters (log_X scale)
    HB = dict(a=F(1, 10), b=F(3, 20), c=F(3, 20), h=F(1, 10),
              weil=F(19, 40), target=F(69, 160))
    V78 = dict(a=F(5, 51), b=F(8, 51), c=F(8, 51), h=F(6, 51),
               weil=F(1, 2), target=F(23, 51))
    RIDGE = dict(a=F(2, 15), b=F(2, 15), c=F(2, 15), r=F(1, 5))

    # Codex 25 eq. (1) & (2) at HB:
    a, b, c, h = HB["a"], HB["b"], HB["c"], HB["h"]
    q = b + c
    assert q == 3 * a  # Q = A^3 exactly at HB
    assert q - h == F(1, 5)  # R_0 = Q/H = X^{32/160}
    c25_t1 = q + h
    c25_t2 = 2 * a + F(2, 3) * q + F(1, 3) * h
    c25_t3 = a + q + F(1, 3) * h
    assert c25_t1 == F(2, 5) == F(64, 160)
    assert c25_t2 == F(13, 30) and c25_t3 == F(13, 30)
    assert F(13, 30) - HB["target"] == F(1, 480)

    # Gap window: 32 + 2r/3 + min(16, 48-r) > 69 iff 63/2 < r < 33 (in 1/160 units)
    assert F(32) + F(2, 3) * F(63, 2) + F(16) == F(69)
    assert F(32) + F(2, 3) * F(33) + (F(48) - F(33)) == F(69)

    # Theorem 1.1: S_3^diff Jensen floor on r in (32, 33)
    # S_3^diff(R) >> A^3 R^2 / Q => weighted Holder: (Q/R) * Q^{2/3} (A^3 R^2 / Q)^{1/3} = A Q^{4/3} R^{-1/3}
    for num in [3201, 3250, 3299]:
        r = F(num, 100) * F(1, 160)
        s3_floor = 3 * a + 2 * r - q
        weighted_holder = (q - r) + F(2, 3) * q + F(1, 3) * s3_floor
        assert weighted_holder == a + F(4, 3) * q - F(1, 3) * r
        assert weighted_holder > HB["target"], f"Expected > 69/160 at r={r}"
    # Limit as r -> 32/160^+
    assert a + F(4, 3) * q - F(1, 3) * F(32, 160) == F(13, 30)

    # Theorem 1.2: Dirichlet pointwise bound & higher moments S_k^diff
    # Pointwise max n <= A * sqrt(R/Q) at R_0 = Q/H
    r0 = q - h
    dir_pt = a + F(1, 2) * (r0 - q)
    assert dir_pt == F(8, 160) == a / 2
    dir_sum = q + dir_pt
    assert dir_sum == F(56, 160)
    # Compare with Ridge: Codex 25 A^2 R^{2/3} vs Dirichlet A Q^{1/2} R^{1/2}
    q_ridge = RIDGE["b"] + RIDGE["c"]
    c25_ridge = 2 * RIDGE["a"] + F(2, 3) * RIDGE["r"]
    dir_ridge = RIDGE["a"] + F(1, 2) * q_ridge + F(1, 2) * RIDGE["r"]
    assert c25_ridge == F(2, 5) and dir_ridge == F(11, 30)
    assert c25_ridge - dir_ridge == F(1, 30)

    # Higher moments r = 2, 3, 4, 5 at HB peak R_0:
    # Pure determinant bound: S_r <= A^2 T^{r-1} max(1, Q/A^r), T = 2a + r0 - q = a
    T = 2 * a + r0 - q
    assert T == a
    det_exps = {}
    jensen_exps = {}
    for k in (2, 3, 4, 5):
        s_det = 2 * a + (k - 1) * T + max(F(0), q - k * a)
        n_det = (1 - F(1, k)) * q + F(1, k) * s_det
        det_exps[k] = n_det
        s_jen = k * a + (k - 1) * r0 - (k - 2) * q
        n_jen = (1 - F(1, k)) * q + F(1, k) * s_jen
        jensen_exps[k] = n_jen
    assert det_exps == {2: F(56, 160), 3: F(160, 480), 4: F(56, 160), 5: F(576, 1600)}
    assert jensen_exps[3] + h == F(13, 30)
    assert jensen_exps[4] + h == F(68, 160) < HB["target"]
    # Target on S_4 for HB: (3/4)*Q + (1/4)*S_4 + H <= 69/160 => S_4 <= 68/160
    s4_target = 4 * (HB["target"] - h - F(3, 4) * q)
    assert s4_target == F(68, 160)
    # Combining S_3 <= 64/160 with Dirichlet pointwise max <= 8/160 gives 72/160
    assert F(64, 160) + dir_pt == F(72, 160)
    assert F(72, 160) - s4_target == F(4, 160) == a / 4

    # Proposition 1.3: Strategy (b2) collapse at r = 32
    k_sigma = a + r0 - b
    assert k_sigma == b == F(24, 160)  # K_Sigma = B at r=32!
    b1_bound = 2 * a + r0
    assert b1_bound == a + b + c == F(64, 160)
    assert b1_bound - (HB["target"] - h) == F(11, 160) == F(11, 16) * a

    # Theorem 1.4: Fejer-anchored S_3 with H_1 = X^{2/160} across entire gap window r in [63/2, 33]
    h1 = F(2, 160)
    for r_unit in (F(63, 2), F(32), F(65, 2), F(33)):
        r_exp = r_unit / 160
        s3_diff_r = 2 * r_exp
        s3_tgt_r = max(F(63, 160), 3 * r_exp - F(33, 160))
        assert s3_diff_r - h1 <= s3_tgt_r - F(1, 160)
    assert F(64, 160) - h1 == F(62, 160) < F(63, 160)
    # Required L2 bound for CS in q: Q^{1/2} * L2^{1/2} <= 63/160 => L2 <= 78/160
    l2_req = 2 * (F(63, 160) - F(1, 2) * q)
    assert l2_req == F(78, 160)
    # Unsigned 6-tuple lower bound: (S_3)^2 / Q = 80/160
    assert 2 * F(64, 160) - q == F(80, 160) > l2_req
    # Type 1 (n,0,0) Fourier slice: R^2 A^{5/2} / Q = 56/160
    assert 2 * r0 + F(5, 2) * a - q == F(56, 160) < F(63, 160)

    # Front 2: M'_{b,c}(n) deficits, trace-moment barriers, decoupling barrier, Bettin-Chandee
    for name, P in [("HB", HB), ("v78", V78)]:
        triv = P["a"] + P["b"] + P["c"] + P["h"]
        deficit = triv - P["target"]
        ratio_to_B = deficit / P["b"]
        if name == "HB":
            assert triv == F(1, 2) and deficit == F(11, 160) and ratio_to_B == F(11, 24)
            # Trace-moment saving 1/2 - 1/(2k) > 11/24 <=> k > 12 (k=12 ties, k=13 clears)
            assert F(1, 2) - F(1, 24) == F(11, 24)
            assert F(1, 2) - F(1, 26) > F(11, 24)
        else:
            assert triv == F(27, 51) and deficit == F(4, 51) and ratio_to_B == F(1, 2)
        # Decoupling barrier: oracle ||M'||_2 << B^{1/2} + sqrt(A) loss from chi mod a
        decoupled = P["h"] + P["a"] + F(1, 2) * P["a"] + F(3, 2) * P["b"]
        assert decoupled == P["weil"], f"Decoupled != Weil_std at {name}"
        # Bettin-Chandee sparse m=b^2 (M=B^2, N=B):
        # Fixed n: B * (B^3)^{7/20} * (B^2)^{1/4} = B^{51/20} > B^2
        bc_fixed = F(1) + F(21, 20) + F(1, 2)
        assert bc_fixed == F(51, 20) > F(2)
        # Averaged over n ~ H: H^{1/2} B * (H B^3)^{7/20} * (B^2)^{1/4} vs H B^2
        bc_avg = (F(1, 2) + F(7, 20)) * P["h"] + (F(1) + F(21, 20) + F(1, 2)) * P["b"]
        assert bc_avg > P["h"] + 2 * P["b"]
        # Progression length B/A vs s^{1/2} = B^{1/2}:
        assert P["b"] - P["a"] < F(1, 2) * P["b"]  # sub-PV at both HB and v78!

    print("All exact Fraction exponent assertions PASSED (HB, v78, Ridge).")


def section_2_algebraic_and_modular_identities():
    print("\n=== SECTION 2: EXACT ALGEBRAIC & MODULAR IDENTITIES ===")
    # 2a. Front 1 identities + Dirichlet syzygy a_j k_i - a_i k_j = r t_{ij} + Strategy (b2) syzygy a_j K_i - a_i K_j = s t_{ij}
    cnt_f1 = 0
    cnt_viol = 0
    for a in range(2, 22):
        for b in range(a + 1, 32):
            for c in range(b + 1, 40):
                q, s = b * c, b + c
                if gcd(a, q) != 1 or gcd(b, c) != 1:
                    continue
                r = (pow(a, -1, q) + pow(s, -1, q)) % q
                u = r - q if 2 * r > q else r
                num = a * s * u - (a + s)
                assert num % q == 0
                k = num // q
                assert (a * u - k * b - 1) * s == a - k * b * b
                assert (k * q + s) % a == 0
                v = (a - k * b * b) // s
                assert (v + k * b + 1) % a == 0
                if (u * q - s) % a != 0:
                    cnt_viol += 1
                cnt_f1 += 1
    assert cnt_viol > 0

    # Verify Dirichlet pointwise bound and syzygies on 200 fibers
    dir_checked = 0
    syz_checked = 0
    for b in range(15, 25):
        for c in range(b + 1, 32):
            if gcd(b, c) != 1:
                continue
            q, s = b * c, b + c
            A = 6
            R = max(2, q // A)
            theta = pow(s, -1, q)
            # Find Dirichlet approximation 1 <= r_dir <= K0 with |r_dir*theta - p*q| <= q/K0
            K0 = int(math.isqrt(q // R))
            K0 = max(1, min(K0, q - 1))
            best_r, best_eta = None, None
            for r_try in range(1, K0 + 1):
                p_try = round(r_try * theta / q)
                eta_try = r_try * theta - p_try * q
                if abs(eta_try) * K0 <= q:
                    best_r, best_eta = r_try, eta_try
                    break
            assert best_r is not None
            fiber_pts = []
            for a in range(A, 2 * A):
                if gcd(a, q) != 1:
                    continue
                u_res = (pow(a, -1, q) + theta) % q
                u = u_res - q if 2 * u_res > q else u_res
                if abs(u) <= R:
                    num_dir = a * (best_r * u - best_eta) - best_r
                    assert num_dir % q == 0
                    k_dir = num_dir // q
                    assert k_dir * q + best_r != 0
                    assert (k_dir * q + best_r) % a == 0
                    assert abs(k_dir) <= (2 * A * best_r * R + 2 * A * abs(best_eta) + best_r) // q + 1
                    K_sig = (a * s * u - a - s) // q
                    fiber_pts.append((a, u, k_dir, K_sig))
                    dir_checked += 1
            for i in range(len(fiber_pts)):
                for j in range(i + 1, len(fiber_pts)):
                    a1, u1, k1, K1 = fiber_pts[i]
                    a2, u2, k2, K2 = fiber_pts[j]
                    # Codex 25 sign: m_i = -u_i, t_{12} = (a1*a2*(u1 - u2) + a1 - a2) / q
                    num_t = a1 * a2 * (u1 - u2) + a1 - a2
                    assert num_t % q == 0
                    t12 = num_t // q
                    assert a2 * k1 - a1 * k2 == best_r * t12
                    assert a2 * K1 - a1 * K2 == s * t12
                    # Also verify Fejer reciprocity phase identity:
                    # (a1^{-1} mod q)/q == (t12 * a2^{-1} mod a1)/a1 + 1/(a1*q) (mod 1)
                    if gcd(a1, a2) == 1:
                        lhs = F(pow(a1, -1, q), q)
                        rhs = F((t12 * pow(a2, -1, a1)) % a1, a1) + F(1, a1 * q)
                        assert (lhs - rhs).denominator == 1
                    syz_checked += 1

    # 2b. Front 2 quadruple identity + exact K_1(u; c) p-adic stationary phase
    cnt_f2 = 0
    for b in range(2, 40):
        for c in range(b + 1, 50):
            if gcd(b, c) != 1:
                continue
            q, s = b * c, b + c
            t1 = F(pow(c * c, -1, b), b) + F(pow(b * b, -1, c), c)
            t2 = F(pow(s, -1, q), q)
            t3 = F(pow(b * b, -1, s), s) + F(1, q * s)
            t4 = F((-pow(b, -1, c * c) + c * pow(b * b, -1, c * c)) % (c * c), c * c) + F(1, b * c * c)
            assert (t1 - t2).denominator == 1
            assert (t1 - t3).denominator == 1
            assert (t1 - t4).denominator == 1
            cnt_f2 += 1

    # Verify closed-form K_1(u; c) = c * sum_{b0 mod c, u*b0^2 == -n (mod c)} e_{c^2}(...)
    two_pi_i = 2j * math.pi
    max_k1_err = 0.0
    k1_cases = 0
    for c in [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15]:
        c2 = c * c
        for n in [1, 2, 3, 5]:
            for u in range(c2):
                # Direct sum mod c^2
                direct = 0j
                for b in range(1, c2):
                    if gcd(b, c) != 1:
                        continue
                    inv_b = pow(b, -1, c2)
                    inv_b2 = (inv_b * inv_b) % c2
                    phase = (-n * inv_b + n * c * inv_b2 + u * b) % c2
                    direct += np.exp(two_pi_i * phase / c2)
                # Closed-form formula
                closed = 0j
                for b0 in range(1, c):
                    if gcd(b0, c) != 1:
                        continue
                    if (u * b0 * b0 + n) % c == 0:
                        inv_b0 = pow(b0, -1, c2)
                        inv_b02 = (inv_b0 * inv_b0) % c2
                        phase = (-n * inv_b0 + n * c * inv_b02 + u * b0) % c2
                        closed += c * np.exp(two_pi_i * phase / c2)
                err = abs(direct - closed)
                if err > max_k1_err:
                    max_k1_err = err
                k1_cases += 1
    assert max_k1_err < 1e-10, f"K1 mismatch: {max_k1_err}"

    print(f"Front 1 identities: {cnt_f1} triples ({cnt_viol} violate Codex 24), "
          f"{dir_checked} Dirichlet pts, {syz_checked} syzygies/reciprocity checks PASSED.")
    print(f"Front 2 quadruple identity: {cnt_f2} coprime pairs; "
          f"K_1(u; c) closed form: {k1_cases} cases, max err = {max_k1_err:.2e} PASSED.")


def section_3_prime_power_and_gauss_lock():
    print("\n=== SECTION 3: PRIME-POWER K_s^{(2,1)} BOUND & EXACT GAUSS-SUM CONSTANT ===")
    two_pi_i = 2j * math.pi
    # Check |K_{p^e}^{(2,1)}(n, h)| / (gcd(n, p^e)^{1/2} * p^{e/2}) across primes and prime powers
    max_ratio_odd = 0.0
    max_ratio_all = 0.0
    worst_case = None
    pp_list = [2, 4, 8, 16, 32, 3, 9, 27, 81, 5, 25, 125, 7, 49, 11, 13, 17]
    for pe in pp_list:
        p = 2 if pe % 2 == 0 else (3 if pe % 3 == 0 else (5 if pe % 5 == 0 else (7 if pe % 7 == 0 else pe)))
        # Test n covering all p-adic valuations v_p(n) <= v_p(pe)
        n_vals = [1, 2, 3]
        v = p
        while v <= pe:
            n_vals.append(v)
            n_vals.append(v * 2 if p != 2 else v * 3)
            v *= p
        n_vals = sorted(set(n_vals))
        units = [b for b in range(1, pe) if gcd(b, p) == 1]
        inv_b2 = [pow(b * b, -1, pe) for b in units]
        for n in n_vals:
            g = gcd(n, pe)
            denom = math.sqrt(g * pe)
            for h in range(pe):
                val = 0j
                for idx, b in enumerate(units):
                    val += np.exp(two_pi_i * ((n * inv_b2[idx] + h * b) % pe) / pe)
                ratio = abs(val) / denom
                if ratio > max_ratio_all:
                    max_ratio_all = ratio
                    worst_case = (pe, n, h, ratio)
                if p >= 5 and ratio > max_ratio_odd:
                    max_ratio_odd = ratio
    assert max_ratio_odd <= 3.0001, f"Odd p>=5 exceeded 3: {max_ratio_odd}"
    assert max_ratio_all <= 9.0001, f"All prime powers exceeded 9: {max_ratio_all}"
    print(f"Prime-power K_{{p^e}}^{{(2,1)}}(n,h) / sqrt(gcd(n,p^e)*p^e): "
          f"max(p>=5)={max_ratio_odd:.4f} (<=3), max(all)={max_ratio_all:.4f} at {worst_case} (<=9) PASSED.")

    # Verify exact vanishing of G^*(1, s) for p^2 | s (odd p) and 16 | s, and exact values for s = 2^a m
    for s in range(1, 240):
        g_star = sum(np.exp(two_pi_i * ((x * x) % s) / s) for x in range(1, s) if gcd(x, s) == 1)
        # Check odd p^2 | s or 16 | s => G^*(1, s) == 0
        m = s
        a2 = 0
        while m % 2 == 0:
            m //= 2
            a2 += 1
        odd_sqful = False
        tmp = m
        d = 3
        while d * d <= tmp:
            if tmp % (d * d) == 0:
                odd_sqful = True
                break
            d += 2
        if odd_sqful or a2 >= 4:
            assert abs(g_star) < 1e-10, f"Expected G^*(1,{s})=0, got {g_star}"
    # Verify analytic constant c_1 = (3/pi^2)*(32/3 + 8*sqrt(2)/3 - 8*sqrt(3)) * (1+i)
    I0 = 32 / 3 + 8 * math.sqrt(2) / 3 - 8 * math.sqrt(3)
    c1_scalar = (3 / (math.pi ** 2)) * I0
    # Compute exact h=0 sum for B = 1000 (fast using multiplicative formula for G^*(1, s)!)
    # Even simpler: check directly at B = 400 and via multiplicative formula at B = 4000
    def G_star_1(s):
        # Fast exact evaluation by prime-power factorization
        res = 1 + 0j
        tmp = s
        a2 = 0
        while tmp % 2 == 0:
            tmp //= 2
            a2 += 1
        if a2 >= 4:
            return 0j
        # Odd part must be squarefree
        m = tmp
        d = 3
        while d * d <= tmp:
            if tmp % (d * d) == 0:
                return 0j
            while tmp % d == 0:
                tmp //= d
            d += 2
        # Now s = 2^a2 * m with m odd squarefree.
        # Compute G^*(1, 2^a2 * m) via CRT: e_{2^a2 m}(x^2) = e_{2^a2}(m^{-1} x^2) * e_m((2^a2)^{-1} x^2)
        # Note for odd prime p | m, sum_{x mod p}^* e_p(u x^2) = (u/p) * eps_p * sqrt(p) - 1!
        # Let's evaluate directly by factoring m into primes:
        # G^*(1, s) = G^*(m^{-1}, 2^a2) * prod_{p | m} G^*((s/p)^{-1}, p)
        if a2 == 1:
            g2 = -1.0  # e_2(1) = -1
        elif a2 == 2:
            g2 = 2 * (1j if (m % 4 == 1) else -1j)
        elif a2 == 3:
            inv_m = pow(m, -1, 8)
            g2 = 4 * np.exp(two_pi_i * inv_m / 8)
        else:
            g2 = 1.0
        res = g2
        # Factor m
        tmp = m
        primes = []
        d = 3
        while d * d <= tmp:
            if tmp % d == 0:
                primes.append(d)
                tmp //= d
            d += 2
        if tmp > 1:
            primes.append(tmp)
        for p in primes:
            u = pow(s // p, -1, p)
            # Legendre symbol (u/p)
            leg = 1 if pow(u, (p - 1) // 2, p) == 1 else -1
            eps_p = 1.0 if p % 4 == 1 else 1j
            res *= (leg * eps_p * math.sqrt(p) - 1.0)
        return res

    # Cross-check G_star_1 against brute force for s <= 120
    for s in range(1, 121):
        brute = sum(np.exp(two_pi_i * ((x * x) % s) / s) for x in range(s) if gcd(x, s) == 1)
        assert abs(brute - G_star_1(s)) < 1e-10, f"G_star_1 mismatch at s={s}"

    for B in [500, 2000, 8000]:
        slices = {0: 0j, 1: 0j, 2: 0j, 3: 0j}
        for s in range(2 * B, 4 * B - 1):
            a2 = 0
            tmp = s
            while tmp % 2 == 0:
                tmp //= 2
                a2 += 1
            if a2 <= 3:
                slices[a2] += (min(s - 2 * B + 1, 4 * B - 1 - s) / s) * G_star_1(s)
        h0 = sum(slices.values())
        val = h0 / (B ** 1.5)
        if B == 8000:
            # Verify exact per-slice weights: (2/pi^2, 0, 1/(2*pi^2), 1/(2*pi^2)) * I0 * (1+i)
            w_exp = {0: 2 / (math.pi ** 2) * I0, 1: 0.0,
                     2: 1 / (2 * math.pi ** 2) * I0, 3: 1 / (2 * math.pi ** 2) * I0}
            for a2 in (0, 1, 2, 3):
                sv = slices[a2] / (B ** 1.5)
                target_sv = w_exp[a2] * (1 + 1j)
                assert abs(sv - target_sv) < 0.003, f"a2={a2} mismatch: {sv} vs {target_sv}"
            print(f"B=8000 slices / B^1.5: " + ", ".join(
                f"a2={k}:{slices[k].real/B**1.5:+.4f}{slices[k].imag/B**1.5:+.4f}i"
                for k in (0, 1, 2, 3)))
        print(f"B={B:4d}: h0_pred/B^1.5 = {val.real:.6f} + {val.imag:.6f}i "
              f"(analytic c1 = {c1_scalar:.6f} + {c1_scalar:.6f}i, "
              f"err = {abs(val - c1_scalar*(1+1j)):.5f})")


def section_4_svd_and_barrier_checks():
    print("\n=== SECTION 4: M'_{b,c} SVD & FRONT 1 JENSEN BARRIER CHECK ===")
    two_pi_i = 2j * math.pi
    rng = np.random.default_rng(20270102)
    # Theoretical D4/B^3 = prod_p (1 - 2/p^2 + 1/p^3)
    theo_d4 = 1.0
    for p in range(2, 5000):
        if all(p % d != 0 for d in range(2, int(p ** 0.5) + 1)):
            theo_d4 *= (1.0 - 2.0 / (p * p) + 1.0 / (p ** 3))
    print(f"Theoretical E[(phi(b)/b)^2] = {theo_d4:.6f}")

    for B in [100, 250]:
        M = np.zeros((B, B), dtype=np.complex128)
        for i in range(B):
            b = B + i
            for j in range(B):
                c = B + j
                if gcd(b, c) == 1:
                    p1 = pow(c * c, -1, b)
                    p2 = pow(b * b, -1, c)
                    M[i, j] = np.exp(two_pi_i * (p1 / b + p2 / c))
        svals = np.linalg.svd(M, compute_uv=False)
        mask = (np.abs(M) > 0.5)
        R_mat = rng.choice([-1.0, 1.0], size=(B, B))
        R_mat = np.triu(R_mat, 1)
        R_mat = (R_mat + R_mat.T) * mask
        r_s1 = np.linalg.svd(R_mat, compute_uv=False)[0]
        T4 = float(np.sum(svals ** 4))
        D4 = float(np.sum(mask.sum(axis=1).astype(np.float64) ** 2))
        O4 = T4 - D4
        frob_floor = math.sqrt(float(mask.sum()) / B) / math.sqrt(B)
        assert svals[0] / math.sqrt(B) >= frob_floor - 1e-9
        print(f"B={B:3d}, n=1: s1/sqrt(B)={svals[0]/math.sqrt(B):.4f} (rand={r_s1/math.sqrt(B):.4f}, "
              f"Frob_floor={frob_floor:.4f}), D4/B^3={D4/B**3:.4f}, O4/D4={O4/D4:.4f}")

    # Verify Front 1 Jensen inequality n(n-1)(n-2) >= max(0, n-2)^3 for all integers 0..1000
    for n in range(1001):
        assert n * (n - 1) * (n - 2) >= max(0, n - 2) ** 3

    # Verify prime-a g=1 S3_diff Jensen lower bound directly on an explicit finite box with mu >= 4
    A = 40
    B = 80  # small enough for fast check, choose R so mu >= 5
    primes_A = [p for p in range(A, 2 * A) if all(p % d != 0 for d in range(2, int(p ** 0.5) + 1))]
    # Number of primes in [40, 80) is 10; choose R = bc // 2? Wait: want 2R < q/2 so K = ceil(q/R) = 2 => mu = 5
    # Better: A = 100..200 (21 primes), K = 4 arcs => R = q // 4, mu = 5.25 >= 4!
    primes_A = [p for p in range(100, 200) if all(p % d != 0 for d in range(2, int(p ** 0.5) + 1))]
    assert len(primes_A) == 21
    jensen_ok = 0
    for b in range(210, 225):
        for c in range(b + 1, 235):
            if gcd(b, c) != 1:
                continue
            q, s = b * c, b + c
            R = q // 5  # K = 5 arcs of length <= R, 2R < q/2
            K = (q + R - 1) // R
            good_p = [p for p in primes_A if gcd(p, q * s) == 1]
            # Bin inverses mod q into K consecutive arcs of width R
            bins = [0] * K
            for p in good_p:
                inv_p = pow(p, -1, q)
                bins[inv_p // R] += 1
            lhs = sum(x * (x - 1) * (x - 2) for x in bins)
            mu = len(good_p) / K
            rhs = K * max(0.0, mu - 2.0) ** 3
            assert lhs >= rhs - 1e-9
            jensen_ok += 1
    print(f"Front 1 prime-a, g=1 Jensen lower bound verified on {jensen_ok} coprime (b,c) fibers PASSED.")


if __name__ == "__main__":
    section_1_exact_exponents()
    section_2_algebraic_and_modular_identities()
    section_3_prime_power_and_gauss_lock()
    section_4_svd_and_barrier_checks()
    print("\nALL TRACK B VERIFICATION CHECKS PASSED (EXIT 0).")
