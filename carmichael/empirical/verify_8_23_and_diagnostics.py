#!/usr/bin/env python3
"""
Track C (c3-empirical): Independent exact-Fraction LP verification + sensitivity
at the NEW 8/23 bottleneck vertex (5/46, 7/46, 7/46, 9/46),
real C3(10^14) multiplicity & occupancy check,
and empirical verification of the #36 CRT Poisson error sum for S_3^*!
"""

import cmath
import csv
from collections import Counter
from fractions import Fraction
import math
import os
import random
import numpy as np
from numba import njit

from lp_sandbox import solve_exact_lp, bound_expr, print_result


def check_8_23_lps():
    print("=== 1. Exact-Fraction LP Verification of New 8/23 Bound (bound3-reciprocity #34) ===")

    def base_b12():
        return [
            ("ord_ab", [1, -1, 0, 0, 0], 0),
            ("ord_bc", [0, 1, -1, 0, 0], 0),
            ("vol",    [1, 1, 1, 3, 0], 1),
            ("b1_BM",  [0, -1, 0, -1, 1], 0),
            ("b2_M2AB", [-1, 1, 0, -2, 1], 0),
        ]

    # Case II: 2*M*A
    print_result(solve_exact_lp(base_b12() + [bound_expr("caseII_MA", 1, 0, 0, 1)], "Case II: MA"))
    # Case I: 5a = BC, 5b = A^2 M^(2/3), 5c = A M^(2/3) (BC)^(1/3)
    print_result(solve_exact_lp(base_b12() + [bound_expr("5a_BC", 0, 1, 1, 0)], "Bound 5a: BC"))
    r5b = solve_exact_lp(base_b12() + [bound_expr("5b_A2M23", 2, 0, 0, Fraction(2, 3))], "Bound 5b: A^2 M^(2/3)")
    print_result(r5b)
    r5c = solve_exact_lp(base_b12() + [bound_expr("5c_AM23BC13", 1, Fraction(1, 3), Fraction(1, 3), Fraction(2, 3))], "Bound 5c: A M^(2/3) (BC)^(1/3)")
    print_result(r5c)

    # Check value of HB's Bound 3c at the 8/23 vertex
    a, b, g, m = Fraction(5, 46), Fraction(7, 46), Fraction(7, 46), Fraction(9, 46)
    hb3c_val = a / 2 + b + g
    print(f"\n  Check at (5/46, 7/46, 7/46, 9/46): alpha+beta+gamma+3mu = {a+b+g+3*m}, "
          f"A^3 = {3*a} vs BC = {b+g} (H0 = L/Q = x^{3*a-b-g}), HB_3c = {hb3c_val} ({float(hb3c_val):.6f})")
    print(f"  Check K = M/A = x^{m-a} ({float(m-a):.6f}), H = AM/B = x^{a+m-b} ({float(a+m-b):.6f}), "
          f"T = A^2 M / Q = x^{2*a+m-b-g} ({float(2*a+m-b-g):.6f})")
    print(f"  Check N0_box = B*C/M = x^{b+g-m} ({float(b+g-m):.6f})")
    print(f"  Check Case I condition M < BC: {m} < {b+g} ({float(m):.5f} < {float(b+g):.5f}) -> TRUE")

    print("\n=== 2. Exact Sensitivity Around 8/23 (adding 5c and 5a simultaneously) ===")
    # Also test: if 5b saves delta > 0, i.e., S_3^* << A^2 T^2 * x^(-3*delta) -> N << A^2 M^(2/3) * x^(-delta)!
    # How large a saving delta on 5b hits 9/26?
    # Solve (8/23) - (3/23)*delta = 9/26 => (3/23)*delta = 8/23 - 9/26 = (208-207)/598 = 1/598 => delta = 1/78!
    # So saving JUST 3/78 = 1/26 = 0.03846 on S_3^* (i.e. S_3^* << A^2 T^2 * x^(-1/26)) reaches 9/26!
    print("  Threshold for 5b saving to reach 9/26: delta_N = 1/78 (0.012821), i.e. delta_{S3*} = 1/26 (0.038462)!")
    for label, cons in [
        ("Save 1/100 (0.01) on 5b (delta_S3*=0.03)",
         base_b12() + [bound_expr("5b_s01", 2, 0, 0, Fraction(2, 3), Fraction(-1, 100)),
                       bound_expr("5c", 1, Fraction(1, 3), Fraction(1, 3), Fraction(2, 3))]),
        ("Save 1/78 on 5b (delta_S3*=1/26 -> hits 9/26!)",
         base_b12() + [bound_expr("5b_s1_78", 2, 0, 0, Fraction(2, 3), Fraction(-1, 78)),
                       bound_expr("5c", 1, Fraction(1, 3), Fraction(1, 3), Fraction(2, 3))]),
        ("Save 1/200 (0.005) on Bound 1 (BM)",
         base_b12()[:-2] + [bound_expr("b1_s005", 0, 1, 0, 1, Fraction(-1, 200)),
                            ("b2_M2AB", [-1, 1, 0, -2, 1], 0),
                            bound_expr("5b", 2, 0, 0, Fraction(2, 3)),
                            bound_expr("5c", 1, Fraction(1, 3), Fraction(1, 3), Fraction(2, 3))]),
        ("Save 1/100 (0.01) on Bound 1 (BM)",
         base_b12()[:-2] + [bound_expr("b1_s01", 0, 1, 0, 1, Fraction(-1, 100)),
                            ("b2_M2AB", [-1, 1, 0, -2, 1], 0),
                            bound_expr("5b", 2, 0, 0, Fraction(2, 3)),
                            bound_expr("5c", 1, Fraction(1, 3), Fraction(1, 3), Fraction(2, 3))]),
        ("Save 1/100 (0.01) on Bound 2 (M^2 A/B)",
         base_b12()[:-1] + [bound_expr("b2_s01", 1, -1, 0, 2, Fraction(-1, 100)),
                            bound_expr("5b", 2, 0, 0, Fraction(2, 3)),
                            bound_expr("5c", 1, Fraction(1, 3), Fraction(1, 3), Fraction(2, 3))]),
        ("HB 3c + 5b + 5c combined (no saving)",
         base_b12() + [bound_expr("3c", Fraction(1, 2), 1, 1, 0),
                       bound_expr("5b", 2, 0, 0, Fraction(2, 3)),
                       bound_expr("5c", 1, Fraction(1, 3), Fraction(1, 3), Fraction(2, 3))]),
        # What if we ALSO have a 2nd-moment bound S_2^* ~ A T + Q T / A?
        # Check: N <= Q + Q^{1/2} (S_2^*)^{1/2} with S_2^* <= A T + Q T / A = A^3 M/Q + A^2 M?
        # Wait: A T = A^3 M/Q -> Q^{1/2}(A^3 M/Q)^{1/2} = A^{3/2} M^{1/2} (no, t_12 q == a_1-a_2 mod a_1 a_2 gives Q/A^2 + 1 -> AT + QT/A = A^3 M/Q + A^2 M/Q^0? Wait: t12 <= A^2 M/Q, a1,a2 <= A, q in [Q,4Q) mod a1a2 gives 1+Q/A^2 -> A^2*T*(1+Q/A^2) = A^2 T + QT = A^4 M/Q + A^2 M!)
        ("Hypothetical 2nd-moment: Q^(1/2) (A^4 M/Q)^(1/2) = A^2 M^(1/2)",
         base_b12() + [bound_expr("m2a", 2, 0, 0, Fraction(1, 2))]),
        # What about 4th-moment? X <= 3 + (X(X-1)(X-2)(X-3))^{1/4}:
        # If S_4^* << A^4 T^3 (naive: 3 free t_ij, a_1,a_2,a_3,a_4 linked by determinant, +1 in q mod L~A^4)?
        # Let's check N <= Q^(3/4) * (A^3 T^3)^(1/4) = Q^(3/4) A^(3/4) (A^2 M/Q)^(3/4) = A^(9/4) M^(3/4)!
        ("Test S_4^* ~ A^3 T^3 -> N = A^(9/4) M^(3/4)",
         base_b12() + [bound_expr("m4_A3T3", Fraction(9, 4), 0, 0, Fraction(3, 4))]),
        # Wait: if S_4^* ~ A^2 T^3 -> N = Q^(3/4) (A^2 T^3)^(1/4) = A^2 M^(3/4) (worse than 5b!)
        # If S_4^* ~ A^2 T^2 (fixing a1,a2,t13,t23 fixes a3,t12, AND a4,t14,t24? Wait: a1 t24 - a2 t14 = a4 t12):
        # Checking Q^(3/4)*(A^2 T^2)^(1/4) = Q^(1/4) A^(3/2) M^(1/2)!
        ("Test S_4^* ~ A^2 T^2 -> N = Q^(1/4) A^(3/2) M^(1/2)",
         base_b12() + [bound_expr("m4_A2T2", Fraction(3, 2), Fraction(1, 4), Fraction(1, 4), Fraction(1, 2))]),
        # Checking S_4^* main term Q T^3 / A^2 -> Q^(3/4)*(Q T^3/A^2)^(1/4) = Q^(1/4) A M^(3/4)!
        ("Test S_4^* main QT^3/A^2 -> N = Q^(1/4) A M^(3/4)",
         base_b12() + [bound_expr("m4_main", 1, Fraction(1, 4), Fraction(1, 4), Fraction(3, 4))]),
    ]:
        print_result(solve_exact_lp(cons, label))

    # Also test exact S_r^* main-term / +1-term scaling for r = 3, 4, 5!
    # Wait: for r distinct a_1,...,a_r, if a_1,a_2,t_{13},t_{23},t_{14},t_{24},... are chosen:
    # a_1 t_{2j} - a_2 t_{1j} = a_j t_{12} (j = 3,...,r) => (r-2) equations, each fixes (a_j, t_{1j}?)
    # Wait: a_1, a_2 (A^2), t_{12} (T) -> 3 vars, PLUS for each j>=3, t_{2j} (T) -> a_1 t_{2j} - a_j t_{12} = a_2 t_{1j} (gives divisor bound on a_2 t_{1j}? No, choose a_1, a_2, t_{13}, t_{23} -> fixes (a_3, t_{12}) in tau ways! Then for j=4..r, choose t_{1j} (T) and t_{2j} (T) -> fixes (a_j, ...)? NO, choose t_{2j} mod a_2? Wait: a_1 t_{2j} == a_2 t_{1j} (mod t_{12})?
    # Better: a_j t_{12} = a_1 t_{2j} - a_2 t_{1j} has ONLY 1 factor a_j, and t_{12} is ALREADY fixed, so choose t_{2j} (T values) and solve a_1 t_{2j} == a_j t_{12} (mod a_2), OR simply notice for fixed (a_1, a_2, t_{12}), each j in {3..r} has (a_j, t_{1j}, t_{2j}) satisfying a_j t_{12} + a_2 t_{1j} - a_1 t_{2j} = 0!
    # Wait: how many solutions to a_j t_{12} == a_1 t_{2j} (mod a_2) with a_j ~ A, t_{2j} ~ T? Roughly A*T / a_2 ~ T!
    # So total tuples (a_1..a_r, t_ij) ~ A^2 * T * T^{r-2} = A^2 T^{r-1}!!
    # Multiplied by (1 + Q/A^r):
    #   +1 term:   A^2 T^{r-1}            => N ~ Q^{1-1/r} (A^2 T^{r-1})^{1/r} = Q^{1/r} A^{2 - 2/r} M^{1 - 1/r}
    #   main term: A^2 T^{r-1} Q / A^r    => N ~ Q^{1-1/r} (Q A^{2-r} T^{r-1})^{1/r} = Q^{1/r} A^{1 - 2/r + 1/r?}
    # Wait: check algebra! Q^{1-1/r} * Q^{1/r} * A^{(2-r)/r} * (A^2 M/Q)^{(r-1)/r} = Q^{1/r} * A^{(2-r+2r-2)/r} * M^{1-1/r} = Q^{1/r} * A * M^{1-1/r}!
    print("\n=== 3. Exact LP for Hypothetical r-th Moment Bounds N <= Q^{1-1/r} (A^2 T^{r-1} (1 + Q/A^r))^{1/r} ===")
    for r in [3, 4, 5, 6]:
        # +1 term: Q^{1-1/r} A^{2/r} (A^2 M / Q)^{1-1/r} = A^2 M^{1-1/r}  (independent of Q!! Wait: check r=3: A^2 M^{2/3}!)
        # main term: Q^{1/r} A M^{1-1/r}  (check r=3: Q^{1/3} A M^{2/3}!)
        p1 = solve_exact_lp(base_b12() + [bound_expr(f"r{r}_plus1", 2, 0, 0, Fraction(r - 1, r))], f"r={r} (+1 term: A^2 M^{{(r-1)/r}})")
        pm = solve_exact_lp(base_b12() + [bound_expr(f"r{r}_main", 1, Fraction(1, r), Fraction(1, r), Fraction(r - 1, r))], f"r={r} (main: Q^{{1/r}} A M^{{(r-1)/r}})")
        print(f"  r={r}: +1 term -> max z = {p1['z']} ({float(p1['z']):.6f}) at ({p1['vertex']['alpha']},{p1['vertex']['beta']},{p1['vertex']['gamma']},{p1['vertex']['mu']}) | "
              f"main -> max z = {pm['z']} ({float(pm['z']):.6f}) at ({pm['vertex']['alpha']},{pm['vertex']['beta']},{pm['vertex']['gamma']},{pm['vertex']['mu']})")


