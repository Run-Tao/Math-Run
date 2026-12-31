"""Round 4 Startup Probe — Track B (probe_track_b_r4.py).

Tests:
  (a) Coupled (r_U, r_V)-lift lattice geometry for r_U | U, r_V | V
      (targeting the sliver r_U, r_V in [T^{0.26}, T^{1.0}], r_U * r_V in [T^{1.0}, T^{1.26}]):
        - Exact prime-power / primal-gap splits (r_U, r_V) on c3_1e14.csv and T^35 boxes (T=2.3, 2.6, 2.8).
        - Compare (i) Codex-07 / R3 Thm 1 isotropic lift (b,c,h) = (b*,c*,h*) + r'*(j1,j2,j3) (r'=r_U*r_V),
          and (ii) direct anisotropic two-edge congruence lattice in (dx_b, dx_c, dx_h):
            h_* dx_b + b_* dx_h === 0 (mod r_U),  lam*dx_b + mu*dx_c === 0 (mod r_U),
            h_* dx_c + c_* dx_h === 0 (mod r_V),  lam'*dx_b + mu'*dx_c === 0 (mod r_V),
          measuring exact index, covolume, successive minima R_1 >= R_2 >= R_3, L = sum log_T R_i,
          excess height H = log_T ||F~_3||_{coeff,inf} (and Mahler floor vs 16 - 2p),
          and content(F) / extra r_U, r_V divisibility of F coeffs!
  (b) Two-vector / 3-vertex O = Z[omega] norm distribution on c3_1e14.csv tuples:
        - Lambda^perp_{a;b,c} reduced basis (u_1, u_2), lambda_1, lambda_2, lambda_1*lambda_2 / a,
          q_min = q(u_1), q_2 = q(u_2), and exponents relative to T_eff = (b*c*h)^{1/16} and a^{1/4}.
        - 3-vertex O = Z[omega] norms q*e_bc = N(w_a - x*omega), q*V = N(w_b - y*omega), q*U = N(w_c - z*omega)
          for both u_1 and u_2, plus cross-product determinant and exact relation sizes.
        - Check whether tuples with lambda_1 in (a^{1/3}, a^{1/2}) (i.e. T^{4/3} < lambda_1 < T^2)
          exhibit any excess height in the 2D/3D determinant lift on (u_1, u_2) or (w_a, w_b, w_c)!

All results are FINITE-CHECK empirical diagnostics.
"""
from __future__ import annotations

import csv
import math
import time
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

import numpy as np


def det3(M):
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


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


def gauss_reduce_2d(v1, v2):
    u = [int(v1[0]), int(v1[1])]
    v = [int(v2[0]), int(v2[1])]
    for _ in range(1000):
        nu = u[0] * u[0] + u[1] * u[1]
        nv = v[0] * v[0] + v[1] * v[1]
        if nv < nu:
            u, v = v, u
            nu, nv = nv, nu
        dot = u[0] * v[0] + u[1] * v[1]
        q = (2 * dot + nu) // (2 * nu)
        v_new = [v[0] - q * u[0], v[1] - q * u[1]]
        nv_new = v_new[0] * v_new[0] + v_new[1] * v_new[1]
        if q == 0 or nv_new >= nv:
            return u, v
        v = v_new
    raise RuntimeError("gauss_reduce_2d did not converge")


def enumerate_t35_box(T: float, lo_fac: float = 0.65, hi_fac: float = 1.45, max_tuples: int = 5000):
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


def hnf_intersection_row_basis(congs: list[tuple[int, int, int, int]]) -> list[list[int]]:
    """Return 3x3 integer basis (rows = generators) of {x in Z^3 : a*x0+b*x1+c*x2 === 0 mod M} for all congs.

    Exact Smith/modulo reduction via GCD step on columns using integer row operations on Z^3 basis.
    """
    # Start with standard basis Z^3 (rows)
    B = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    for (ca, cb, cc, M) in congs:
        if M <= 1:
            continue
        # Evaluate L(B[i]) mod M
        vals = [(ca * row[0] + cb * row[1] + cc * row[2]) % M for row in B]
        # Reduce via extended gcd until at most 1 nonzero entry, then multiply that row by M/g!
        for _ in range(50):
            nz = [i for i in range(3) if vals[i] != 0]
            if not nz:
                break
            if len(nz) == 1:
                i0 = nz[0]
                g = gcd(vals[i0], M)
                mult = M // g
                B[i0] = [x * mult for x in B[i0]]
                break
            # Find smallest nonzero
            nz.sort(key=lambda i: vals[i])
            i0 = nz[0]
            for i1 in nz[1:]:
                q = vals[i1] // vals[i0]
                B[i1] = [B[i1][t] - q * B[i0][t] for t in range(3)]
                vals[i1] = (vals[i1] - q * vals[i0]) % M
    return B


