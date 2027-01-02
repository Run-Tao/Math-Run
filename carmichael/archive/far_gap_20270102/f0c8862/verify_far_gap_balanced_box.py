"""Reproducible exact rational & finite numerical checks for the far-gap balanced box
(U ~ B, K^{5/2} << G <= A, small gcd(N_1, N_2), true 4-variable signed weights).

Standard library only (Python 3.10+). Finite numerical tests verify sharpness,
counterexamples, and structural mechanisms; they do NOT constitute asymptotic proofs.
"""
from fractions import Fraction as F
import cmath
import math


def check_exact_scale_ledgers():
    print("=== 1. EXACT RATIONAL SCALE LEDGER (log_T, X = T^21) ===")
    A, B, K, U = F(3), F(3), F(1), F(3)
    N = U + K          # 4
    y = N - A          # 1
    target = 2 * N     # 8
    assert (N, y, target) == (F(4), F(1), F(8))

    for g in (F(2), F(5, 2), F(11, 4), F(3)):
        b = g - A
        L = N + b                 # 1 + g
        lam = N + g               # AL = NG = 4 + g
        diag = N + L              # 5 + g
        b1_floor = 2 * N + L - A  # N^2 L / A = 6 + g (C3-394 §6)
        c23 = N + L + y / 2       # NL sqrt(y) = 5.5 + g (C3-Codex-23)
        dual_diag = 2 * K + A + g # K^2 A G = 5 + g
        dual_off = (A + g) + 2 * K + (A + K) + (K - N)  # A^2 K^4 G / N = 6 + g
        lemma_a_req = 3 * N - L   # N^3 / L = 11 - g
        lemma_a_save = b1_floor - lemma_a_req  # 2g - 5

        assert diag == F(5) + g
        assert b1_floor == F(6) + g
        assert dual_diag == diag
        assert dual_off == b1_floor
        assert (diag + lemma_a_req) / 2 == target
        assert lemma_a_save == 2 * g - 5

        # Codex 21 stationary-phase dual sum checks
        pref = (N - A) - (N + g) / 2           # -1 - g/2
        vol_Q = A + g                          # 3 + g
        vol_R = N + L                          # 5 + g
        vol_tot = vol_Q + vol_R                # 8 + 2g
        triv_I = pref + vol_tot                # 7 + 3g/2
        # Bilinear LS: E_R = max(vol_R, 2*vol_R - lam) = 6 + g, E_Q = 3 + g
        E_R = max(vol_R, 2 * vol_R - lam)
        E_Q = max(vol_Q, 2 * vol_Q - lam)
        ls_bound = pref + (lam + E_R + E_Q) / 2
        assert ls_bound == c23                 # exact match to Codex 23!
        # Balanced (T^{4+g} x T^{4+g}) operator-norm floor: pref + lam/2 + vol_tot/2
        bal_floor = pref + lam / 2 + vol_tot / 2
        assert bal_floor == diag               # <= 8 for all g <= 3!

        print(f"g={str(g):>4}: L={str(L):>4}, diag={str(diag):>4}, B1/dual_off={str(b1_floor):>4}, "
              f"C23/LS={str(c23):>5}, LemmaA_req={str(lemma_a_req):>5} (save {str(lemma_a_save):>4})")

    # Exhaustive single-CS check at g = 3
    g = F(3)
    for o_num in range(0, 29):
        o = F(o_num, 2)
        diag_cs = F(-5, 2) + (o + (14 - o) / 2)      # requires o <= 7 for <= 8
        off_cs = F(-5, 2) + (3 * o / 4 + (14 - o))   # requires o >= 14 for <= 8
        assert max(diag_cs, off_cs) > F(8)

    # Adjacent off-balance rays (0 <= delta <= 1/10) at g = 3
    for num in (0, 1, 2):
        delta = F(num, 20)
        for mode, A_r, U_r, K_r, G_r in (
            ("A+,G=A", F(3) + delta, F(3), F(1), F(3) + delta),
            ("A+,G=B", F(3) + delta, F(3), F(1), F(3) - delta),
            ("U+,G=A", F(3), F(3) + delta, F(1) - delta, F(3)),
        ):
            N_r = U_r + K_r
            L_r = N_r + G_r - A_r
            assert (N_r + L_r + (3 * N_r - L_r)) / 2 == 2 * N_r
    print("Exact scale ledgers, exhaustive CS barrier, and adjacent ray checks: OK")


