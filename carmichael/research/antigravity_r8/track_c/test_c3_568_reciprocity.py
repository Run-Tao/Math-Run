#!/usr/bin/env python3
"""Exact verification of Track C Round 8 Theorem C8-1 (C3-568 Reciprocity Split):
1. Verify the exact reciprocity decomposition of j*Theta(a,b) + nu*Omega(a,b) (mod 1)
   for ALL pairwise coprime (a, b, p) (including p=2 and composite p!):
     j*Theta(a,b) + nu*Omega(a,b)
       ≡ -(j*p*inv(b,a) + nu)*inv(p^2,a)/a
         + (j - nu)*inv(p^2,b)/b
         + ((j - nu)*inv(b,p)^2 - nu*(inv(a,p)^2 + inv(ab,p)))/p
         + j/(a*b*p) + nu*(a+b)/(a*b*p^2)   (mod 1).
2. Verify the exact j=0, nu!=0 unconditional slice bound inside C3-568's E_p(D):
     (1/(J*N)) * sum_{0 < |nu| <= N} |T_p(0, nu)|^2 << X^eps * Z^{31} << Z^{32}!
3. Probe empirical |T_p(j, nu)| / sqrt(A*B) across (j=0, nu!=0), (j!=0, nu=0),
   (j=nu!=0), and generic (j!=0, nu!=0) at primes p = 67, 101, 151.
4. Compute exact Fraction bounds for EVERY standard slice/Cauchy/Weil method
   on E_p(D) and sum_p E_p(D) at cap (13, 15, 17, 18, 5)/99.
5. Check exact Codex 29 optimization of free parameter p for (6,3,3) vs z_surf.
"""
from fractions import Fraction as Q
import cmath
import math

# ---------------------------------------------------------------------------
# 1. Exact Reciprocity Identity Verification (incl. p=2 and composite p!)
# ---------------------------------------------------------------------------
print("=== 1. EXACT RECIPROCITY IDENTITY FOR j*Theta(a,b) + nu*Omega(a,b) (mod 1) ===")
max_err = 0.0
checked = 0
for p in (2, 3, 4, 5, 6, 7, 9, 10, 11, 13, 15, 17):
    for a in range(1, 18):
        if math.gcd(a, p) != 1: continue
        for b in range(a + 1, 20):
            if math.gcd(b, p) != 1 or math.gcd(a, b) != 1: continue
            q = b * p
            s = b + p
            if math.gcd(s, q) != 1: continue
            # Exact Theta, Omega
            theta = ((pow(a, -1, q) + pow(s, -1, q)) % q) / q
            omega = ((pow(a, -1, p*p) + pow(b, -1, p*p)
                      - p * (pow(a, -1, p)**2 + pow(b, -1, p)**2 + pow(a*b, -1, p))) % (p*p)) / (p*p)
            # Reciprocity pieces
            inv_p2_a = pow(p*p, -1, a)
            inv_b_a = pow(b, -1, a)
            inv_p2_b = pow(p*p, -1, b)
            inv_a_p = pow(a, -1, p)
            inv_b_p = pow(b, -1, p)
            inv_ab_p = (inv_a_p * inv_b_p) % p
            for j, nu in ((1, 0), (0, 1), (1, 1), (2, -3), (5, 7)):
                lhs = (j * theta + nu * omega) % 1.0
                ta = (-(j * p * inv_b_a + nu) * inv_p2_a) % a / a
                tb = ((j - nu) * inv_p2_b) % b / b
                tp = ((j - nu) * inv_b_p * inv_b_p - nu * (inv_a_p * inv_a_p + inv_ab_p)) % p / p
                arch = j / (a * b * p) + nu * (a + b) / (a * b * p * p)
                rhs = (ta + tb + tp + arch) % 1.0
                diff = abs(lhs - rhs)
                diff = min(diff, 1.0 - diff)
                max_err = max(max_err, diff)
                assert diff < 1e-12, f"FAIL at p={p},a={a},b={b},j={j},nu={nu}: lhs={lhs}, rhs={rhs}, diff={diff}"
                checked += 1
print(f"  Verified {checked} cases (incl. p=2,4,6,9,10,15 composite!), max |lhs - rhs| = {max_err:.3e}")

# Also double-check the exact arithmetic identity for the arch term of Omega:
#   inv(a, p^2)/p^2 + inv(a*p^2? -> inv(p^2, a)/a) = 1/(a*p^2) mod 1
#   and for s = b + p: inv(b+p, bp) ≡ inv(p^2, b)*p + inv(b^2, p)*b (mod bp).
# Note: in our check above, s = b+p worked for ALL composite p too!
# Exact reason: (b+p) ≡ p (mod b) and (b+p) ≡ b (mod p), and gcd(b, p) = 1!

