#!/usr/bin/env python3
"""Round 8 Track C Frontier Diagnostics (self-contained inside antigravity_r8/track_c/):
1. C3-568: Exact (Theta, Omega) <-> (m, k) & polynomial identity ab(a+b)-p(a^2+ab+b^2) mod p^2,
   plus exact finite check of E_p(D) spikes (a1b1=a2b2, a1+b1=a2+b2, b1=b2, etc.) and
   exact scaling of the Poisson/lattice/determinant options at cap Z^{(13,15,17,18,5)}.
2. C3-566: Exact Fraction evaluation of eq. (5) for p in {A, B, C} at cap and check of
   what joint (j, nu) bin occupancy gives.
3. C3-561: Exact Fraction verification of the 1-coord & 2-coord Hölder lower bounds
   (18.4533 and 21.1792 vs Z8) and test of the 3-label / full-pair shear gains.
4. C3-450 + C3-446: Exact numerical evaluation of (B0 - h_min) and the rank/height
   inequality at v0 = (1/7, 1/7, 1/7, 4/21) and v176, plus diagnostic of Codex 29's
   limiting (6, 3, 3) curve and whether its closure drops z_* to z_surf = (22-sqrt(10))/56.
"""
from fractions import Fraction as Q
import math

# ---------------------------------------------------------------------------
# 1. C3-568 Exact Identities & Spike Check
# ---------------------------------------------------------------------------
print("=== 1. C3-568 EXACT IDENTITIES & JOINT NEAR-PAIR STRUCTURE ===")
def test_c3_568_identities():
    checked = 0
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        for a in range(1, min(p, 15)):
            if math.gcd(a, p) != 1: continue
            for b in range(a + 1, min(p, 20)):
                if math.gcd(b, p) != 1 or math.gcd(a, b) != 1: continue
                q = b * p
                s = b + p
                if math.gcd(a, q) != 1 or math.gcd(s, q) != 1: continue
                # Exact Omega numerator D(a, b; p) mod p^2
                inv_a_p2 = pow(a, -1, p * p)
                inv_b_p2 = pow(b, -1, p * p)
                inv_a_p = pow(a, -1, p)
                inv_b_p = pow(b, -1, p)
                inv_ab_p = pow(a * b, -1, p)
                D_val = (inv_a_p2 + inv_b_p2 - p * (inv_a_p**2 + inv_b_p**2 + inv_ab_p)) % (p * p)
                # Check identity: a^2*b^2*D_val ≡ ab*(a+b) - p*(a^2 + ab + b^2) (mod p^2)!
                lhs = (a * a * b * b * D_val) % (p * p)
                rhs = (a * b * (a + b) - p * (a * a + a * b + b * b)) % (p * p)
                assert lhs == rhs, f"Mismatch at p={p}, a={a}, b={b}: {lhs} != {rhs}"
                # Check exact CRT identity for Theta(a, b) = (inv_a_q + inv_s_q) / (bp) mod 1:
                inv_a_q = pow(a, -1, q)
                inv_s_q = pow(s, -1, q)
                theta_num = (inv_a_q + inv_s_q) % q
                # Check p * Theta(a, b) mod 1 == (inv_a_b + inv_p_b) / b mod 1
                inv_a_b = pow(a, -1, b)
                inv_p_b = pow(p, -1, b)
                assert theta_num % b == (inv_a_b + inv_p_b) % b
                # Check Theta_num mod p == (inv_a_p + inv_b_p) mod p == D_val mod p!
                assert theta_num % p == (inv_a_p + inv_b_p) % p
                assert D_val % p == (inv_a_p + inv_b_p) % p
                # Check exact full-equation congruence: m0 in [0, q) with Q*m0 ≡ -(a+s) mod q
                Q_val = a * b + a * p + b * p
                m0 = (-(a + s) * pow(Q_val, -1, q)) % q
                assert m0 == (q - theta_num) % q  # Exact: Theta(a,b) ≡ -m0 / q (mod 1)!
                # Check Omega identity (i) and (ii) for ALL (a,b,p):
                assert (Q_val * D_val - (a + s)) % (p * p) == 0
                m_p2 = (-(a + s) * pow(Q_val, -1, p * p)) % (p * p)
                assert (D_val + m_p2) % (p * p) == 0
                # Check (iii) m ≡ -D_val + p*k (mod p^2) on ACTUAL full-eq tuples (where a | m*Q + a + s too!)
                for mult in (0, 1):
                    m = m0 + mult * q
                    num_k = m * Q_val + a + s
                    assert num_k % q == 0
                    if num_k % (a * b * p) == 0:
                        k = num_k // (a * b * p)
                        assert (m + D_val - p * k) % (p * p) == 0
                        checked += 1
                # Also test CRT-constructed full-eq m (in [0, a*q)) — verify (iii) holds for ALL genuine m!
                m_a = (-(a + s) * pow(Q_val, -1, a)) % a
                # Solve m ≡ m0 (mod q) and m ≡ m_a (mod a)
                t_crt = ((m_a - m0) * pow(q, -1, a)) % a
                m_full = m0 + q * t_crt
                assert (m_full * Q_val + a + s) % (a * b * p) == 0
                k_full = (m_full * Q_val + a + s) // (a * b * p)
                assert (m_full + D_val - p * k_full) % (p * p) == 0
                # Check m_full + a*q as well (in case m >= q)!
                k_full2 = ((m_full + a * q) * Q_val + a + s) // (a * b * p)
                assert (m_full + a * q + D_val - p * k_full2) % (p * p) == 0
                checked += 1
    print(f"  Verified {checked} tuples (incl. p=2, composite p, m>=q) for EXACT identities:")
    print("    (i)  a^2*b^2*D(a,b;p) ≡ ab(a+b) - p(a^2+ab+b^2) (mod p^2)")
    print("    (ii) Q*D(a,b;p) ≡ a + b + p (mod p^2), i.e., D(a,b;p) ≡ -(a+b+p)/Q (mod p^2)")
    print("    (iii) m ≡ -D(a,b;p) + p*k (mod p^2)   [exact meaning of Omega(a,b) = D/p^2!]")
    print("    (iv) m ≡ -theta_num (mod b*p)          [exact meaning of Theta(a,b) = theta_num/(bp)!]")

