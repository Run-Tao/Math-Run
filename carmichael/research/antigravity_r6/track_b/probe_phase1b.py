"""Phase 1b probes:
1. Front 2 Type I inner sum S_TypeI(b; n) = sum_{c~B} M'_{b,c}(n) and smooth unweighted M'_{b,c}(n)
2. Front 1 S_4^diff vs S_4^true and max_q N(q, theta; R) at HB scaling
"""
import math
from math import gcd
import numpy as np


def probe_type1_and_smooth():
    print("=== 1. FRONT 2: TYPE I INNER SUM S_TypeI(b; n) = sum_{c~B} M'_{b,c}(n) ===")
    two_pi_i = 2j * math.pi
    for B in [60, 120, 240, 480]:
        for n in [1, 2, 3]:
            vals = []
            for b in range(B, 2 * B):
                s_val = 0j
                for c in range(B, 2 * B):
                    if gcd(b, c) != 1:
                        continue
                    p1 = (n * pow(c * c, -1, b)) % b
                    p2 = (n * pow(b * b, -1, c)) % c
                    s_val += np.exp(two_pi_i * (p1 / b + p2 / c))
                vals.append(abs(s_val))
            arr = np.array(vals)
            rms = float(np.sqrt(np.mean(arr ** 2)))
            mx = float(np.max(arr))
            print(f"B={B:3d}, n={n} | RMS(|S_TypeI|)/sqrt(B)={rms/math.sqrt(B):.4f}, "
                  f"max/sqrt(B)={mx/math.sqrt(B):.4f}, max/B={mx/B:.4f}")

    print("\n=== 2. FRONT 2: SMOOTH-WEIGHTED UNWEIGHTED SUM sum w(b/B)w(c/B) M'_{b,c}(n) ===")
    # Smooth bump w(x) = sin^2(pi*(x-1)) on [1, 2]
    for B in [40, 80, 160, 320]:
        xs = np.linspace(1.0, 2.0, B, endpoint=False)
        w = np.sin(math.pi * (xs - 1.0)) ** 2
        line = f"B={B:3d}:"
        for n in [1, 2, 3, 4, 5, 7, 9]:
            total = 0j
            for i in range(B):
                b = B + i
                wi = w[i]
                for j in range(B):
                    c = B + j
                    if gcd(b, c) != 1:
                        continue
                    p1 = (n * pow(c * c, -1, b)) % b
                    p2 = (n * pow(b * b, -1, c)) % c
                    total += wi * w[j] * np.exp(two_pi_i * (p1 / b + p2 / c))
            line += f" n={n}:|S|/B^1.5={abs(total)/(B**1.5):.4f}(/B={abs(total)/B:.2f})"
        print(line)


def probe_front1_max_fiber_and_S4():
    print("\n=== 3. FRONT 1: MAX FIBER SIZE N(q, theta; R) vs DIRICHLET BOUND A*sqrt(R/Q) ===")
    # HB scaling: Q = B^2 ~ A^3, R = Q/A = A^2
    for A in [8, 12, 16, 20]:
        B = int(round(A ** 1.5))
        Q_scale = B * B
        R = max(1, int(round(Q_scale / A)))
        a_list = list(range(A, 2 * A))
        max_n_true = 0
        max_n_any_theta = 0
        S3_diff = 0
        S4_diff = 0
        S4_true = 0
        fibers = 0
        # Sample up to 600 coprime (b, c) fibers in [B, 2B)
        step = max(1, (B * B) // 1200)
        idx = 0
        for b in range(B, 2 * B):
            for c in range(b + 1, 2 * B):
                if gcd(b, c) != 1:
                    continue
                idx += 1
                if idx % step != 0:
                    continue
                q = b * c
                s = b + c
                fibers += 1
                inv_s = pow(s, -1, q)
                res = []
                n_true = 0
                for a in a_list:
                    if gcd(a, q) != 1:
                        continue
                    ia = pow(a, -1, q)
                    res.append(ia)
                    u = (ia + inv_s) % q
                    if 2 * u > q:
                        u -= q
                    if abs(u) <= R:
                        n_true += 1
                if n_true > max_n_true:
                    max_n_true = n_true
                if n_true >= 4:
                    S4_true += n_true * (n_true - 1) * (n_true - 2) * (n_true - 3)
                # Max cluster of diameter <= 2R over ALL theta mod q:
                res.sort()
                m = len(res)
                if m > 0:
                    ext = res + [x + q for x in res]
                    j = 0
                    limit = 2 * R
                    if limit < q // 2:
                        for i in range(m):
                            while j + 1 < i + m and ext[j + 1] - ext[i] <= limit:
                                j += 1
                            span_cnt = j - i + 1
                            if span_cnt > max_n_any_theta:
                                max_n_any_theta = span_cnt
                            k = j - i
                            if k >= 2:
                                S3_diff += 6 * (k * (k - 1) // 2)
                            if k >= 3:
                                S4_diff += 24 * (k * (k - 1) * (k - 2) // 6)
        dir_bound = A * math.sqrt(R / Q_scale)
        print(f"A={A:2d}, B={B:3d}, R={R:4d}, sampled_fibers={fibers:4d} | "
              f"max_n_true={max_n_true:2d}, max_n_any_theta={max_n_any_theta:2d}, "
              f"Dirichlet A*sqrt(R/Q)={dir_bound:.2f} | "
              f"S4_diff/S3_diff={S4_diff/max(1,S3_diff):.2f}, S4_true={S4_true}")


if __name__ == "__main__":
    probe_type1_and_smooth()
    probe_front1_max_fiber_and_S4()