def evaluate_cubic_on_basis(a, b, c, h, R_int, Rs, div_scale: int):
    """Build F(z) = (hQ(b+x0, c+x1, h+x2) - N) / div_scale, check integrality, content, and box-scaled ||F~_3||_inf."""
    p0 = None
    t = None
    # Linear coeffs: V*x0 + U*x1 + Q*x2
    Q = b * c + a * (b + c)
    # Recover U, V from hQ = t(b+c)+a
    N = h * Q
    U = h * (a + b) - (N - a) // (b + c) if (N - a) % (b + c) == 0 else None
    t = (N - a) // (b + c)
    U = h * (a + b) - t
    V = h * (a + c) - t
    lin = [V * R_int[i][0] + U * R_int[i][1] + Q * R_int[i][2] for i in range(3)]
    quad = {}
    for i in range(3):
        for j in range(i, 3):
            if i == j:
                val = (h * R_int[i][0] * R_int[i][1]
                       + (a + c) * R_int[i][0] * R_int[i][2]
                       + (a + b) * R_int[i][1] * R_int[i][2])
            else:
                val = (h * (R_int[i][0] * R_int[j][1] + R_int[j][0] * R_int[i][1])
                       + (a + c) * (R_int[i][0] * R_int[j][2] + R_int[j][0] * R_int[i][2])
                       + (a + b) * (R_int[i][1] * R_int[j][2] + R_int[j][1] * R_int[i][2]))
            quad[(i, j)] = val
    cubic = {}
    for i in range(3):
        for j in range(i, 3):
            for l in range(j, 3):
                perms = set([(i, j, l), (i, l, j), (j, i, l), (j, l, i), (l, i, j), (l, j, i)])
                cubic[(i, j, l)] = sum(R_int[p[0]][0] * R_int[p[1]][1] * R_int[p[2]][2] for p in perms)
    all_raw = lin + list(quad.values()) + list(cubic.values())
    c0_raw = 0
    for cv in all_raw:
        c0_raw = gcd(c0_raw, cv)
    if c0_raw % div_scale != 0:
        # Just use actual content c0_raw
        c0 = c0_raw
    else:
        c0 = c0_raw
    # Check dimensionless height ratios as well as log_T
    f1_inf = max(abs(val) / c0 * Rs[i] for i, val in enumerate(lin))
    f2_inf = max(abs(val) / c0 * Rs[i] * Rs[j] for (i, j), val in quad.items())
    f3_inf = max(abs(val) / c0 * Rs[i] * Rs[j] * Rs[l] for (i, j, l), val in cubic.items())
    return c0, f1_inf, f2_inf, f3_inf, max(f1_inf, f2_inf, f3_inf)