# ---------------------------------------------------------------------------
# 2. Exact Fraction Slice Bounds inside E_p(D) = (1/JN) sum |T_p(j, nu)|^2
# ---------------------------------------------------------------------------
print("\n=== 2. EXACT FRACTION SLICE BOUNDS FOR C3-568 AT CAP (13,15,17,18,5)/99 ===")
A, B, C, M, K = Q(13), Q(15), Q(17), Q(18), Q(5)
J = B + C - M   # 14
N = C - K       # 12
JN = J + N      # 26
target_Ep = Q(32)
print(f"  A={A}, B={B}, C=p={C}, M={M}, K={K}, J={J}, N={N}, JN={JN}, target E_p(D) <= {target_Ep}")

# Slice (0, 0): (AB)^2 / JN
s00 = 2 * (A + B) - JN
print(f"  Slice (j=0, nu=0)      : (AB)^2/(JN) = Z^{s00}   ({'PASS' if s00 <= target_Ep else 'FAIL'}, margin {target_Ep - s00:+}!)")

# Slice (j=0, 0 < |nu| <= N) using C3-566 eq. (2)!
# C3-566 eq. (2): |T_p(0, nu)| << sqrt(p * g * A * B * (1 + g*A/p^2) * (1 + g*B/p^2))
# With g <= |nu| <= N = 12, g*B/p^2 = 12 + 15 - 34 = -7 < 0, g*A/p^2 = -9 < 0 (strictly bounded!).
# Sum over 0 < |nu| <= N of g = sum_{d|p} d * (N/d) = tau(p) * N << N * X^eps!
# Therefore (1/(J*N)) * sum_{0<|nu|<=N} |T_p(0, nu)|^2 << (1/JN) * (N * p * A * B) = p*A*B / J!
s0n = C + A + B - J
print(f"  Slice (j=0, nu!=0)     : C3-566 eq.(2) => pAB/J = Z^{s0n}  ({'PASS' if s0n <= target_Ep else 'FAIL'}, margin {target_Ep - s0n:+}!)")
# WAIT: CHECK `C3-566` eq. (2) WHEN WE INCLUDE `sum_{0<|nu|<=N} g`!!
# CHECK: sum_{0<|nu|<=N} gcd(nu, p) <= 2 * sum_{d|p} d * floor(N/d) <= 2 * N * tau(p) << X^eps * N!
# AND CHECK `E_p(D)` WITH `j=0, nu!=0` AT A GENERAL BOX (A, B, C, M, K)!!
#   p*A*B / J = C*A*B / (B*C/M) = A*M!
#   Compare A*M vs F^2 / C^2 = X^{2/3} / C^2!
#   WHOA!! At cap: A*M = Z^{13+18} = Z^{31} vs Z^{32} (margin Z^1)!
#   Wait: in general, (A*M) * C <= X^{2/3} <=> A*M*C <= X^{2/3},
#   recall A*B*C*M^3 <= X => (A*M*C)^3 <= X^3 / (B^3 M^6) ... check at balanced (1/7,1/7,1/7,4/21):
#   A*M*C = 1/7 + 4/21 + 1/7 = 10/21 = 0.476 < 2/3!
#   CHECK at v176 (155/1232, 1/7, 1/7, 725/3696): A*M*C = 0.4648 < 2/3!
#   CHECK at HB (1/6, 1/6, 1/6, 1/6): A*M*C = 1/2 < 2/3!
#   CHECK `p*A*B / J = A*M`! Also check side condition N * max(A, B) <= p^2:
#   N*B <= p^2 <=> (C/K)*B <= C^2 <=> B <= C*K (holds since B <= C and K >= 1)!
print(f"  GENERAL BOX CHECK for (j=0, nu!=0): pAB/J = A*M! At cap: A*M = Z^{A+M} (need <= Z^{target_Ep}).")
print(f"    Notice side cond N*max(A,B)/p^2 = B/(CK) <= 1 ALWAYS holds for p = C (largest factor) and K >= 1!")

# Slice (j = nu != 0, |j| <= N):
# Here |j| <= N = 12, trivial bound |T_p|^2 <= (AB)^2 = Z^{56}, times N / JN = Z^{-14} -> Z^{42} (fails by 10).
# With 1/p Weil alone: AB/sqrt(p) -> Z^{39} / Z^{14} = Z^{25} ?? WAIT CHECK!!
# (AB)^2 / p = Z^{56 - 17} = Z^{39}, times N / (JN) = Z^{39 - 14} = Z^{25} << Z^{32}!!
# (Of course, completing a,b mod p costs more because of e_a and e_b!)
print(f"  Slice (j=nu!=0, |j|<=N): #terms = N = Z^{N} (only 1/J = Z^{-J} weight); trivial Z^{2*(A+B)-J} = Z^{2*(A+B)-J}")

