#!/usr/bin/env python3
"""
Exact integer & Fraction verification for:
1. Factorable-a composite-modulus d'-adic determinant at T^35 = (4,5,5,7)/35:
   a = d * e, d ~ T^{4 - Delta}, e ~ T^{Delta}, Y = g_d * e^2 * k ~ T^{3 + 2*Delta}.
   - 3D determinant (D = 200, u = 5/2 and optimal u) with uniform box L1 = T^{2*Delta}
     and anisotropic box L1*L2*L3 = T^{4*Delta}, L1 <= T^{2*Delta}.
   - 2D plane determinant (D = 10, u = 5/2) and constant-s plane (D = 10).
   - 2D Hilbert-function determinant on irreducible surface S of degree d_S >= 2
     with intersection degree d_tilde >= 1: exact integer formulas for N, S, J1, B0, V0!
2. Exact a-shifted q-van der Corput exponents on S_{a,s}(nu).
"""
from fractions import Fraction
import math

def comb(n, k):
    if k < 0 or k > n:
        return 0
    return math.comb(n, k)

print("=== 1. EXACT 3D d'-ADIC DETERMINANT AT T^35 (FACTORABLE a = d*e) ===")
def det3d_exact(D, u_num, u_den):
    N_pure = comb(D + 3, 3)
    S_pure = 3 * comb(D + 3, 4)
    # By symmetry, each of l1, l2, l3 gets S_pure / 3 in pure monomials
    S_pure_each = comb(D + 3, 4)

    N_mix = 0
    S_mix = 0
    J1 = 0
    j = 1
    while u_num * j <= D * u_den:
        r = (D * u_den - u_num * j) // u_den
        cnt = comb(r + 2, 2)
        deg_sum = 2 * comb(r + 2, 3)
        N_mix += cnt
        S_mix += deg_sum
        J1 += j * cnt
        j += 1
    # In mixed monomials (l1, l2 only), l1 and l2 each get S_mix / 2, l3 gets 0
    S1 = S_pure_each + S_mix // 2
    S2 = S_pure_each + S_mix // 2
    S3 = S_pure_each
    assert S1 + S2 + S3 == S_pure + S_mix

    N = N_pure + N_mix
    S = S_pure + S_mix
    # Find least d with comb(d+3, 3) >= N
    d = 0
    while comb(d + 3, 3) < N:
        d += 1
    B0 = 3 * comb(d - 1 + 3, 4) + d * (N - comb(d - 1 + 3, 3))
    V0 = B0 - S - 2 * J1
    # Uniform box (L1 = L2 = L3 = T^{2*Delta}):
    # (4 - Delta)*V0 > 2*Delta*S + (3 + 2*Delta)*J1
    # <=> (V0 + 2*S + 2*J1)*Delta < 4*V0 - 3*J1
    Delta_unif = Fraction(4 * V0 - 3 * J1, V0 + 2 * S + 2 * J1)
    # Anisotropic worst case (L1 = L2 = T^{2*Delta}, L3 = 1 -> 2*Delta*(S1 + S2)):
    Delta_aniso = Fraction(4 * V0 - 3 * J1, V0 + 2 * (S1 + S2) + 2 * J1)
    return N, S, J1, B0, V0, Delta_unif, Delta_aniso

for D, (un, ud) in [(200, (5, 2)), (200, (3, 1)), (200, (2, 1)), (200, (11, 4)), (100, (5, 2)), (60, (5, 2))]:
    N, S, J1, B0, V0, Du, Da = det3d_exact(D, un, ud)
    print(f"D={D:3d}, u={un}/{ud}: N={N}, V0={V0}, 4V0-3J1={4*V0-3*J1} | "
          f"Delta_unif < {Du} ({float(Du):.5f}), Delta_aniso < {Da} ({float(Da):.5f})")