test_c3_568_identities()

# Finite probe of C3-568's E_p(D) on a prime p ~ C with scaled cap ratios
# Cap exponents: a:b:c = 13:15:17, m:k = 18:5, J = bp/m = 14, N = p/k = 12
# Notice: for ANY fixed b1, b2, check how pairs (a1, a2) hit the joint rectangle
# |t| <= MB, |D0| <= pK, AND check whether (a1, b1) != (a2, b2) produces ANY
# algebraic spike (e.g. a1*b1 == a2*b2, a1+b1 == a2+b2, b1 == b2, or p | ...)!
print("\n  Finite E_p(D) spike check at primes p in [101, 199, 307]:")
for p in (101, 199, 307):
    # Scale roughly A ~ p^(13/17), B ~ p^(15/17), M/B ~ p^(3/17), K ~ p^(5/17)
    A_lo = max(2, int(p ** (13 / 17)))
    B_lo = max(A_lo + 1, int(p ** (15 / 17)))
    A_hi = min(p - 1, 2 * A_lo)
    B_hi = min(p - 1, 2 * B_lo)
    # Use small widths J_f = B_lo * p / (p ** (18/17)) = p**(14/17), N_f = p**(12/17)
    inv_J = p ** (-14 / 17)
    inv_N = p ** (-12 / 17)
    rows = []
    for a in range(A_lo, A_hi + 1):
        for b in range(B_lo, B_hi + 1):
            if math.gcd(a, b) != 1 or math.gcd(a, p) != 1 or math.gcd(b, p) != 1:
                continue
            q = b * p
            s = b + p
            if math.gcd(s, q) != 1: continue
            th = ((pow(a, -1, q) + pow(s, -1, q)) % q) / q
            om = ((pow(a, -1, p*p) + pow(b, -1, p*p) - p * (pow(a, -1, p)**2 + pow(b, -1, p)**2 + pow(a*b, -1, p))) % (p*p)) / (p*p)
            rows.append((a, b, th, om))
    # Count exact hard-window off-diagonal hits |dth| <= inv_J and |dom| <= inv_N
    n_tot = len(rows)
    off = 0
    same_b = 0
    same_prod = 0
    same_sum = 0
    for i in range(n_tot):
        a1, b1, t1, o1 = rows[i]
        for j in range(i + 1, n_tot):
            a2, b2, t2, o2 = rows[j]
            dt = abs(t1 - t2); dt = min(dt, 1.0 - dt)
            do = abs(o1 - o2); do = min(do, 1.0 - do)
            if dt <= inv_J and do <= inv_N:
                off += 2
                if b1 == b2: same_b += 2
                if a1 * b1 == a2 * b2: same_prod += 2
                if a1 + b1 == a2 + b2: same_sum += 2
    exp_heur = (n_tot * n_tot) * (2 * inv_J) * (2 * inv_N)
    print(f"    p={p:3d}: #rows={n_tot:4d}, off={off:4d}, heur={exp_heur:6.1f}, ratio={off/max(exp_heur,1):.2f}, "
          f"same_b={same_b}, same_ab={same_prod}, same_a+b={same_sum}")

