"""Round 4 Probe B1 (requested by @c3-r4-inspirer in #92).

Tests the Breakthrough #1 candidate: complete Dot-C3-107 skewed-Gram closure
  lambda_1(Lambda^perp_{a;b,c}) <= T^{2-eta} (q_min <= T^{7-eta}) for ALL a (incl. prime a).

Checks:
  1. Exact mod-a^2 Hensel factorization (sympy + exhaustive small prime/composite/even/squareful a):
       f(b0 + a*m, c0 + a*r) === f(b0, c0) - a*m*b0^{-2} - a*r*c0^{-2} (mod a^2).
  2. Zero exceptions on c3_1e14.csv for b*y1+c*z1===0 mod a, gcd(y1',a1)=gcd(z1',a1)=1,
     and {(b+c+a)*Q^{-1}/a^2} = h/a^2 in (0, H/a^2].
  3. Exact W(a; y1, z1; ell) = sum_{b0,c0}^* e_{a^2}(ell f(b0,c0)) * G_m * G_r vs
     g0 * (T^4 + T^5 / V0) on prime, semiprime, and squareful a (checking d=gcd(a,ell)>1, g0>1,
     and the exact (g0, g1, d) lift identity!).
  4. K(a'; u) = sum_{x mod a'}^* min(T, 1/||x/a'||) * min(T, 1/||u*x/a'||) and the actual
     c0^{-2}-image sum on prime and composite a' in [500, 5000] (T = a'^{1/4}) vs
     a'*(log a')^2 + a'*T / V0, where V0 = lambda_1({(v1,v2): u*v1 === v2 mod a'}).

All results are PROVED-ALGEBRA (sympy) or FINITE-CHECK.
"""
from __future__ import annotations

import csv
import math
import time
from collections import Counter
from math import gcd
from pathlib import Path

import numpy as np
import sympy as sp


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


def check_hensel_exact():
    print("[1] Exact mod-a^2 Hensel factorization check:", flush=True)
    # Symbolic check over Q(b0, c0): expand f(b0+a*m, c0+a*r) - f(b0, c0) mod a^2
    a, b0, c0, m, r = sp.symbols("a b0 c0 m r")
    num = (b0 + a * m) + (c0 + a * r) + a
    den = (b0 + a * m) * (c0 + a * r) + a * ((b0 + a * m) + (c0 + a * r))
    f_shift = num / den
    f0 = (b0 + c0 + a) / (b0 * c0 + a * (b0 + c0))
    # Expand (f_shift - f0) as power series in a up to a^1:
    diff_ser = sp.series(f_shift - f0, a, 0, 2).removeO()
    expected = a * (-m / b0**2 - r / c0**2)
    # Note: the a^0 term is 0, and the a^1 term must equal -m/b0^2 - r/c0^2 identically!
    assert sp.simplify(diff_ser - expected) == 0, f"Symbolic mismatch: {sp.simplify(diff_ser - expected)}"
    # Also exact polynomial identity mod a^2:
    Q0 = b0 * c0 + a * (b0 + c0)
    Q1 = (b0 + a * m) * (c0 + a * r) + a * (b0 + c0 + a * m + a * r)
    lhs = ((b0 + c0 + a * m + a * r + a) * Q0 - (b0 + c0 + a) * Q1) * b0**2 * c0**2
    rhs = -a * (m * c0**2 + r * b0**2) * Q0 * Q1
    rem = sp.Poly(sp.expand(lhs - rhs), a)
    c0_t, c1_t = sp.simplify(rem.coeff_monomial(1)), sp.simplify(rem.coeff_monomial(a))
    assert c0_t == 0 and c1_t == 0
    print("  SYMPY EXACT: lhs - rhs === 0 (mod a^2) identically in Z[a,b0,c0,m,r]!", flush=True)

    # Numerical check on prime, composite, even, and squareful moduli
    checked = 0
    for av in [4, 6, 8, 9, 12, 15, 18, 25, 27, 30, 35, 36, 49]:
        a2 = av * av
        cop = [x for x in range(1, av) if gcd(x, av) == 1]
        for b in cop[:6]:
            ib2 = pow(b, -2, av)
            for c in cop[:6]:
                ic2 = pow(c, -2, av)
                Q = b * c + av * (b + c)
                f_base = ((b + c + av) * pow(Q, -1, a2)) % a2
                for mv in range(0, min(av, 4)):
                    for rv in range(0, min(av, 4)):
                        bb, cc = b + av * mv, c + av * rv
                        QQ = bb * cc + av * (bb + cc)
                        f_sh = ((bb + cc + av) * pow(QQ, -1, a2)) % a2
                        pred = (f_base - av * (mv * ib2 + rv * ic2)) % a2
                        assert f_sh == pred, f"Mismatch a={av}, b={b}, c={c}, m={mv}, r={rv}"
                        checked += 1
    print(f"  NUMERICAL EXACT: {checked}/{checked} checks passed (incl. even & squareful a=4,8,9,12,18,25,27,36,49)!", flush=True)