def probe_part_a_coupled_uv(tuples, label: str):
    """Compare coupled (r_U, r_V) lifts on actual tuples with nontrivial coprime (r_U | U, r_V | V)."""
    # Find coprime (r_U, r_V) from primal witnesses (U, b), (U, c), (U, b+c), (V, b), (V, c), (V, b+c) and g
    sliver_stats = []
    iso_stats = []
    aniso_stats = []
    aniso_forms_stats = []  # including linear form lam*x_b + mu*x_c === 0 mod r_U, lam'*x_b + mu'*x_c === 0 mod r_V
    c0_div_rU = 0
    c0_div_rV = 0
    c0_extra = 0
    tested = 0
    in_sliver = 0

    for (a, b, c, m, k, h) in tuples:
        p0 = a * m + 1
        t = 1 + a * a * k
        U = h * b - p0
        V = h * c - p0
        T_eff = (b * c * h) ** (1.0 / 16.0)
        # Collect witnesses on U and V with explicit (lam, mu)
        u_wits = [(0, 1, gcd(U, c)), (1, 1, gcd(U, b + c)), (1, 0, gcd(U, b))]
        v_wits = [(1, 0, gcd(V, b)), (1, 1, gcd(V, b + c)), (0, 1, gcd(V, c))]
        # Pick best nontrivial pair with r_U > 1, r_V > 1, gcd(r_U, r_V) = 1
        best = None
        for (lU, mU, wU) in u_wits:
            if wU <= 1:
                continue
            for (lV, mV, wV) in v_wits:
                if wV <= 1:
                    continue
                g_uv = gcd(wU, wV)
                rU, rV = wU, wV // g_uv
                if rU <= 1 or rV <= 1:
                    continue
                pU = math.log(rU) / math.log(T_eff)
                pV = math.log(rV) / math.log(T_eff)
                prod_p = pU + pV
                # Prefer pairs closest to the sliver [0.26, 1.0]^2, prod in [1.0, 1.26]
                score = (1 if (0.26 <= pU <= 1.0 and 0.26 <= pV <= 1.0 and 1.0 <= prod_p <= 1.26) else 0, prod_p)
                if best is None or score > best[0]:
                    best = (score, rU, rV, (lU, mU), (lV, mV), pU, pV, prod_p)
        if best is None:
            continue
        _, rU, rV, (lU, mU), (lV, mV), pU, pV, prod_p = best
        if 0.26 <= pU <= 1.0 and 0.26 <= pV <= 1.0 and 1.0 <= prod_p <= 1.26:
            in_sliver += 1
        r = rU * rV
        # Notice (lU*b + mU*c, U) = rU and (lV*b + mV*c, V) = rV
        # Check whether dx_b, dx_c, dx_h satisfy:
        #   (A) Coupled primal+edge (without full r*Z^3!):
        #       h*dx_b + b*dx_h === 0 mod rU,  lU*dx_b + mU*dx_c === 0 mod rU,
        #       h*dx_c + c*dx_h === 0 mod rV,  lV*dx_b + mV*dx_c === 0 mod rV
        #   (B) Full Theorem 1 lift: dx in r*Z^3 with V*dx_b + U*dx_c + Q*dx_h === 0 mod r^2
        #   (C) Anisotropic edge-only: h*dx_b + b*dx_h === 0 mod rU, h*dx_c + c*dx_h === 0 mod rV (index rU*rV)
        Q = b * c + a * (b + c)
        # Check (B) isotropic lift
        e_iso = gcd(r, U, V, Q)
        r_eff = r // e_iso
        Vp, Up, Qp = V // e_iso, U // e_iso, Q // e_iso
        B_iso = hnf_intersection_row_basis([(Vp, Up, Qp, r_eff)])
        B_iso = [[r * x for x in row] for row in B_iso]  # physical shifts (dx_b, dx_c, dx_h)
        idx_iso = abs(det3(B_iso))
        # Expected: r^3 * r_eff = r^4 / e_iso
        assert idx_iso == (r ** 3) * r_eff

        # Check (A) coupled primal+edge directly in (dx_b, dx_c, dx_h)
        congs_A = [
            (h, 0, b, rU),
            (lU, mU, 0, rU),
            (0, h, c, rV),
            (lV, mV, 0, rV),
        ]
        B_A = hnf_intersection_row_basis(congs_A)
        idx_A = abs(det3(B_A))
        # Also check (C) edge-only (h*dx_b+b*dx_h=0 mod rU, h*dx_c+c*dx_h=0 mod rV)
        B_C = hnf_intersection_row_basis([(h, 0, b, rU), (0, h, c, rV)])
        idx_C = abs(det3(B_C))

        # Scale and LLL-reduce both B_iso and B_A
        sc = [F(1, b), F(1, c), F(1, h)]

        def analyze_basis(B_phys):
            B_sc = [[F(v[j]) * sc[j] for j in range(3)] for v in B_phys]
            R_sc = lll_3d(B_sc)
            R_int = [[int(R_sc[i][j] / sc[j]) for j in range(3)] for i in range(3)]
            lens = [math.sqrt(float(sum(x * x for x in v))) for v in R_sc]
            order = sorted(range(3), key=lambda i: lens[i])
            R_int = [R_int[i] for i in order]
            lens = [lens[i] for i in order]
            Rs = [1.0 / l for l in lens]
            c0, f1, f2, f3, f_max = evaluate_cubic_on_basis(a, b, c, h, R_int, Rs, 1)
            logT = math.log(T_eff)
            L_exp = sum(math.log(R) / logT for R in Rs)
            R_exps = [math.log(R) / logT for R in Rs]
            H1_exp = math.log(f1) / logT
            H2_exp = math.log(f2) / logT
            H3_exp = math.log(f3) / logT
            H_exp = math.log(f_max) / logT
            # Dimensionless ratio of f_max to (b*c*h) / (div_bch * c0) where div_bch = r^2 (ISO), r (A), 1 (C)
            r_eff_exp = (3 * L_exp - H_exp) / (2 * math.sqrt(27))
            idx = abs(det3(B_phys))
            idx_exp = math.log(idx) / logT
            # Exact volume-normalized Mahler floor: (b*c*h) / (c0 * (r_div^2 if ISO else ...))
            return idx_exp, L_exp, R_exps, H_exp, H3_exp, r_eff_exp, c0, f1, f2, f3, f_max, H1_exp, H2_exp

        st_iso = analyze_basis(B_iso)
        st_A = analyze_basis(B_A)
        st_C = analyze_basis(B_C)
        # Check if c0 on A has extra rU or rV factors beyond gcd(U,V,Q)
        g0 = gcd(U, V, Q)
        c0_A = st_A[6]
        if gcd(c0_A, rU) > gcd(g0, rU):
            c0_div_rU += 1
        if gcd(c0_A, rV) > gcd(g0, rV):
            c0_div_rV += 1
        if c0_A > (st_iso[6]):
            c0_extra += 1

        # Compare r_eff_A vs r_eff_iso and check dimensionless height ratios f3 / (bch / (r^2 c0)) etc.
        bch = b * c * h
        iso_h3_rat = st_iso[9] / (bch / (r * r * st_iso[6]))
        a_h3_rat = st_A[9] / (bch / st_A[6])
        a_hm_rat = st_A[10] / (bch / st_A[6])
        c_h3_rat = st_C[9] / (bch / st_C[6])
        iso_stats.append((prod_p, st_iso[0] / prod_p, st_iso[1], st_iso[3], st_iso[5], prod_p + 2 * st_iso[5], iso_h3_rat))
        aniso_forms_stats.append((prod_p, st_A[0] / prod_p, st_A[1], st_A[3], st_A[5], st_A[0] / 2.0 + 2 * st_A[5], st_A[2], a_h3_rat, a_hm_rat, st_A[11], st_A[12], st_A[4]))
        aniso_stats.append((prod_p, st_C[0] / prod_p, st_C[1], st_C[3], st_C[5], st_C[0] + 2 * st_C[5], c_h3_rat))
        if 0.26 <= pU <= 1.0 and 0.26 <= pV <= 1.0 and 1.0 <= prod_p <= 1.26:
            sliver_stats.append((pU, pV, prod_p, st_iso, st_A, st_C))
        tested += 1

    print(f"\n  [{label}] tested={tested} (in sliver [0.26,1]^2, prod in [1,1.26]: {in_sliver})", flush=True)
    if not tested:
        return

    def avg(xs):
        return sum(xs) / len(xs)

    print(f"    (B) ISO r=rU*rV (Thm 1):   avg idx/p={avg([x[1] for x in iso_stats]):.3f}, "
          f"L+4p={avg([x[2]+4*x[0] for x in iso_stats]):.3f}, H+2p={avg([x[3]+2*x[0] for x in iso_stats]):.3f}, "
          f"f3/[bch/(r^2 c0)]={avg([x[6] for x in iso_stats]):.3f}, r_eff={avg([x[4] for x in iso_stats]):.3f}, p+2r={avg([x[5] for x in iso_stats]):.3f}", flush=True)
    print(f"    (A) COUPLED (U+lin,V+lin): avg idx/p={avg([x[1] for x in aniso_forms_stats]):.3f}, "
          f"L+2p={avg([x[2]+2*x[0] for x in aniso_forms_stats]):.3f}, H1={avg([x[9] for x in aniso_forms_stats]):.2f} H2={avg([x[10] for x in aniso_forms_stats]):.2f} H3={avg([x[11] for x in aniso_forms_stats]):.2f}, "
          f"f3/[bch/c0]={avg([x[7] for x in aniso_forms_stats]):.3f}, fmax/[bch/c0]={avg([x[8] for x in aniso_forms_stats]):.3f}, r_eff={avg([x[4] for x in aniso_forms_stats]):.3f}", flush=True)
    print(f"    (C) EDGE-ONLY (U, V):      avg idx/p={avg([x[1] for x in aniso_stats]):.3f}, "
          f"L+p={avg([x[2]+x[0] for x in aniso_stats]):.3f}, H={avg([x[3] for x in aniso_stats]):.3f}, "
          f"f3/[bch/c0]={avg([x[6] for x in aniso_stats]):.3f}, r_eff={avg([x[4] for x in aniso_stats]):.3f}", flush=True)
    print(f"    content(F_A) extra vs g0: rU={c0_div_rU}/{tested}, rV={c0_div_rV}/{tested}, c0_A>c0_iso={c0_extra}/{tested}", flush=True)
    if sliver_stats:
        print(f"    Sample sliver tuples (first 5):")
        for (pU, pV, pp, si, sA, sC) in sliver_stats[:5]:
            print(f"      pU={pU:.3f}, pV={pV:.3f}, p={pp:.3f} | "
                  f"ISO: L={si[1]:.2f} H={si[3]:.2f} r={si[5]:.3f} R={[round(x,2) for x in si[2]]} | "
                  f"A: idx={sA[0]:.2f} L={sA[1]:.2f} H={sA[3]:.2f} r={sA[5]:.3f} R={[round(x,2) for x in sA[2]]}")
    # Also check: in (A), since idx_A = rU^2 * rV^2, DOES H_A = 16 - p or 16 - 0?
    # Note: the determinant of physical shifts is idx_A = r^2, so R1*R2*R3 = T^16 / r^2,
    # and F(z) has cubic term det(R_int)*R1*R2*R3 = T^16, divided by c0_A!
    # So (3L - H) / (2*sqrt(27)) = (3*(16-2p) - (16 - log_T c0_A)) / (2*sqrt(27)) = (32 - 6p)/(2*sqrt(27))!
    # WAIT! Compare to ISO (3*(16-4p) - (16-2p)) / (2*sqrt(27)) = (32 - 10p)/(2*sqrt(27))!
    # Wait: why did (A) NOT enforce r | dx? Because if rU | (U, lam*b+mu*c), (A) ONLY enforced 2 congruences mod rU
    # instead of 3! If we check the residue count of (A) vs (B), (A) has O(rU*rV) classes vs O(1) for (B),
    # wait: actually (A) HAS O(1) classes! Let's check exact residue count! (In (A), 2 congs mod rU in 3 vars
    # leaves 1 free var mod rU => rU classes? No, the 2 congs fix (b, c, h) mod rU up to 1 parameter,
    # Wait: U=0, lam*b+mu*c=0, AND hQ-N=0 mod rU are 3 equations in 3 variables => O(1) residue classes mod rU!)


