"""Phase 1 exact probes for Round 6 Track B:
Front 1: HB 1/480 gap in Codex 25 (S_3 vs S_3^diff, S_4^diff, Strategy (b2) identities)
Front 2: Irreducible bilinear core M'_{b,c}(n) = e_b(n c^{-2}) e_c(n b^{-2})
         - Exact triple identity verification
         - Unweighted sum: square n (Gauss-sum B^{3/2} lock) vs non-square n
         - Exact SVD spectrum and operator norm scaling ||M'(n)||_2 / sqrt(B)
         - 4th trace moment Tr((M' M'^*)^2) diagonal vs off-diagonal
"""
import math
from fractions import Fraction as F
from math import gcd
import numpy as np


def verify_identities():
    """Verify exact Fraction identities for Front 1 and Front 2."""
    print("=== 1. EXACT FRACTION IDENTITY CHECKS ===")
    # Front 2 triple identity:
    # (c^{-2} mod b)/b + (b^{-2} mod c)/c == ((b+c)^{-1} mod bc)/(bc)
    # == ((b^2)^{-1} mod (b+c))/(b+c) + 1/(bc(b+c)) (mod 1)
    checked_f2 = 0
    for b in range(2, 45):
        for c in range(b + 1, 55):
            if gcd(b, c) != 1:
                continue
            s = b + c
            q = b * c
            t1 = F(pow(c * c, -1, b), b) + F(pow(b * b, -1, c), c)
            t2 = F(pow(s, -1, q), q)
            t3 = F(pow(b * b, -1, s), s) + F(1, q * s)
            assert (t1 - t2).denominator == 1, f"t1!=t2 at {b},{c}"
            assert (t1 - t3).denominator == 1, f"t1!=t3 at {b},{c}"
            checked_f2 += 1
    print(f"Front 2 triple identity verified on {checked_f2} coprime pairs (0 failures).")

    # Front 1 exact identities for relaxed majorant Sigma:
    # u = centered residue of (a^{-1} + s^{-1}) mod q, a*s*u - (a+s) = k*q
    # Check: (a*u - k*b - 1)*(b+c) = a - k*b^2
    # Check: k*q + s == 0 (mod a) ALWAYS (even in relaxed model!)
    # Check: full-equation congruence u*q == s (mod a) <==> k == -u (mod a), FAILS generically in relaxed model
    checked_f1 = 0
    relaxed_violates_full = 0
    for a in range(2, 20):
        for b in range(a + 1, 30):
            for c in range(b + 1, 38):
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
                # Check v = (a - k*b^2)/s == -(k*b + 1) (mod a)
                v = (a - k * b * b) // s
                assert (v + k * b + 1) % a == 0
                # Check Strategy (b2) fixed-(b,k) form: M = kb+1, N0 = kb^2
                # s | (N0 - a) and a | (M*s - N0) whenever (a, s) = 1
                M_val = k * b + 1
                N0 = k * b * b
                assert (N0 - a) % s == 0
                if gcd(a, s) == 1:
                    assert (M_val * s - N0) % a == 0
                # Check full-eq congruence equivalence
                full_cong = ((u * q - s) % a == 0)
                k_eq_minus_u = ((k + u) % a == 0)
                if gcd(a, q) == 1:
                    assert full_cong == k_eq_minus_u
                if not full_cong:
                    relaxed_violates_full += 1
                checked_f1 += 1
    print(f"Front 1 identities verified on {checked_f1} triples; "
          f"{relaxed_violates_full}/{checked_f1} violate Codex 24 full-eq congruence.")


