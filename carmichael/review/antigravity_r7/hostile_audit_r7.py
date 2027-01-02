#!/usr/bin/env python3
"""Independent Hostile Audit & Counterexample Script for Round 7 (Tracks A, B, C, D, E).

Zero imports from any author directory; 100% independent re-implementation.
Run via `python -I -B`, exit 0.
"""
from __future__ import annotations

import cmath
import math
import random
from fractions import Fraction as Q
from itertools import combinations
import sympy as sp

assert __debug__


def e_mod(num: int, mod: int) -> complex:
    return cmath.exp(2j * math.pi * ((num % mod) / mod))


def vec(*xs) -> tuple[Q, ...]:
    return tuple(Q(x) for x in xs)


def vdot(a: tuple[Q, ...], b: tuple[Q, ...]) -> Q:
    return sum((x * y for x, y in zip(a, b)), Q(0))


def solve_q(rows: list[tuple[tuple[Q, ...], Q]]) -> tuple[Q, ...] | None:
    n = len(rows)
    M = [list(a) + [b] for a, b in rows]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv_p = Q(1) / M[col][col]
        M[col] = [x * inv_p for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [x - f * y for x, y in zip(M[r], M[col])]
    return tuple(row[-1] for row in M)


def enum_verts(rows: list[tuple[tuple[Q, ...], Q]], d: int) -> list[tuple[Q, ...]]:
    out = set()
    for rs in combinations(rows, d):
        pt = solve_q(list(rs))
        if pt is not None and all(vdot(a, pt) <= b for a, b in rows):
            out.add(pt)
    return sorted(out)


# =============================================================================
# 1. TRACK A HOSTILE AUDIT
# =============================================================================
def audit_track_a() -> dict:
    # 1A. Independent check of C_{p^e}(t; h1, h2) on p=2 (e=1..4), p=3 (e=1..3), p=5 (e=1..2)
    # including p|h1*h2 vanishing at e>=2, p∤t, and exact bound <= c_p * p^e * gcd(p^e, t, h1, h2)
    def C_pe(p: int, e: int, t: int, h1: int, h2: int) -> complex:
        M = p ** e
        units = [x for x in range(1, M) if x % p != 0]
        invs = {x: pow(x, -1, M) for x in units}
        tot = 0j
        for x in units:
            ix = invs[x]
            for y in units:
                tot += e_mod(t * ix * invs[y] + h1 * x + h2 * y, M)
        return tot

    max_ratios = {}
    vanish_max = 0.0
    for p, e, cp in ((2, 1, 2), (2, 2, 2), (2, 3, 2), (2, 4, 2), (3, 1, 3), (3, 2, 9), (3, 3, 9), (5, 1, 3), (5, 2, 3)):
        M = p ** e
        rng = random.Random(100 * p + e)
        triples = (
            [(t, h1, h2) for t in range(M) for h1 in range(M) for h2 in range(M)]
            if M <= 9
            else [(rng.randrange(M), rng.randrange(M), rng.randrange(M)) for _ in range(120)]
            + [(1, p, 1), (1, 1, p), (p, 0, 0), (0, p, 0)]
        )
        mr = 0.0
        for t, h1, h2 in triples:
            val = abs(C_pe(p, e, t, h1, h2))
            g = math.gcd(M, t, h1, h2)
            mr = max(mr, val / (M * g))
            assert val <= cp * M * g + 1e-8
            if e >= 2 and t % p != 0 and (h1 % p == 0 or h2 % p == 0):
                vanish_max = max(vanish_max, val)
                assert val < 1e-9
        max_ratios[f"{p}^{e}"] = round(mr, 5)

    # 1B. Theorem 2(2): Q_{2^e}(t, r) == 0 for ALL e>=2, ALL t, ALL odd r;
    #     AND check counterexample when r is EVEN (confirming odd-r hypothesis is sharp!)
    even_r_nonzero = 0
    for e in (2, 3, 4, 5):
        M = 2 ** e
        for t in range(0, min(M, 8)):
            for r in range(1, min(M, 8), 2):
                Q_val = sum(e_mod(t * pow((y * y) % M, -1, M) + r * y, M) for y in range(1, M, 2))
                assert abs(Q_val) < 1e-10
        # Even r=2, t=0 at e=2: sum_{y=1,3} e_4(2y) = -1 + -1 = -2 != 0!
        Q_even = sum(e_mod(2 * y, M) for y in range(1, M, 2))
        if abs(Q_even) > 1e-6:
            even_r_nonzero += 1
    assert even_r_nonzero > 0

    # 1C. Independent check of Mellin expansion Theorem 2(4) for s = 5, 7, 9, 12, 15
    # Verify K_s(T) = sum_{psi mod s} gamma_s(psi) psi(T) and |gamma_s(psi)| <= sqrt(s)/phi(s)
    mellin_max_err = 0.0
    for s in (5, 7, 9, 12, 15):
        units = [u for u in range(1, s) if math.gcd(u, s) == 1]
        phi_s = len(units)
        # Generate all Dirichlet characters mod s via structure of (Z/sZ)^*
        # Factor s into prime powers
        chars = []
        if s == 5:
            g_gen = 2
            idx = {pow(g_gen, k, 5): k for k in range(4)}
            chars = [{u: cmath.exp(2j * math.pi * a * idx[u] / 4) for u in units} for a in range(4)]
        elif s == 7:
            g_gen = 3
            idx = {pow(g_gen, k, 7): k for k in range(6)}
            chars = [{u: cmath.exp(2j * math.pi * a * idx[u] / 6) for u in units} for a in range(6)]
        elif s == 9:
            g_gen = 2
            idx = {pow(g_gen, k, 9): k for k in range(6)}
            chars = [{u: cmath.exp(2j * math.pi * a * idx[u] / 6) for u in units} for a in range(6)]
        elif s == 12:
            # (Z/12Z)^* = {1, 5, 7, 11} ~= C2 x C2 generated by 5, 7
            chars = []
            for a1 in (0, 1):
                for a2 in (0, 1):
                    chars.append({
                        1: 1.0 + 0j,
                        5: (-1) ** a1 + 0j,
                        7: (-1) ** a2 + 0j,
                        11: (-1) ** (a1 + a2) + 0j,
                    })
        elif s == 15:
            # (Z/15Z)^* ~= (Z/3Z)^* x (Z/5Z)^*
            idx3 = {1: 0, 2: 1}
            idx5 = {pow(2, k, 5): k for k in range(4)}
            for a1 in range(2):
                for a2 in range(4):
                    chars.append({
                        u: cmath.exp(2j * math.pi * (a1 * idx3[u % 3] / 2 + a2 * idx5[u % 5] / 4))
                        for u in units
                    })
        assert len(chars) == phi_s
        gammas = []
        for psi in chars:
            tau1 = sum(psi[u].conjugate() * e_mod(u, s) for u in units)
            tau2 = sum((psi[u].conjugate() ** 2) * e_mod(u, s) for u in units)
            gam = tau1 * tau2 / (math.sqrt(s) * phi_s)
            assert abs(gam) <= math.sqrt(s) / phi_s + 1e-10
            gammas.append((psi, gam))
        for T in units:
            K_direct = sum(e_mod(T * pow((u * u) % s, -1, s) + u, s) for u in units) / math.sqrt(s)
            K_mellin = sum(gam * psi[T] for psi, gam in gammas)
            mellin_max_err = max(mellin_max_err, abs(K_direct - K_mellin))
            if s % 4 == 0:
                assert abs(K_direct) < 1e-10
    assert mellin_max_err < 1e-11

    return {
        "C_pe_max_ratios": max_ratios,
        "vanish_max": vanish_max,
        "even_r_nonzero_cases": even_r_nonzero,
        "mellin_max_err": mellin_max_err,
    }


# =============================================================================
# 2. TRACK B HOSTILE AUDIT
# =============================================================================
def audit_track_b() -> dict:
    # 2A. Independent check of Theorem 1.1 a=1 double-lift except (2,3) and a>=2 uniqueness on 1 <= m < 2q
    dup_a1 = 0
    unique_a1_only_23 = True
    for c in range(3, 55):
        for b in range(2, c):
            if math.gcd(b, c) != 1:
                continue
            q, s = b * c, b + c
            # a = 1: full eq m*(s+q) + (1+s) == 0 mod q
            m0 = (-(1 + s) * pow(s % q, -1, q)) % q
            sols_1 = [m for m in range(1, 2 * q) if (m * (s + q) + 1 + s) % q == 0]
            if (b, c) == (2, 3):
                assert sols_1 == [6]
            else:
                if len(sols_1) != 2:
                    unique_a1_only_23 = False
                dup_a1 += 1
            for a in range(2, b):
                if math.gcd(a, q) != 1:
                    continue
                aq = a * q
                coeff = a * s + q
                sols_a = [m for m in range(1, 2 * q) if (m * coeff + a + s) % aq == 0]
                assert len(sols_a) <= 1
    assert unique_a1_only_23

    # 2B. Independent check of m1 = m2 pairs when C > AB in Theorem 3.1(c) (P_ab bound!)
    # Construct concrete (a, b, m) where TWO distinct c1 < c2 > ab solve the full equation with SAME m!
    m1_eq_m2_found = 0
    for a in range(1, 6):
        for b in range(a + 1, 10):
            if math.gcd(a, b) != 1:
                continue
            for m in range(1, 80):
                N_val = m * a * b + a + b
                # Full eq: k*a*b*c = m*a*b + a + b + c*(m*(a+b)+1) => c | N_val AND a*b | (N_val/c + m*(a+b) + 1)
                cs = []
                for c in range(b + 1, N_val + 1):
                    if N_val % c == 0 and math.gcd(c, a * b) == 1:
                        if (N_val // c + m * (a + b) + 1) % (a * b) == 0:
                            cs.append(c)
                if len(cs) >= 2:
                    for c1, c2 in combinations(cs, 2):
                        assert N_val % c1 == 0 and N_val % c2 == 0
                        if c2 > a * b:
                            m1_eq_m2_found += 1
    assert m1_eq_m2_found > 0

    # 2C. Independent verification of ALL Theorem 2.1 & 3.1 exact dual certificates
    # Variables (x, y, z, w, g) or (x, y, z, w)
    V0 = vec(1, 1, 1, 3)
    B1 = vec(0, 1, 0, 1)
    B2 = vec(1, -1, 0, 2)
    R = vec(Q(1, 6), Q(-1, 2), Q(2, 3), Q(3, 2))
    # 5*V0 - 7*B1 - 6*R = (4, 1, 1, -1) <= 2/3
    lhs_k = tuple(5 * V0[i] - 7 * B1[i] - 6 * R[i] for i in range(4))
    assert lhs_k == vec(4, 1, 1, -1)
    assert 5 * Q(1) - 7 * Q(1, 3) - 6 * Q(1, 3) == Q(2, 3)
    # 6x + w - y <= 19/21 via (16, 5, 24, 30)/7 on (V0, -B1, -R, x-y)
    xy = vec(1, -1, 0, 0)
    lhs_arch1 = tuple((16 * V0[i] - 5 * B1[i] - 24 * R[i] + 30 * xy[i]) / 7 for i in range(4))
    assert lhs_arch1 == vec(6, -1, 0, 1)
    assert (16 - Q(5, 3) - Q(24, 3)) / 7 == Q(19, 21)
    # 3x + z + w <= 16/21 via (19, 23, 18, 5)/7
    lhs_arch2 = tuple((19 * V0[i] - 23 * B1[i] - 18 * R[i] + 5 * xy[i]) / 7 for i in range(4))
    assert lhs_arch2 == vec(3, 0, 1, 1)
    assert (19 - Q(23, 3) - Q(18, 3)) / 7 == Q(16, 21)

    # 2D. Exhaustive check of Barrier B8 local survival density at ell = 2, 3, 5, 7
    for ell in (2, 3, 5, 7):
        tot = 0
        surv = 0
        for a in range(ell):
            for b in range(ell):
                for c in range(ell):
                    if sum(1 for v in (a, b, c) if v == 0) > 1:
                        continue
                    for m in range(ell):
                        rhs = (m * (a * b + a * c + b * c) + a + b + c) % ell
                        for k in range(ell):
                            if (k * a * b * c) % ell == rhs:
                                tot += 1
                                if ((1 + a * m) * (1 + b * m) * (1 + c * m)) % ell != 0:
                                    surv += 1
        assert tot == ell * (ell - 1) ** 2 * (ell + 2)
        assert surv == (ell - 1) * (ell ** 3 - 2 * ell ** 2 + 7 * ell - 7)

    return {
        "a1_double_lift_checked": dup_a1,
        "m1_eq_m2_C_gt_AB_pairs": m1_eq_m2_found,
        "dual_certs": "OK",
        "b8_local_density_ell_2_3_5_7": "OK",
    }


# =============================================================================
# 3. TRACK C HOSTILE AUDIT (CONSTRUCTING GENUINE INTEGRAL POINTS ON G & C1!)
# =============================================================================
def audit_track_c() -> dict:
    # 3A. Construct GENUINE integral points (c, k) satisfying BOTH G(c,k) = 0 AND Q(c) | (aN*k + bN)
    #     with P2(c) = p22*c^2 + ell0*Q(c), deg P1, P0 <= 2, covering q=0, p=2, 2|A0, gcd(p,A0)>1, d>1!
    #     How: pick coprime (a,b), pick ANY genuine point (c_pt, k_pt) with Q(c_pt) | (aN*k_pt + bN),
    #     pick p22, ell0, p, q (with p | p22*q, aN*q + bN*p != 0, p*k_pt != q),
    #     and solve the 2 linear conditions G(c*, k*)=0 and G(c_pt, k_pt)=0 to build a concrete
    #     primitive integral bidegree-(2,2) curve G passing through BOTH (c*, k*) AND (c_pt, k_pt)!
    genuine_pts_verified = 0
    d_gt_1_verified = 0
    q0_verified = 0
    p2_verified = 0

    test_configs = [
        # (a, b, p22, ell0, p, q, label)
        (2, 3, 1, 0, 1, 0, "2|ab, q=0, p=1"),
        (3, 5, 2, 1, 2, 1, "2|A0, p=2, q=1"),
        (3, 4, 7, 1, 7, 2, "p=7=A0, gcd(p,A0)>1"),
        (5, 7, 6, -1, 2, 3, "2|A0, p=2, q=3"),
        (4, 9, 4, 1, 4, 3, "2|a, p=4, q=3"),
    ]

    for a, b, p22, ell0, p_r, q_r, label in test_configs:
        assert math.gcd(a, b) == 1 and math.gcd(p_r, q_r) == 1 and (p22 * q_r) % p_r == 0
        A0 = a + b
        ab = a * b
        aN = ab * ab
        bN = a * a + ab + b * b
        q0 = (p22 * q_r) // p_r
        assert aN * q_r + bN * p_r != 0

        # Find genuine points (c_pt, k_pt) with Q(c_pt) | (aN*k_pt + bN), preferring d = gcd(p*k - q, Q) > 1
        candidates = []
        for c_pt in range(1, 200):
            Qc = A0 * c_pt + ab
            if math.gcd(aN, Qc) != 1:
                continue
            k_min = (-bN * pow(aN, -1, Qc)) % Qc
            for t_step in range(1, 4):
                k_pt = k_min + t_step * Qc
                Lk = p_r * k_pt - q_r
                if Lk == 0:
                    continue
                d_val = math.gcd(abs(Lk), Qc)
                candidates.append((d_val, c_pt, k_pt, Qc, Lk))
        # Sort to test BOTH d=1 and d>1 if available!
        candidates.sort(key=lambda x: -x[0])
        chosen = candidates[:2]
        assert chosen

        for d_val, c_pt, k_pt, Qc, Lk in chosen:
            # Build P1(c) = p12*c^2 + p11*c + p10 and P0(c) = p02*c^2 + p01*c + p00 over Q so that:
            #   (i)  A0^2 P1(c*) = bN*p22 - aN*q0  (= P1_hat)
            #   (ii) A0^2 P0(c*) = -bN*q0          (= P0_hat)
            #   (iii) P2(c_pt)*k_pt^2 + P1(c_pt)*k_pt + P0(c_pt) = 0!
            # Note: adding t_free * Q(c) to P1(c) preserves (i), and adding s_free * Q(c) to P0(c) preserves (ii),
            # while shifting G(c_pt, k_pt) by Q(c_pt)*(t_free*k_pt + s_free)!
            inv_ab2 = pow((ab * ab) % A0, -1, A0)
            inv_nab = pow((-ab) % A0, -1, A0)
            P1_hat = bN * p22 - aN * q0
            p12 = (P1_hat * inv_ab2) % A0 + A0
            r1 = (P1_hat - p12 * ab * ab) // A0
            p11 = (r1 * inv_nab) % A0 + 2 * A0
            p10 = (r1 + p11 * ab) // A0

            P0_hat = -bN * q0
            p02 = (P0_hat * inv_ab2) % A0 + 3 * A0
            r0 = (P0_hat - p02 * ab * ab) // A0
            p01 = (r0 * inv_nab) % A0
            p00 = (r0 + p01 * ab) // A0

            P2c = [ell0 * ab, ell0 * A0, p22]
            P1c = [p10, p11, p12]
            P0c = [p00, p01, p02]

            # Evaluate base G(c_pt, k_pt):
            def eval_p(cs, x):
                return cs[0] + cs[1] * x + cs[2] * x * x

            G0_val = eval_p(P2c, c_pt) * k_pt * k_pt + eval_p(P1c, c_pt) * k_pt + eval_p(P0c, c_pt)
            # Scale G by Qc so we can subtract G0_val * Q(c) from Qc*P0(c) to force G(c_pt, k_pt) == 0!
            # Wait: scaling G by Qc scales p22 -> Qc*p22, preserving q0/p22 = q_r/p_r!
            P2c = [x * Qc for x in P2c]
            P1c = [x * Qc for x in P1c]
            P0c = [x * Qc for x in P0c]
            # Subtract G0_val * Q(c) = G0_val * (ab + A0*c) from P0c:
            P0c[0] -= G0_val * ab
            P0c[1] -= G0_val * A0
            # Divide out exact content of G so G is primitive!
            cont_G = 0
            for coef in P2c + P1c + P0c:
                cont_G = math.gcd(cont_G, abs(coef))
            P2c = [x // cont_G for x in P2c]
            P1c = [x // cont_G for x in P1c]
            P0c = [x // cont_G for x in P0c]

            # Verify G(c_pt, k_pt) == 0 and G(c*, k*) == 0!
            assert eval_p(P2c, c_pt) * k_pt * k_pt + eval_p(P1c, c_pt) * k_pt + eval_p(P0c, c_pt) == 0
            c_star = Q(-ab, A0)
            k_star = Q(-bN, aN)
            assert (
                (P2c[0] + P2c[1] * c_star + P2c[2] * c_star * c_star) * k_star * k_star
                + (P1c[0] + P1c[1] * c_star + P1c[2] * c_star * c_star) * k_star
                + (P0c[0] + P0c[1] * c_star + P0c[2] * c_star * c_star)
                == 0
            )
            # Compute U(c) = p^2 G(c, q/p) / Q(c) = u1*c + v1
            g_qp = [q_r * q_r * P2c[i] + p_r * q_r * P1c[i] + p_r * p_r * P0c[i] for i in range(3)]
            assert g_qp[2] % A0 == 0
            u1 = g_qp[2] // A0
            v1 = (g_qp[1] - u1 * ab) // A0
            assert v1 * ab == g_qp[0] and u1 != 0
            Uc_pt = u1 * c_pt + v1
            if Uc_pt == 0:
                continue

            # Now test Theorem C1's ENTIRE map (c_pt, k_pt) -> (x1, Z') on this genuine integral point!
            assert math.gcd(A0, d_val) == 1 and math.gcd(p_r, d_val) == 1
            Lp = Lk // d_val
            assert Uc_pt % Lp == 0
            Z_val = Uc_pt // Lp
            c0 = (-ab * pow(A0, -1, d_val)) % d_val
            assert (c_pt - c0) % d_val == 0
            x1_val = (c_pt - c0) // d_val
            Q1_0 = (A0 * c0 + ab) // d_val
            assert math.gcd(A0, Q1_0) == 1  # primitivity!
            # Check C1(x1_val, Z_val) == 0 AND sheared C1_sh(x1_val, Z'_val) == 0!
            Q1_pt = A0 * x1_val + Q1_0
            assert Q1_pt * d_val == Qc
            C1_val = Q1_pt * Z_val * Z_val + (2 * q_r * eval_p(P2c, c_pt) + p_r * eval_p(P1c, c_pt)) * Z_val + d_val * Uc_pt * eval_p(P2c, c_pt)
            assert C1_val == 0
            # Check exact inverse recovery of (c_pt, k_pt) from (x1_val, Z_val):
            assert c0 + d_val * x1_val == c_pt
            assert (q_r * Z_val + d_val * Uc_pt) == p_r * Z_val * k_pt
            # Check unimodular shear Z' = Z - lam*x1 - z0 preserves primitivity and exact vanishing!
            xx, zz = sp.symbols("xx zz")
            c_e = c0 + d_val * xx
            P2_e = P2c[0] + P2c[1] * c_e + P2c[2] * c_e ** 2
            P1_e = P1c[0] + P1c[1] * c_e + P1c[2] * c_e ** 2
            U_e = u1 * c_e + v1
            Q1_e = A0 * xx + Q1_0
            C1_poly = sp.expand(Q1_e * zz ** 2 + (2 * q_r * P2_e + p_r * P1_e) * zz + d_val * U_e * P2_e)
            lam1, z0_sh = 11, -7
            C1_sh = sp.expand(C1_poly.subs(zz, zz + lam1 * xx + z0_sh))
            P_sh = sp.Poly(C1_sh, xx, zz, domain="ZZ")
            assert P_sh.total_degree() == 3 and sp.Poly(C1_sh, zz).degree() == 2
            cont_sh = 0
            for cf in P_sh.coeffs():
                cont_sh = math.gcd(cont_sh, abs(int(cf)))
            assert cont_sh == 1
            Zp_val = Z_val - lam1 * x1_val - z0_sh
            assert int(C1_sh.subs({xx: x1_val, zz: Zp_val})) == 0

            genuine_pts_verified += 1
            if d_val > 1:
                d_gt_1_verified += 1
            if q_r == 0:
                q0_verified += 1
            if p_r % 2 == 0 or A0 % 2 == 0:
                p2_verified += 1

    assert genuine_pts_verified >= 8 and d_gt_1_verified >= 2 and q0_verified >= 1 and p2_verified >= 4

    # 3B. Independent check of Track C's 19-vertex P(1/3) vs check_c135_floor_and_divisors.py's 18-vertex leak!
    a_v, b_v, c_v, m_v = vec(1, 0, 0, 0), vec(0, 1, 0, 0), vec(0, 0, 1, 0), vec(0, 0, 0, 1)
    V0 = vec(1, 1, 1, 3)
    B1 = vec(0, 1, 0, 1)
    B2 = vec(1, -1, 0, 2)
    U_v = vec(2, 0, 0, Q(2, 3))
    V_v = vec(1, Q(1, 3), Q(1, 3), Q(2, 3))
    F_v = vec(0, 0, 1, 1)
    E_v = vec(Q(1, 2), Q(-3, 2), 0, Q(5, 2))
    R_v = vec(Q(1, 6), Q(-1, 2), Q(2, 3), Q(3, 2))
    z0 = Q(1, 3)
    base = [
        (vec(-1, 0, 0, 0), Q(0)),
        (vec(1, -1, 0, 0), Q(0)),
        (vec(0, 1, -1, 0), Q(0)),
        (vec(0, 0, 0, -1), Q(0)),
        (V0, Q(1)),
        (tuple(-x for x in B1), -z0),
        (tuple(-x for x in B2), -z0),
    ]
    vs_proper = set()
    for O in (U_v, V_v):
        rows = base + [(tuple(-x for x in O), -z0)]
        for bd, cond in ((F_v, tuple(F_v[i] - E_v[i] for i in range(4))), (R_v, tuple(E_v[i] - F_v[i] for i in range(4)))):
            vs_proper.update(enum_verts(rows + [(tuple(-x for x in bd), -z0), (cond, Q(0))], 4))
    assert len(vs_proper) == 19
    assert vec(Q(1, 6), Q(1, 6), Q(1, 6), Q(1, 6)) not in vs_proper  # excluded because R=11/36 < 1/3!

    return {
        "genuine_integral_pts_verified_on_C1_sh": genuine_pts_verified,
        "d_gt_1_pts": d_gt_1_verified,
        "q0_pts": q0_verified,
        "p2_or_2divA0_pts": p2_verified,
        "P_1_3_proper_verts": len(vs_proper),
    }


# =============================================================================
# 4. TRACK D HOSTILE AUDIT
# =============================================================================
def audit_track_d() -> dict:
    # 4A. Catch D-3: u_x = t*x - g >= 1 AND t - g/x < 3g/y => y < 3*g*x => ty <= tg + tx!
    # Check Vertices 1 and 2 of Track D Lemma 0.2 violate ty <= tg + tx (so those corners are EMPTY)!
    v1 = (Q(1, 12), Q(1, 12), Q(1, 4), Q(5, 12))  # tg+tx = 1/6 < ty = 1/4!
    v2 = (Q(1, 10), Q(1, 10), Q(3, 10), Q(3, 10))  # tg+tx = 1/5 < ty = 3/10!
    assert v1[2] > v1[0] + v1[1] and v2[2] > v2[0] + v2[1]

    # Check all 6 vertices of R_2 satisfy ty <= tg + tx strictly:
    R2_verts = [
        (Q(1, 6), Q(1, 6), Q(1, 6), Q(1, 6)),
        (Q(1, 5), Q(1, 15), Q(2, 15), Q(1, 5)),
        (Q(7, 33), Q(2, 33), Q(5, 33), Q(5, 33)),
        (Q(2, 9), Q(1, 18), Q(1, 9), Q(1, 6)),
        (Q(2, 9), Q(1, 18), Q(5, 36), Q(5, 36)),
        (Q(2, 9), Q(1, 9), Q(1, 9), Q(1, 9)),
    ]
    for v in R2_verts:
        tg, tx, ty, tz = v
        assert ty <= tg + tx
        assert 3 * tg + tx + ty + tz == 1
        # Verify Variant 5A bounds on all 6 vertices of R_2:
        assert tg <= Q(2, 9)
        assert tx + (ty + tz) / 2 <= Q(1, 3)
        assert Q(1, 2) - tg <= Q(1, 3)

    # 4B. Catch D-5: Sharp CCDN/Walsh d^2 curve bound for high-degree components d ~ k_Q on Q_{x, u_x}:
    # At P* = (3/14, 1/14, 1/7, 1/7): D_p = 3/14, log_X k_Q = 3*sqrt(2)/56 ~ 0.07576144
    # With O(d^2) (necessary because a degree-d curve can pass through Omega(d^2) arbitrary points!):
    # D_p + 2*log_X k_Q = 3/14 + 3*sqrt(2)/28 ~ 0.3658086 > 5/14 = 0.3571429!
    D_p_star = Q(3, 14)
    kQ_star = 3 * math.sqrt(2) / 56
    Q_d2_star = float(D_p_star) + 2 * kQ_star
    assert Q_d2_star > 5 / 14  # BREAKS the conditional 5/14 claim unless high-degree components d~k_Q are separately controlled!

    # 4C. Verify Lemma 5.1 reciprocity identity on 2 | xyz (even x, y, or z!)
    recip_d_err = 0.0
    for x, y, z in ((2, 3, 5), (3, 4, 5), (2, 5, 7), (3, 5, 8), (5, 7, 11)):
        m = x * y * z
        g0 = (-(x + y + z) * pow((x * y + x * z + y * z) % m, -1, m)) % m
        lhs = (g0 / m) % 1.0
        rhs = (
            ((z - x) * pow((y * z * z) % (x * x), -1, x * x)) / (x * x)
            + ((z - y) * pow((x * z * z) % (y * y), -1, y * y)) / (y * y)
            - (x + y) / (x * x * y * y * z)
        ) % 1.0
        diff = min(abs(lhs - rhs), 1.0 - abs(lhs - rhs))
        recip_d_err = max(recip_d_err, diff)
    assert recip_d_err < 1e-12

    return {
        "empty_P_vertices_caught": 2,
        "Q_d2_at_Pstar_breaks_5_14": round(Q_d2_star, 6),
        "lemma_5_1_even_xyz_err": recip_d_err,
    }


# =============================================================================
# 5. TRACK E HOSTILE AUDIT
# =============================================================================
def audit_track_e() -> dict:
    # 5A. Exact symbolic verification of Theorem E1 & E6 (Delta D_0)
    th, delta = sp.symbols("th delta", positive=True)
    # At v0 = (1/7, 1/7, 1/7, 4/21), J = 1/3, D0 = 4/7:
    cx = (th ** 2 + th + sp.Rational(1, 3)) / 2
    cA = (th + sp.Rational(1, 3)) / 2
    cJ = (th + sp.Rational(2, 3)) / 2
    u0 = sp.simplify((cA * sp.Rational(4, 7) - cJ * sp.Rational(1, 3)) / cx)
    du0 = sp.diff(u0, th)
    th_v0 = [r for r in sp.solve(du0, th) if r.is_positive][0]
    Bsurf_v0 = sp.simplify(sp.Rational(3, 7) - u0.subs(th, th_v0))
    assert sp.simplify(Bsurf_v0 - (sp.Rational(4, 3) - 2 * sp.sqrt(109) / 21)) == 0

    # Along v(z) = (1/7 - 3*delta, 1/7, 1/7, 4/21 + delta):
    # a+b+c = 3/7 - 3*delta; u_req = a+b+c - (1/3 + delta) = 2/21 - 4*delta
    # K = 1/21 + 4*delta; J = 2a + b - c + K = 2/7 - 6*delta + 1/21 + 4*delta = 1/3 - 2*delta
    # D0 = 2a + 2b = 4/7 - 6*delta
    u_req = sp.Rational(2, 21) - 4 * delta
    J_d = sp.Rational(1, 3) - 2 * delta
    D0_d = sp.Rational(4, 7) - 6 * delta
    E_d = sp.expand(6 * (cx * u_req + cJ * J_d - cA * D0_d))
    # E_d is quadratic in th; tangent to 0 iff discriminant in th == 0!
    poly_th = sp.Poly(E_d, th)
    disc_d = sp.factor(poly_th.discriminant())
    roots_d = [r for r in sp.solve(disc_d, delta) if r.evalf() > 0 and r.evalf() < 0.01]
    assert len(roots_d) == 1
    d_surf = sp.simplify(roots_d[0])
    assert sp.simplify(d_surf - (10 - 3 * sp.sqrt(10)) / 168) == 0
    assert sp.simplify(sp.Rational(1, 3) + d_surf - (22 - sp.sqrt(10)) / 56) == 0

    # Delta D0_min at v0, u = 2/21:
    dD_expr = sp.simplify((cx * sp.Rational(2, 21) + cJ * sp.Rational(1, 3) - cA * sp.Rational(4, 7)) / cA)
    th_dD = [r for r in sp.solve(sp.diff(dD_expr, th), th) if r.is_positive][0]
    dD_min = sp.simplify(dD_expr.subs(th, th_dD))
    assert sp.simplify(dD_min - (2 * sp.sqrt(46) - 13) / 63) == 0

    # 5B. Hostile adversarial test of Theorem E2 (discontinuous, non-monotone h(t) >= t AND h(t) < t!)
    u_val, J_val, D0_val = 2 / 21, 1 / 3, 4 / 7
    th_opt = (D0_val - u_val - J_val) / (2 * u_val)  # 3/4
    E_q1 = 5 / 1008  # exact E_{q=1}(3/4, 2/21)
    N = 120
    dt = 1.0 / N
    ts = [(i + 0.5) * dt for i in range(N)]

    def eval_F_discrete(hs: list[float]) -> float:
        cx_h = 0.5 * sum(h * h for h in hs) * dt
        cJ_h = sum(t * h for t, h in zip(ts, hs)) * dt
        cA_h = 0.0
        for i in range(N):
            for j in range(i + 1, N):
                v = min(hs[i], hs[j] - (ts[j] - ts[i]))
                if v > 0:
                    cA_h += v
        cA_h *= dt * dt
        return u_val * cx_h + J_val * cJ_h - D0_val * cA_h

    # Test rough non-monotone / discontinuous h(t) >= t (exact SOS lower bound must hold!)
    rng = random.Random(777)
    min_sos_margin = 1e9
    for trial in range(15):
        hs = [t + rng.uniform(0.0, 2.5) * (1 if i % 3 else 0.1) for i, t in enumerate(ts)]
        F_h = eval_F_discrete(hs)
        sos = 0.5 * u_val * sum((h - (th_opt + t)) ** 2 for h, t in zip(hs, ts)) * dt
        margin = F_h - (E_q1 + sos)
        min_sos_margin = min(min_sos_margin, margin)
        assert margin >= -2e-4, f"SOS violation at trial {trial}: {margin}"

    # Also test rough h(t) dipping BELOW t (check if any beats E_q1 = 5/1008!)
    min_below_t = 1e9
    for trial in range(25):
        hs = [max(0.0, th_opt + t - rng.uniform(0.0, 1.2) * (t ** 2)) for t in ts]
        min_below_t = min(min_below_t, eval_F_discrete(hs))
    assert min_below_t >= E_q1 - 2e-4

    return {
        "Bsurf_v0_exact": str(Bsurf_v0),
        "z_surf_exact": str(sp.simplify(sp.Rational(1, 3) + d_surf)),
        "dD_min_exact": str(dD_min),
        "E2_rough_h_ge_t_min_sos_margin": round(min_sos_margin, 6),
        "E2_rough_h_lt_t_min_F": round(min_below_t, 6),
        "E_q1_exact": round(E_q1, 6),
    }


def main() -> None:
    print("=== ROUND 7 TRACK F INDEPENDENT HOSTILE AUDIT & COUNTEREXAMPLE SUITE ===")
    print("[Track A]", audit_track_a())
    print("[Track B]", audit_track_b())
    print("[Track C]", audit_track_c())
    print("[Track D]", audit_track_d())
    print("[Track E]", audit_track_e())
    print("ALL INDEPENDENT HOSTILE AUDIT CHECKS COMPLETED (exit 0).")


if __name__ == "__main__":
    main()