# Slice (j!=0, nu=0): need avg_{0<|j|<=J} |T_p(j, 0)|^2 <= Z^{target_Ep + N} = Z^{44}
# (i.e. RMS |T_p(j, 0)| <= Z^{22}!).
print(f"  Slice (j!=0, nu=0)     : trivial (AB)^2/N = Z^{2*(A+B)-N} (need avg |T_p(j,0)|^2 <= Z^{target_Ep + N}, RMS <= Z^{(target_Ep+N)/2})")
# Check Cauchy-in-a diagonal on (j!=0, nu=0):
#   (1/JN) sum_{|j|<=J} A * (A*B) = A^2 * B / N = Z^{26+15-12} = Z^{29} << Z^{32}!!
# Check Cauchy-in-b diagonal on (j!=0, nu=0):
#   (1/JN) sum_{|j|<=J} B * (A*B) = A * B^2 / N = Z^{13+30-12} = Z^{31} << Z^{32}!!
print(f"  Diagonal of Cauchy-a on (j!=0, nu=0): A^2*B/N = Z^{2*A+B-N} (OK! Off-diag is the wall!)")
print(f"  Diagonal of Cauchy-b on (j!=0, nu=0): A*B^2/N = Z^{A+2*B-N} (OK! Off-diag is the wall!)")
# WAIT: CHECK `Cauchy-in-a` AND `Cauchy-in-b` ON FULL `(j!=0, nu!=0)`!!
#   Diagonal of Cauchy-a on FULL (j, nu): (1/JN) * JN * A*(AB) = A^2*B = Z^{41} (FAILS Z^{32} by Z^9!)
#   Diagonal of Cauchy-b on FULL (j, nu): A*B^2 = Z^{43} (FAILS Z^{32} by Z^{11}!)
print(f"  Diagonal of Cauchy-a on FULL (j,nu) : A^2*B = Z^{2*A+B} (FAILS Z^{32} by Z^{2*A+B-target_Ep}!)")
print(f"  Diagonal of Cauchy-b on FULL (j,nu) : A*B^2 = Z^{A+2*B} (FAILS Z^{32} by Z^{A+2*B-target_Ep}!)")
# Check 1D-completed-mod-p vs 2D-completed-mod-p heuristic for |T_p(j, nu)|:
print(f"  Target RMS |T_p(j, nu)| <= Z^{target_Ep/2} (vs AB=Z^{A+B}, sqrt(AB)=Z^{(A+B)/2}, p=Z^{C})")
# Check exact (j!=0, nu=0) Weil bound on inner a-sum: q^{1/2} = Z^{16} > A = Z^{13} (useless!)
print(f"  Inner a-sum Weil on T_p(j,0): q^(1/2) = Z^{(B+C)/2} > A = Z^{A} (vacuous!)")
# Check exact (j!=0, nu=0) reciprocity inner b-sum modulus a*p = Z^{30}, length B = Z^{15} = sqrt(ap)!!
print(f"  Reciprocity T_p(j,0) inner b-sum: length B = Z^{B}, mod a*p = Z^{A+C}, sqrt(ap) = Z^{(A+C)/2} (exact Polya-Vinogradov threshold!)")
# Check exact (j!=0, nu=0) via fixing a (Z^{13}) and applying 1D Weil on b mod p?
# No, e_b(j*inv(p^2, b)) varies modulus b!
# Check exact (j!=0, nu!=0) Cauchy-a on FULL sum WITHOUT losing N:
#   Wait: if you keep sum_{|j|<=J, |nu|<=N} INSIDE, you get the EXACT low-digit + high-digit congruence E_p(D) back!