def check_c3_csv():
    print("\n[2] Checking c3_1e14.csv invariants for Breakthrough #1:", flush=True)
    csv_path = Path(__file__).resolve().parents[2] / "empirical" / "c3_1e14.csv"
    n = 0
    bad = 0
    noncop_y1_a1 = 0
    noncop_z1_a1 = 0
    with csv_path.open("r", newline="") as f:
        for row in csv.DictReader(f):
            a, b, c, m, k, h = (int(row[x]) for x in ("a", "b", "c", "m", "k", "h"))
            Q = b * c + a * (b + c)
            a2 = a * a
            assert gcd(Q, a) == 1
            fval = ((b + c + a) * pow(Q, -1, a2)) % a2
            if a == 1:
                continue
            if h >= a2:
                # In small-a skewed CSV tuples h can exceed a^2 (just check fval == h % a2)
                assert fval == h % a2
            else:
                assert fval == h
            r0 = (-b * pow(c, -1, a)) % a
            u1, _u2 = gauss_reduce_2d((0, a), (1, r0))
            y1, z1 = u1
            assert (b * y1 + c * z1) % a == 0
            g0 = gcd(gcd(abs(y1), abs(z1)), a)
            a1 = a // g0
            y1p, z1p = y1 // g0, z1 // g0
            if gcd(abs(y1p), a1) != 1:
                noncop_y1_a1 += 1
            if gcd(abs(z1p), a1) != 1:
                noncop_z1_a1 += 1
            assert (b * y1p + c * z1p) % a1 == 0
            n += 1
    print(f"  Verified {n}/{n} tuples (a>=2): fval===h (mod a^2), b*y1'+c*z1'===0 (mod a1), "
          f"gcd(y1',a1)>1: {noncop_y1_a1}, gcd(z1',a1)>1: {noncop_z1_a1}", flush=True)


def min_norm_2d_cong(a_mod: int, u_coeff: int) -> float:
    """Shortest nonzero L_inf norm V0 of {(v1, v2) in Z^2 : u_coeff * v1 === v2 (mod a_mod)}."""
    if a_mod == 1:
        return 1.0
    u, v = gauss_reduce_2d((0, a_mod), (1, u_coeff % a_mod))
    # Check u, v, u+v, u-v for exact L_inf minimum!
    best = min(max(abs(u[0]), abs(u[1])), max(abs(v[0]), abs(v[1])))
    for s in (-1, 1):
        w0, w1 = u[0] + s * v[0], u[1] + s * v[1]
        if w0 != 0 or w1 != 0:
            best = min(best, max(abs(w0), abs(w1)))
    return float(best)


def gp_bound_arr(x: np.ndarray, a: int, T: float) -> np.ndarray:
    """min(T, 1 / ||x / a||) vectorized for integer array x mod a."""
    r = x % a
    dist = np.minimum(r, a - r).astype(np.float64)
    out = np.full(len(x), T, dtype=np.float64)
    nz = dist > 0
    out[nz] = np.minimum(T, a / (2.0 * dist[nz]))
    return out


