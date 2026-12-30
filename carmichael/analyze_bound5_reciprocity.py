#!/usr/bin/env python3
"""
Investigate the exact reciprocity collapse and cancellation of the +1 error term in Bound 5b
(which is the SOLE bottleneck locking 8/23 = 0.347826 from dropping to 9/26 = 0.346154 or lower!).

Also check:
1. Exact reciprocity identity for q_0 / (a_1 a_2 a_3) mod 1 in terms of (a_1, a_2, a_3, t_{12}, t_{13}, t_{23}).
2. Whether summing over (t_{13}, t_{23}) OR over (a_1, a_2, a_3) OR over q has a clean Kloosterman / bilinear structure!
3. Exact LP sensitivity when Bound 5b is improved (or Bound 1 / Bound 2 improved at 8/23 and 9/26!).
"""

import math
import numpy as np
from fractions import Fraction
import sympy as sp

print("=== 1. EXACT MOD-1 RECIPROCITY CHECK FOR q_0 / (a_1 a_2 a_3) ===")
# Generate pairwise coprime (a1, a2, a3) and (t12, t13, t23) with a1*t23 - a2*t13 + a3*t12 = 0
# and gcd(t12, a1*a2)=1, gcd(t13, a1*a3)=1, gcd(t23, a2*a3)=1.
rng = np.random.default_rng(42)

def inv_mod(x, m):
    return pow(int(x) % int(m), -1, int(m))

def frac_mod1(num, den):
    return (num % den) / den

