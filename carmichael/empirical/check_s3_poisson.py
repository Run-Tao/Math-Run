#!/usr/bin/env python3
"""
Verify #36 CRT Poisson phase on 2000 valid coprime tuples AND measure
cancellation in the Poisson error sum over 1 <= |h| <= H_0 at (5/46, 7/46, 7/46, 9/46)
(where L = a1*a2*a3 ~ A^3 = x^{15/46}, Q = x^{14/46}, T ~ A, H_0 = L/Q = x^{1/46}).
"""

import cmath
from fractions import Fraction
import math
import random
import numpy as np
from numba import njit


@njit
def gcd_i64(a, b):
    while b != 0:
        t = a % b
        a = b
        b = t
    return a


@njit
def inv_mod_i64(a, m):
    a = a % m
    t, new_t = 0, 1
    r, new_r = m, a
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    if t < 0:
        t += m
    return t


def verify_phase_2000():
    rng = random.Random(20261230)
    ok = 0
    while ok < 2000:
        a1 = rng.randint(5, 80)
        a2 = rng.randint(5, 80)
        if a1 == a2 or math.gcd(a1, a2) != 1:
            continue
        a3 = rng.randint(5, 80)
        if a3 in (a1, a2) or math.gcd(a1, a3) != 1 or math.gcd(a2, a3) != 1:
            continue
        t12 = rng.randint(-60, 60)
        if t12 == 0 or math.gcd(abs(t12), a1 * a2) != 1:
            continue
        # Solve a2 * t13 == a3 * t12 (mod a1)
        t13_mod = (a3 * t12 * pow(a2, -1, a1)) % a1
        t13 = t13_mod + rng.randint(-2, 2) * a1
        if t13 == 0 or math.gcd(abs(t13), a1 * a3) != 1:
            continue
        t23 = (a2 * t13 - a3 * t12) // a1
        if t23 == 0 or math.gcd(abs(t23), a2 * a3) != 1:
            continue
        q1 = ((a1 - a2) * pow(t12 % a1, -1, a1)) % a1
        q2 = ((a1 - a2) * pow(t12 % a2, -1, a2)) % a2
        q3 = ((a1 - a3) * pow(t13 % a3, -1, a3)) % a3
        L = a1 * a2 * a3
        q0 = (
            q1 * (a2 * a3) * pow((a2 * a3) % a1, -1, a1)
            + q2 * (a1 * a3) * pow((a1 * a3) % a2, -1, a2)
            + q3 * (a1 * a2) * pow((a1 * a2) % a3, -1, a3)
        ) % L
        lhs = Fraction(q0, L)
        rhs = (
            -Fraction(pow((a3 * t12) % a1, -1, a1), a1)
            + Fraction(pow((a3 * t12) % a2, -1, a2), a2)
            + Fraction(pow((a2 * t13) % a3, -1, a3), a3)
        )
        assert (lhs - rhs).denominator == 1
        ok += 1
    print(f"[PASS] #36 CRT phase: +q0/L == -inv(a3*t12,a1)/a1 + inv(a3*t12,a2)/a2 + inv(a2*t13,a3)/a3 (mod 1) on {ok}/2000 tuples")