print("\n=== 2. EXACT 2D PLANE & CONSTANT-s PLANE DETERMINANTS ===")
# 2D plane D=10, u=5/2 (from Dot-C3-37):
N2 = comb(12, 2) + sum(comb(10 - (5*j+1)//2 + 1, 1) for j in range(1, 5))
# Wait: r_j = floor(D - 5j/2)
r_list = [(10 * 2 - 5 * j) // 2 for j in range(1, 5)]
N2 = comb(12, 2) + sum(r + 1 for r in r_list)
S2 = 2 * comb(12, 3) + sum(r * (r + 1) // 2 for r in r_list)
J1_2 = sum(j * (r + 1) for j, r in enumerate(r_list, 1))
d2 = 0
while comb(d2 + 2, 2) < N2:
    d2 += 1
B0_2 = 2 * comb(d2 + 1, 3) + d2 * (N2 - comb(d2 + 1, 2))
V0_2 = B0_2 - S2 - 2 * J1_2
Delta_2d = Fraction(4 * V0_2 - 3 * J1_2, V0_2 + 2 * S2 + 2 * J1_2)
print(f"2D plane D=10, u=5/2: N={N2}, S={S2}, J1={J1_2}, B0={B0_2}, V0={V0_2}, Delta < {Delta_2d} ({float(Delta_2d):.5f})")
# Constant-s plane D=10: sum_r = 54, S = 440, s_good = T^5 => 54*5 > 440 * 2*Delta
Delta_cs = Fraction(54 * 5, 880)
print(f"Constant-s plane D=10: Delta < {Delta_cs} ({float(Delta_cs):.5f})")

print("\n=== 3. EXACT 2D HILBERT-FUNCTION DETERMINANT ON SURFACE S (deg d_S, curve deg d_tilde) ===")
def det_surface_exact(d_S, d_tilde, D, u_num, u_den):
    # Hilbert function of Q[l]/(Q): h_S(k) = comb(k+2,2) - comb(k-d_S+2, 2)
    def h_S(k):
        return comb(k + 2, 2) - comb(k - d_S + 2, 2)
    # Hilbert function of Q[x1,x2]/(Q_tilde) (degree d_tilde):
    # h_C(k) = (k+1) for k < d_tilde, else d_tilde
    def h_C(k):
        return (k + 1) if k < d_tilde else d_tilde

    N_pure = sum(h_S(k) for k in range(D + 1))
    S_pure = sum(k * h_S(k) for k in range(D + 1))

    N_mix = 0
    S_mix = 0
    J1 = 0
    j = 1
    while u_num * j <= D * u_den:
        r = (D * u_den - u_num * j) // u_den
        cnt = sum(h_C(k) for k in range(r + 1))
        deg_sum = sum(k * h_C(k) for k in range(r + 1))
        N_mix += cnt
        S_mix += deg_sum
        J1 += j * cnt
        j += 1

    N = N_pure + N_mix
    S = S_pure + S_mix
    # Compute B0: minimum degree sum of N linearly independent elements in Q[l]/(Q)
    rem = N
    B0 = 0
    k = 0
    while rem > 0:
        take = min(rem, h_S(k))
        B0 += k * take
        rem -= take
        k += 1
    V0 = B0 - S - 2 * J1
    Delta_max = Fraction(4 * V0 - 3 * J1, V0 + 2 * S + 2 * J1)
    return N, S, J1, B0, V0, Delta_max

# Test for quadrics (d_S=2, d_tilde=1,2), cubics (d_S=3, d_tilde=1..3), and high degree (d_S=440, d_tilde=1)!
for d_S, d_tilde, D in [(2, 2, 20), (2, 1, 20), (3, 3, 20), (3, 1, 30), (10, 1, 60), (50, 1, 300), (440, 1, 2000)]:
    N, S, J1, B0, V0, Dm = det_surface_exact(d_S, d_tilde, D, 5, 2)
    print(f"d_S={d_S:3d}, d_tilde={d_tilde:2d}, D={D:4d}: N={N:10d}, V0={V0:12d}, "
          f"4V0-3J1={4*V0-3*J1:13d}, Delta < {float(Dm):.6f}")