def check_c3_1e14_multiplicities():
    p14 = os.path.join(os.path.dirname(__file__), "c3_1e14.csv")
    if not os.path.exists(p14):
        return
    print("\n=== 4. Real C3(10^14) Occupancy at NEW 8/23 Bottleneck (5/46, 7/46, 7/46, 9/46) & X(b,c) Multiplicities ===")
    with open(p14) as f:
        rows = list(csv.DictReader(f))
    target = (5.0 / 46.0, 7.0 / 46.0, 7.0 / 46.0, 9.0 / 46.0)
    print(f"  Target 8/23 vertex: ({target[0]:.5f}, {target[1]:.5f}, {target[2]:.5f}, {target[3]:.5f})")
    dists = []
    bc_counter = Counter()
    for r in rows:
        n = int(r["n"])
        a, b, c, m = int(r["a"]), int(r["b"]), int(r["c"]), int(r["m"])
        bc_counter[(b, c)] += 1
        ln = math.log(n)
        exps = (math.log(a) / ln, math.log(b) / ln, math.log(c) / ln, math.log(m) / ln)
        d = math.sqrt(sum((exps[i] - target[i]) ** 2 for i in range(4)))
        dists.append((d, n, a, b, c, m, exps))
    dists.sort()
    for rad in [0.03, 0.05, 0.08, 0.10]:
        cnt = sum(1 for x in dists if x[0] <= rad)
        print(f"  Within L2 ball r={rad:.2f} of 8/23 vertex (log_n): {cnt:4d} / {len(rows)} ({100*cnt/len(rows):.2f}%)")
    print("  5 closest real C3(<=10^14) to 8/23 vertex:")
    for d, n, a, b, c, m, exps in dists[:5]:
        print(f"    n={n} | (a,b,c,m)=({a},{b},{c},{m}) | exps=({exps[0]:.3f},{exps[1]:.3f},{exps[2]:.3f},{exps[3]:.3f}) dist={d:.4f}")
    mult_hist = Counter(bc_counter.values())
    print(f"  Real X(b,c) multiplicity histogram across ALL C3(<=10^14): {dict(sorted(mult_hist.items()))}")
    top_bc = bc_counter.most_common(5)
    print(f"  Most frequent (b,c) pairs in C3(<=10^14): {top_bc}")