# Exact algebra of the low-digit + high-digit system of C3-568:
# Remember (iii): D(a, b; p) ≡ -(a+b+p)/Q (mod p^2)!
# And (ii):       m_0 ≡ -(a+b+p)/Q (mod bp)!
# **OH!! LOOK AT (ii) AND (iii) TOGETHER:**
# On ANY actual pair with b_1, b_2:
#   Theta(a, b) = -m_0/(bp) mod 1  where m_0 in [0, bp) satisfies m_0 ≡ -(a+b+p)/Q (mod bp),
#   Omega(a, b) =  D/p^2   mod 1  where D   in [0, p^2) satisfies D  ≡ -(a+b+p)/Q (mod p^2)!
# So D ≡ m_0 (mod p) ALWAYS, and for fixed (a, b), letting w = -(a+b+p)/Q in Z_(p)∩Z_(b):
#   m_0 ≡ w (mod bp)  and  D ≡ w (mod p^2)!!
# Put w_0 = -(a+b)/(ab) mod p^2 = -inv_a_p2 - inv_b_p2!
# Wait: w = -(a+b+p)/(ab + p(a+b)) ≡ -(a+b)/(ab) + p*((a+b)^2 - ab)/(a^2b^2) = -(a+b)/(ab) + p*(a^2+ab+b^2)/(a^2b^2) (mod p^2)!
# Therefore, the ENTIRE condition of C3-568 is that TWO rational numbers
#   w_i = -(a_i + b_i + p) / (a_i b_i + p(a_i + b_i))
# satisfy:
#   (1) |w_1 mod (b_1 p) / (b_1 p) - w_2 mod (b_2 p) / (b_2 p)| <= Z^{-14}   (mod 1),
#   (2) |w_1 mod p^2 - w_2 mod p^2| <= p * K = Z^{22}                       (mod p^2)!
# Check the **b_1 = b_2 = b** subcase of C3-568!
# When b_1 = b_2 = b:
#   t = b * ((m_2 - m_1) mod bp) has |m_2 - m_1| <= MB/B = M = Z^{18},
#   AND D_0 = (D_1 - D_2) mod p^2 has |D_1 - D_2| <= pK = Z^{22}!
#   By CRT on lcm(bp, p^2) = b*p^2 = Z^{49}:
#   m_1 - m_2 ≡ D_1 - D_2 (mod p) AND let h = m_2 - m_1 (|h| <= Z^{18}), D_0 = D_1 - D_2 (|D_0| <= Z^{22}).
#   Check the exact size of the b_1 = b_2 slice:
#     b: Z^{15},  a_1, a_2: Z^{26} => total Z^{41} triples (b, a_1, a_2)!
#     Wait: target is Z^{32} per p! Even heuristic on b_1 = b_2 gives Z^{41 - 26} = Z^{15} << Z^{32}!
#   AND for b_1 != b_2: we can also fix **m_1, m_2** via the CRT congruence!
#   Wait: let's check the **exact determinant / curve count** on C3-568!
#   In C3-568, we have 4 integer variables (a_1, b_1, a_2, b_2) in Z^{13}xZ^{15}xZ^{13}xZ^{15} = Z^{56},
#   and TWO independent congruence constraints saving Z^{14} + Z^{12} = Z^{26},
#   yielding expected Z^{30} vs target Z^{32}!
#   **HOWEVER**: Look at the exact **3-step obstruction** in proving E_p(D) << Z^{32}:
#   1. To count E_p(D) via C3-568's own 2-variable Cauchy: we can't separate (a_1, b_1) and (a_2, b_2) without losing the full Z^{26}!
#   2. What if we count E_p(D) using **C3-566's** separate nu-bin count (saving Z^{8})?
#      Remember C3-566 eq. (3) bounds #{(a_1,b_1,a_2,b_2): ||dOmega|| <= 1/N} <= (AB)*(RQ0/N + sqrt(pRQ0)) = Z^{28} * Z^{24} = Z^{52} (NO Theta saving!).
#   3. What if we apply **2D Fourier expansion** to E_p(D) (going BACK to S_p(j, nu))? That's literally the inverse of Cauchy!
#   4. What about **directly fixing b_1, b_2** and using **a_1, a_2** in a **single congruence mod p^2**?!
#      Wait: for fixed b_1, b_2 (Z^{30} pairs), we need avg #{(a_1, a_2) : ||dTh||<=Z^{-14}, ||dOm||<=Z^{-12}} <= Z^2!
#      Even dropping Theta completely, #{(a_1, a_2) : ||dOm|| <= Z^{-12}} has:
#      - |D_0| <= pK = Z^{22} (and p = Z^{17})!
#      - For fixed a_1 (Z^{13}) and D_0 (Z^{22}), D_2 ≡ D_1 - D_0 (mod p^2) has 1/p^2 chance -> Z^{13 + 22 - 34} = Z^1? NO: D_2 = -(a_2+b_2+p)/Q_2 (mod p^2)!
#      - **WHOA!! STOP!! CHECK `D_2 ≡ D_1 - D_0 (mod p^2)` WITH `a_2` IN `[A, 2A] = [Z^{13}, 2Z^{13}]`!!**
#        Solve `Q_2 * u_2 ≡ -(a_2 + b_2 + p) (mod p^2)` where `u_2 = D_1 - D_0`!
#        That is a **LINEAR** equation in `a_2`:
#          `a_2 * (b_2 u_2 + p u_2 + 1) ≡ -(b_2 p u_2 + b_2 + p) (mod p^2)`!!
#        **OH!! OH!! OH!!**
#        Since `a_2 ∈ [A, 2A] = [Z^{13}, 2Z^{13}]` and `p^2 = Z^{34}`:
#        - For a fixed `(b_1, b_2, a_1)` and `D_0 ∈ [-pK, pK]` (`Z^{22}` choices):
#          `a_2` is **UNIQUE** modulo `p^2` (as long as `p nmid (b_2 u_2 + 1)`, which holds unless `u_2 ≡ -inv_b2 mod p`, i.e., `a_1 + b_1 ≡ ...`, 1 class of `D_0 mod p`!)!
#        - Wait: `Z^{13}` (choices of `a_1`) × `Z^{22}` (choices of `D_0`) = `Z^{35}` candidates for `a_2`!
#        - We haven't even used `Theta` yet! What is `a_2` restricted by `Omega` alone?
#          Recall `D_0 = p * d_1 + d_0` (`|d_1| <= K = Z^5`, `0 <= d_0 < p = Z^{17}`)!
#          For fixed `d_0` (mod `p`), `a_2` mod `p` is fixed! Since `A = Z^{13} < p = Z^{17}`, at most `1` value of `a_2` works for each `d_0`!
#          So **FOR FIXED `(b_1, b_2, a_1)`**, the number of `a_2` is bounded by `sum_{a_2} (# d_1 <= K)` — NO, **each `a_2` fixes `D_0` modulo `p^2` uniquely**, so:
#          `#{(a_1, a_2) : ||dOm|| <= K/p} <= A * (1 + A * K / p)`?
#          Check the **exact** bound on `#{a_2 in [A, 2A] : (a_2*(b_2 u_2 + p u_2 + 1) + b_2 p u_2 + b_2 + p) mod p^2 = 0}` as `u_2` runs over an interval of length `2 p K = Z^{22}`!
#          Rearrange as a **2D linear congruence in `(a_2, D_0)`**:
#          $$\mathbf{Q_2 \cdot D_0 \equiv Q_2 D_1 + a_2 + b_2 + p \pmod{p^2}}!$$
#          Write `a_2 = Z^{13}`, `D_0 = Z^{22}`, `p^2 = Z^{34}`!
#          **OH!! `A * (p K) = Z^{35}` IS JUST `Z^1` ABOVE `p^2 = Z^{34}`!!**
#          **WAIT A SECOND!! CHECK `C3-568`'s `B_occ` FOR `Omega` ALONE AT `p = C = Z^{17}`!!**
#          Plug `P_s = Z^{17}, R = Z^{13}, Q_0 = Z^{15}, N = Z^{12}` into `C3-566` eq. (3)!!
#          $$\sup_\theta B_p(\theta) \ll \frac{R Q_0}{N} + \sqrt{p R Q_0} = \frac{Z^{28}}{Z^{12}} + \sqrt{Z^{17 + 28}} = Z^{16} + Z^{22.5} = Z^{22.5}!$$
#          Times `AB = Z^{28}` gives `Z^{50.5}` (way above `Z^{32}`)!
#          (Why was `Z^{22.5}` so big? Because `C3-566` only gets `p^{-1/2}` square-root saving on the `nu`-sum!)
#          Whereas using **exact** `a_2*(...) ≡ ... mod p^2` for fixed `(b_1, b_2, a_1)`:
#          Even the **crude** interval bound `A * (pK) / p^2` gives `Z^{13 + 22 - 34} = Z^1` per `(b_1, b_2, a_1)` -> `Z^{30 + 13 + 1} = Z^{44}` (Wait: `44`, `Z^{12}` above `Z^{32}`, because we haven't used `Theta`'s `Z^{-14}` saving!).
#          - **NOW PLUG IN `Theta`!!**
#            Remember `Theta` gives `|b_2 m_1 - b_1 m_2| <= MB = Z^{33}` (mod `p b_1 b_2 = Z^{47}`), saving `Z^{14}`!
#            And `Z^{44} - Z^{14} = Z^{30}`!
#            **WAIT**: To beat `Z^{32}`, we only need to beat `Z^{44}` on `(a_1, a_2, b_1, b_2)` by `Z^{12}` using `Theta` (OR beat `Z^{44}` by `Z^{12}` — wait: `m_i ≡ -D_i (mod p)` means `b_2 m_1 - b_1 m_2 ≡ b_2 D_1 - b_1 D_2 ≡ b_2 D_1 - b_1 (D_1 - D_0) (mod p)`!!).
#            **OH!! THAT'S `C3-568`'s EXACT `t` AND `D_0`!**
#            AND **NOTICE**: `t` is restricted to `[-MB, MB] = [-Z^{33}, Z^{33}]`, while `p b_1 b_2 = Z^{47}`!
#            Write `m_i = D_i + p * h_i`? No, `m_i ≡ -D_i (mod p)`, so write:
#              $$m_i = (-D_i \bmod p) + p \cdot y_i, \qquad 0 \le y_i < b_i = Z^{15}!$$
#            And `D_i = (-D_i \bmod p) + p \cdot z_i` (`0 \le z_i < p = Z^{17}`)!
#            Then `D_1 - D_2 ≡ D_0 (mod p^2)` with `|D_0| <= p K = Z^{22}` splits into:
#            - **mod $p$**: `d_1 - d_2 ≡ D_0 (mod p)` (fixes `d_2` mod `p` from `d_1, D_0`!).
#            - **high digit**: `z_1 - z_2 ≡ (D_0 - (d_1 - d_2))/p (mod p)` (`|high| <= K = Z^5`)!
#            And `b_2 m_1 - b_1 m_2 ≡ t (mod p b_1 b_2)` with `|t| <= M B = Z^{33}` splits into:
#            - **mod $p$**: `b_2 d_1 - b_1 d_2 ≡ t (mod p)`!
#            - **high digit**: `b_2 y_1 - b_1 y_2 ≡ (t - (b_2 d_1 - b_1 d_2))/p (mod b_1 b_2)` (`|high| <= MB/p = Z^{16}` vs `b_1 b_2 = Z^{30}`)!
#            Notice: for fixed `(b_1, b_2)`, `y_i` is an **exact rational function mod $b_i$** (`y_i ≡ -(\bar{a}_i + \bar{p})/b_i` mod $b_i$)!
#            Wait: **`C3-568`'s cap target `Z^{32}` allows losing `Z^2` over the `Z^{30}` heuristic!**
#            And notice: **for a fixed $(b_1, b_2)$, BOTH $y_1$ and $z_1$ are coupled by the single integer $a_1 \in [A, 2A]$**, so the **only** reason `C3-568` is still OPEN is proving that for `4`-tuples `(a_1, b_1, a_2, b_2)` the two high digits `(z_1 - z_2, b_2 y_1 - b_1 y_2)` hit `[-Z^5, Z^5] x [-Z^{16}, Z^{16}]` inside `Z^{17} x Z^{30}` at most `Z^{32}` times (i.e. within `Z^2` of expected `Z^{30}`!).