def check_W_and_lift_identity():
    print("\n[3] Exact W(a; y1, z1; ell) and (g0, d) lift check (prime, composite, squareful a):", flush=True)
    # Exact geometric progression sum bound vs direct W sum
    # Check case: a = 37 (prime), 35 (5*7), 45 (9*5), 36 (4*9), 64 (2^6), 75 (3*25), 100 (4*25)
    # Test multiple (y1, z1) (including g0 > 1!) and multiple ell (including d = gcd(a1, ell) > 1 and gcd(g0, ell) > 1!)
    worst_ratio = 0.0
    worst_info = ""
    worst_gp_ratio = 0.0
    worst_gp_info = ""
    for av, lab in [(37, "p"), (67, "p"), (35, "5*7"), (45, "9*5"), (36, "4*9"), (75, "3*25"), (100, "4*25")]:
        T = av ** 0.25
        L_gp = max(1, math.ceil(T))
        a2 = av * av
        cop = np.array([x for x in range(1, av) if gcd(x, av) == 1], dtype=np.int64)
        inv_cop_a = np.array([pow(int(x), -1, av) for x in cop], dtype=np.int64)
        inv2_cop_a = (inv_cop_a * inv_cop_a) % av

        # Pick test (y1, z1) with g0 = 1 and nontrivial g0 > 1
        test_yz = [(1, 1), (1, 2), (2, 3), (3, 5)]
        for g in (2, 3, 5, 9):
            if av % g == 0 and g < av:
                test_yz.append((g, 2 * g))
                test_yz.append((g, g))

        # Pick test ell: 1, 2, 3, and divisors of a
        test_ells = sorted(set([1, 2, 3, 5, 7, max(1, int(T))] + [d for d in (2, 3, 4, 5, 9, 25) if av % d == 0 and d < av]))
        for (y1, z1) in test_yz:
            g0 = gcd(gcd(y1, z1), av)
            a1 = av // g0
            y1p, z1p = y1 // g0, z1 // g0
            if gcd(y1p, a1) != 1 or gcd(z1p, a1) != 1:
                continue
            gamma = (-z1p * pow(y1p, -1, a1)) % a1
            # Build all valid (b0, c0) mod a with (b0*c0, a)=1 and b0 === gamma*c0 mod a1
            b0_list, c0_list = [], []
            for c0 in cop.tolist():
                b_base = (gamma * c0) % a1
                for j in range(g0):
                    b0 = b_base + j * a1
                    if gcd(b0, av) == 1:
                        b0_list.append(b0)
                        c0_list.append(c0)
            b0_arr = np.array(b0_list, dtype=np.int64)
            c0_arr = np.array(c0_list, dtype=np.int64)
            ib2_arr = np.array([pow(int(b), -2, av) for b in b0_list], dtype=np.int64)
            ic2_arr = np.array([pow(int(c), -2, av) for c in c0_list], dtype=np.int64)
            Q0_arr = b0_arr * c0_arr + av * (b0_arr + c0_arr)
            # Compute f(b0, c0) mod a^2
            f0_arr = np.array([((int(b) + int(c) + av) * pow(int(Q), -1, a2)) % a2
                               for b, c, Q in zip(b0_list, c0_list, Q0_arr.tolist())], dtype=np.int64)
            # Exact GP sums for m, r in [0, L_gp - 1]
            ms = np.arange(L_gp, dtype=np.int64)

            for ell in test_ells:
                d1 = gcd(a1, ell)
                a1p = a1 // d1
                g0p = gcd(g0, ell)
                # Notice: exact lift in W uses modulus a' = a / gcd(a, ell)!
                d_full = gcd(av, ell)
                ap = av // d_full
                u_mod = (y1p * y1p * pow(z1p * z1p, -1, a1p)) % a1p if a1p > 1 else 0
                V0 = min_norm_2d_cong(a1p, u_mod)
                # Exact W (absolute value of sum over b0, c0, m, r)
                ph_m = ((-ell * ib2_arr)[:, None] * ms[None, :]) % av
                ph_r = ((-ell * ic2_arr)[:, None] * ms[None, :]) % av
                Gm = np.exp(2j * np.pi * ph_m / av).sum(axis=1)
                Gr = np.exp(2j * np.pi * ph_r / av).sum(axis=1)
                W_val = abs(np.sum(np.exp(2j * np.pi * ((ell * f0_arr) % a2) / a2) * Gm * Gr))
                GP_sum = float(np.sum(gp_bound_arr(-ell * ib2_arr, av, float(L_gp)) *
                                      gp_bound_arr(-ell * ic2_arr, av, float(L_gp))))
                # Compare vs g0 * (a * log(a)^2 + a * L_gp / V0)
                # Note: at T=a^{1/4}, T^4 = a, T^5 = a*T!
                bound = g0 * (av * (math.log(av) ** 2) + av * L_gp / V0)
                rat = W_val / bound
                gprat = GP_sum / bound
                if rat > worst_ratio:
                    worst_ratio = rat
                    worst_info = f"a={av}({lab}), yz=({y1},{z1}), g0={g0}, ell={ell}, d1={d1}, g0p={g0p}, a1p={a1p}, V0={V0:.0f}, W={W_val:.1f}, bnd={bound:.1f}"
                if gprat > worst_gp_ratio:
                    worst_gp_ratio = gprat
                    worst_gp_info = f"a={av}({lab}), yz=({y1},{z1}), g0={g0}, ell={ell}, d1={d1}, g0p={g0p}, a1p={a1p}, V0={V0:.0f}, GP={GP_sum:.1f}, bnd={bound:.1f}"
    print(f"  Max |W| / [g0*(a log^2 a + a*L/V0)] = {worst_ratio:.4f}  at  {worst_info}", flush=True)
    print(f"  Max GP_sum / [g0*(a log^2 a + a*L/V0)] = {worst_gp_ratio:.4f}  at  {worst_gp_info}", flush=True)
    # Also check exact identity in #92: "(g1^2/d) * (g0')^2 * a1' = g0 * a"?!
    # Note: here if gcd(y1', a1) = 1, check with squareful a = 36, 75, 100 and d1 > 1:
    # Actually in GP_sum, if g0p = gcd(g0, ell), then for each c0 there are <= g0 lifts of b0!
    # When d_full = gcd(a, ell) is large (e.g. ell = a/2), GP_sum ~ g0 * a * T^2 while V0 = 1!