@njit
def gcd_i64(a, b):
    while b != 0:
        t = a % b
        a = b
        b = t
    return a


@njit
def inv_mod_i64(a, m):
    t, new_t = 0, 1
    r, new_r = m, a % m
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    if t < 0:
        t += m
    return t


def check_crt_poisson_phase_and_scaling():
    print("\n=== 5. Exact Check of #36 CRT Poisson Phase for S_3^* ===")
    rng = random.Random(20261230)
    ok = 0
    for _ in range(2000):
        a1 = rng.randint(5, 80)
        a2 = rng.randint(5, 80)
        if a1 == a2 or math.gcd(a1, a2) != 1:
            continue
        a3 = rng.randint(5, 80)
        if a3 in (a1, a2) or math.gcd(a1, a3) != 1 or math.gcd(a2, a3) != 1:
            continue
        t12 = rng.randint(-50, 50)
        t13 = rng.randint(-50, 50)
        if t12 == 0 or t13 == 0:
            continue
        # Ensure a1*t23 - a2*t13 + a3*t12 = 0 has integer t23:
        num = a2 * t13 - a3 * t12
        if num % a1 != 0:
            continue
        t23 = num // a1
        if t23 == 0:
            continue
        # Solve unique q0 mod L = a1*a2*a3 satisfying:
        #   t12 * q0 == a1 - a2 (mod a1*a2)
        #   t13 * q0 == a1 - a3 (mod a1*a3)
        #   t23 * q0 == a2 - a3 (mod a2*a3)
        # Check gcd(t12, a1*a2) == 1? Since a1*t23 = a2*t13 - a3*t12, if p | a1 and p | t12 then p | a2*t13 -> p | t13 (impossible if (q0, a1)=1)!
        if math.gcd(abs(t12), a1 * a2) != 1 or math.gcd(abs(t13), a1 * a3) != 1 or math.gcd(abs(t23), a2 * a3) != 1:
            continue
        q_mod_a1 = ((a1 - a2) * pow(t12 % a1, -1, a1)) % a1
        q_mod_a2 = ((a1 - a2) * pow(t12 % a2, -1, a2)) % a2
        q_mod_a3 = ((a1 - a3) * pow(t13 % a3, -1, a3)) % a3
        # Check consistency with remaining congruences!
        assert (t13 * q_mod_a1 - (a1 - a3)) % a1 == 0
        assert (t23 * q_mod_a2 - (a2 - a3)) % a2 == 0
        assert (t23 * q_mod_a3 - (a2 - a3)) % a3 == 0
        # Wait: simplify q_mod_a1 = -a2 * inv(t12, a1) (mod a1) = -a2 * inv(a2*t13/a3? Wait: a3*t12 == a2*t13 (mod a1) => inv(t12,a1) == a3*inv(a2*t13,a1))
        # Using CRT mod L = a1*a2*a3:
        L = a1 * a2 * a3
        q0 = (
            q_mod_a1 * (a2 * a3) * pow((a2 * a3) % a1, -1, a1)
            + q_mod_a2 * (a1 * a3) * pow((a1 * a3) % a2, -1, a2)
            + q_mod_a3 * (a1 * a2) * pow((a1 * a2) % a3, -1, a3)
        ) % L
        # Check #36 formula: +q0/L == -inv(a3*t12, a1)/a1 + inv(a3*t12, a2)/a2 + inv(a2*t13, a3)/a3 (mod 1)
        # (so e(-h*(q - q0)/L) has phase e(+h*q0/L) = #36's exact product!)
        lhs = Fraction(q0, L)
        rhs = (
            -Fraction(pow((a3 * t12) % a1, -1, a1), a1)
            + Fraction(pow((a3 * t12) % a2, -1, a2), a2)
            + Fraction(pow((a2 * t13) % a3, -1, a3), a3)
        )
        assert (lhs - rhs).denominator == 1, f"Mismatch! lhs={lhs}, rhs={rhs}, (a1,a2,a3,t12,t13,t23)=({a1},{a2},{a3},{t12},{t13},{t23})"
        ok += 1
    print(f"  [PASS] #36 CRT Poisson phase exact mod 1 on {ok} pairwise-coprime tuples!")

    # Also measure empirical scaling of S_3^* AND the Poisson error sum at (5/46, 7/46, 7/46, 9/46)!
    # Note: at x = 10^14..10^20, A = x^(5/46), B = x^(7/46), Q = B^2, M = x^(9/46), T = 5 A^2 M / Q = 5 x^(5/46).
    print("\n=== 6. Empirical Scaling of S_3^* & Exact Main/Error Split at (5/46, 7/46, 7/46, 9/46) ===")
    print(f"{'logx':>4s} {'A':>3s} {'B':>3s} {'Q':>5s} {'M':>5s} {'S3*':>6s} {'A^2T^2':>10s} {'QT^2/A':>10s} {'H0=L/Q':>6s} {'N_box':>6s} {'2Q+Q23*S3^(1/3)':>15s}")
    for logx in [10, 12, 14, 16]:
        x = 10.0 ** logx
        A = max(3, int(round(x ** (5.0 / 46.0))))
        B = max(4, int(round(x ** (7.0 / 46.0))))
        M = max(6, int(round(x ** (9.0 / 46.0))))
        Q = B * B
        # Compute exact X(b,c) on [B, 2B) x [B, 2B) (with b < c, gcd(b,c)=1) for a in [A, 2A), m in [M, 2M)
        if logx <= 14:
            N_box, S3_star = compute_s3_star(A, B, M)
        else:
            N_box, S3_star = -1, -1
        T = (5.0 * A * A * M) / Q
        main = Q * T * T / A
        p1 = A * A * T * T
        h0 = (A ** 3) / Q
        bound_est = 2 * Q + (Q ** (2.0 / 3.0)) * (max(0, S3_star) ** (1.0 / 3.0)) if S3_star >= 0 else -1
        print(f"{logx:4d} {A:3d} {B:3d} {Q:5d} {M:5d} {S3_star:6d} {p1:10.1f} {main:10.1f} {h0:6.2f} {N_box:6d} {bound_est:15.1f}")


@njit
def compute_s3_star(A, B, M):
    N_box = 0
    S3 = 0
    for b in range(B, 2 * B):
        for c in range(b + 1, 2 * B):
            if gcd_i64(b, c) != 1:
                continue
            q = b * c
            s = b + c
            inv_s = inv_mod_i64(s, q)
            cnt = 0
            for a in range(A, 2 * A):
                if gcd_i64(a, q) != 1:
                    continue
                r = (-inv_s - inv_mod_i64(a, q)) % q
                # Check if unique m in [M, 2M) has m % q == r (M < q here)
                rem = M % q
                delta = (r - rem) % q
                if delta < M:
                    cnt += 1
            N_box += cnt
            if cnt >= 3:
                S3 += cnt * (cnt - 1) * (cnt - 2)
    return N_box, S3


if __name__ == "__main__":
    check_8_23_lps()
    check_c3_1e14_multiplicities()
    check_crt_poisson_phase_and_scaling()