def check_hessian_and_rank3_phase():
    print("\n=== 2. 2D HESSIAN DEGENERACY & RANK-3 PHASE IDENTITY ===")
    # f(x, y) = (sqrt(x) - sqrt(y))^2 => det H_f == 0 identically
    for x in (11, 29, 73):
        for y in (7, 19, 53):
            f_xx = 0.5 * math.sqrt(y) * (x ** -1.5)
            f_yy = 0.5 * math.sqrt(x) * (y ** -1.5)
            f_xy = -0.5 * (x ** -0.5) * (y ** -0.5)
            det = f_xx * f_yy - f_xy * f_xy
            assert abs(det) < 1e-15

    # Rank-3 phase mod 1: (sqrt(k1*n1) - sqrt(k2*n2))^2 * u3*(u3+h)/h
    # == (k1*n1)*(u3^2/h) + n2*(k2*u3^2/h) - 2*sqrt(k1*n1*n2)*sqrt(k2)*u3*(u3+h)/h (mod 1)
    max_err = 0.0
    for k1, k2, n1, n2, u3, h in (
        (3, 5, 17, 11, 13, 7),
        (7, 11, 23, 19, 29, 13),
        (5, 13, 41, 17, 37, 19),
    ):
        N1, N2 = k1 * n1, k2 * n2
        lhs = ((math.sqrt(N1) - math.sqrt(N2)) ** 2) * u3 * (u3 + h) / h
        rhs = (
            (k1 * n1) * (u3 * u3 / h)
            + n2 * (k2 * u3 * u3 / h)
            - 2.0 * math.sqrt(k1 * n1 * n2) * math.sqrt(k2) * u3 * (u3 + h) / h
        )
        diff = abs((lhs - rhs) - (N1 + N2) * u3)
        max_err = max(max_err, diff)
    assert max_err < 1e-11
    print(f"2D Hessian det == 0 and rank-3 phase mod 1 verified (max_err={max_err:.3e})")


def tukey_window(u, alpha=0.3):
    if u <= 0.0 or u >= 1.0:
        return 0.0
    if u < 0.5 * alpha:
        return 0.5 * (1.0 - math.cos(2.0 * math.pi * u / alpha))
    if u > 1.0 - 0.5 * alpha:
        return 0.5 * (1.0 - math.cos(2.0 * math.pi * (1.0 - u) / alpha))
    return 1.0


def check_counterexamples_and_paradox():
    print("\n=== 3. COUNTEREXAMPLES 1 & 2 AND C3-394 vs CODEX-23 PARADOX ===")
    # 3a. Negative-sidelobe resolution of C3-394 §6 vs C3-Codex-23 (6)
    N, L, A = 32, 32, 6
    Z = A * math.sqrt(N)
    freqs = [Z * (math.sqrt(n + l) - math.sqrt(n))
             for n in range(N, 2 * N) for l in range(L, 2 * L)]
    M = len(freqs)  # NL = 1024
    bin_floor = (N * N * L) / A  # 5461.33

    # Integrate |S(tau)|^2 over tau in [1, 2] with smooth w(u) = 2*sin^2(pi*u)
    n_grid = 2048
    dt = 1.0 / n_grid
    j_smooth = 0.0
    j_zero = 0.0
    for idx in range(n_grid):
        u = (idx + 0.5) * dt
        w = 2.0 * (math.sin(math.pi * u) ** 2)
        tau1 = 1.0 + u
        tau0 = -0.5 + u
        s1 = sum(cmath.exp(2j * math.pi * tau1 * f) for f in freqs)
        s0 = sum(cmath.exp(2j * math.pi * tau0 * f) for f in freqs)
        j_smooth += w * (abs(s1) ** 2) * dt
        j_zero += w * (abs(s0) ** 2) * dt

    # Width-1 bin count lower bound (C3-394 §6)
    bins = {}
    for f in freqs:
        b = int(math.floor(f))
        bins[b] = bins.get(b, 0) + 1
    bin_sq = sum(c * c for c in bins.values())

    print(f"Paradox check (N={N}, L={L}, A={A}): NL={M}, N^2L/A={bin_floor:.1f}")
    print(f"  J_smooth[1,2]/NL     = {j_smooth / M:.4f}  (tracks diagonal NL, NOT N^2L/A!)")
    print(f"  J_zero[-.5,.5]/(N^2L/A) = {j_zero / bin_floor:.4f}  (tau=0 coherent peak)")
    print(f"  bin_sq / (N^2L/A)    = {bin_sq / bin_floor:.4f}  (positive C3-394 §6 floor)")
    assert 0.5 < j_smooth / M < 2.0
    assert j_zero > 2.5 * bin_floor

    # 3b. Counterexample 1 (arbitrary |c(N1,N2)| <= 1 on coprime pairs) & Counterexample 2
    A2, N2, L2 = 10, 80, 20
    y2 = N2 / A2
    Z2 = A2 * math.sqrt(N2)
    ord_freqs = [Z2 * (math.sqrt(n + l) - math.sqrt(n))
                 for n in range(N2, 2 * N2) for l in range(L2, 2 * L2)]
    cop_freqs = [Z2 * (math.sqrt(n + l) - math.sqrt(n))
                 for n in range(N2, 2 * N2) for l in range(L2, 2 * L2)
                 if math.gcd(n, n + l) == 1]

    ng = 1024
    dt2 = 1.0 / ng
    taus = [1.0 + (i + 0.5) * dt2 for i in range(ng)]
    ws = [tukey_window((i + 0.5) * dt2, 0.3) for i in range(ng)]
    S_vals = [sum(cmath.exp(2j * math.pi * t * f) for f in ord_freqs) for t in taus]

    # Exact dual max_{|c|<=1} |I_arb| = sum_{cop} |hat{wS}(xi)|
    dual_sum = 0.0
    for f in cop_freqs:
        hat_wS = sum(ws[i] * S_vals[i] * cmath.exp(-2j * math.pi * taus[i] * f) for i in range(ng)) * dt2
        dual_sum += abs(hat_wS)

    # Rank-1 spike c(N1,N2) = e(+tau_0 * f) at tau_0 = 1.5
    tau0 = 1.5
    L2_spike = 0.0
    for i in range(ng):
        p_val = sum(cmath.exp(2j * math.pi * (tau0 - taus[i]) * f) for f in cop_freqs)
        L2_spike += ws[i] * (abs(p_val) ** 2) * dt2

    n_cop = len(cop_freqs)
    n_ord = len(ord_freqs)
    print(f"Counterexample 1 (A={A2}, N={N2}, L={L2}, #cop={n_cop}, #ord={n_ord}):")
    print(f"  max_|c|<=1 |I_arb| / (#cop * sqrt(y)) = {dual_sum / (n_cop * math.sqrt(y2)):.4f}")
    print(f"  L2(P_spike) / (#cop^2 / (A*L))        = {L2_spike / (n_cop * n_cop / (A2 * L2)):.4f}")
    assert dual_sum / (n_cop * math.sqrt(y2)) > 0.35
    assert L2_spike / (n_cop * n_cop / (A2 * L2)) > 1.0