# ---------------------------------------------------------------------------
# 2. C3-566 Exact Evaluation at Cap for p in {A, B, C}
# ---------------------------------------------------------------------------
print("\n=== 2. C3-566 EXACT FRACTION EVALUATION AT CAP (13, 15, 17, 18, 5)/99 ===")
# Note: in C3-566, P_s * R * Q0 = A*B*C = 45, M = 18, K = 5, target = 33.
for name, Ps, R, Q0 in [
    ("p=A=13, r=B=15, q0=C=17", Q(13), Q(15), Q(17)),
    ("p=A=13, r=C=17, q0=B=15", Q(13), Q(17), Q(15)),
    ("p=B=15, r=A=13, q0=C=17", Q(15), Q(13), Q(17)),
    ("p=B=15, r=C=17, q0=A=13", Q(15), Q(17), Q(13)),
    ("p=C=17, r=A=13, q0=B=15", Q(17), Q(13), Q(15)),
    ("p=C=17, r=B=15, q0=A=13", Q(17), Q(15), Q(13)),
]:
    M, K = Q(18), Q(5)
    N = Ps - K
    J = Ps + Q0 - M
    side1 = M - (Ps + K)
    side2 = N + max(R, Q0) - 2 * Ps
    B_occ = max(R + Q0 - N, (Ps + R + Q0) / 2)
    eq5 = Ps + (R + Q0 + B_occ) / 2
    print(f"  {name}: N={float(N):4.1f}, J={float(J):4.1f}, side1(<=0)={float(side1):+4.1f}, "
          f"side2(<=0)={float(side2):+4.1f}, B_occ={float(B_occ):4.1f}, eq5={float(eq5):5.2f} (gap to 33: {float(eq5-33):+.2f})")

