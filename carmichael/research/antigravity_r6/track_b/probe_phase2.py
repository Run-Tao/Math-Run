"""Phase 2 probes:
1. Worst-case max_{theta} N(q, theta; R) at HB aspect ratio A = Q^{1/3}, R = Q^{2/3} (and q = bc vs general q)
2. Exact h=0 quadratic Gauss-sum prediction vs actual sum_{b,c} M'_{b,c}(n) for n=1,4,9
3. Front 1 Spark B check: sum_q |F_1(q)|^2 vs Q * (S3/Q)^2 and exact exponent check for all HB gaps
"""
import math
from fractions import Fraction as F
from math import gcd
import numpy as np


def probe_hyperbola_worst_case():
    """Find actual max_{q, theta} N(q, theta; R) at A ~ q^{1/3}, R ~ q^{2/3}."""
    print("=== 1. MODULAR HYPERBOLA CONCENTRATION: max_{theta} N(q, theta; R) AT A=q^{1/3}, R=q^{2/3} ===")
    for A in [8, 12, 16, 20, 24, 30]:
        Q = A ** 3
        R = A ** 2
        # Test q in a window around Q: primes, highly composite, products b*c, and special q = k*M +/- 1
        a_list = list(range(A, 2 * A))
        best_q = None
        best_cnt = 0
        best_bc_cnt = 0
        avg_max = 0.0
        n_tested = 0
        # Test 200 consecutive integers around Q
        for q in range(Q, Q + 200):
            res = [pow(a, -1, q) for a in a_list if gcd(a, q) == 1]
            res.sort()
            m = len(res)
            ext = res + [x + q for x in res]
            j = 0
            mx = 0
            limit = 2 * R
            for i in range(m):
                while j + 1 < i + m and ext[j + 1] - ext[i] <= limit:
                    j += 1
                if j - i + 1 > mx:
                    mx = j - i + 1
            if mx > best_cnt:
                best_cnt = mx
                best_q = q
            avg_max += mx
            n_tested += 1
        avg_max /= n_tested
        # Also test structured q = m * P + 1 where P has small factors
        special_max = 0
        special_q = None
        B = int(round(A ** 1.5))
        for offset in [-1, 1, -2, 2]:
            for base_mult in range(1, 30):
                # Try q near Q divisible by nothing small, or q+1 highly divisible
                # Find integer near Q such that q+offset is divisible by lcm of small numbers
                q = (Q // (base_mult * A)) * (base_mult * A) - offset
                if q < Q // 2:
                    continue
                res = [pow(a, -1, q) for a in a_list if gcd(a, q) == 1]
                res.sort()
                m = len(res)
                if m == 0:
                    continue
                ext = res + [x + q for x in res]
                j = 0
                mx = 0
                limit = 2 * R
                for i in range(m):
                    while j + 1 < i + m and ext[j + 1] - ext[i] <= limit:
                        j += 1
                    if j - i + 1 > mx:
                        mx = j - i + 1
                if mx > special_max:
                    special_max = mx
                    special_q = q
        dir_bnd = A * math.sqrt(R / Q)  # = sqrt(A) = Q^{1/6}
        print(f"A={A:2d}, Q={Q:5d}, R={R:3d} | avg_max={avg_max:.2f}, best_200={best_cnt:2d} (q={best_q}), "
              f"special={special_max:2d} (q={special_q}) | sqrt(A)={dir_bnd:.2f}, A^{1/4}={A**0.25:.2f}")


def probe_gauss_sum_lock():
    """Compare actual sum_{b,c~B} M'_{b,c}(n) against exact h=0 Gauss-sum main term."""
    print("\n=== 2. FRONT 2: EXACT h=0 QUADRATIC GAUSS-SUM PREDICTION VS ACTUAL sum M'_{b,c}(n) ===")
    two_pi_i = 2j * math.pi
    for B in [80, 160, 320]:
        for n in [1, 2, 4, 9]:
            # Actual sum
            actual = 0j
            for b in range(B, 2 * B):
                for c in range(B, 2 * B):
                    if gcd(b, c) != 1:
                        continue
                    p1 = (n * pow(c * c, -1, b)) % b
                    p2 = (n * pow(b * b, -1, c)) % c
                    actual += np.exp(two_pi_i * (p1 / b + p2 / c))
            # Exact h=0 prediction: sum_{s in [2B, 4B-2]} (L(s) / s) * G^*(n, s)
            # where L(s) = #{b in [B, 2B-1] : s-b in [B, 2B-1]} = min(s - 2B + 1, 4B - 1 - s)
            # and G^*(n, s) = sum_{x mod s, gcd(x,s)=1} e_s(n x^2)
            # Note: since b in I_s only counts gcd(b, s) = 1, the density of units is accounted for
            # directly in (1/s) sum_{x mod s}^* e_s(n x^2) * L(s)!
            h0_pred = 0j
            for s in range(2 * B, 4 * B - 1):
                L_s = min(s - 2 * B + 1, 4 * B - 1 - s)
                if L_s <= 0:
                    continue
                # Compute G^*(n, s) directly
                xs = np.arange(s, dtype=np.int64)
                # Fast coprime mask via math.gcd
                g_val = 0j
                for x in range(1, s):
                    if gcd(x, s) == 1:
                        g_val += np.exp(two_pi_i * ((n * x * x) % s) / s)
                h0_pred += (L_s / s) * g_val
            diff = actual - h0_pred
            print(f"B={B:3d}, n={n} | actual/B^1.5 = {actual.real/B**1.5:+.4f}{actual.imag/B**1.5:+.4f}i "
                  f"| h0_pred/B^1.5 = {h0_pred.real/B**1.5:+.4f}{h0_pred.imag/B**1.5:+.4f}i "
                  f"| |diff|/B^1.5 = {abs(diff)/B**1.5:.4f} (|diff|/B = {abs(diff)/B:.2f})")


def probe_spark_b_L2():
    """Check sum_q |F_1(q)|^2 vs Q*(S3/Q)^2 and vs S3^2/Q (Spark B L2 check)."""
    print("\n=== 3. FRONT 1 SPARK B: sum_q |F_1(q)|^2 vs S3^2/Q (HB SCALING) ===")
    two_pi_i = 2j * math.pi
    for A in [8, 12, 16, 20]:
        B = int(round(A ** 1.5))
        Q_scale = B * B
        R = max(1, int(round(Q_scale / A)))
        a_list = list(range(A, 2 * A))
        S3_tot = 0
        sum_abs_F1 = 0.0
        sum_F1_sq = 0.0
        sum_S3q_sq = 0
        fibers = 0
        step = max(1, (B * B) // 1000)
        idx = 0
        for b in range(B, 2 * B):
            for c in range(b + 1, 2 * B):
                if gcd(b, c) != 1:
                    continue
                idx += 1
                if idx % step != 0:
                    continue
                q = b * c
                fibers += 1
                res = [pow(a, -1, q) for a in a_list if gcd(a, q) == 1]
                res.sort()
                m = len(res)
                if m < 3:
                    continue
                ext = res + [x + q for x in res]
                limit = 2 * R
                if limit >= q // 2:
                    continue
                # Exact ordered triples with max circular pairwise dist <= 2R
                # Wait: for each triple {x_i, x_j, x_k} with span <= 2R, there are 6 orderings:
                # 2 with a_1 = x_i, 2 with a_1 = x_j, 2 with a_1 = x_k!
                # Let's compute F_1(q) = sum_{ordered distinct triples with span<=2R} e_q(a_1^{-1})
                # For each unordered triple (i < j < k) with ext[k] - ext[i] <= 2R:
                # contributes 2*(e_q(ext[i]) + e_q(ext[j]) + e_q(ext[k])) to F_1(q) and 6 to S3(q)!
                phases = [np.exp(two_pi_i * (x % q) / q) for x in ext]
                S3_q = 0
                F1_q = 0j
                r_ptr = 0
                # Using prefix sums of phases for O(m) exact computation!
                pref = np.zeros(len(ext) + 1, dtype=np.complex128)
                for t in range(len(ext)):
                    pref[t + 1] = pref[t] + phases[t]
                for i in range(m):
                    while r_ptr + 1 < i + m and ext[r_ptr + 1] - ext[i] <= limit:
                        r_ptr += 1
                    k = r_ptr - i  # number of elements strictly after i in [i, r_ptr]
                    if k >= 2:
                        # Unordered triples with leftmost element i: choose 2 from {i+1..r_ptr}
                        S3_q += 6 * (k * (k - 1) // 2)
                        # i appears in C(k,2) triples -> weight 2*C(k,2)
                        # each u in {i+1..r_ptr} appears in (k-1) triples -> weight 2*(k-1)
                        sum_after = pref[r_ptr + 1] - pref[i + 1]
                        F1_q += 2 * (k * (k - 1) // 2) * phases[i] + 2 * (k - 1) * sum_after
                S3_tot += S3_q
                sum_abs_F1 += abs(F1_q)
                sum_F1_sq += abs(F1_q) ** 2
                sum_S3q_sq += S3_q ** 2
        if S3_tot > 0:
            cs_ratio = math.sqrt(fibers * sum_F1_sq) / S3_tot
            l1_ratio = sum_abs_F1 / S3_tot
            l2_ratio = sum_F1_sq / max(1, sum_S3q_sq)
            print(f"A={A:2d}, B={B:3d}, fibers={fibers:3d} | S3={S3_tot:7d} | "
                  f"L1: sum|F1|/S3={l1_ratio:.4f} | CS: sqrt(Q*sum|F1|^2)/S3={cs_ratio:.4f} | "
                  f"sum|F1|^2 / sum S3(q)^2 = {l2_ratio:.4f}")


if __name__ == "__main__":
    probe_hyperbola_worst_case()
    probe_gauss_sum_lock()
    probe_spark_b_L2()