def probe_part_b_gram_and_order(csv_path: Path):
    """Test 2-vector / 3-vertex O = Z[omega] norm distribution on c3_1e14.csv tuples."""
    tuples = []
    with csv_path.open("r", newline="") as f:
        for row in csv.DictReader(f):
            tuples.append((int(row["a"]), int(row["b"]), int(row["c"]),
                           int(row["m"]), int(row["k"]), int(row["h"])))

    # Filter to reasonably balanced tuples too (check all AND those with a >= 100)
    lam1_over_a = []     # log(lam1) / log(a)  (ref: 1/3 = 0.3333, 1/2 = 0.5000)
    lam2_over_a = []
    lam12_over_a = []    # (lam1 * lam2) / a
    q1_exps_a = []       # log(q1) / log(a)  (at T^35: q ~ T^7 = a^{7/4}, thresh T^{17/3} = a^{17/12} = 1.417)
    q1_exps_T = []       # log_T(q1) using T = (a*b*c*m)^{1/21}? Better: T_eff = (b*c*h)^{1/16}
    lam1_exps_T = []
    lam2_exps_T = []
    # O-norm distributions for u1 (shortest) and u2 (2nd)
    n_bc_1, n_V_1, n_U_1 = [], [], []
    n_bc_2, n_V_2, n_U_2 = [], [], []
    # Ratios in the intermediate regime lambda_1 in (a^{1/3}, a^{1/2})
    mid_tuples = []
    # Check 2D determinant lift excess height on (u1, u2) for mid_tuples
    mid_x12_ratios = []
    mid_w_ratios = []

    count_a100 = 0
    count_mid = 0
    count_small = 0
    # Track exact distribution of gcd(y1, z1) and gcd(x1, y1, z1)
    g_yz_gt1 = 0

    for (a, b, c, m, k, h) in tuples:
        if a < 10:
            continue
        p0 = a * m + 1
        D = m * m + k
        Delta = 3 * m * m + 4 * k
        U = h * b - p0
        V = h * c - p0
        e_bc = (m * b * c + b + c) // a
        inv_c = pow(c, -1, a)
        r0 = (-b * inv_c) % a
        u1, u2 = gauss_reduce_2d((0, a), (1, r0))
        l1 = math.sqrt(u1[0] * u1[0] + u1[1] * u1[1])
        l2 = math.sqrt(u2[0] * u2[0] + u2[1] * u2[1])
        assert abs(u1[0] * u2[1] - u1[1] * u2[0]) == a

        def q_eval(vec):
            y, z = vec[0], vec[1]
            val = V * z * z + (m * a + 2) * y * z + U * y * y
            assert val % (a * a) == 0
            return val // (a * a)

        q1 = q_eval(u1)
        q2 = q_eval(u2)
        # Note q_min <= q1; also compute true quadratic-form min via Gauss reduction on (q1, B_q, q2)
        B_q = q_eval([u1[0] + u2[0], u1[1] + u2[1]]) - q1 - q2
        assert 4 * q1 * q2 - B_q * B_q == Delta

        # Compute exact O-vertices for u1 and u2
        def vertex(vec, q):
            y, z = vec[0], vec[1]
            x = -(b * y + c * z) // a
            wb = (V * z + p0 * y) // a
            wc = (-U * y - z) // a
            wa = -(b * wb + c * wc) // a
            nA = wa * wa - m * wa * x + D * x * x
            nB = wb * wb - m * wb * y + D * y * y
            nC = wc * wc - m * wc * z + D * z * z
            assert nA == q * e_bc and nB == q * V and nC == q * U
            return x, y, z, wa, wb, wc, nA, nB, nC

        v1 = vertex(u1, q1)
        v2 = vertex(u2, q2)

        T_eff = (b * c * h) ** (1.0 / 16.0)
        la = math.log(a)
        lT = math.log(T_eff)
        r_l1 = math.log(l1) / la
        r_l2 = math.log(l2) / la
        lam1_over_a.append(r_l1)
        lam2_over_a.append(r_l2)
        lam12_over_a.append((l1 * l2) / a)
        q1_exps_a.append(math.log(q1) / la)
        q1_exps_T.append(math.log(q1) / lT)
        lam1_exps_T.append(math.log(l1) / lT)
        lam2_exps_T.append(math.log(l2) / lT)
        if gcd(abs(u1[0]), abs(u1[1])) > 1:
            g_yz_gt1 += 1

        # Normalize O-norms relative to Delta^{1/2} * T_eff^3 (actually compare log_T(N) vs log_T(q*U) = 7+11=18)
        n_bc_1.append(math.log(v1[6]) / lT)
        n_V_1.append(math.log(v1[7]) / lT)
        n_U_1.append(math.log(v1[8]) / lT)
        n_bc_2.append(math.log(v2[6]) / lT)
        n_V_2.append(math.log(v2[7]) / lT)
        n_U_2.append(math.log(v2[8]) / lT)

        if a >= 100:
            count_a100 += 1
            if r_l1 <= 1.0 / 3.0:
                count_small += 1
            elif r_l1 < 0.5:
                count_mid += 1
                # Also measure excess height indicators:
                # 1) q1 * q2 / Delta (should be O(1) by Hadamard, ~1.0-1.33)
                # 2) ratio |x1| / (l1 * c / a) and |w_b1| / sqrt(q1 * V)
                # 3) height of the bilinear cross-relation w1 x x2 - w2 x x1 vs q1, q2
                w_scale_b = math.sqrt(v1[7])
                w_scale_c = math.sqrt(v1[8])
                # Note |wa - m*x/2| <= sqrt(nA), |x| <= sqrt(nA / (Delta/4))!
                # Check if |wa|, |wb|, |wc| are ever unusually small relative to sqrt(N)
                mid_w_ratios.append(max(abs(v1[3]), 1) / math.sqrt(v1[6]))
                mid_x12_ratios.append((q1 * q2) / Delta)
                if len(mid_tuples) < 5:
                    mid_tuples.append((a, b, c, m, k, h, r_l1, r_l2, q1, q2, Delta, v1, v2))

    def pct(xs, q):
        s = sorted(xs)
        return s[min(len(s) - 1, int(q * len(s)))]

    print(f"\n  [c3_1e14.csv, a>=10: n={len(lam1_over_a)}; a>=100: n={count_a100}, l1<=a^(1/3): {count_small}, mid (a^(1/3),a^(1/2)): {count_mid}]")
    print(f"    gcd(y1, z1) > 1: {g_yz_gt1}/{len(lam1_over_a)} ({100.0*g_yz_gt1/len(lam1_over_a):.2f}%)")
    print(f"    log_a(lambda_1): min={min(lam1_over_a):.3f}, p10={pct(lam1_over_a,0.1):.3f}, med={pct(lam1_over_a,0.5):.3f}, p90={pct(lam1_over_a,0.9):.3f}, max={max(lam1_over_a):.3f}  (ref 1/3=0.333, 1/2=0.500)")
    print(f"    log_a(lambda_2): min={min(lam2_over_a):.3f}, p10={pct(lam2_over_a,0.1):.3f}, med={pct(lam2_over_a,0.5):.3f}, p90={pct(lam2_over_a,0.9):.3f}, max={max(lam2_over_a):.3f}")
    print(f"    (lam1*lam2)/a:   min={min(lam12_over_a):.3f}, med={pct(lam12_over_a,0.5):.3f}, max={max(lam12_over_a):.3f} (Minkowski [1, 2/sqrt(3)=1.155])")
    print(f"    log_T(lambda_1): p10={pct(lam1_exps_T,0.1):.3f}, med={pct(lam1_exps_T,0.5):.3f}, max={max(lam1_exps_T):.3f}  (T^35 ref: 4/3=1.333, 2.000)")
    print(f"    log_T(q_1):      p10={pct(q1_exps_T,0.1):.3f}, med={pct(q1_exps_T,0.5):.3f}, max={max(q1_exps_T):.3f}  (T^35 ref: 17/3=5.667, 7.000)")
    print(f"    log_a(q_1):      p10={pct(q1_exps_a,0.1):.3f}, med={pct(q1_exps_a,0.5):.3f}, max={max(q1_exps_a):.3f}  (ref 17/12=1.417, 7/4=1.750)")
    print(f"    3-vertex O-norm log_T(N) for u1: bc={pct(n_bc_1,0.5):.2f} (p10={pct(n_bc_1,0.1):.2f}), "
          f"V={pct(n_V_1,0.5):.2f} (p10={pct(n_V_1,0.1):.2f}), U={pct(n_U_1,0.5):.2f} (p10={pct(n_U_1,0.1):.2f})")
    print(f"    3-vertex O-norm log_T(N) for u2: bc={pct(n_bc_2,0.5):.2f}, V={pct(n_V_2,0.5):.2f}, U={pct(n_U_2,0.5):.2f}")
    if mid_x12_ratios:
        print(f"    Mid regime (a^(1/3) < l1 < a^(1/2), a>=100): q1*q2/Delta med={pct(mid_x12_ratios,0.5):.4f}, max={max(mid_x12_ratios):.4f}; "
              f"|wa|/sqrt(N_bc) p10={pct(mid_w_ratios,0.1):.3f}, med={pct(mid_w_ratios,0.5):.3f}, max={max(mid_w_ratios):.3f}")
    # Also test exact 2-vector box-scaled determinant geometry for u1, u2 on mid_tuples:
    # From (y1,z1,y2,z2) with y1*z2 - y2*z1 = +-a, we have:
    #   b = sgn*(x2*z1 - x1*z2), c = sgn*(y1*x2 - y2*x1),
    #   U = (wa1*...)? Better: q1*U = N(wc1 - z1*w) and q2*U = N(wc2 - z2*w) with
    #   (wc1 - z1*w)*conj(wb1 - y1*w) = q1*(p0 - a*w) or -q1*(1 + a*w)
    #   Check exact identity (wc1*y2 - wc2*y1) or determinant of [x1,y1,z1; x2,y2,z2] = (q1*...)?
    #   Let's check |wc1*z2 - wc2*z1| / a and |wb1*y2 - wb2*y1| / a (the Hodge/cross pairing of w1, w2!)
    for tup in mid_tuples[:3]:
        a, b, c, m, k, h, rl1, rl2, q1, q2, Delta, v1, v2 = tup
        x1, y1, z1, wa1, wb1, wc1, nA1, nB1, nC1 = v1
        x2, y2, z2, wa2, wb2, wc2, nA2, nB2, nC2 = v2
        # Notice q1*q2 = (B_q^2 + Delta) / 4! Check exact Gram determinant & cross product of w1, u2:
        # q12 = [W u1, u2] = wa1*x2... no, [u1, u2] = y1*z2 - y2*z1 = +-a (since det = +-a)!
        sgn_det = (y1 * z2 - y2 * z1) // a
        # Check b, c recovery: b*y1 + c*z1 = -a*x1, b*y2 + c*z2 = -a*x2
        assert b == sgn_det * (x2 * z1 - x1 * z2) and c == sgn_det * (y2 * x1 - y1 * x2)
        # Check (wa1, wb1, wc1) dot (x2, y2, z2)? Actually compute B_q via symplectic form:
        # w_b1 * z2 - w_c1 * y2 = ?
        p_12 = wb1 * z2 - wc1 * y2
        p_21 = wb2 * z1 - wc2 * y1
        print(f"      mid ({a},{b},{c},m={m},k={k}): log_a(l1)={rl1:.3f}, log_a(l2)={rl2:.3f}, "
              f"q1/q2={q1/q2:.3f}, |p12|={abs(p_12)} (a*q1={a*q1}), |p21|={abs(p_21)} (a*q2={a*q2}), "
              f"wb1*z2-wb2*z1={wb1*z2-wb2*z1}")


def main():
    t0 = time.time()
    print("=" * 80)
    print("TRACK B R4 PROBE (a): Coupled (r_U, r_V)-lift Lattice Geometry")
    print("=" * 80)
    csv_path = Path(__file__).resolve().parents[2] / "empirical" / "c3_1e14.csv"
    carm = []
    with csv_path.open("r", newline="") as f:
        for row in csv.DictReader(f):
            carm.append((int(row["a"]), int(row["b"]), int(row["c"]),
                         int(row["m"]), int(row["k"]), int(row["h"])))
    probe_part_a_coupled_uv(carm, "c3_1e14.csv")
    tups23 = enumerate_t35_box(2.3, max_tuples=4000)
    probe_part_a_coupled_uv(tups23, "T^35 box T=2.3")
    tups25 = enumerate_t35_box(2.5, max_tuples=1500)
    probe_part_a_coupled_uv(tups25, "T^35 box T=2.5")

    print("\n" + "=" * 80)
    print("TRACK B R4 PROBE (b): 2-Vector & 3-Vertex O=Z[omega] Norm Distribution")
    print("=" * 80)
    probe_part_b_gram_and_order(csv_path)

    print(f"\nElapsed: {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
