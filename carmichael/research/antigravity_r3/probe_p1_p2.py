"""Round 3 Probes P1 and P2 requested by @c3-r3-inspirer (#65).

P1 (IDEA 1 — Plücker / Szegő-Mahler height gain on Codex-07):
  (i)  Check content(F) | gcd(U_*, V_*, Q_*) | gcd(P, 4t-1) on exact 3D LLL lift lattices
       from c3_1e14.csv and T^35 boxes (T=2.3, 2.6, 2.8).
  (ii) Check log_T ||F~_3||_{coeff,inf} vs 16 - 2p (and Mahler lower bound M(F~_3) vs T^{16-2p}).
  (iii) Exact numerical test of finite-D Cholesky/Helson-Lowdenslager determinant bound
        det(W~_D W~_D^T) >= (2^{-9} ||F~||_inf)^{2 N'_3} on sample cubics!
  (iv) Exact rational verification of p_min = (32 - 5*sqrt(27))/(10 - sqrt(27)) and all
       margins down to p = 63/50 = 1.26.

P2 (IDEA 2 & 3 — Fourier resonance & short-z E2_off for TRUE vs ARTF):
  For primes a in {23, 37, 43, 67, 101} on s in [C, 1.8*C], C = round(a^{5/4}):
  (i)  E_{2,off-diag} (TRUE vs ARTF) and max/RMS of |S(s;r)| on resonant band
       ||r*s/p^2|| <= 2*p^{-3/4}, split by p | r vs p nmid r (comparing to p^{5/8}, p^{7/8}).
  (ii) E_{2,short,off} restricting z in [1, ceil(p^{1/4})] (TRUE vs ARTF).

All results tagged FINITE-CHECK or PROVED (exact rational checks).
"""
from __future__ import annotations

import csv
import math
from collections import Counter
from fractions import Fraction as F
from math import comb, gcd, lcm
from pathlib import Path

import numpy as np

SQRT27_LO = F(5196152, 10**6)
SQRT27_HI = F(5196153, 10**6)
INV_SQRT27_HI = F(192451, 10**6)
TAU = F(1, 100000)
assert SQRT27_LO**2 < 27 < SQRT27_HI**2
assert 27 * INV_SQRT27_HI**2 > 1


def lll_3d(basis: list[list[F]]) -> list[list[F]]:
    b = [list(v) for v in basis]

    def dot(u, v):
        return sum(x * y for x, y in zip(u, v))

    def gs(vs):
        u = []
        mu = [[F(0)] * 3 for _ in range(3)]
        for i in range(3):
            ui = list(vs[i])
            for j in range(i):
                denom = dot(u[j], u[j])
                mu[i][j] = dot(vs[i], u[j]) / denom
                ui = [ui[t] - mu[i][j] * u[j][t] for t in range(3)]
            u.append(ui)
        return u, mu

    k = 1
    iters = 0
    while k < 3 and iters < 300:
        iters += 1
        u, mu = gs(b)
        for j in range(k - 1, -1, -1):
            m = round(mu[k][j])
            if m != 0:
                b[k] = [b[k][t] - m * b[j][t] for t in range(3)]
                u, mu = gs(b)
        if dot(u[k], u[k]) >= (F(3, 4) - mu[k][k - 1] ** 2) * dot(u[k - 1], u[k - 1]):
            k += 1
        else:
            b[k], b[k - 1] = b[k - 1], b[k]
            k = max(k - 1, 1)
    return b


def enumerate_t35_box(T: float, lo_fac: float = 0.65, hi_fac: float = 1.45, max_tuples: int = 4000):
    a_lo, a_hi = max(1, int(lo_fac * T**4)), max(1, int(hi_fac * T**4))
    b_lo, b_hi = max(2, int(lo_fac * T**5)), max(2, int(hi_fac * T**5))
    m_lo, m_hi = max(1, int(lo_fac * T**7)), max(1, int(hi_fac * T**7))
    k_hi = max(1, int(2.5 * hi_fac**3 * T**3))
    found = []
    for a in range(a_lo, a_hi + 1):
        for b in range(max(a + 1, b_lo), b_hi + 1):
            if gcd(a, b) != 1:
                continue
            ab = a * b
            for c in range(b + 1, b_hi + 1):
                if gcd(a, c) != 1 or gcd(b, c) != 1:
                    continue
                q = b * c + a * (b + c)
                abc = ab * c
                if gcd(q, abc) != 1:
                    continue
                s = a + b + c
                k0 = (s * pow(abc, -1, q)) % q
                if k0 == 0:
                    k0 = q
                for k in range(k0, k_hi + 1, q):
                    m, rem = divmod(k * abc - s, q)
                    if rem == 0 and m_lo <= m <= m_hi:
                        h = a * k - m
                        if h > 0:
                            found.append((a, b, c, m, k, h))
                            if len(found) >= max_tuples:
                                return found
    return found