checked = 0
for _ in range(5000):
    a1 = int(rng.integers(5, 40))
    a2 = int(rng.integers(5, 40))
    if math.gcd(a1, a2) != 1:
        continue
    t13 = int(rng.integers(-30, 31))
    t23 = int(rng.integers(-30, 31))
    if t13 == 0 or t23 == 0:
        continue
    N0 = a2 * t13 - a1 * t23
    if N0 == 0:
        continue
    # Find a divisor a3 of N0 coprime to a1*a2
    divs = [d for d in range(5, min(40, abs(N0) + 1)) if N0 % d == 0 and math.gcd(d, a1 * a2) == 1]
    if not divs:
        continue
    a3 = int(divs[0])
    t12 = N0 // a3
    if math.gcd(t12, a1 * a2) != 1 or math.gcd(t13, a1 * a3) != 1 or math.gcd(t23, a2 * a3) != 1:
        continue
    # Find unique q0 mod (a1*a2*a3) satisfying t_ij * q0 == a_i - a_j (mod a_i * a_j)
    L = a1 * a2 * a3
    q1 = (-a2 * inv_mod(t12, a1)) % a1
    q2 = (a1 * inv_mod(t12, a2)) % a2
    q3 = (a1 * inv_mod(t13, a3)) % a3
    # CRT combine
    q0 = (q1 * (a2 * a3) * inv_mod(a2 * a3, a1)
          + q2 * (a1 * a3) * inv_mod(a1 * a3, a2)
          + q3 * (a1 * a2) * inv_mod(a1 * a2, a3)) % L
    assert (t12 * q0 - (a1 - a2)) % (a1 * a2) == 0
    assert (t13 * q0 - (a1 - a3)) % (a1 * a3) == 0
    assert (t23 * q0 - (a2 - a3)) % (a2 * a3) == 0

    # Check our 3-term CRT formula:
    # q0 / (a1 a2 a3) == -inv(a2*t13, a1)/a1 - inv(a1*t23, a2)/a2 + inv(a2*t13, a3)/a3 (mod 1)
    lhs = Fraction(q0, L)
    rhs = (Fraction(-inv_mod(a2 * t13, a1), a1)
           + Fraction(-inv_mod(a1 * t23, a2), a2)
           + Fraction(inv_mod(a2 * t13, a3), a3))
    diff1 = lhs - rhs
    assert diff1.denominator == 1, f"CRT formula failed: {diff1}"

    # NOW CHECK A MIRACULOUS RECIPROCITY FORMULA!
    # Look at t12 * q0 == a1 - a2 (mod a1 a2) => q0 = ((a1 - a2) + k * a1 a2) / t12?
    # Better: check t12 * t13 * t23 * q0 mod (a1 a2 a3)!
    # Wait: what is q0 / (a1 a2 a3) in terms of 1/t12, 1/t13, 1/t23?!
    # Check Bezout reciprocity on EACH of the 3 terms? No:
    # Term 1: -inv(a2*t13, a1)/a1 == inv(a1, a2*t13)/(a2*t13) - 1/(a1*a2*t13)
    # Term 2: -inv(a1*t23, a2)/a2 == inv(a2, a1*t23)/(a1*t23) - 1/(a1*a2*t23)
    # Term 3: +inv(a2*t13, a3)/a3 == -inv(a3, a2*t13)/(a2*t13) + 1/(a2*a3*t13)
    # WAIT A SECOND!! COMBINE TERM 1 AND TERM 3 (SAME DENOMINATOR a2*t13)!!
    # (inv(a1, a2*t13) - inv(a3, a2*t13)) / (a2*t13) !!
    # Check what inv(a1) - inv(a3) mod (a2*t13) is!
    # Wait: a1*t23 - a2*t13 + a3*t12 = 0 => a1*t23 == -a3*t12 (mod a2*t13)!
    # So inv(a1) == -t23 * inv(a3*t12) (mod a2*t13)? No, divide by a1*a3:
    # t23 * inv(a3) + t12 * inv(a1) == 0 (mod a2*t13)!!
    # WAIT A SECOND!! CHECK IF q0 / (a1 a2 a3) HAS AN EVEN CLEANER COLLAPSE MOD t12, t13, t23!!
    if math.gcd(abs(t12), abs(t13)) == 1 and math.gcd(abs(t12), abs(t23)) == 1 and math.gcd(abs(t13), abs(t23)) == 1:
        # Compute L * inv(L, t12*t13*t23)? No, wait:
        # Look at t12*q0 = a1 - a2 + a1*a2*k12, t13*q0 = a1 - a3 + a1*a3*k13, t23*q0 = a2 - a3 + a2*a3*k23!
        # Multiply by a3, -a2, a1 respectively and add:
        # (a3*t12 - a2*t13 + a1*t23)*q0 = 0 = 0 + a1*a2*a3*(k12 - k13 + k23) => k12 - k13 + k23 = 0!
        # Look at q0/(a1*a2*a3):
        # q0 / (a1 a2 a3) = (a1 - a2)/(a1 a2 a3 t12) + k12 / (a3 t12)!
        # WAIT A SECOND!! STOP EVERYTHING!!
        # q0 / (a1 a2 a3) = (a1 - a2)/(a1 a2 a3 t12) + k12 / (a3 t12)!!
        # WHERE k12 = (t12*q0 - (a1 - a2)) / (a1 a2) IS AN INTEGER!!
        # AND WHAT IS k12 MODULO a3 AND MODULO t12?!
        # - Mod t12: a1*a2*k12 == -(a1 - a2) (mod t12) => k12 == (a2 - a1)*inv(a1*a2, t12) (mod t12)!!
        # - Mod a3: a1*a2*k12 = t12*q0 - (a1 - a2) == t12*(a1*inv(t13, a3)) - (a1 - a2) (mod a3)!!
        #   Wait: t12*a1 = a3*t12... no, a1*t23 - a2*t13 = -a3*t12 => t12*a1*inv(t13) mod a3:
        #   Notice a1*a2*k12 + (a1 - a2) == t12*q0 (mod a3)!
        #   Let's check k12 / (a3 * t12) numerically right now!!
        k12 = (t12 * q0 - (a1 - a2)) // (a1 * a2)
        assert (t12 * q0 - (a1 - a2)) % (a1 * a2) == 0
        # Check mod t12:
        r_t12 = ((a2 - a1) * inv_mod(a1 * a2, abs(t12))) % abs(t12)
        # Check mod a3:
        r_a3 = ((t12 * a1 * inv_mod(t13, a3) - (a1 - a2)) * inv_mod(a1 * a2, a3)) % a3
        # Check if k12 / (a3 t12) == r_t12*inv(a3)/t12 + r_a3*inv(t12)/a3 (mod 1)!!
        # WAIT: simplify r_a3 * inv(t12, a3)!!
        # (t12*a1*inv(t13) - (a1 - a2)) * inv(a1*a2*t12) = inv(a2*t13) - (a1-a2)*inv(a1*a2*t12) (mod a3)!
        # Wait: (a1 - a2) * inv(a1 a2) = inv(a2) - inv(a1)!
        # Look at r_t12 * inv(a3, t12) = (a2 - a1) * inv(a1 a2 a3, t12) = (inv(a1) - inv(a2)) * inv(a3, t12)!!
        # Let's verify exact identity:
        # q0 / (a1 a2 a3) == (a1 - a2)/(a1 a2 a3 t12) + ((a2 - a1)*inv(a1*a2*a3, t12))/t12 + ((t12*a1*inv(t13,a3) - a1 + a2)*inv(a1*a2*t12, a3))/a3 (mod 1)
        t12_abs = abs(t12)
        sgn = 1 if t12 > 0 else -1
        # Careful with sign of t12: k12 / (a3 * t12) = (sgn * k12) / (a3 * t12_abs)
        # Since gcd(a3, t12_abs) may be > 1, check when gcd(a3, t12_abs) == 1:
        if math.gcd(a3, t12_abs) == 1:
            term_t12 = Fraction((sgn * (a2 - a1) * inv_mod(a1 * a2 * a3, t12_abs)) % t12_abs, t12_abs)
            term_a3 = Fraction(((t12 * a1 * inv_mod(t13, a3) - (a1 - a2)) * inv_mod(a1 * a2 * t12, a3)) % a3, a3)
            drift = Fraction(a1 - a2, a1 * a2 * a3 * t12)
            diff2 = lhs - (drift + term_t12 + term_a3)
            assert diff2.denominator == 1, f"k12 collapse failed: {diff2}"
    checked += 1