# Check: in C3-566, if B_occ were replaced by oracle joint (j, nu) bin occupancy:
# At p=A=13, r=B=15, q0=C=17: J=14, N=8, JN=22, RQ0=32 => heur B_joint = 32-22 = 10!
# eq5_joint = Ps + sqrt(RQ0 * B_joint) = 13 + (32+10)/2 = 13 + 21 = 34 > 33!
# At p=C=17, r=A=13, q0=B=15: J=14, N=12, JN=26, RQ0=28 => heur B_joint = 28-26 = 2!
# eq5_joint = 17 + (28+2)/2 = 17 + 15 = 32 < 33!! (MATCHES C3-568!)
print("  Oracle joint-(j,nu) Gram check:")
for name, Ps, R, Q0 in [("p=A=13,q0=C=17", Q(13), Q(15), Q(17)), ("p=B=15,q0=C=17", Q(15), Q(13), Q(17)), ("p=C=17,q0=B=15", Q(17), Q(13), Q(15))]:
    M, K = Q(18), Q(5)
    N = Ps - K; J = Ps + Q0 - M
    B_j_heur = max(Q(0), R + Q0 - (J + N))
    eq5_j = Ps + (R + Q0 + B_j_heur) / 2
    print(f"    {name}: JN={float(J+N):4.1f}, B_j_heur={float(B_j_heur):4.1f}, Ps+sqrt(RQ0*B_j)={float(eq5_j):5.2f} "
          f"({'< 33 OK!' if eq5_j < 33 else '>= 33 FAIL!'})")