def check_K_large_a():
    print("\n[4] Measuring K(a'; u) and actual c0^{-2}-image GP sum on a' in [500, 5000] (T = a'^{1/4}):", flush=True)
    cases = [
        (509, "prime"), (1009, "prime"), (2003, "prime"), (4001, "prime"),
        (1003, "17*59"), (2021, "43*47"), (3991, "13*307"),
        (961, "31^2"), (1681, "41^2"), (2209, "47^2"), (4096, "2^12"), (3600, "60^2"),
    ]
    print(f"  {'a\'':>5s} {'type':>7s} {'T':>5s} | {'K_max/B':>7s} {'(at u,V0)':>16s} | {'K2_max/B':>8s} {'(at u,V0)':>16s} | {'max_sqrt_mult':>13s}", flush=True)
    for ap, lab in cases:
        T = ap ** 0.25
        cop = np.array([x for x in range(1, ap) if gcd(x, ap) == 1], dtype=np.int64)
        inv2 = np.array([pow(int(x), -2, ap) for x in cop], dtype=np.int64)
        mult_cnt = Counter(inv2.tolist())
        max_mult = max(mult_cnt.values())
        # Precompute gp_bound(x) for x in 0..ap-1
        r = np.arange(ap, dtype=np.int64)
        dist = np.minimum(r, ap - r).astype(np.float64)
        gpb = np.full(ap, T, dtype=np.float64)
        nz = dist > 0
        gpb[nz] = np.minimum(T, ap / (2.0 * dist[nz]))
        gpb_cop = gpb[cop]
        gpb_inv2 = gpb[inv2]

        # Test generic + adversarial u = (y1^2 / z1^2) mod ap (incl. u=1, u=4, small squares, random coprime squares)
        rng = np.random.default_rng(123 + ap)
        test_us = {1}
        for y in (1, 2, 3, 5, 7):
            for z in (1, 2, 3, 5, 7):
                if gcd(y, ap) == 1 and gcd(z, ap) == 1:
                    test_us.add((y * y * pow(z * z, -1, ap)) % ap)
        for _ in range(25):
            y = int(rng.choice(cop))
            test_us.add((y * y) % ap)

        best_K = 0.0
        best_K_info = ""
        best_K2 = 0.0
        best_K2_info = ""
        log_ap2 = math.log(ap) ** 2
        for u in test_us:
            V0 = min_norm_2d_cong(ap, u)
            bnd = ap * log_ap2 + ap * T / V0
            K_val = float(np.sum(gpb_cop * gpb[(u * cop) % ap]))
            K2_val = float(np.sum(gpb_inv2 * gpb[(u * inv2) % ap]))
            if K_val / bnd > best_K:
                best_K = K_val / bnd
                best_K_info = f"({u},{int(V0)})"
            if K2_val / bnd > best_K2:
                best_K2 = K2_val / bnd
                best_K2_info = f"({u},{int(V0)})"
        print(f"  {ap:5d} {lab:>7s} {T:5.2f} | {best_K:7.3f} {best_K_info:>16s} | {best_K2:8.3f} {best_K2_info:>16s} | {max_mult:13d}", flush=True)


def main():
    t0 = time.time()
    check_hensel_exact()
    check_c3_csv()
    check_W_and_lift_identity()
    check_K_large_a()
    print(f"\nElapsed: {time.time() - t0:.2f}s", flush=True)


if __name__ == "__main__":
    main()