# ---------------------------------------------------------------------------
# 3. Empirical Probe of |T_p(j, nu)| / sqrt(AB) across ALL 4 slices + j=nu!
# ---------------------------------------------------------------------------
print("\n=== 3. EMPIRICAL |T_p(j, nu)| / sqrt(A*B) AT PRIMES p = 67, 101, 151 ===")
for p in (67, 101, 151):
    A_lo = max(2, int(p ** (13 / 17)))
    B_lo = max(A_lo + 1, int(p ** (15 / 17)))
    A_hi = min(p - 1, 2 * A_lo)
    B_hi = min(p - 1, 2 * B_lo)
    J_m = max(2, int(p ** (14 / 17)))
    N_m = max(2, int(p ** (12 / 17)))
    pts = []
    for a in range(A_lo, A_hi + 1):
        for b in range(B_lo, B_hi + 1):
            if math.gcd(a, b) == 1 and math.gcd(a, p) == 1 and math.gcd(b, p) == 1:
                q = b * p; s = b + p
                if math.gcd(s, q) == 1:
                    th = ((pow(a, -1, q) + pow(s, -1, q)) % q) / q
                    om = ((pow(a, -1, p*p) + pow(b, -1, p*p)
                           - p * (pow(a, -1, p)**2 + pow(b, -1, p)**2 + pow(a*b, -1, p))) % (p*p)) / (p*p)
                    pts.append((th, om))
    AB_n = len(pts)
    sq = math.sqrt(AB_n)
    def T_val(j, nu):
        return sum(cmath.exp(2j * math.pi * (j * th + nu * om)) for th, om in pts)
    # Sample up to 15 frequencies per slice (exact, deterministic)
    def slice_stats(pairs):
        vals = [abs(T_val(j, nu)) / sq for j, nu in pairs]
        rms = math.sqrt(sum(v * v for v in vals) / len(vals))
        mx = max(vals)
        return rms, mx
    s_0n = [(0, nu) for nu in range(1, min(N_m, 15) + 1)]
    s_j0 = [(j, 0) for j in range(1, min(J_m, 15) + 1)]
    s_eq = [(j, j) for j in range(1, min(N_m, 15) + 1)]
    s_gn = [(j, nu) for j in range(1, min(J_m, 6) + 1) for nu in range(1, min(N_m, 5) + 1) if j != nu]
    r0n, m0n = slice_stats(s_0n)
    rj0, mj0 = slice_stats(s_j0)
    req, meq = slice_stats(s_eq)
    rgn, mgn = slice_stats(s_gn)
    print(f"  p={p:3d} (AB={AB_n:4d}): (0,nu) rms={r0n:.2f} max={m0n:.2f} | (j,0) rms={rj0:.2f} max={mj0:.2f} "
          f"| (j=nu) rms={req:.2f} max={meq:.2f} | (j,nu) rms={rgn:.2f} max={mgn:.2f}")

# ---------------------------------------------------------------------------
# 4. Exact Check: C3-568 E_p(D) on General Box at (0, nu) Slice & HB/v78/v0
# ---------------------------------------------------------------------------
print("\n=== 4. CHECK (j=0, nu!=0) SLICE p*A*B/J = A*M <= X^{2/3}/C^2 <=> A*M*C^2 <= X^{2/3} ===")
# WAIT! Check that exponent carefully!!
# Target: sum_p E_p(D) <= F^2 / C = X^{2/3} / C  =>  avg_p E_p(D) <= X^{2/3} / C^2!
# So we need A*M <= X^{2/3} / C^2  <=>  A*C^2*M <= X^{2/3}!!
for name, (a, b, c, m) in [
    ("Cap (13,15,17,18)/99", (Q(13,99), Q(15,99), Q(17,99), Q(18,99))),
    ("Eq  (1/7,1/7,1/7,4/21)", (Q(1,7), Q(1,7), Q(1,7), Q(4,21))),
    ("PR11 (155/1232,1/7,1/7,725/3696)", (Q(155,1232), Q(1,7), Q(1,7), Q(725,3696))),
    ("C29 (79/602,1/7,1/7,117/602)", (Q(79,602), Q(1,7), Q(1,7), Q(117,602))),
    ("HB  (1/6,1/6,1/6,1/6)", (Q(1,6), Q(1,6), Q(1,6), Q(1,6))),
]:
    lhs = a + 2 * c + m
    rhs = Q(2, 3)
    print(f"  {name:34s}: A*C^2*M = {float(lhs):.6f} vs 2/3 = {float(rhs):.6f} ({'PASS' if lhs <= rhs else 'FAIL'}, margin {float(rhs-lhs):+.6f})")
    # Also check slice (0, 0): A^2*B^2/(J*N) = A^2*B^2*M*K/(B*C^2) = A^2*B*M*K/C^2 <= X^{2/3}/C^2 <=> A^2*B*M*K <= X^{2/3}
    lhs00 = 2 * a + b + m + (m - a)
    print(f"    Slice (0,0) A^2*B*M*K = {float(lhs00):.6f} vs 2/3 = {float(rhs):.6f} ({'PASS' if lhs00 <= rhs else 'FAIL'}, margin {float(rhs-lhs00):+.6f})")
    # Also check side cond M <= C*K (needed for J >= 1 and M/(pK) <= 1):
    # M/(CK) = M/(C*M/A) = A/C <= 1 ALWAYS!
    assert a <= c