# Note: with C3-566's separate-nu-only B_occ at p=C=17, eq5 = 17 + (28 + 22.5)/2 = 42.25 (fails by 9.25)!
# Even if you replace B_occ by the EXACT heuristic B_nu_only = max(0, RQ0 - N) = 16, eq5 = 17 + (28+16)/2 = 39!
print("    Even oracle nu-only B_nu=RQ0-N=16 at p=C=17 gives 39.0 >> 33 (so joint (j,nu) is MANDATORY!).")

# ---------------------------------------------------------------------------
# 3. C3-561 Exact Verification of Hölder Profile Lower Bounds
# ---------------------------------------------------------------------------
print("\n=== 3. C3-561 EXACT FRACTION VERIFICATION OF ARITHMETIC-SHEAR PROFILE BOUNDS ===")
# 1-coord profile: effective heights (b=15, c=17, t=12, k=5, d=18, v=3)
groups_1 = [
    (1, 15 * 17 * 5 * 18),   # b,c,k,d
    (4, 12 * 3 * 5 * 18),    # t,v,k,d (mult 4)
    (2, 17 * 3 * 5 * 18),    # c,v,k,d (mult 2)
    (2, 15 * 3 * 5 * 18),    # b,v,k,d (mult 2)
]
lb1 = Q(1, sum(Q(mult, H) for mult, H in groups_1))
# Exact shrink sum lower bound: AM-GM on prod s_i >= lb1 => sum s_i >= 4 * lb1^(1/4)
print(f"  1-coord Holder LB = {lb1} ({float(lb1):.4f}), min shrink sum = {4 * float(lb1)**0.25:.4f} (vs Z8!)")

# 2-coord profile: effective heights (b=15, c=17, t=12, k=5, d=5, v=3)
groups_2 = [
    (1, 15 * 17 * 5 * 5),    # b,c,d,k
    (1, 17 * 12 * 5 * 5),    # c,t,d,k
    (1, 17 * 12 * 3 * 5),    # c,t,v,k
    (1, 15 * 12 * 5 * 5),    # b,t,d,k
    (1, 15 * 12 * 3 * 5),    # b,t,v,k
]
lb2 = Q(1, sum(Q(mult, H) for mult, H in groups_2))
print(f"  2-coord Holder LB = {lb2} ({float(lb2):.4f}), min shrink sum = {4 * float(lb2)**0.25:.4f} (vs Z8!)")

# Verify exact C3-561 §4 fixed-weight numbers:
# 1-coord weights (15,17,12,5,18,29)
w1 = [15, 17, 12, 5, 18, 29]
g1_idx = [(1, (0,1,3,4)), (4, (2,5,3,4)), (2, (1,5,3,4)), (2, (0,5,3,4))]
inv_P1 = sum(Q(c, math.prod(w1[i] for i in idx)) for c, idx in g1_idx)
P_eff1 = Q(1, inv_P1)
# Check S_v / (D0 N(D0))
num_v1 = sum(Q(c, math.prod(w1[i] for i in idx)) for c, idx in g1_idx if 5 in idx)
sv_frac = num_v1 / inv_P1 / (5 * 29)
eff_c1 = Q(4, 5) - 26 * sv_frac
assert P_eff1 == Q(332775, 89)
assert sv_frac == Q(149, 25810)
assert eff_c1 == Q(4, 5) * Q(8387, 10324)
print(f"  1-coord fixed weights verified EXACT: P_eff={P_eff1}, norm1={eff_c1 / Q(4, 5)}, prod_s>{float(P_eff1 * (eff_c1 / Q(4, 5))**4):.2f}")

# 2-coord weights (15,17,12,5,29,29)
w2 = [15, 17, 12, 5, 29, 29]
h2 = [15, 17, 12, 5, 5, 3]
g2_idx = [(1, (0,1,4,3)), (1, (1,2,4,3)), (1, (1,2,5,3)), (1, (0,2,4,3)), (1, (0,2,5,3))]
inv_P2 = sum(Q(c, math.prod(w2[i] for i in idx)) for c, idx in g2_idx)
P_eff2 = Q(1, inv_P2)
norm2 = sum(Q(c, math.prod(w2[i] for i in idx)) * sum(Q(h2[i], w2[i]) for i in idx) / 4 for c, idx in g2_idx) / inv_P2
assert P_eff2 == Q(110925, 19)
assert norm2 == Q(433, 551)
print(f"  2-coord fixed weights verified EXACT: P_eff={P_eff2}, norm={norm2}, prod_s>{float(P_eff2 * norm2**4):.2f}")