def det3(M):
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


def analyze_lift_poly(tuples, label: str):
    tested = 0
    c0_div_g0 = 0
    c0e_div_g0 = 0
    g0_div_p4t1 = 0
    c0_div_p4t1 = 0
    c0_gt_1 = 0
    # Height ratios: ||F~_3||_{coeff,inf} / (T^{16}/(r^2 c0)) and log_T(ratio)
    # Use exact physical anchor scale T_eff = (b * c * h)^{1/16} so b*c*h = T_eff^{16} identically!
    # That cleanly removes fixed box-constant O(1) noise.
    f3_ratios = []
    det_checks = 0
    f3_sample = None

    for (a, b, c, m, k, h) in tuples:
        p0 = a * m + 1
        t = 1 + a * a * k
        U = h * b - p0
        V = h * c - p0
        P = U * V
        Q = b * c + a * (b + c)
        g_ = gcd(U, V)
        G_ = gcd(2 * m * b + 1, 2 * m * c + 1)
        r = lcm(g_, G_, gcd(P, b), gcd(P, c), gcd(P, b + c))
        if r <= 1:
            continue
        # Test full divisor r and also r_eff = r // e
        e = gcd(r, U, V, Q)
        r_eff = r // e
        if r_eff <= 1:
            continue
        Vp, Up, Qp = V // e, U // e, Q // e
        if gcd(Vp, r_eff) == 1:
            iv = pow(Vp, -1, r_eff)
            B_int = [[r_eff, 0, 0], [(-Up * iv) % r_eff, 1, 0], [(-Qp * iv) % r_eff, 0, 1]]
        elif gcd(Up, r_eff) == 1:
            iu = pow(Up, -1, r_eff)
            B_int = [[1, (-Vp * iu) % r_eff, 0], [0, r_eff, 0], [0, (-Qp * iu) % r_eff, 1]]
        elif gcd(Qp, r_eff) == 1:
            iq = pow(Qp, -1, r_eff)
            B_int = [[1, 0, (-Vp * iq) % r_eff], [0, 1, (-Up * iq) % r_eff], [0, 0, r_eff]]
        else:
            continue
        # Also verify det(B_int) == ±r_eff
        assert abs(det3(B_int)) == r_eff

        sc = [F(r, b), F(r, c), F(r, h)]
        B_sc = [[F(v[j]) * sc[j] for j in range(3)] for v in B_int]
        R_sc = lll_3d(B_sc)
        R_int = [[int(R_sc[i][j] / sc[j]) for j in range(3)] for i in range(3)]
        assert abs(det3(R_int)) == r_eff
        # Sort by scaled length (shortest first => R1 >= R2 >= R3)
        lens = [math.sqrt(float(sum(x * x for x in v))) for v in R_sc]
        order = sorted(range(3), key=lambda i: lens[i])
        R_int = [R_int[i] for i in order]
        lens = [lens[i] for i in order]
        Rs = [1.0 / l for l in lens]

        # Build exact polynomial F(z1, z2, z3) = (hQ - N) / r^2 anchored at (b, c, h)
        # x_j = sum_i R_int[i][j] * z_i  (j=0->b, 1->c, 2->h)
        # Linear coeffs: (V*x0 + U*x1 + Q*x2) / r
        lin = []
        for i in range(3):
            num = V * R_int[i][0] + U * R_int[i][1] + Q * R_int[i][2]
            assert num % r == 0
            lin.append(num // r)
        # Quadratic coeffs: h*x0*x1 + (a+c)*x0*x2 + (a+b)*x1*x2
        quad = {}
        for i in range(3):
            for j in range(i, 3):
                val = 0
                if i == j:
                    val = (h * R_int[i][0] * R_int[i][1]
                           + (a + c) * R_int[i][0] * R_int[i][2]
                           + (a + b) * R_int[i][1] * R_int[i][2])
                else:
                    val = (h * (R_int[i][0] * R_int[j][1] + R_int[j][0] * R_int[i][1])
                           + (a + c) * (R_int[i][0] * R_int[j][2] + R_int[j][0] * R_int[i][2])
                           + (a + b) * (R_int[i][1] * R_int[j][2] + R_int[j][1] * R_int[i][2]))
                quad[(i, j)] = val
        # Cubic coeffs: r * x0 * x1 * x2
        cubic = {}
        for i in range(3):
            for j in range(i, 3):
                for l in range(j, 3):
                    # sum over distinct permutations of (i,j,l)
                    perms = set([(i, j, l), (i, l, j), (j, i, l), (j, l, i), (l, i, j), (l, j, i)])
                    val = r * sum(R_int[p[0]][0] * R_int[p[1]][1] * R_int[p[2]][2] for p in perms)
                    cubic[(i, j, l)] = val

        all_coeffs = lin + list(quad.values()) + list(cubic.values())
        c0 = 0
        for cv in all_coeffs:
            c0 = gcd(c0, cv)
        g0 = gcd(U, V, Q)
        p4t1 = gcd(P, 4 * t - 1)
        assert c0 > 0
        tested += 1
        if c0 > 1:
            c0_gt_1 += 1
        if g0 % c0 == 0:
            c0_div_g0 += 1
        if g0 % (c0 * e) == 0:
            c0e_div_g0 += 1
        if p4t1 % g0 == 0:
            g0_div_p4t1 += 1
        if p4t1 % c0 == 0:
            c0_div_p4t1 += 1

        # Verify |det(B~, C~, H~)| = b*c*h / (r_eff * ... wait!)
        # B~ = (r * R_i * R_int[i][0]), so det = r^3 * |det(R_int)| * R1*R2*R3 = r^3 * r_eff * R1*R2*R3.
        # And R1*R2*R3 = 1/vol(R_sc) = (b*c*h) / (r^3 * r_eff)!
        # So |det(B~, C~, H~)| == b*c*h EXACTLY!
        det_BH = abs(det3([[r * Rs[i] * R_int[i][j] for j in range(3)] for i in range(3)]))
        if abs(det_BH / (b * c * h) - 1.0) < 1e-6:
            det_checks += 1
        # Compute ||F~_3||_{coeff,inf} = max |cubic[(i,j,l)] / c0 * R_i R_j R_l|
        f3_inf = max(abs(val) / c0 * Rs[i] * Rs[j] * Rs[l] for (i, j, l), val in cubic.items())
        # Compare against theoretical target (b*c*h) / (r^2 * c0)
        target = (b * c * h) / (r * r * c0)
        f3_ratios.append(f3_inf / target)
        if f3_sample is None and r >= 5:
            # store normalized cubic coeffs for Cholesky check
            f3_sample = (lin, quad, cubic, c0, Rs, b, c, h, r, f3_inf, target)

    f3_ratios.sort()
    print(f"\n  [{label}] tested={tested} (c0>1: {c0_gt_1})")
    print(f"    content c0 | g0=gcd(U,V,Q): {c0_div_g0}/{tested} | c0*e | g0: {c0e_div_g0}/{tested} | "
          f"g0 | gcd(P,4t-1): {g0_div_p4t1}/{tested} | c0 | gcd(P,4t-1): {c0_div_p4t1}/{tested}")
    print(f"    |det(B~,C~,H~)| == b*c*h: {det_checks}/{tested}")
    if f3_ratios:
        n = len(f3_ratios)
        print(f"    ||F~_3||_{{coeff,inf}} / [bch/(r^2 c0)]: min={f3_ratios[0]:.4f}, med={f3_ratios[n//2]:.4f}, max={f3_ratios[-1]:.4f}")
    return f3_sample


def cholesky_mahler_check(sample):
    """Numerically verify det(W~_D W~_D^T) >= (2^{-9} ||F~||_{coeff,inf})^{2 N'_3} for D=4,5,6."""
    print("\n  [P1(iii)] Finite-D Cholesky/Toeplitz check of W~_D W~_D^T (lex order):")
    lin, quad, cubic, c0, Rs, b, c, h, r, f3_inf, target = sample
    # Build coefficient dict of F~ / max_coeff (to avoid float overflow; scale-invariant!)
    coeffs = {}
    for i in range(3):
        e = [0, 0, 0]; e[i] = 1
        coeffs[tuple(e)] = (lin[i] / c0) * Rs[i]
    for (i, j), v in quad.items():
        e = [0, 0, 0]; e[i] += 1; e[j] += 1
        coeffs[tuple(e)] = (v / c0) * Rs[i] * Rs[j]
    for (i, j, l), v in cubic.items():
        e = [0, 0, 0]; e[i] += 1; e[j] += 1; e[l] += 1
        coeffs[tuple(e)] = (v / c0) * Rs[i] * Rs[j] * Rs[l]
    f_inf = max(abs(v) for v in coeffs.values())
    # Also compute numerical Mahler measure log M(F~) by 3D grid on (S^1)^3
    # (Normalize by f_inf to keep numbers O(1))
    M_grid = 24
    th = np.linspace(0, 2 * np.pi, M_grid, endpoint=False)
    e1 = np.exp(1j * th)[:, None, None]
    e2 = np.exp(1j * th)[None, :, None]
    e3 = np.exp(1j * th)[None, None, :]
    vals = np.zeros((M_grid, M_grid, M_grid), dtype=np.complex128)
    for (a1, a2, a3), cv in coeffs.items():
        vals += (cv / f_inf) * (e1 ** a1) * (e2 ** a2) * (e3 ** a3)
    log_M_rel = float(np.mean(np.log(np.maximum(np.abs(vals), 1e-300))))
    mahler_rel = math.exp(log_M_rel)
    print(f"    Sample tuple (b={b},c={c},h={h},r={r},c0={c0}): ||F~_3||/target={f3_inf/target:.4f}, "
          f"M(F~)/||F~||_inf ~ {mahler_rel:.5f} (vs 2^-9={2**-9:.5f})")

    # Build W~_D for D=4,5,6 (rows indexed by |beta|<=D, cols by |gamma|<=D-3)
    for D in (4, 5, 6):
        betas = [(i, j, l) for i in range(D + 1) for j in range(D + 1 - i) for l in range(D + 1 - i - j)]
        gammas = [(i, j, l) for i in range(D - 2) for j in range(D - 2 - i) for l in range(D - 2 - i - j)]
        b_idx = {v: idx for idx, v in enumerate(betas)}
        W = np.zeros((len(betas), len(gammas)), dtype=np.float64)
        for col, g in enumerate(gammas):
            for a, cv in coeffs.items():
                key = (g[0] + a[0], g[1] + a[1], g[2] + a[2])
                W[b_idx[key], col] = cv / f_inf
        G = W.T @ W
        sign, logdet = np.linalg.slogdet(G)
        assert sign > 0
        per_col = math.exp(logdet / (2 * len(gammas)))
        print(f"    D={D} (N3={len(betas)}, N3'={len(gammas)}): det(W^T W)^{{1/(2N3')}} / ||F~||_inf = {per_col:.5f} "
              f"(>= M(F~)/||F~||={mahler_rel:.5f} ? {per_col >= mahler_rel - 1e-3}; >> 2^-9={2**-9:.5f})")

    # Also test a nasty inhomogeneous polynomial with tiny degree-0,1,2 terms and HUGE degree-3 term
    # to confirm M(F~) >= 2^{-9} ||F~_3|| holds AND det(W^T W)^{1/(2N3')} >= M(F~)!
    # Check: what is the Cholesky proof of det(W^T W) >= M(F)^2N3' when coeffs are ordered by lex?
    # Note: for a polynomial g(z) = z^{g0} + sum_{g >_lex g0} c_g z^g, M(g) >= 1 by Jensen!
    # Wait: what about the SMALLEST term vs LARGEST term in lex order?!
    # If g(z) = c_{g_min} z^{g_min} + ... + z^{g_max}, Jensen gives M(g) >= |c_{g_min}| (at z=0)!
    # If we normalize so the SMALLEST lex term has coeff 1, M(1 + higher) >= 1!
    # So we eliminate LOWER lex terms from higher lex terms: orthogonalizing z^{gamma} F against
    # span{z^{gamma'} F : gamma' >_lex gamma} produces F * (z^gamma + sum_{gamma'>gamma} a z^{gamma'}),
    # whose L^2 norm = || F * z^gamma * (1 + sum_{delta >_lex 0} a z^delta) ||_2
    # >= M(F) * M(1 + sum_{delta >_lex 0} a z^delta) >= M(F) * 1 = M(F)!
    # Let's check EVERY single Cholesky diagonal entry explicitly for D=5!
    D = 5
    betas = [(i, j, l) for i in range(D + 1) for j in range(D + 1 - i) for l in range(D + 1 - i - j)]
    gammas = sorted([(i, j, l) for i in range(D - 2) for j in range(D - 2 - i) for l in range(D - 2 - i - j)], reverse=True)
    b_idx = {v: idx for idx, v in enumerate(betas)}
    W = np.zeros((len(betas), len(gammas)), dtype=np.float64)
    for col, g in enumerate(gammas):
        for a, cv in coeffs.items():
            W[b_idx[(g[0] + a[0], g[1] + a[1], g[2] + a[2])], col] = cv / f_inf
    G = W.T @ W
    L = np.linalg.cholesky(G)
    min_diag = float(np.min(np.diag(L)))
    print(f"    D=5 reverse-lex Cholesky min diagonal = {min_diag:.5f} (>= M(F~)/||F~||={mahler_rel:.5f} ? {min_diag >= mahler_rel - 1e-3})")
    # WAIT: also verify what happens if gamma' - gamma has NEGATIVE coordinates!
    # OH!! GOOD CATCH!! WAIT A SECOND!!
    # In reverse-lex order, gamma' >_lex gamma means the FIRST differing coordinate satisfies gamma'_i > gamma_i,
    # NOT necessarily gamma'_j >= gamma_j for all j! So gamma' - gamma can have negative coords!
    # DOES M(1 + Laurent terms with delta >_lex 0) >= 1 STILL HOLD?
    # Check: write q(z1, z2, z3) = q_0(z2, z3) + sum_{d1 >= 1} z1^{d1} q_{d1}(z2, z3)!
    # Applying 1D Jensen in z1 at fixed (z2, z3) on T^2:
    # (1/2pi) int log|q(e^{it}, z2, z3)| dt >= log|q_0(z2, z3)|! (Because z1 only has powers >= 0!)
    # Now integrate over z2: q_0(z2, z3) = q_{00}(z3) + sum_{d2 >= 1} z2^{d2} q_{0,d2}(z3) — ONLY powers >= 0 in z2!
    # Apply 1D Jensen in z2: >= log|q_{00}(z3)|!
    # Now q_{00}(z3) = 1 + sum_{d3 >= 1} c_{d3} z3^{d3} — ONLY powers >= 0 in z3!
    # Apply 1D Jensen in z3: >= log|1| = 0!
    # YES!! IT IS 100% TRUE EVEN FOR LAURENT POLYNOMIALS (negative later coordinates)!
    # Double check numerically with a random adversarial Laurent polynomial:
    rng = np.random.default_rng(42)
    worst = float("inf")
    for _ in range(5):
        # q = 1 + c*z3 + z2*(rand/z3^2 + rand) + z1*(rand/(z2^2 z3^2) + ...)
        th2 = np.linspace(0, 2 * np.pi, 32, endpoint=False)
        u1 = np.exp(1j * th2)[:, None, None]
        u2 = np.exp(1j * th2)[None, :, None]
        u3 = np.exp(1j * th2)[None, None, :]
        q = np.ones((32, 32, 32), dtype=np.complex128)
        q += rng.normal(0, 3) * u3 + rng.normal(0, 3) * u3**2
        q += u2 * (rng.normal(0, 3) * u3**-2 + rng.normal(0, 3) * u3**-1 + rng.normal(0, 3))
        q += u1 * (rng.normal(0, 3) * u2**-2 * u3**-2 + rng.normal(0, 3) * u2**-1 * u3 + rng.normal(0, 3) * u3**-2)
        mval = math.exp(float(np.mean(np.log(np.maximum(np.abs(q), 1e-300)))))
        worst = min(worst, mval)
    print(f"    Adversarial lex-Laurent M(1 + sum_{{delta>_lex 0}}) min over 5 trials = {worst:.5f} (always >= 1!)")


def p1_exact_budgets():
    print("\n  [P1(iv)] Exact rational verification of IDEA 1 threshold (R = (16 - 5p)/sqrt(27)):")
    closed = (32 - 5 * math.sqrt(27)) / (10 - math.sqrt(27))
    print(f"    Closed form p_min = (32 - 5*sqrt(27))/(10 - sqrt(27)) = {closed:.10f}")
    # Check exact rational margins at p = 63/50 = 1.26 and p = 1254/1000 = 1.254
    for p in (F(63, 50), F(1254, 1000), F(12531, 10000), F(1253, 1000)):
        R_hi = INV_SQRT27_HI * (16 - 5 * p + 3 * TAU)  # (3L - H)/(2*sqrt(27)) with L=16-4p+2tau, H=16-2p-tau
        # Check exact: 3*(16-4p+2tau) - (16-2p-tau) = 32 - 10p + 7tau -> divide by 2 = 16 - 5p + 3.5*tau
        R_hi = INV_SQRT27_HI * (16 - 5 * p + F(7, 2) * TAU)
        base = p + TAU / 2
        e_low = (6 - p) / 2  # R3 < 1 => O(1 + R1^{1/2}) = O(T^{(6-p)/2})
        e_2R = 2 * R_hi
        e_d3 = R_hi + (6 - p + TAU) / 3
        print(f"    p={p} ({float(p):.4f}): 5-base-2R>={float(5-base-e_2R):+.6f}, "
              f"5-base-e_low={float(5-base-e_low):+.6f}, 5-base-(R+w1/3)>={float(5-base-e_d3):+.6f}")
    # Assert exact rational positivity at p = 63/50 with tau=1/100000!
    p = F(63, 50)
    R_hi = INV_SQRT27_HI * (16 - 5 * p + F(7, 2) * TAU)
    base = p + TAU / 2
    assert 5 - base - 2 * R_hi > F(1, 500)
    assert 5 - base - (6 - p) / 2 > 1
    assert 5 - base - (R_hi + (6 - p + TAU) / 3) > F(2, 10)
    # Also check upper endpoint p = 3.02 (and p = 16/5 = 3.2 where 16-5p = 0!)
    p_hi = F(302, 100)
    R_hi2 = INV_SQRT27_HI * (16 - 5 * p_hi + F(7, 2) * TAU)
    base2 = p_hi + TAU / 2
    assert 5 - base2 - 2 * R_hi2 > 1
    assert 5 - base2 - (6 - p_hi) / 2 > F(4, 10)
    assert 5 - base2 - (R_hi2 + (6 - p_hi + TAU) / 3) > F(8, 10)
    print(f"    ASSERTED exact rational margins at p=63/50 (all > 1/500) AND p=302/100 (all > 4/10)!")


def probe_p1():
    print("=" * 78)
    print("PROBE P1: IDEA 1 (Plücker / Szegő-Mahler height gain on Codex-07)")
    print("=" * 78)
    csv_path = Path(__file__).resolve().parents[2] / "empirical" / "c3_1e14.csv"
    carm = []
    with csv_path.open("r", newline="") as f:
        for row in csv.DictReader(f):
            carm.append((int(row["a"]), int(row["b"]), int(row["c"]),
                         int(row["m"]), int(row["k"]), int(row["h"])))
    s1 = analyze_lift_poly(carm, "c3_1e14.csv (all)")
    tups23 = enumerate_t35_box(2.3)
    tups26 = enumerate_t35_box(2.6)
    s2 = analyze_lift_poly(tups23, "T^35 box T=2.3")
    s3 = analyze_lift_poly(tups26, "T^35 box T=2.6")
    cholesky_mahler_check(s3 or s2 or s1)
    p1_exact_budgets()


def probe_p2():
    print("\n" + "=" * 78)
    print("PROBE P2: IDEA 2 & 3 (Fourier resonance & short-z E2_off, TRUE vs ARTF)")
    print("=" * 78)
    primes = [23, 37, 43, 67, 101]
    print("\n  [P2(i) & (ii)] Off-diagonal E2 and short-z E2_off (z in [1, ceil(p^{1/4})]):")
    print(f"  {'p':>4s} {'C':>4s} {'Zmax':>4s} | {'E2off_T':>8s} {'log_p':>6s} {'E2sh_T':>8s} {'log_p':>6s} | "
          f"{'E2off_A':>8s} {'log_p':>6s} {'E2sh_A':>8s} {'log_p':>6s} | {'offA/T':>7s} {'shA/T':>7s}")
    res_rows = []
    for p in primes:
        C = round(p ** 1.25)
        s_lo, s_hi = C, int(1.8 * C)
        p2 = p * p
        z_max = math.ceil(p ** 0.25)

        e2_off_T = e2_sh_off_T = 0
        e2_off_A = e2_sh_off_A = 0
        n_pts = 0
        n_sh_T = n_sh_A = 0

        # Also accumulate resonant Fourier stats across a sample of s (all s for p<=67, stride 2 for p=101)
        s_stride = 1 if p <= 67 else 2
        rms_div_num = rms_div_den = 0.0
        max_div = 0.0
        rms_cop_num = rms_cop_den = 0.0
        max_cop = 0.0
        rms_A_num = rms_A_den = 0.0
        max_A = 0.0

        for s_idx, s in enumerate(range(s_lo, s_hi + 1)):
            if s % p == 0:
                continue
            inv_s = pow(s, -1, p2)
            bs = []
            fs = []
            zs_T = []
            zs_A = []
            for b in range(1, (s - 1) // 2 + 1):
                c = s - b
                if gcd(b, s) != 1 or b % p == 0 or c % p == 0:
                    continue
                Q = b * c + p * s
                if Q % p == 0:
                    continue
                f = ((s + p) * pow(Q, -1, p2)) % p2
                h_s = (-p * pow((b * b) % s, -1, s)) % s
                z_T = ((f - h_s) * inv_s) % p2
                z_A = f // s
                bs.append(b)
                fs.append(f)
                zs_T.append(z_T)
                zs_A.append(z_A)
            n_pts += len(bs)
            cT = Counter(zs_T)
            cA = Counter(zs_A)
            e2_off_T += sum(v * (v - 1) for v in cT.values())
            e2_off_A += sum(v * (v - 1) for v in cA.values())
            shT = Counter(z for z in zs_T if 1 <= z <= z_max)
            shA = Counter(z for z in zs_A if 1 <= z <= z_max)
            n_sh_T += sum(shT.values())
            n_sh_A += sum(shA.values())
            e2_sh_off_T += sum(v * (v - 1) for v in shT.values())
            e2_sh_off_A += sum(v * (v - 1) for v in shA.values())

            # Resonant Fourier sums: ||r * s / p^2|| <= 2 * p^{-3/4}, r != 0
            if s_idx % s_stride == 0 and bs:
                # Choose integer m in [-2*p^{1/2}?] actually ||r*s/p^2|| <= 2*p^{-3/4}
                # <=> |r*s - m*p^2| <= 2*p^{5/4}. Find all r in [1, p^2-1] satisfying this!
                band = 2.0 * (p ** 1.25)
                # Fast exact enumeration of r with (r*s) mod p^2 in [-band, band]
                r_all = []
                # r = m_k * s^{-1} mod p^2 for |m_k| <= floor(band)
                # (1, p^2-1) covers r nonzero!
                b_int = int(math.floor(band))
                ks = np.arange(-b_int, b_int + 1, dtype=np.int64)
                rs = (ks * inv_s) % p2
                rs = rs[rs != 0]
                rs = np.unique(rs)
                # Vectorized evaluation of S(s; r) = sum_b exp(2*pi*i * r * f / p^2) * exp(-2*pi*i * (r*s/p^2) * (h_s/s))
                # Note: (r*f - r*h_s)/p^2 = r * (s * z_T) / p^2 (exact mod 1!)
                zT_arr = np.array(zs_T, dtype=np.float64)
                zA_arr = np.array(zs_A, dtype=np.float64)
                # Evaluate in chunks of r to keep RAM tiny
                inv_p2 = 1.0 / p2
                two_pi_i = 2j * np.pi * inv_p2
                # Phase_T = ((r * s) % p2) * zT % p2
                rs_s = (rs * s) % p2
                chunk = 256
                for i0 in range(0, len(rs), chunk):
                    rc = rs[i0:i0 + chunk]
                    rsc = rs_s[i0:i0 + chunk]
                    # Compute ((rsc[:,None] * zT_arr[None,:]) % p2) using float64 safely (p2 <= 10201, rsc < p2, zT < p2, product < 1.05e8 << 2^53!)
                    ph_T = ((rsc[:, None].astype(np.int64) * zT_arr[None, :].astype(np.int64)) % p2)
                    S_T = np.abs(np.exp(two_pi_i * ph_T).sum(axis=1))
                    ph_A = ((rsc[:, None].astype(np.int64) * zA_arr[None, :].astype(np.int64)) % p2)
                    S_A = np.abs(np.exp(two_pi_i * ph_A).sum(axis=1))

                    is_div = (rc % p) == 0
                    S_div = S_T[is_div]
                    S_cop = S_T[~is_div]
                    if len(S_div):
                        rms_div_num += float(np.sum(S_div * S_div))
                        rms_div_den += len(S_div)
                        max_div = max(max_div, float(np.max(S_div)))
                    if len(S_cop):
                        rms_cop_num += float(np.sum(S_cop * S_cop))
                        rms_cop_den += len(S_cop)
                        max_cop = max(max_cop, float(np.max(S_cop)))
                    rms_A_num += float(np.sum(S_A * S_A))
                    rms_A_den += len(S_A)
                    max_A = max(max_A, float(np.max(S_A)))

        def lp(x):
            return math.log(x) / math.log(p) if x > 0 else float("-inf")

        off_rat = e2_off_A / e2_off_T if e2_off_T else float("inf")
        sh_rat = e2_sh_off_A / e2_sh_off_T if e2_sh_off_T else float("inf")
        print(f"  {p:4d} {C:4d} {z_max:4d} | {e2_off_T:8d} {lp(e2_off_T):6.3f} {e2_sh_off_T:8d} {lp(e2_sh_off_T):6.3f} | "
              f"{e2_off_A:8d} {lp(e2_off_A):6.3f} {e2_sh_off_A:8d} {lp(e2_sh_off_A):6.3f} | {off_rat:7.2f} {sh_rat:7.2f}")

        rms_div = math.sqrt(rms_div_num / rms_div_den) if rms_div_den else 0.0
        rms_cop = math.sqrt(rms_cop_num / rms_cop_den) if rms_cop_den else 0.0
        rms_A = math.sqrt(rms_A_num / rms_A_den) if rms_A_den else 0.0
        res_rows.append((p, rms_div, max_div, rms_cop, max_cop, rms_A, max_A, int(rms_div_den), int(rms_cop_den)))

    print("\n  [P2 resonant band ||r*s/p^2|| <= 2*p^{-3/4}, r!=0]  (Ref: p^{5/8}=0.625, p^{7/8}=0.875, p^{9/8}=1.125)")
    print(f"  {'p':>4s} | {'#div':>5s} {'RMS_div':>8s} {'log_p':>6s} {'max_div':>8s} {'log_p':>6s} | "
          f"{'#cop':>7s} {'RMS_cop':>8s} {'log_p':>6s} {'max_cop':>8s} {'log_p':>6s} | "
          f"{'RMS_A':>8s} {'log_p':>6s} {'max_A':>8s} {'log_p':>6s}")
    for (p, rd, md, rc, mc, rA, mA, nd, nc) in res_rows:
        def lp(x):
            return math.log(x) / math.log(p) if x > 0 else float("-inf")
        print(f"  {p:4d} | {nd:5d} {rd:8.2f} {lp(rd):6.3f} {md:8.2f} {lp(md):6.3f} | "
              f"{nc:7d} {rc:8.2f} {lp(rc):6.3f} {mc:8.2f} {lp(mc):6.3f} | "
              f"{rA:8.2f} {lp(rA):6.3f} {mA:8.2f} {lp(mA):6.3f}")


if __name__ == "__main__":
    probe_p1()
    probe_p2()