@njit
def s3_poisson_error_stats(A, T, Q):
    """
    Sum over pairwise-coprime distinct (a1, a2, a3) in [A, 2A) and nonzero t12, t13, t23 in [-T, T]
    satisfying a1*t23 - a2*t13 + a3*t12 = 0 with (t_ij, a_i*a_j) = 1.
    At (5/46, 7/46, 7/46, 9/46), Q = A^(14/5), L ~ 3.4 * A^3, so H_0 = ceil(2 * L_max / Q).
    Evaluates:
      E_signed = sum_{a1,a2,a3,t} sum_{h != 0} (Q/L) * Phi_hat(hQ/L) * e(h*q0/L)
      E_abs_h  = sum_{h != 0} | sum_{a1,a2,a3,t} (Q/L) * Phi_hat(hQ/L) * e(h*q0/L) |
      main     = sum_{a1,a2,a3,t} (Q/L) * Phi_hat(0)
      count    = # valid tuples (~ A^2 * T^2)
    Using Phi_hat(u) = exp(-pi * u^2).
    """
    two_pi = 2.0 * math.pi
    L_max = (2 * A) ** 3
    H0 = max(3, int(math.ceil(2.0 * float(L_max) / float(Q))))
    E_h_re = np.zeros(H0 + 1, dtype=np.float64)
    E_h_im = np.zeros(H0 + 1, dtype=np.float64)
    main = 0.0
    cnt = 0
    var_h1 = 0.0
    # Also track sum_{a1,a2,t13} |sum_{t23}| or just exact h=1 sum over (a1, a2, t12, t13)!
    for a1 in range(A, 2 * A):
        for a2 in range(A, 2 * A):
            if a1 == a2 or gcd_i64(a1, a2) != 1:
                continue
            inv_a2_a1 = inv_mod_i64(a2, a1)
            a1a2 = a1 * a2
            for t13 in range(-T, T + 1):
                if t13 == 0 or gcd_i64(abs(t13), a1) != 1:
                    continue
                for t23 in range(-T, T + 1):
                    if t23 == 0 or gcd_i64(abs(t23), a2) != 1:
                        continue
                    N0 = a2 * t13 - a1 * t23
                    if N0 == 0:
                        continue
                    # Factor N0 = a3 * t12 with a3 in [A, 2A), |t12| <= T
                    absN = N0 if N0 > 0 else -N0
                    for a3 in range(A, 2 * A):
                        if a3 == a1 or a3 == a2 or absN % a3 != 0:
                            continue
                        t12 = N0 // a3
                        if t12 < -T or t12 > T or t12 == 0:
                            continue
                        if gcd_i64(a3, a1) != 1 or gcd_i64(a3, a2) != 1:
                            continue
                        if gcd_i64(abs(t12), a1a2) != 1 or gcd_i64(abs(t13), a3) != 1 or gcd_i64(abs(t23), a3) != 1:
                            continue
                        cnt += 1
                        L = a1 * a2 * a3
                        # phase0 = q0 / L mod 1
                        ph = (
                            -float(inv_mod_i64((a3 * t12) % a1, a1)) / float(a1)
                            + float(inv_mod_i64((a3 * t12) % a2, a2)) / float(a2)
                            + float(inv_mod_i64((a2 * t13) % a3, a3)) / float(a3)
                        )
                        w0 = float(Q) / float(L)
                        main += w0
                        for h in range(1, H0 + 1):
                            u = (float(h) * float(Q)) / float(L)
                            phi = math.exp(-math.pi * u * u)
                            if phi < 1e-10:
                                break
                            wh = w0 * phi
                            ang = two_pi * (float(h) * ph)
                            E_h_re[h] += 2.0 * wh * math.cos(ang)
                            E_h_im[h] += 2.0 * wh * math.sin(ang)
                            if h == 1:
                                var_h1 += 2.0 * wh * wh
    E_signed = 0.0
    E_abs_h = 0.0
    for h in range(1, H0 + 1):
        E_signed += E_h_re[h]
        E_abs_h += math.sqrt(E_h_re[h] * E_h_re[h] + E_h_im[h] * E_h_im[h])
    return cnt, main, E_signed, E_abs_h, math.sqrt(var_h1), abs(E_h_re[1]), H0


def main():
    verify_phase_2000()
    _ = s3_poisson_error_stats(5, 5, 90)
    print("\n=== S_3^* CRT Poisson Error Cancellation (A = T, Q = round(A^(14/5)), H0 ~ 2 L_max / Q) ===")
    print(f"{'A':>3s} {'Q':>6s} {'H0':>3s} {'cnt':>8s} {'main':>10s} {'E_signed':>11s} {'E_abs_h':>10s} {'|E_h=1|':>9s} {'RMS_h1':>8s} {'E/main':>9s} {'|E_s|/cnt':>10s}")
    for A in [8, 12, 16, 20]:
        Q = max(10, int(round(A ** 2.8)))
        cnt, main, Es, Eah, rms1, e1, H0 = s3_poisson_error_stats(A, A, Q)
        print(f"{A:3d} {Q:6d} {H0:3d} {cnt:8d} {main:10.2f} {Es:+11.2f} {Eah:10.2f} {e1:9.2f} {rms1:8.2f} {Es/max(1e-9,main):+9.5f} {abs(Es)/max(1,cnt):10.6f}")


if __name__ == "__main__":
    main()
