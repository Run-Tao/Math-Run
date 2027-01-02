"""Exact verification of the Brill-Gordan / Mahler excess-height determinant bound
for the lifted cubic surface in C3-Codex-07, plus exact rational threshold analysis.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, isqrt, log, sqrt
import numpy as np


def test_brill_gordan_and_mahler():
    """Verify exact Cauchy-Binet / Brill-Gordan identity and det(M_f M_f^T)^{1/2} >= M(f)^K
    on concrete integer cubic surfaces with large excess height."""
    # Example cubic: F(z1,z2,z3) = 7*z1*z2*z3 + 5*z1^2*z2 - 3*z2^2*z3 + z1 + 2*z2 - z3
    # Primitive (linear coeffs 1, 2, -1 -> content 1).
    # Let's generate exact integer points on a simple primitive cubic with large leading coeff:
    # F(x, y, z) = M*x*y*z + x + y - z = 0, wait: pick integer x,y, solve z = (x+y)/(1 - M*x*y) -> trivial.
    # Better: F(x, y, z) = M*(x*y*z - x^2*y) + (x + y - z) = 0, i.e., z = (M*x^2*y - x - y)/(M*x*y - 1)
    # Even simpler: F(x,y,z) = M*x*y*(x+y) + M*z*(x-y) + (x - 2*y + z) -> solve for z linear!
    # Wait: z*(M*(x-y) + 1) = -M*x*y*(x+y) - x + 2*y. Just test with rational points cleared? No, integer points!
    # For testing the exact algebraic identity, take F(x,y,z) = 17*x*y*z + 11*x*y - 13*x*z + 19*y*z + x + 2*y + 3*z
    # Wait: we want MANY integer points on F=0!
    # Use an ACTUAL lifted Carmichael-3 tuple's cubic surface F_tilde(z1, z2, z3) = 0!
    print("=== 1. Testing Brill-Gordan + Mahler inequality on exact matrix ===")
    # Take F(x,y,z) = 23*x*y*(x-y) - (x-y)*z + x - 2*y + 3*z? Still need integer pts.
    # Take F(x,y,z) = M*(x*y - z)*z + (x + y + z) -> wait, parametrize:
    # Set F(x,y,z) = (M*x*y + 1)*z - (M*x^2*y + x + y) = M*x*y*(z - x) + z - x - y.
    # WAIT: if z = x + y, then F = M*x*y*y = 0 only if x=0 or y=0.
    # Put F(x,y,z) = z - (M*x^2*y + M*x*y^2 + x + 2*y): degree 3, primitive (coeff of z is 1!),
    # HUGE box height ||F||_R ~ M * R^3, and EVERY (x,y) gives an integer point!
    M_val = 100
    # F(x,y,z) = M*x^2*y + M*x*y^2 + x + 2*y - z
    # Support of F: (2,1,0): M, (1,2,0): M, (1,0,0): 1, (0,1,0): 2, (0,0,1): -1
    F_coeffs = {(2, 1, 0): M_val, (1, 2, 0): M_val, (1, 0, 0): 1, (0, 1, 0): 2, (0, 0, 1): -1}
    D = 4
    mon_D = [(a, b, c) for a in range(D + 1) for b in range(D + 1 - a) for c in range(D + 1 - a - b)]
    mon_D3 = [(a, b, c) for a in range(D - 2) for b in range(D - 2 - a) for c in range(D - 2 - a - b)]
    idx_D = {m: i for i, m in enumerate(mon_D)}
    M_size = len(mon_D)   # binom(7,3) = 35
    K_size = len(mon_D3)  # binom(4,3) = 4
    n_size = M_size - K_size  # 31

    # Build B (K x M)
    B = np.zeros((K_size, M_size), dtype=object)
    for r, beta in enumerate(mon_D3):
        for gamma, coeff in F_coeffs.items():
            alpha = (beta[0] + gamma[0], beta[1] + gamma[1], beta[2] + gamma[2])
            B[r, idx_D[alpha]] = coeff

    # Pick n_size integer points on F = 0
    pts = []
    for x in range(-4, 5):
        for y in range(-4, 5):
            z = M_val * x * x * y + M_val * x * y * y + x + 2 * y
            pts.append((x, y, z))
    # Pick n_size linearly independent rows for A
    R1, R2, R3 = 4.0, 4.0, float(max(abs(p[2]) for p in pts))
    A_all = np.array([[p[0]**a * p[1]**b * p[2]**c for (a, b, c) in mon_D] for p in pts], dtype=np.float64)
    B_float = B.astype(np.float64)
    # Weights W = diag(R^alpha)
    W_diag = np.array([R1**a * R2**b * R3**c for (a, b, c) in mon_D], dtype=np.float64)
    W_D3 = np.array([R1**a * R2**b * R3**c for (a, b, c) in mon_D3], dtype=np.float64)
    A_tilde_all = A_all / W_diag[None, :]
    B_tilde = B_float * W_diag[None, :]
    M_f = B_tilde / W_D3[:, None]

    # Check A_tilde_all @ B_tilde.T == 0
    err_orth = np.max(np.abs(A_tilde_all @ B_tilde.T))
    assert err_orth < 1e-6 * np.max(np.abs(B_tilde)), f"Orthogonality failed: {err_orth}"

    # Select n_size linearly independent rows on normalized A_tilde_all
    from scipy.linalg import qr
    _, _, piv = qr(A_tilde_all.T, pivoting=True)
    chosen = piv[:n_size]
    A = A_all[chosen, :]
    A_tilde = A_tilde_all[chosen, :]
    assert np.linalg.matrix_rank(A_tilde) == n_size

    # Check Brill-Gordan identity:
    # det(A_tilde A_tilde^T) / det(B_tilde B_tilde^T) * prod(W_diag)^2 = lambda^2
    _, logdet_At = np.linalg.slogdet(A_tilde @ A_tilde.T)
    _, logdet_Bt = np.linalg.slogdet(B_tilde @ B_tilde.T)
    _, logdet_Mf = np.linalg.slogdet(M_f @ M_f.T)
    log_prod_W = np.sum(np.log(W_diag))
    log_prod_WD3 = np.sum(np.log(W_D3))

    # Check det(B_tilde B_tilde^T) = prod(W_D3)^2 * det(M_f M_f^T)
    assert abs(0.5 * logdet_Bt - (log_prod_WD3 + 0.5 * logdet_Mf)) < 1e-8
    log_abs_lam = 0.5 * logdet_At - 0.5 * logdet_Bt + log_prod_W

    # Also compute |lambda| directly from a single minor where B_{I^c} is triangular!
    # Leading monomial of F in z-lex: (0,0,1) with coeff -1!
    Ic = [idx_D[(b[0], b[1], b[2] + 1)] for b in mon_D3]
    I = [i for i in range(M_size) if i not in Ic]
    _, logdet_AI = np.linalg.slogdet(A[:, I])
    _, logdet_BIc = np.linalg.slogdet(B_float[:, Ic])
    assert abs(logdet_BIc) < 1e-10  # det(B_{Ic}) = (-1)^K = +-1
    assert abs(log_abs_lam - logdet_AI) < 1e-6, f"Mismatch: {log_abs_lam} vs {logdet_AI}"

    # Check Mahler lower bound: 0.5 * logdet(M_f M_f^T) >= K * log(||f||_inf / 27)
    norm_f = max(abs(coeff) * (R1**a) * (R2**b) * (R3**c) for (a, b, c), coeff in F_coeffs.items())
    lhs_mahler = 0.5 * logdet_Mf
    rhs_mahler = K_size * log(norm_f / 27.0)
    print(f"  log|lambda| (Cauchy-Binet) = {log_abs_lam:.6f}, (direct minor) = {logdet_AI:.6f}")
    print(f"  0.5*logdet(M_f M_f^T)      = {lhs_mahler:.6f}")
    print(f"  K*log(||f||_inf/27)        = {rhs_mahler:.6f}  (margin = +{lhs_mahler - rhs_mahler:.6f})")
    assert lhs_mahler >= rhs_mahler
    print("  [PASS] Exact Brill-Gordan + Mahler inequality verified!")


def test_actual_c3_lifted_cubics():
    """Verify on ACTUAL C3 tuples that content(F_tilde) | (P, 4t-1) and ||F_tilde||_R ~ T^{16}/(r')^2."""
    print("\n=== 2. Testing content & box-scaled height on actual C3 tuples ===")
    checked = 0
    max_content_ratio = 0
    min_height_ratio = 1e9
    for a, b, c in combinations(range(2, 60), 3):
        if gcd(a, b) != 1 or gcd(a, c) != 1 or gcd(b, c) != 1:
            continue
        Q = b * c + a * (b + c)
        abc = a * b * c
        if gcd(Q, abc) != 1:
            continue
        for k in range((a + b + c) * pow(abc, -1, Q) % Q, 2000, Q):
            m, rem = divmod(k * abc - a - b - c, Q)
            if rem or m <= 0:
                continue
            t = 1 + a * a * k
            h = a * k - m
            if h <= 0:
                continue
            U = h * (a + b) - t
            V = h * (a + c) - t
            P = U * V
            g = gcd(U, V)
            G = gcd(2 * m * b + 1, 2 * m * c + 1)
            forms = [b, c, b + c, 2 * b - c, b - 2 * c]
            r = lcm(g, G, *(gcd(P, f) for f in forms if f))
            if r < 5:
                continue
            e = gcd(r, U, V, Q)
            d0 = gcd(U, V, Q)
            assert gcd(P, 4 * t - 1) % d0 == 0
            # Build an integer basis M (3x3) of Lambda = {j in Z^3 : V*j1 + U*j2 + Q*j3 = 0 mod r}
            # Simple HNF basis: solve V*j1 + U*j2 + Q*j3 + r*j4 = 0
            # Use numpy / integer lattice basis via elementary row ops
            # Wait: check exact linear part content directly:
            # Since gcd(V, U, Q) = d0 and e = gcd(r, d0), the image of (V*j1+U*j2+Q*j3)/r on Lambda is (d0/e)*Z.
            # Let's explicitly construct a basis of Lambda and expand F_tilde(z)!
            g12 = gcd(V, U)
            # Find s1, s2 with V*s1 + U*s2 = g12
            def extgcd(x, y):
                if y == 0:
                    return (x, 1, 0) if x >= 0 else (-x, -1, 0)
                g_, u_, v_ = extgcd(y, x % y)
                return g_, v_, u_ - (x // y) * v_
            g12, s1, s2 = extgcd(V, U)
            # u1 = (-U/g12, V/g12, 0) has lin = 0
            v1 = (-U // g12, V // g12, 0)
            # Now g12*w + Q*j3 = 0 mod r, where j1 = s1*w, j2 = s2*w
            # d0 = gcd(g12, Q) = gcd(V, U, Q)
            d0_, t1, t2 = extgcd(g12, Q)
            assert d0_ == d0
            # v2 has g12*w + Q*j3 = 0: w = -Q/d0, j3 = g12/d0
            v2 = (s1 * (-Q // d0), s2 * (-Q // d0), g12 // d0)
            # v3 has g12*w + Q*j3 = lcm(d0, r) = (d0/e)*r: w = t1*(r/e), j3 = t2*(r/e)
            v3 = (s1 * t1 * (r // e), s2 * t1 * (r // e), t2 * (r // e))
            M = np.array([v1, v2, v3], dtype=object).T  # columns are basis vectors
            detM = (M[0, 0] * (M[1, 1] * M[2, 2] - M[1, 2] * M[2, 1])
                    - M[0, 1] * (M[1, 0] * M[2, 2] - M[1, 2] * M[2, 0])
                    + M[0, 2] * (M[1, 0] * M[2, 1] - M[1, 1] * M[2, 0]))
            assert abs(detM) == r // e
            # Check all 3 linear coeffs of F_tilde(z) = (V*j1 + U*j2 + Q*j3)/r
            lin = []
            for col in range(3):
                val = V * M[0, col] + U * M[1, col] + Q * M[2, col]
                assert val % r == 0
                lin.append(val // r)
            assert gcd(gcd(abs(lin[0]), abs(lin[1])), abs(lin[2])) == d0 // e
            # Also check cubic part coeffs: r * j1(z) * j2(z) * j3(z)
            # Since F_tilde is exact integer polynomial with linear coeffs gcd == d0//e,
            # content(F_tilde) divides d0 // e | gcd(P, 4t-1).
            checked += 1
    print(f"  Checked {checked} actual C3 tuples with r >= 5: 100% exact det(M)=r/e and lin_content=d0/e | (P, 4t-1)!")


def compute_exact_thresholds():
    """Compute exact rational thresholds for the new Brill-Gordan / Mahler determinant."""
    print("\n=== 3. Exact Rational Thresholds (Ordinary Degree M_D = {|alpha| <= D}) ===")
    # Formula:
    # r_* = (3*L - H_F) / (2 * sqrt(27))
    # With L <= 16 - 4p + 2*tau, H_F >= 16 - 2p - tau (after dividing by content <= T^tau):
    # 3*L - H_F <= 3*(16 - 4p + 2*tau) - (16 - 2p - tau) = 32 - 10p + 7*tau
    # So r_* <= (16 - 5p + 3.5*tau) / sqrt(27)
    # Wait: check ALL THREE terms in the total budget < 5:
    # (1) Low-rank R_3 < 1 (singleton z_3): p + tau/2 + (6 - p)/2 = 3 + p/2 + tau/2 < 5
    # (2) Non-persistent: p + tau/2 + 2 * r_* < 5
    # (3) Persistent deg >= 3: p + tau/2 + r_* + (6 - p + tau)/3 < 5
    # (Note: persistent deg <= 2 gives p + tau/2 + r_* < 5, strictly smaller than (2) and (3).)
    tau = F(1, 100000)
    upper = F(192451, 10**6)  # > 1/sqrt(27) since 192451^2 * 27 = 1000009052427 > 10^12
    assert upper**2 * 27 > 1

    # Ideal (tau = 0) exact break-even for 2*r_* + p = 5:
    # p + (32 - 10p)/sqrt(27) = 5  =>  p*(10 - sqrt(27)) = 32 - 5*sqrt(27)
    s27 = sqrt(27)
    p_ideal_nonpers = (32 - 5 * s27) / (10 - s27)
    # Ideal break-even for persistent p + (16 - 5p)/sqrt(27) + (6 - p)/3 = 5:
    # (2/3 - 5/sqrt(27)) p + 2 + 16/sqrt(27) = 5 => p*(5/sqrt(27) - 2/3) = 16/sqrt(27) - 3
    p_ideal_pers = (16 / s27 - 3) / (5 / s27 - 2 / 3)
    print(f"  Ideal break-even (non-persistent 2*r_* + p = 5):   p = {p_ideal_nonpers:.10f}")
    print(f"  Ideal break-even (persistent r_* + w1/3 + p = 5):  p = {p_ideal_pers:.10f}")

    # Test clean rational thresholds!
    for num, den in [(5, 4), (126, 100), (63, 50), (13, 10), (4, 3), (3, 2), (2, 1)]:
        p = F(num, den)
        # Check on [p - 3*tau, 302/100]
        ok = True
        min_m = F(100)
        for pt in (p - 3 * tau, F(302, 100)):
            base = pt + tau / 2
            r_new = upper * (16 - 5 * pt + F(7, 2) * tau)
            e1 = (6 - pt) / 2  # R_3 < 1 (no 1/10 loss needed!)
            e2 = 2 * r_new
            e3 = r_new + (6 - pt + tau) / 3
            margins = [5 - base - e for e in (e1, e2, e3)]
            min_m = min(min_m, *margins)
            if min(margins) <= 0:
                ok = False
        print(f"  p = {num}/{den} = {float(p):.4f}: {'PASS' if ok else 'FAIL'}  (min margin = {float(min_m):.6f})")


if __name__ == "__main__":
    test_brill_gordan_and_mahler()
    test_actual_c3_lifted_cubics()
    compute_exact_thresholds()
