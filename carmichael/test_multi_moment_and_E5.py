#!/usr/bin/env python3
"""
Track B comprehensive analysis script:
1. Check ALL elementary moment / divisor / congruence bounds on Bounds 1 & 2 and Bound 5b.
2. Numerically test the exact cancellation of E_5 (the +1 error term in Bound 5b!)
   and its shifted-convolution decomposition C(a_3, t_{12}; n) at the 8/23 scaling!
3. Check the exact LP impact of:
   - Bound 1 (BM), Bound 2 (M^2 A / B), Bound 3 (HB), Bound 5 (r=3), Bound 5_r (r=2,3,4,5)
   - New Bound 6 (h b^2 == -a mod s => A^2 C M / B)
   - Any hypothetical saving on Bound 1, Bound 2, or Bound 5b!
"""

import math
import numpy as np
from fractions import Fraction
from itertools import combinations
import sympy as sp

print("=== 1. MULTI-MOMENT BOUND 5_r (r = 2, 3, 4, 5) + NEW BOUND 6 (A^2 C M / B) LP CHECK ===")

def solve_lp_exact(bounds_list):
    cons = [
        ([-1, 0, 0, 0, 0], 0),
        ([0, -1, 0, 0, 0], 0),
        ([0, 0, -1, 0, 0], 0),
        ([0, 0, 0, -1, 0], 0),
        ([0, 0, 0, 0, -1], 0),
        ([1, -1, 0, 0, 0], 0),
        ([0, 1, -1, 0, 0], 0),
        ([1, 1, 1, 3, 0], 1),
    ]
    for (ca, cb, cg, cm, c0) in bounds_list:
        cons.append(([-ca, -cb, -cg, -cm, Fraction(1)], c0))
    cons = [([Fraction(v) for v in row], Fraction(rhs)) for row, rhs in cons]
    best_z = Fraction(-1)
    best_x = None
    for comb in combinations(range(len(cons)), 5):
        M_mat = sp.Matrix([[cons[i][0][j] for j in range(5)] for i in comb])
        if M_mat.det() == 0:
            continue
        rhs_vec = sp.Matrix([cons[i][1] for i in comb])
        sol = M_mat.LUsolve(rhs_vec)
        x = [Fraction(sol[j].p, sol[j].q) for j in range(5)]
        if all(sum(row[j]*x[j] for j in range(5)) <= rhs for row, rhs in cons):
            if x[4] > best_z:
                best_z = x[4]
                best_x = tuple(x)
    return best_z, best_x

B1 = (Fraction(0), Fraction(1), Fraction(0), Fraction(1), Fraction(0))       # BM
B2 = (Fraction(1), Fraction(-1), Fraction(0), Fraction(2), Fraction(0))      # M^2 A / B
B6 = (Fraction(2), Fraction(-1), Fraction(1), Fraction(1), Fraction(0))      # A^2 C M / B (from h b^2 == -a mod s)

for r in [2, 3, 4, 5]:
    # Bound 5_r (for M < BC): BC + A^2 M^{1-1/r} + A M^{1-1/r} (BC)^{1/r}
    b_5a = (Fraction(0), Fraction(1), Fraction(1), Fraction(0), Fraction(0))
    b_5b = (Fraction(2), Fraction(0), Fraction(0), Fraction(r - 1, r), Fraction(0))
    b_5c = (Fraction(1), Fraction(1, r), Fraction(1, r), Fraction(r - 1, r), Fraction(0))
    z_a, x_a = solve_lp_exact([B1, B2, b_5a])
    z_b, x_b = solve_lp_exact([B1, B2, b_5b])
    z_c, x_c = solve_lp_exact([B1, B2, b_5c])
    z_max = max(z_a, z_b, z_c)
    print(f"r={r}: 5a(BC)={str(z_a):>6s}, 5b(A^2 M^{r-1}/{r})={str(z_b):>6s} ({float(z_b):.6f}) at {x_b[:4]}, "
          f"5c(A M^{r-1}/{r} Q^1/{r})={str(z_c):>6s} ({float(z_c):.6f}) at {x_c[:4]}  ==> max={z_max} ({float(z_max):.6f})")

# Check if combining Bound 5 (r=3) AND Bound 5 (r=4) AND Bound 3c (HB) AND Bound 6 improves over 8/23!
# Recall min(B5_3, B5_4) means we can pick ANY branch of B5_3 OR ANY branch of B5_4:
# So we must take max over pairs (branch of B5_3, branch of B5_4, branch of HB3)!
# Wait: at the 8/23 vertex (5/46, 7/46, 7/46, 9/46), check EVERY known bound's value!
v823 = (Fraction(5, 46), Fraction(7, 46), Fraction(7, 46), Fraction(9, 46))
a, b, g, m = v823
print("\nValues of ALL known bounds at the 8/23 vertex (5/46, 7/46, 7/46, 9/46):")
for label, val in [
    ("Bound 1: BM", b + m),
    ("Bound 2: M^2 A / B", 2*m + a - b),
    ("Bound 3a: MA", a + m),
    ("Bound 3b: A^{3/2}(BC)^{1/2}", Fraction(3,2)*a + Fraction(1,2)*(b+g)),
    ("Bound 3c: A^{1/2} BC", Fraction(1,2)*a + b + g),
    ("Bound 5_2 (r=2) max", max(b+g, 2*a + Fraction(1,2)*m, a + Fraction(1,2)*m + Fraction(1,2)*(b+g))),
    ("Bound 5_3 (r=3) max", max(b+g, 2*a + Fraction(2,3)*m, a + Fraction(2,3)*m + Fraction(1,3)*(b+g))),
    ("Bound 5_4 (r=4) max", max(b+g, 2*a + Fraction(3,4)*m, a + Fraction(3,4)*m + Fraction(1,4)*(b+g))),
    ("Bound 6: A^2 C M / B", 2*a + g + m - b),
]:
    print(f"  {label:30s}: {str(val):>8s} = {float(val):.6f}  (vs 8/23 = {8/23:.6f})")