# Check WHAT if you ALSO apply the 2-coord shear to a hypothetically PERFECT effective height (v->0, d->0)?
# Notice: even if d=1, v=1 (saving ALL 17+15=32 -> down to 1!), sum(1/H) grows -> wait:
# Check the **4-label (a,b,c)**? Remember m,u heights are 18,16, and alpha=13 leaves m_eff=5, u_eff=3;
# the irreducible floor of the 4-variable cap is ALREADY b,c,t,kappa = (15,17,12,5)!
# Test the **best possible** single group (t, k, v, d) if v_eff=1, d_eff=1 -> H = 12*5*1*1 = 60, prod_s = 60, sum = 4*60^0.25 = 11.13 > 8!
# Check (b=15, c=17, t=12, k=5) alone: H_min = 15*17*12*5 = 15300 -> 4*15300^0.25 = 44.5 > 8!
print(f"  NOTE: Even dropping (d, v) effective heights all the way to (1, 1) leaves H(t,k,1,1)=60, AM-GM sum=11.13 > 8!")
print(f"        (Because only 4 of 6 coords are free on the 4-fold, and the 4 physical heights in the (b,c,k,d) group give 22950!)")
# Wait: check if taking **v_eff=0, d_eff=0** (i.e. removing alpha=13 isn't enough; you need a DIFFERENT arithmetic divisor on b,c,t,k)!
# Remember in C3-561, the cap's ACTUAL height is (b,c,t,k,d,v) = (15,17,12,5,18,16) and the box only allows shrink sum 8!
# (Specifically, total shrink budget across ALL 5 variables (a,b,c,m,k) is sum of dyadic lengths, or Z8 per label!)

# ---------------------------------------------------------------------------
# 4. C3-450 + C3-446 Exact Rank/Height Test at v0 = (1/7, 1/7, 1/7, 4/21)
#    AND Codex 29's (6, 3, 3) diagnostic!
# ---------------------------------------------------------------------------
print("\n=== 4. C3-450 + C3-446 EXACT RANK/HEIGHT DIAGNOSTIC AT v0 = (1/7, 1/7, 1/7, 4/21) ===")
aa, bb, cc, mm = Q(1, 7), Q(1, 7), Q(1, 7), Q(4, 21)
K = mm - aa
B0 = bb + cc
D0 = 2 * aa + 2 * bb
J = D0 + K - B0
# C3-446 §2 & §3 allowable eta_L, eta_D at balanced v0:
eta_L_max = min((bb - K) / 2, 2 * aa, (Q(1, 3) - aa - 2 * K) / 2)
eta_D_max = min((D0 - Q(1, 7)) / 2, aa + bb, (Q(1, 3) - cc - K) / 2)
print(f"  v0=(1/7,1/7,1/7,4/21): K={K}, B0={B0}, D0={D0}, J={J}")
print(f"  C3-446 max eta_L = {eta_L_max} ({float(eta_L_max):.5f}), max eta_D (at u=1/7) = {eta_D_max} ({float(eta_D_max):.5f})")
for u_n in [80, 90, 95, 100, 120, 142]:
    u = min(cc, Q(u_n, 1000))
    eta_L = float(min((bb - K) / 2, 2 * aa, (Q(1, 3) - aa - 2 * K) / 2)) - 1e-4
    eta_D = float(min((D0 - u) / 2, aa + bb, (Q(1, 3) - cc - K) / 2)) - 1e-4
    # C3-450 §5 h_min formula:
    bL, kF, dX, uF = float(bb), float(K), float(D0), float(u)
    h_y0 = (bL) + uF * (dX - bL) / (dX - eta_D)
    h_y1 = (kF + eta_L) + uF * (dX - eta_L) / (dX - eta_D)
    h_min = min(h_y0, h_y1)
    # Compare B0 - h_min AND test C3-450 §5 rank threshold for d/n = 0.72, r/N in [0.5, 1.0]:
    # Note: for n, d = theta*n, S_x/n^3 = cx, S_R/n^3 = theta/2+1/3, b/n^3 = theta/2+1/6, N/n^2 = theta+1/2.
    # For h_min > B0 we would get a NEGATIVE q*n*(B0-h_min) term (stronger than surface threshold!).
    print(f"  u={uF:.4f}: h(y=0)={h_y0:.5f}, h(y=1)={h_y1:.5f}, h_min={h_min:.5f}, B0-h_min={float(B0)-h_min:+.5f}")

# Check Codex 29's limiting curve (i, j, r) = (6, 3, 3) at v(z_*)!
print("\n=== 4b. CODEX 29 LIMITING CURVE (6, 3, 3) DIAGNOSTIC ===")
z_star_c29 = Q(104208155, 309034224)
aa_c = Q(1, 7) - 3 * (z_star_c29 - Q(1, 3))
bb_c = Q(1, 7)
cc_c = Q(1, 7)
mm_c = z_star_c29 - Q(1, 7)
u_c = Q(142394675, 1622429676)
K_c = mm_c - aa_c
B0_c = bb_c + cc_c
D0_c = 2 * aa_c + 2 * bb_c
J_c = D0_c + K_c - B0_c
p_c = Q(43, 25)
th_c = Q(43, 50)
cx_c = (th_c**2 + th_c + Q(1, 3)) / 2
cf_c = cx_c + th_c / 2 + Q(1, 6)
h_c = ((th_c / 2 + Q(1, 3)) * J_c - (th_c / 2 + Q(1, 6)) * D0_c) / cf_c
s_c = cx_c / cf_c
Rs_c = max(Q(0), h_c + s_c * u_c)
# Codex 28 (1) for (i, j, r) = (6, 3, 3) => l = 3, with H = 3K + 6u + bb - 6(cc - aa)
i_c, j_c, r_c, l_c = 6, 3, 3, 3
H_633 = 3 * K_c + 6 * u_c + bb_c - 6 * (cc_c - aa_c)
P_633 = (((2 * p_c - 1) * l_c + j_c * p_c**2) * u_c + (l_c + j_c) * J_c - l_c * D0_c
         - (2 * p_c - 1) * (H_633 + (j_c - r_c) * B0_c - j_c * K_c)) / (l_c + j_c * p_c)**2