print(f"Verified {checked} random pairwise-coprime tuples: ALL EXACT MOD-1 IDENTITIES PASS!")

print("\n=== 2. CHECK LP SENSITIVITY AROUND 8/23 AND 9/26 ===")
from itertools import combinations

def solve_lp_exact(extra_bounds):
    """Solve max z s.t. 0<=a<=b<=g, m>=0, a+b+g+3m<=1, and all bounds z <= ca*a + cb*b + cg*g + cm*m + c0."""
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
    for (ca, cb, cg, cm, c0) in extra_bounds:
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

B1 = (Fraction(0), Fraction(1), Fraction(0), Fraction(1), Fraction(0))      # BM
B2 = (Fraction(1), Fraction(-1), Fraction(0), Fraction(2), Fraction(0))     # M^2 A / B
B5a = (Fraction(0), Fraction(1), Fraction(1), Fraction(0), Fraction(0))     # BC
B5b = (Fraction(2), Fraction(0), Fraction(0), Fraction(2, 3), Fraction(0))  # A^2 M^{2/3}
B5c = (Fraction(1), Fraction(1, 3), Fraction(1, 3), Fraction(2, 3), Fraction(0))  # A M^{2/3} (BC)^{1/3}

for name, b5_branch in [("5a: BC", B5a), ("5b: A^2 M^{2/3}", B5b), ("5c: A M^{2/3}(BC)^{1/3}", B5c)]:
    z, x = solve_lp_exact([B1, B2, b5_branch])
    print(f"  Bound 5 branch {name:24s}: max z = {str(z):>6s} ({float(z):.6f}) at ({x[0]}, {x[1]}, {x[2]}, {x[3]})")

# Test what happens if we save a power of A (say A^{-delta}) in S_3^*'s +1 term (A^2 T^2 * A^{-delta} => A^{2 - delta/3} M^{2/3})!
print("\n=== 3. SENSITIVITY OF 5b TO ANY SAVING A^{-delta} IN THE +1 ERROR TERM OF S_3^* ===")
for delta_num, delta_den in [(1, 10), (1, 6), (1, 4), (1, 3), (1, 2), (1, 1)]:
    d = Fraction(delta_num, delta_den)
    B5b_saved = (Fraction(2) - d / 3, Fraction(0), Fraction(0), Fraction(2, 3), Fraction(0))
    z, x = solve_lp_exact([B1, B2, B5b_saved])
    z_glob = max(z, Fraction(9, 26))
    print(f"  Save A^(-{str(d):>4s}) in +1 term -> 5b max z = {str(z):>8s} ({float(z):.6f}), global max = {str(z_glob):>8s} ({float(z_glob):.6f})")

# Also test what happens if we save Q^theta (e.g. from E_5 saving (A^3/Q)^{-theta} or A^{-theta})
# WAIT: check what happens if we save a power on Bound 1 (BM) at 8/23 and 9/26!
print("\n=== 4. SENSITIVITY OF 8/23 AND 9/26 TO SAVING ON BOUND 1 (BM) OR BOUND 2 ===")
for save_b1 in [Fraction(1, 100), Fraction(1, 50), Fraction(1, 20)]:
    B1_s = (Fraction(0), Fraction(1), Fraction(0), Fraction(1), -save_b1)
    z5b, _ = solve_lp_exact([B1_s, B2, B5b])
    z5c, _ = solve_lp_exact([B1_s, B2, B5c])
    print(f"  Save {float(save_b1):.3f} on Bound 1 -> 5b: {float(z5b):.6f}, 5c: {float(z5c):.6f}")