def check_true_product_and_voronoi():
    print("\n=== 4. TRUE SMOOTH PRODUCT SUM P_true(tau) ON [1,2] vs [0] ===")
    # Test K=3 (U=27, A=27, N=81, L=81) — exact balance ratio U = A = K^3, N = K^4
    K = 3
    U = K ** 3      # 27
    A = K ** 3      # 27
    N = K ** 4      # 81
    L = N           # 81
    Z = A * math.sqrt(N)  # 243

    # Build smooth product weights c(n) = sum_{k~K, m~U, km=n} 1 on [N, 2N) and [2N, 3N)
    # Using [K, 2K) x [U, 2U) -> products in [N, 4N)
    w_prod = {}
    for k in range(K, 2 * K):
        for m in range(U, 2 * U):
            v = k * m
            w_prod[v] = w_prod.get(v, 0) + 1
    keys = sorted(w_prod.keys())
    # P_1(tau) = sum_v w_prod[v] e(-Z * tau * sqrt(v)), so |P_true(tau)|^2 ~ |P_1(tau)|^4 (g=3 decoupled)
    n_grid = 2048
    dt = 1.0 / n_grid
    j1_12 = 0.0
    j1_0 = 0.0
    for i in range(n_grid):
        u = (i + 0.5) * dt
        w = 2.0 * (math.sin(math.pi * u) ** 2)
        t1 = 1.0 + u
        t0 = -0.5 + u
        p1 = sum(w_prod[v] * cmath.exp(-2j * math.pi * Z * t1 * math.sqrt(v)) for v in keys)
        p0 = sum(w_prod[v] * cmath.exp(-2j * math.pi * Z * t0 * math.sqrt(v)) for v in keys)
        j1_12 += w * (abs(p1) ** 4) * dt
        j1_0 += w * (abs(p0) ** 4) * dt

    s2 = sum(c * c for c in w_prod.values())
    s4 = sum(c ** 4 for c in w_prod.values())
    diag4 = 2 * s2 * s2 - s4
    print(f"True product K={K}, U=A={U}, N={N}:")
    print(f"  int_1^2 |P_1(tau)|^4 dtau / exact_diag4 = {j1_12 / diag4:.4f}  (no spike on [1,2]!)")
    print(f"  int_-.5^.5 |P_1(tau)|^4 dtau / diag4    = {j1_0 / diag4:.4f}  (tau=0 coherent peak)")
    assert 0.5 < j1_12 / diag4 < 2.0
    assert j1_0 > 2.0 * diag4


if __name__ == "__main__":
    check_exact_scale_ledgers()
    check_hessian_and_rank3_phase()
    check_counterexamples_and_paradox()
    check_true_product_and_voronoi()
    print("\nALL VERIFICATION CHECKS PASSED.")