def probe_front1_s3_gap():
    """Compare true S_3(R) vs shift-invariant S_3^diff(R) vs Jensen lower bound on HB-scaled boxes."""
    print("\n=== 2. FRONT 1: S_3 vs S_3^diff (q=bc, g=1) AT HB SCALING ===")
    # HB scaling: A = T^2, B = C = T^3, Q = T^6, H = T^2, R = Q/H = T^4
    # Let's test small T = 2.5, 3.0, 3.5, 4.0 (integer boxes A, B, R)
    for A in [6, 8, 10, 12]:
        B = int(round(A ** 1.5))
        # Q ~ B^2 = A^3, R = B^2 // A = A^2 (HB peak r = 32/160 -> R = Q/H = Q/A)
        # Also test R_hi = int(1.5 * Q / A) to see the r > 32 Jensen regime clearly
        b_list = list(range(B, 2 * B))
        a_list = list(range(A, 2 * A))
        Q_scale = B * B
        for mult_label, mult in [("R=Q/A (r=32)", 1.0), ("R=2Q/A", 2.0)]:
            R = max(1, int(round(mult * Q_scale / A)))
            N_true = 0
            S3_true = 0
            S3_diff = 0
            S3_diff_g1 = 0
            fibers = 0
            for idx_b, b in enumerate(b_list):
                for c in b_list[idx_b + 1:]:
                    if gcd(b, c) != 1:
                        continue
                    q = b * c
                    s = b + c
                    fibers += 1
                    inv_s = pow(s, -1, q)
                    # Collect residues inv_a mod q for coprime a in [A, 2A)
                    res_all = []
                    res_g1 = []
                    cnt_true = 0
                    for a in a_list:
                        if gcd(a, q) != 1:
                            continue
                        inv_a = pow(a, -1, q)
                        u = (inv_a + inv_s) % q
                        if 2 * u > q:
                            u -= q
                        if abs(u) <= R:
                            cnt_true += 1
                        res_all.append(inv_a)
                        if gcd(a, s) == 1:
                            res_g1.append(inv_a)
                    N_true += cnt_true
                    if cnt_true >= 3:
                        S3_true += cnt_true * (cnt_true - 1) * (cnt_true - 2)
                    # Exact count of ordered distinct triples with pairwise circular dist <= 2R
                    # (Wait: for circular intervals of length <= 2R, sort residues and count
                    #  triples contained in an arc of length <= 2R, which matches Codex 25's |u_i - u_j| <= 2R!)
                    for arr, is_g1 in ((res_all, False), (res_g1, True)):
                        m = len(arr)
                        if m < 3:
                            continue
                        arr.sort()
                        # Duplicate shifted by +q for circular sweep
                        ext = arr + [x + q for x in arr]
                        # For each i in 0..m-1, find largest j < i+m with ext[j] - ext[i] <= 2R
                        # Each triple with diameter <= 2R (when 2R < q/2) has a unique leftmost element i
                        # Wait: unordered triples with span <= 2R (assuming 2R < q/3):
                        # sum_i C(j - i, 2); ordered = 6 * sum_i C(j - i, 2)
                        j = 0
                        triples_unord = 0
                        limit = 2 * R
                        if limit < q // 2:
                            for i in range(m):
                                while j + 1 < i + m and ext[j + 1] - ext[i] <= limit:
                                    j += 1
                                k = j - i
                                if k >= 2:
                                    triples_unord += k * (k - 1) // 2
                            if is_g1:
                                S3_diff_g1 += 6 * triples_unord
                            else:
                                S3_diff += 6 * triples_unord
            scale_A3R2_Q = (A ** 3) * (R ** 2) / Q_scale
            scale_true_exp = fibers * ((A * 2 * R / (2.25 * Q_scale)) ** 3)
            print(f"A={A:2d}, B={B:2d}, {mult_label:12s}, R={R:3d} | fibers={fibers:4d}, "
                  f"N={N_true:5d}, S3_true={S3_true:6d}, S3_diff={S3_diff:8d}, "
                  f"S3_diff(g=1)={S3_diff_g1:8d} | "
                  f"S3_diff/(A^3 R^2/Q)={S3_diff/scale_A3R2_Q:.3f}, "
                  f"S3_diff_g1/(A^3 R^2/Q)={S3_diff_g1/scale_A3R2_Q:.3f}, "
                  f"S3_true/S3_diff={S3_true/max(1,S3_diff):.4f}")