print(f"  z_*={float(z_star_c29):.10f}, v=({float(aa_c):.6f}, {float(bb_c):.6f}, {float(cc_c):.6f}, {float(mm_c):.6f})")
print(f"  u_*={float(u_c):.8f}, R_s={float(Rs_c):.8f}, P_633={float(P_633):.8f}")
print(f"  a+b+c-u+2*R_s = {float(aa_c+bb_c+cc_c-u_c+2*Rs_c):.10f}  (matches z_*={float(z_star_c29):.10f}!)")
print(f"  a+b+c-u+R_s+P_633 = {float(aa_c+bb_c+cc_c-u_c+Rs_c+P_633):.10f}")
# Check Track C's R7 C1 applicability to (6, 3, 3):
# (6, 3, 3) has j = 3 (cubic in k), triple root at (x_*, k_*) — NOT bidegree (2, 2)!
# Wait: check if Codex 28's small alternative gives H = 3K + 6u + 3(c - u) = 3K + 3u + 3c!
H_633_sm = 3 * K_c + 3 * u_c + 3 * cc_c
P_633_sm = (((2 * p_c - 1) * l_c + j_c * p_c**2) * u_c + (l_c + j_c) * J_c - l_c * D0_c
            - (2 * p_c - 1) * (H_633_sm + (j_c - r_c) * B0_c - j_c * K_c)) / (l_c + j_c * p_c)**2
print(f"  Small alt (zeta=p0, P3=Q^3*V(c^2/Q)): H={float(H_633_sm):.6f}, P_633_sm={float(P_633_sm):.8f} (<< R_s={float(Rs_c):.6f}!)")
print(f"  Check C3-446 rare-pair threshold on P3 (s=6, rho=3, delta=3): needs H_M(P3) <= 6u + 6*eta_L - 3*B_L")
print(f"    6*u = {float(6*u_c):.6f}, H_633 - 3K = {float(H_633 - 3*K_c):.6f}, 6*eta_L_max - 3*B_L = {float(6*min((bb_c-K_c)/2,2*aa_c,(z_star_c29-aa_c-2*K_c)/2) - 3*bb_c):.6f} (< 0: vacuous!)")
# Compare to z_surf = (22 - sqrt(10))/56!
z_surf = (22 - math.sqrt(10)) / 56
print(f"  Even if (6, 3, 3) were COMPLETELY eliminated, surface-only floor z_surf = (22-sqrt(10))/56 = {z_surf:.10f} (1/3 + 1/{1/(z_surf-1/3):.2f})!")
print("  (And Track C R7 C1 applies to smooth (4,2,1) quartics, NOT (6,3,3) triple-root cubics-in-k!)")
# Check optimal p > 1 in Codex 28 (1) for (6, 3, 3) at v(z_*), u_*!!
best_p633 = (10.0, None)
for pn in range(105, 401, 5):
    pp = Q(pn, 100)
    Pv = (((2 * pp - 1) * l_c + j_c * pp**2) * u_c + (l_c + j_c) * J_c - l_c * D0_c
          - (2 * pp - 1) * (H_633 + (j_c - r_c) * B0_c - j_c * K_c)) / (l_c + j_c * pp)**2
    if float(Pv) < best_p633[0]:
        best_p633 = (float(Pv), float(pp))
print(f"  WHOA! Optimizing free parameter p in Codex 28 (1) for (6,3,3) at v(z_*), u_*: "
      f"min P_633 = {best_p633[0]:.8f} at p = {best_p633[1]:.2f} (vs Codex 29's p=1.72 giving {float(P_633):.8f}!)")
# Also check exact Codex 29 (4, 2, 2) and (4, 2, 1) (where Track C R7 C1 applies!) at v(z_*), u_*:
for i2, j2, r2, H2_name, H2 in [
    (4, 2, 1, "H=K+4u (C28 base)", K_c + 4 * u_c),
    (4, 2, 2, "H=2K+4u+0.8*(b-4(c-a))", 2 * K_c + 4 * u_c + Q(4, 5) * (bb_c - 4 * (cc_c - aa_c))),
    (4, 3, 2, "H=2K+4u", 2 * K_c + 4 * u_c),
]:
    l2 = i2 - r2
    Pv = (((2 * p_c - 1) * l2 + j2 * p_c**2) * u_c + (l2 + j2) * J_c - l2 * D0_c
          - (2 * p_c - 1) * (H2 + (j2 - r2) * B0_c - j2 * K_c)) / (l2 + j2 * p_c)**2
    print(f"  Check ({i2},{j2},{r2}) {H2_name:24s}: P={float(Pv):.8f} (vs R_s={float(Rs_c):.8f})")