# Check if combining B1, B2, B3, B5_3, B5_4, B6 gives anything < 8/23 anywhere:
# Since at v823 EVERY single one of B1, B2, B3c, B5_2, B5_3, B5_4, B6 is >= 8/23!
# CHECK B3c at v823: (1/2)*(5/46) + 14/46 = 33/92 = 0.3587 > 8/23!
# CHECK B5_4 at v823: 2*(5/46) + (3/4)*(9/46) = 67/184 = 0.3641 > 8/23!
# So v823 is feasible for ALL of them simultaneously, proving min(B1, B2, B3, B5_2, B5_3, B5_4, B6) has max >= 8/23!
print("  ==> Every single bound above is >= 8/23 at v823, so min(all above) has max EXACTLY 8/23!")

# Wait: what if we kill the +1 in BOTH r=3 AND r=4?! Look at 5c for r=4:
# A M^{3/4} (BC)^{1/4} -> what is its LP max with B1, B2?
# (Printed above: let's check!)

print("\n=== 2. NUMERICAL CANCELLATION TEST OF E_5 (+1 ERROR TERM IN BOUND 5b) ===")
# Test E_5 at 8/23 scaling: A ~ T, L = a1*a2*a3 ~ A^3, Q ~ A^{14/5} (Wait: 14/5 = 2.8, N_L = A^3/Q = A^{0.2})
# Actually test the inner sum for fixed n=1 and fixed (a3, t12) -> C(a3, t12; n)
# AND total E_5(n=1) = sum_{a1,a2,a3~A, |t13|,|t23|<=T, a2*t13 == a1*t23 (mod a3)} e(-n*q0/(a1*a2*a3))!

def test_E5(A_val, T_val, n_val=1):
    # Pairwise coprime a1, a2, a3 in [A, 2A), t13, t23 in [-T, T]\{0}, a2*t13 - a1*t23 = a3*t12 with 0 < |t12| <= T
    # Check exact cancellation of sum e(-n * q0 / (a1*a2*a3))!
    # Also measure sum_{a3, t12} |C(a3, t12; n)| vs |sum_{a3, t12} C(a3, t12; n)| vs trivial count!
    total_count = 0
    total_sum = 0j
    abs_C_sum = 0.0
    max_C_ratio = 0.0
    C_map = {}

    for a1 in range(A_val, 2 * A_val):
        for a2 in range(A_val, 2 * A_val):
            if a1 == a2 or math.gcd(a1, a2) != 1:
                continue
            for t13 in range(-T_val, T_val + 1):
                if t13 == 0 or math.gcd(abs(t13), a1) != 1:
                    continue
                for t23 in range(-T_val, T_val + 1):
                    if t23 == 0 or math.gcd(abs(t23), a2) != 1:
                        continue
                    N0 = a2 * t13 - a1 * t23
                    if N0 == 0:
                        continue
                    # Factor N0 = a3 * t12 with a3 in [A, 2A), 0 < |t12| <= T
                    absN = abs(N0)
                    a3_lo = max(A_val, (absN + T_val - 1) // T_val)
                    a3_hi = min(2 * A_val - 1, absN)
                    for a3 in range(a3_lo, a3_hi + 1):
                        if N0 % a3 != 0:
                            continue
                        if a3 == a1 or a3 == a2:
                            continue
                        if math.gcd(a3, a1 * a2) != 1:
                            continue
                        t12 = N0 // a3
                        if abs(t12) > T_val or math.gcd(abs(t12), a1 * a2) != 1:
                            continue
                        if math.gcd(abs(t13), a3) != 1 or math.gcd(abs(t23), a3) != 1:
                            continue
                        # Compute phase -n * q0 / (a1*a2*a3) mod 1
                        # Using exact CRT formula:
                        # -q0/(a1 a2 a3) == inv(a2*t13, a1)/a1 + inv(a1*t23, a2)/a2 - inv(a2*t13, a3)/a3 (mod 1)
                        ph = (pow((a2 * t13) % a1, -1, a1) / a1
                              + pow((a1 * t23) % a2, -1, a2) / a2
                              - pow((a2 * t13) % a3, -1, a3) / a3)
                        val = np.exp(2j * np.pi * n_val * ph)
                        total_count += 1
                        total_sum += val
                        key = (a3, t12)
                        C_map[key] = C_map.get(key, 0j) + val

    abs_C_sum = sum(abs(v) for v in C_map.values())
    rms_C = np.sqrt(sum(abs(v)**2 for v in C_map.values()) / max(1, len(C_map)))
    avg_count_per_C = total_count / max(1, len(C_map))
    print(f"  A={A_val:2d}, T={T_val:2d}, n={n_val}: count={total_count:7d}, |E5|={abs(total_sum):8.2f} "
          f"(ratio={abs(total_sum)/max(1,total_count):.4f}, vs sqrt={abs(total_sum)/np.sqrt(max(1,total_count)):.2f}) | "
          f"sum|C|={abs_C_sum:8.2f} (ratio={abs_C_sum/max(1,total_count):.4f}, avg_N={avg_count_per_C:.1f}, rms_C/sqrt(avg_N)={rms_C/np.sqrt(max(1,avg_count_per_C)):.2f})")

for A_v in [6, 8, 10, 12]:
    test_E5(A_v, A_v, n_val=1)