def build_Mprime(B, n, include_arch=False):
    """Build B x B matrix M'_{b,c}(n) = e_b(n c^{-2}) e_c(n b^{-2}) for b,c in [B, 2B)."""
    M = np.zeros((B, B), dtype=np.complex128)
    two_pi_i = 2j * math.pi
    for i in range(B):
        b = B + i
        for j in range(B):
            c = B + j
            if gcd(b, c) != 1:
                continue
            # Use exact phase: e_{bc}(n * (b+c)^{-1} mod bc)
            s = b + c
            q = b * c
            # Actually e_b(n c^{-2}) e_c(n b^{-2}) = exp(2pi i * (n*inv_c2/b + n*inv_b2/c))
            # Computing mod b and mod c separately avoids large pow
            p1 = (n * pow(c * c, -1, b)) % b
            p2 = (n * pow(b * b, -1, c)) % c
            phase = p1 / b + p2 / c
            if include_arch:
                phase -= n / (q * s)
            M[i, j] = np.exp(two_pi_i * phase)
    return M


def probe_front2_Mprime():
    """Probe M'_{b,c}(n): unweighted sum (square vs non-square n), exact SVD, 4th trace moment."""
    print("\n=== 3. FRONT 2: M'_{b,c}(n) UNWEIGHTED SUM (GAUSS-SUM B^{3/2} LOCK) ===")
    for B in [40, 80, 160, 320]:
        line = f"B={B:3d} (B^1.5={B**1.5:7.1f}):"
        for n in [1, 2, 3, 4, 5, 7, 9]:
            M = build_Mprime(B, n)
            S = M.sum()
            line += f" n={n}:{abs(S)/(B**1.5):.3f}"
            if n in (1, 4, 9):
                line += f"({S.real/(B**1.5):+.2f}{S.imag/(B**1.5):+.2f}i)"
        print(line)

    print("\n=== 4. FRONT 2: M'_{b,c}(n) SVD SPECTRUM & 4TH TRACE MOMENT ===")
    rng = np.random.default_rng(20270102)
    for B in [50, 100, 200, 350]:
        for n in [1, 2, 3, 4, 5]:
            M = build_Mprime(B, n)
            svals = np.linalg.svd(M, compute_uv=False)
            sigma1 = svals[0]
            sigma2 = svals[1]
            # Random sign comparison (same coprime support)
            mask = (np.abs(M) > 0.5)
            # Symmetric Rademacher on same support
            R_mat = rng.choice([-1.0, 1.0], size=(B, B))
            R_mat = np.triu(R_mat, 1)
            R_mat = (R_mat + R_mat.T) * mask
            r_s1 = np.linalg.svd(R_mat, compute_uv=False)[0]
            # Exact 4th trace moment: Tr((M M^*)^2) = ||M M^*||_F^2 = sum svals^4
            T4 = float(np.sum(svals ** 4))
            # Diagonal of M M^* is row L2 norm squared = #{c coprime to b}
            row_deg = mask.sum(axis=1).astype(np.float64)
            D4 = float(np.sum(row_deg ** 2))
            O4 = T4 - D4
            # Also check Gram off-diagonal: G = M M^* - diag(row_deg)
            # Note T4 = D4 + ||G_off||_F^2, so O4 >= 0 always; compare O4 / (B^3) vs D4 / (B^3)!
            # Wait: D4 ~ (6/pi^2)^2 * B^3, and for random unimodular entries each off-diag G_{b1,b2}
            # has E[|G_{b1,b2}|^2] ~ (6/pi^2)^2 * B, so E[O4] ~ B^2 * (6/pi^2)^2 * B = D4!
            # Wait: let's check BOTH O4/D4 and T4/(B^3)!
            print(f"B={B:3d}, n={n} | s1/sqrt(B)={sigma1/math.sqrt(B):.4f} "
                  f"(s2/sqrt(B)={sigma2/math.sqrt(B):.4f}, rand={r_s1/math.sqrt(B):.4f}) | "
                  f"T4/B^3={T4/(B**3):.4f}, D4/B^3={D4/(B**3):.4f}, O4/D4={O4/D4:.4f} | "
                  f"|1^T M 1|/B^1.5={abs(M.sum())/(B**1.5):.4f}")


if __name__ == "__main__":
    verify_identities()
    probe_front1_s3_gap()
    probe_front2_Mprime()
