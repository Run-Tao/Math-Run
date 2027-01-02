#!/usr/bin/env python3
"""
Track E (Round 7): Exact Floor Diagnosis & Variational Obstruction Analysis.
Self-contained script using standard library fractions.Fraction + sympy/numpy
(via python -I -B).

Computes:
1. Exact vertex enumeration of surviving polytopes P_legacy(z) and P_411(z) at
   z = 1/3, z = 29/86, z = 179/528, z = 178/525.
2. Exact C3-135 general trapezoid (theta, q) surface-only floor B_surf(v; u, theta, q)
   assuming ORACLE P_c = 0 (zero persistent curve cost!) across all vertices of P(1/3).
3. Exact analysis of the general convex profile h(t) (arbitrary monomial bases in (x, R))
   for the integral-coordinate factorial determinant of C3-135 at v_0 = (1/7,1/7,1/7,4/21)
   and across P(1/3).
4. Exact floor comparison of Codex 29 (integral curve quotient) and PR#11 (179/528)
   along the equilateral family v(z) = (1/7 - 3*delta, 1/7, 1/7, 4/21 + delta).
"""
from fractions import Fraction as F
from itertools import combinations
from math import lcm
import sympy as sp
import numpy as np

assert __debug__

ZERO = F(0)
ONE = F(1)


def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) -
            a[1] * (b[0] * c[2] - b[2] * c[0]) +
            a[2] * (b[0] * c[1] - b[1] * c[0]))


def det4(a, b, c, d):
    return sum((-1) ** j * a[j] * det3(*(w[:j] + w[j + 1:] for w in (b, c, d)))
               for j in range(4))


def vertices(rows):
    """Exact rational vertex enumeration of {v in R^4 : w.v <= rhs}."""
    out = set()
    den = lcm(*(rhs.denominator if isinstance(rhs, F) else 1 for _, rhs in rows))
    data = [(tuple(int(x) for x in w), int(rhs * den)) for w, rhs in rows]
    for selected in combinations(data, 4):
        cols, rhs = zip(*selected)
        matrix = tuple(zip(*cols))
        D = det4(*matrix)
        if not D:
            continue
        num = tuple(det4(*matrix[:j], rhs, *matrix[j + 1:]) for j in range(4))
        if D < 0:
            D, num = -D, tuple(-v for v in num)
        if all(sum(x * y for x, y in zip(w, num)) <= D * b for w, b in data):
            out.add(tuple(F(v, D * den) for v in num))
    return sorted(out)


def base_rows(z, branch):
    return [
        ((-1, 0, 0, 0), ZERO),
        ((1, -1, 0, 0), ZERO),
        ((0, 1, -1, 0), ZERO),
        ((0, 0, 0, -1), ZERO),
        ((1, 1, 1, 3), ONE),
        ((0, -1, 0, -1), -z),
        ((-1, 1, 0, -2), -z),
        (((-6, 0, 0, -2) if branch == "U" else (-3, -1, -1, -2)), -3 * z),
    ]


def get_regions(z, cut411=False):
    out = {}
    for branch in ("U", "V"):
        rows = base_rows(z, branch)
        for sign in ("F", "R"):
            d = ([((-1, 3, 2, -3), ZERO), ((0, 0, -1, -1), -z)] if sign == "F"
                 else [((1, -3, -2, 3), ZERO), ((-1, 3, -4, -9), -6 * z)])
            if not cut411:
                out[branch + sign] = vertices(rows + d)
            else:
                out[branch + sign + "0"] = vertices(
                    rows + d + [((-1, 1, 1, -1), ZERO), ((-5, 5, 0, -8), -4 * z)]
                )
                out[branch + sign + "1"] = vertices(
                    rows + d + [((1, -1, -1, 1), ZERO), ((-1, 1, -4, -4), -4 * z)]
                )
    return out


def c3_135_trapezoid_coeffs(theta, q):
    """Exact C3-135 section 5 coefficients (c_x, c_R, c_f, c_J, c_A)."""
    cx = (theta * theta + theta * q + q * q / 3) / 2
    cR = theta / 2 + q / 6
    cf = cx + cR
    cJ = theta / 2 + q / 3
    if q >= 1:
        cA = theta / 2 + q / 6
    elif theta + q >= 1:
        cA = theta / 2 + q / 3 - F(1, 6) if isinstance(theta, F) else theta / 2 + q / 3 - 1.0 / 6.0
    else:
        l1 = theta + q
        l2 = theta / (1 - q)
        cA = (l1 ** 3 + (1 - l1) * (l1 ** 2 + l1 * l2 + l2 ** 2) + theta * l2 ** 2) / 6
    return cx, cR, cf, cJ, cA


def b_surf_min_u(v, theta, q):
    """Exact minimum over u in [0, gamma] of B_surf = a+b+c-u + 2*max(0, E(u))/c_f."""
    a, b, c, m = v
    K = m - a
    D0 = 2 * a + 2 * b
    B0 = b + c
    J = D0 + K - B0
    cx, cR, cf, cJ, cA = c3_135_trapezoid_coeffs(theta, q)
    const = cJ * J - cA * D0
    # Candidate u values: 0, gamma, and root u0 = -const/cx if in [0, gamma]
    cands = [0.0, float(c)]
    if cx > 0:
        u0 = -const / cx
        if 0.0 <= u0 <= float(c):
            cands.append(u0)
    best = None
    for u in cands:
        E = cx * u + const
        r = max(0.0, E) / cf
        val = float(a + b + c) - u + 2.0 * r
        if best is None or val < best[0]:
            best = (val, u, r)
    return best


def main():
    print("=" * 78)
    print("1. SURVIVING POLYTOPES AT z = 1/3 (WITHOUT AND WITH C3-411 CUT)")
    print("=" * 78)
    z13 = F(1, 3)
    for cut in (False, True):
        regs = get_regions(z13, cut411=cut)
        all_v = sorted({v for vs in regs.values() for v in vs})
        print(f"\n--- cut411={cut}: total distinct vertices = {len(all_v)} ---")
        for k, vs in regs.items():
            print(f"  {k}: {len(vs)} verts")
        print("  Distinct vertices (a, b, c, m) | V0 | K=m-a | a+b+c | B1 | R | J411:")
        for v in all_v:
            a, b, c, m = v
            V0 = a + b + c + 3 * m
            K = m - a
            B1 = b + m
            R = (a - 3 * b + 4 * c + 9 * m) / 6
            J411 = (2 * m + F(5, 4) * (a - b)) if c <= a + m - b else (m + c + F(1, 4) * (a - b))
            print(f"    {str(v):45s} | V0={str(V0):5s} | K={float(K):.5f} | sum={float(a+b+c):.5f} | B1={float(B1):.5f} | R={float(R):.5f} | J411={float(J411):.5f}")

    print("\n" + "=" * 78)
    print("2. EXACT SURFACE-ONLY FLOOR (ORACLE P_c = 0!) FOR C3-135 TRAPEZOID (theta, q)")
    print("=" * 78)
    v0 = (F(1, 7), F(1, 7), F(1, 7), F(4, 21))
    print(f"\nTesting equilateral vertex v0 = {v0} (a+b+c = 3/7 = {3/7:.8f}, J = 1/3, D0 = 4/7)")

    # Symbolic exact optimization for q = 1 at v0:
    th = sp.Symbol("th", positive=True)
    cx_s = (th ** 2 + th + sp.Rational(1, 3)) / 2
    const_s = (th / 2 + sp.Rational(1, 3)) * sp.Rational(1, 3) - (th / 2 + sp.Rational(1, 6)) * sp.Rational(4, 7)
    u0_s = sp.simplify(-const_s / cx_s)
    Bsurf_q1 = sp.simplify(sp.Rational(3, 7) - u0_s)
    dB = sp.simplify(sp.diff(Bsurf_q1, th))
    crit = [sol for sol in sp.solve(dB, th) if sol.is_real and sol > 0]
    print(f"\n[q = 1 exact symbolic at v0]:")
    print(f"  u0(th)    = {u0_s}")
    print(f"  Bsurf(th) = {Bsurf_q1}")
    for sol in crit:
        val = sp.simplify(Bsurf_q1.subs(th, sol))
        uval = sp.simplify(u0_s.subs(th, sol))
        print(f"  Exact critical theta* = {sol} = {float(sol):.10f}")
        print(f"  Exact u0(theta*)      = {uval} = {float(uval):.10f}")
        print(f"  Exact Bsurf_min(q=1)  = {val} = {float(val):.10f}")
        print(f"  Gap above 1/3         = {sp.simplify(val - sp.Rational(1, 3))} = {float(val - sp.Rational(1, 3)):.10f}")

    # Grid search over ALL (theta, q) in (0, 5] x [0, 5] at v0!
    best_all = None
    best_by_regime = {}
    thetas = np.concatenate([np.linspace(0.005, 2.0, 400), np.linspace(2.05, 6.0, 80)])
    qs = np.concatenate([np.linspace(0.0, 2.0, 401), np.linspace(2.05, 6.0, 80)])
    for q in qs:
        for t in thetas:
            res = b_surf_min_u(v0, float(t), float(q))
            reg = "q>=1" if q >= 1 else ("th+q>=1" if t + q >= 1 else "th+q<1")
            if reg not in best_by_regime or res[0] < best_by_regime[reg][0]:
                best_by_regime[reg] = (res[0], float(t), float(q), res[1], res[2])
            if best_all is None or res[0] < best_all[0]:
                best_all = (res[0], float(t), float(q), res[1], res[2], reg)

    print("\n[General trapezoid (theta, q) grid scan at v0]:")
    for reg, info in best_by_regime.items():
        print(f"  Regime {reg:8s}: Bsurf={info[0]:.10f} (gap {info[0]-1/3:+.10f}) at th={info[1]:.5f}, q={info[2]:.5f}, u={info[3]:.6f}, r={info[4]:.6f}")
    print(f"  GLOBAL BEST over all (th,q): Bsurf={best_all[0]:.10f} (gap {best_all[0]-1/3:+.10f}) [{best_all[5]}] at th={best_all[1]:.5f}, q={best_all[2]:.5f}, u={best_all[3]:.6f}, r={best_all[4]:.6f}")

    # Refine symbolically in the winning regime!
    print("\n[Symbolic check in regime th+q >= 1, 0 <= q <= 1, and q >= 1]:")
    q_s = sp.Symbol("q", nonnegative=True)
    # Regime 1: q >= 1
    cx1 = (th**2 + th*q_s + q_s**2/3)/2
    cR1 = th/2 + q_s/6
    cJ1 = th/2 + q_s/3
    cA1 = th/2 + q_s/6
    const1 = cJ1 * sp.Rational(1, 3) - cA1 * sp.Rational(4, 7)
    u0_1 = sp.simplify(-const1 / cx1)
    # Check u0_1 at q=0, q=1, etc. Wait for q>=1, let's maximize u0_1 over th>0, q>=1
    # Note u0_1 is homogeneous of degree -1 in (th, q)!! Wait: numerator degree 1, denominator degree 2!
    # WHOA!! CHECK HOMOGENEITY!!
    # Wait: if u0_1 = (-const1)/cx1 is homogeneous of degree -1 in (th, q), then as (th, q) -> (0, 0) it blows up?!
    # No, q >= 1 prevents (th, q) -> (0, 0)! Let's check q = 1 and th -> 0!
    print("  In regime q >= 1, u0_1(th, q) =", u0_1)
    print("  Wait: check 2*cx1 - cf1 = cx1 - cR1 at q=1:", sp.simplify((cx1 - cR1).subs(q_s, 1)))
    # At q=1, cx1 - cR1 = th^2/2 > 0! What about q > 1?
    # Check at (th, q) = (0.01, 1.0): const1 = (1/3)(1/3) - (1/6)(4/7) = 1/9 - 2/21 = (7-6)/63 = +1/63 > 0!
    # So at th -> 0, q = 1, const1 > 0, hence u0_1 < 0 (E > 0 for all u >= 0)!
    # Regime 2: 0 <= q <= 1, th + q >= 1:
    cx2 = (th**2 + th*q_s + q_s**2/3)/2
    cR2 = th/2 + q_s/6
    cJ2 = th/2 + q_s/3
    cA2 = th/2 + q_s/3 - sp.Rational(1, 6)
    const2 = sp.simplify(cJ2 * sp.Rational(1, 3) - cA2 * sp.Rational(4, 7))
    print("  In regime 0<=q<=1, th+q>=1: const2 =", const2)
    print("  At q=0, th>=1: cx2 = th^2/2, cR2 = th/2, cx2-cR2 = th(th-1)/2 >= 0,")
    u0_q0 = sp.simplify(-const2.subs(q_s, 0) / cx2.subs(q_s, 0))
    print("  At q=0, u0(th) =", u0_q0, "=> Bsurf(q=0, th) =", sp.simplify(sp.Rational(3, 7) - u0_q0))
    sol_q0 = [s for s in sp.solve(sp.diff(u0_q0, th), th) if s.is_real and s > 0]
    for s in sol_q0:
        print(f"    q=0 critical th* = {s} ({float(s):.8f}), u0 = {sp.simplify(u0_q0.subs(th, s))} ({float(u0_q0.subs(th, s)):.8f}), Bsurf = {sp.simplify(sp.Rational(3, 7) - u0_q0.subs(th, s))} ({float(sp.Rational(3, 7) - u0_q0.subs(th, s)):.8f})")

    # Check exact stationary point in Regime 2 interior or boundary th + q = 1!
    # On boundary th + q = 1, put th = 1 - q:
    u0_b = sp.simplify((-const2 / cx2).subs(th, 1 - q_s))
    diff_cx_cR_b = sp.simplify((cx2 - cR2).subs(th, 1 - q_s))
    print("  On th+q=1: cx - cR =", diff_cx_cR_b)
    # WHOA! On th+q=1: cx - cR = ((1-q)^2 + (1-q)q + q^2/3 - (1-q) - q/3)/2
    # = (1 - 2q + q^2 + q - q^2 + q^2/3 - 1 + q - q/3)/2 = (q^2/3 - q/3)/2 = q(q-1)/6 <= 0!!
    # So on th+q=1, cx <= cR!! Therefore B_surf is DECREASING in u when E > 0!!
    # Let's check B_surf(u=gamma=1/7) on th+q=1!
    cf_b = sp.simplify((cx2 + cR2).subs(th, 1 - q_s))
    E_b_gam = sp.simplify((cx2 * sp.Rational(1, 7) + const2).subs(th, 1 - q_s))
    B_b_gam = sp.simplify(sp.Rational(2, 7) + 2 * E_b_gam / cf_b)
    print("  On th+q=1 at u=1/7: E(1/7) =", sp.factor(E_b_gam), "cf =", sp.factor(cf_b))
    print("  On th+q=1 at u=1/7: Bsurf(1/7) =", sp.simplify(B_b_gam))
    for qv in [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)]:
        print(f"    q={qv}: E(1/7)={float(E_b_gam.subs(q_s, qv)):.6f}, Bsurf={float(B_b_gam.subs(q_s, qv)):.8f}")

    print("\n" + "=" * 78)
    print("3. EXACT SURFACE-ONLY FIXED POINT ALONG v(z) = (1/7 - 3*d, 1/7, 1/7, 4/21 + d)")
    print("=" * 78)
    # Find exact z where min_{u, th, q} B_surf(v(z); u, th, q) = z!
    # First for q = 1, theta = 43/50 (Codex 29), and optimal theta!
    # And for ALL (theta, q)!
    for label, q_fixed in [("q=1 (C3-135 standard)", 1.0), ("q=0 (rectangular x,R)", 0.0), ("general (theta,q)", None)]:
        lo, hi = 1.0 / 3.0, 0.345
        for _ in range(50):
            mid = 0.5 * (lo + hi)
            d = mid - 1.0 / 3.0
            vv = (1.0 / 7.0 - 3 * d, 1.0 / 7.0, 1.0 / 7.0, 4.0 / 21.0 + d)
            if q_fixed is not None:
                best_val = min(b_surf_min_u(vv, float(t), q_fixed)[0] for t in np.linspace(0.05, 3.0, 600))
            else:
                best_val = min(
                    b_surf_min_u(vv, float(t), float(q))[0]
                    for q in np.linspace(0.0, 2.0, 101)
                    for t in np.linspace(0.05, 2.5, 100)
                )
            if best_val > mid:
                lo = mid
            else:
                hi = mid
        z_fp = 0.5 * (lo + hi)
        print(f"  {label:24s}: z_surf_floor = {z_fp:.10f}  (1/3 + {z_fp - 1/3:.10f} = 1/3 + 1/{1/(z_fp - 1/3):.2f})")

    print("\n" + "=" * 78)
    print("4. ARBITRARY CONVEX / NON-TRAPEZOID PROFILE h(t) IN C3-135 AT v0")
    print("=" * 78)
    # WAIT A SECOND! Let's formulate the EXACT variational problem for ANY
    # monomial set M = {(i, m) : 0 <= m <= D, 0 <= i <= h(m/D)*D} (with h(t) >= 0)!
    # Wait: even more generally, ANY vertically-and-horizontally-contiguous monomial set
    # M = {(x, y) in R_+^2 : 0 <= y <= 1, f(y) <= x <= g(y)}?
    # For falling factorials in x (for fixed m) and in R (for fixed i):
    # Every column (i, m) gives factor i! * (m - m_0(i))! where m_0(i) is the bottom of the vertical slice at i.
    # Let's check for ANY monotone nondecreasing profile h(t) >= 0 on t in [0, 1] (so 0 <= i <= h(t)*D):
    # 1. c_x = int_0^1 (h(t)^2 / 2) dt
    # 2. c_R = int_0^{h(1)} ((1 - h^{-1}(x))^2 / 2) dx = int_0^1 (1-t) h(t) dt  (integration by parts!)
    #    CHECK THIS for h(t) = theta + q*t:
    #    int_0^1 (1-t)(theta + q*t) dt = theta/2 + q*(1/2 - 1/3) = theta/2 + q/6 = c_R!! EXACT!!
    # 3. c_J (exponent sum of m = sum_{m, i} m = int_0^1 t h(t) dt):
    #    CHECK for h(t) = theta + q*t: int_0^1 t(theta + q*t) dt = theta/2 + q/3 = c_J!! EXACT!!
    # 4. c_A (arithmetic divisor sum_ell binom(#{t : ell = 1 - t + x}, 2) = (1/2) int L(z)^2 dz
    #    where L(z) = meas{t in [0, 1] : 1 - t <= z <= 1 - t + h(t)}):
    #    CHECK for h(t) = theta + q*t:
    #    z in [1-t, 1-t+theta+q*t] <=> 1-z <= t and (1-q)t <= 1+theta-z! EXACT!!
    # Let's optimize over piecewise-constant nondecreasing h(t) on N=40 grid points using scipy.optimize!
    from scipy.optimize import minimize

    N = 40
    t_grid = (np.arange(N) + 0.5) / N
    dt = 1.0 / N
    z_grid = np.linspace(0.0, 4.0, 400)
    dz = z_grid[1] - z_grid[0]

    def eval_profile(h_vals, v_pt, u_val=None):
        a, b, c, m = [float(x) for x in v_pt]
        K = m - a
        D0 = 2 * a + 2 * b
        B0 = b + c
        J = D0 + K - B0
        cx = 0.5 * np.sum(h_vals ** 2) * dt
        cR = np.sum((1.0 - t_grid) * h_vals) * dt
        cf = cx + cR
        cJ = np.sum(t_grid * h_vals) * dt
        # L(z) = sum_t dt * 1[1 - t <= z <= 1 - t + h(t)]
        lo = 1.0 - t_grid[:, None]
        hi = lo + h_vals[:, None]
        # smooth indicator or exact fraction per z-bin
        L_z = np.sum((z_grid[None, :] >= lo) & (z_grid[None, :] <= hi), axis=0) * dt
        cA = 0.5 * np.sum(L_z ** 2) * dz
        const = cJ * J - cA * D0
        if u_val is not None:
            r = max(0.0, cx * u_val + const) / cf
            return a + b + c - u_val + 2.0 * r, u_val, r, (cx, cR, cf, cJ, cA)
        cands = [0.0, c]
        if cx > 1e-12:
            u0 = -const / cx
            if 0.0 <= u0 <= c:
                cands.append(u0)
        best = None
        for u in cands:
            r = max(0.0, cx * u + const) / cf
            val = a + b + c - u + 2.0 * r
            if best is None or val < best[0]:
                best = (val, u, r, (cx, cR, cf, cJ, cA))
        return best

    # Sanity check against exact trapezoid q=1, theta=0.83:
    h_test = 0.83 + 1.0 * t_grid
    r_num = eval_profile(h_test, v0)
    r_ex = b_surf_min_u(v0, 0.83, 1.0)
    print(f"  Profile integrator check (th=0.83, q=1): num={r_num[0]:.8f} vs exact={r_ex[0]:.8f}")

    # Test several non-trapezoid profiles: constant (q=0), linear, concave, convex, step!
    test_profiles = {
        "q=0 constant h=2.0": np.full(N, 2.0),
        "q=0 constant h=1.89": np.full(N, 1.89),
        "q=1 linear 0.83+t": 0.83 + t_grid,
        "step 0 on [0,.3], 2 on [.3,1]": np.where(t_grid < 0.3, 0.0, 2.0),
        "quadratic 0.5+1.5*t^2": 0.5 + 1.5 * t_grid**2,
        "sqrt 0.5+1.5*sqrt(t)": 0.5 + 1.5 * np.sqrt(t_grid),
        "linear decreasing 2.0-t (check)": None,  # note: decreasing h changes m_0(i)!
    }
    for name, hv in test_profiles.items():
        if hv is None:
            continue
        res = eval_profile(hv, v0)
        print(f"  {name:35s}: Bsurf={res[0]:.8f} (gap {res[0]-1/3:+.8f}) u={res[1]:.6f} r={res[2]:.6f}")

    # Coordinate descent on monotone nondecreasing h_0 <= h_1 <= ... <= h_{N-1}
    # Parameterize dh >= 0, h = cumsum(dh)
    h_cur = np.full(N, 1.89)
    best_val = eval_profile(h_cur, v0)[0]
    rng = np.random.default_rng(42)
    for step in [0.2, 0.08, 0.03, 0.01, 0.003]:
        for _ in range(800):
            idx = rng.integers(0, N)
            delta_h = rng.uniform(-step, step)
            h_try = h_cur.copy()
            h_try[idx] += delta_h
            # project to monotone nondecreasing >= 0
            if delta_h > 0:
                h_try[idx:] = np.maximum(h_try[idx:], h_try[idx])
            else:
                h_try[idx] = max(0.0, h_try[idx])
                h_try[:idx + 1] = np.minimum(h_try[:idx + 1], h_try[idx])
            val = eval_profile(h_try, v0)[0]
            if val < best_val:
                best_val = val
                h_cur = h_try
    res_opt = eval_profile(h_cur, v0)
    print(f"\n  [Monotone-nondecreasing numerical optimum at v0]:")
    print(f"    Bsurf = {res_opt[0]:.8f} (gap {res_opt[0]-1/3:+.8f}), u={res_opt[1]:.6f}, r={res_opt[2]:.6f}")
    print(f"    h(t) sampled at t=0,0.25,0.5,0.75,1: {[round(float(h_cur[k]), 4) for k in [0, 10, 20, 30, 39]]}")

    # WAIT A SECOND! What about NON-MONOTONE (general vertically & horizontally convex) sets
    # S = {(x, t) : 0 <= t <= 1, f(t) <= x <= g(t)}?!
    # Wait: for ANY set S in R^2 with vertical slices of length V(x), horizontal slices of length H(t),
    # diagonal slices of length L(z) along z = x - t:
    # - c_x <= (1/2) int H(t)^2 dt (Wait: for shifted base f(t), falling factorial of length H(t) gives (H(t))^2/2,
    #   WAIT: the archimedean upper bound on x^i uses i, NOT i - f(t)! So starting at f(t) > 0 HURTS archimedean
    #   by +f(t)*H(t) while NOT increasing factorial H(t)^2/2! Thus f(t) = 0 is ALWAYS optimal!)
    # - For decreasing h(t): if h(t) is nonincreasing, then at fixed x, m runs from 0 to h^{-1}(x), so
    #   c_R = (1/2) int (h^{-1}(x))^2 dx = int_0^1 t h(t) dt (!!), which is LARGER than int (1-t) h(t) dt!
    #   WAIT A SECOND!! STOP EVERYTHING!! CHECK DECREASING h(t) RIGHT NOW!!
    print("\n" + "=" * 78)
    print("5. WAIT A SECOND! CHECK NON-INCREASING h(t) (SLOPE q < 0) IN C3-135!!")
    print("=" * 78)
    # Suppose 0 <= m <= D and 0 <= i <= h(m/D)*D where h(t) is NON-INCREASING (e.g. triangle h(t) = theta*(1 - t)!)
    # Check EVERY piece of C3-135 for non-increasing h(t):
    # - At fixed m, i runs from 0 to floor(h(m/D)*D): contiguous! Factorial exponent sum:
    #   B_x = sum_m binom(h_m + 1, 2) -> c_x = (1/2) int_0^1 h(t)^2 dt.
    # - At fixed i, since h is non-increasing, m runs from 0 to m_max(i) = floor(h^{-1}(i/D)*D): CONTIGUOUS starting at 0!
    #   Factorial exponent sum:
    #   B_R = sum_i binom(m_max(i) + 1, 2) -> c_R = (1/2) int_0^{h(0)} (h^{-1}(x))^2 dx = int_0^1 t * h(t) dt!!
    #   WHOA!! c_R EQUALS c_J = int_0^1 t * h(t) dt!! (Wait: for triangle h(t) = theta*(1-t),
    #   c_R = int_0^1 t*theta*(1-t) dt = theta/6, and c_J = theta/6!)
    # - Wait: what is c_A for l = D - m + i?!
    #   z = 1 - t + x, with 0 <= x <= h(t), 0 <= t <= 1!
    #   For fixed z, t must satisfy 1 - t <= z <= 1 - t + h(t), i.e. t >= 1 - z AND t - h(t) <= 1 - z!
    #   Since h is non-increasing, t - h(t) is STRICTLY INCREASING!
    #   So the allowed t-interval is STILL CONTIGUOUS!!
    #   Thus B_A = sum_l binom(#m(l), 2) STILL HOLDS EXACTLY with c_A = (1/2) int L(z)^2 dz!!
    def eval_decreasing_profile(h_vals, v_pt):
        a, b, c, m = [float(x) for x in v_pt]
        K = m - a
        D0 = 2 * a + 2 * b
        B0 = b + c
        J = D0 + K - B0
        cx = 0.5 * np.sum(h_vals ** 2) * dt
        cR = np.sum(t_grid * h_vals) * dt   # <-- int t h(t) dt for nonincreasing h!
        cf = cx + cR
        cJ = np.sum(t_grid * h_vals) * dt
        lo = 1.0 - t_grid[:, None]
        hi = lo + h_vals[:, None]
        L_z = np.sum((z_grid[None, :] >= lo) & (z_grid[None, :] <= hi), axis=0) * dt
        cA = 0.5 * np.sum(L_z ** 2) * dz
        const = cJ * J - cA * D0
        cands = [0.0, c]
        if cx > 1e-12:
            u0 = -const / cx
            if 0.0 <= u0 <= c:
                cands.append(u0)
        best = None
        for u in cands:
            r = max(0.0, cx * u + const) / cf
            val = a + b + c - u + 2.0 * r
            if best is None or val < best[0]:
                best = (val, u, r, (cx, cR, cf, cJ, cA))
        return best

    for label, hv in [
        ("triangle h(t)=2*(1-t)", 2.0 * (1 - t_grid)),
        ("triangle h(t)=1.5*(1-t)", 1.5 * (1 - t_grid)),
        ("trapezoid h(t)=2.5-t", 2.5 - t_grid),
        ("trapezoid h(t)=3.0-1.5*t", 3.0 - 1.5 * t_grid),
        ("trapezoid h(t)=2.0-0.5*t", 2.0 - 0.5 * t_grid),
        ("constant h(t)=1.89", np.full(N, 1.89)),
    ]:
        res = eval_decreasing_profile(hv, v0)
        print(f"  {label:30s}: Bsurf={res[0]:.8f} (gap {res[0]-1/3:+.8f}) u={res[1]:.6f} r={res[2]:.6f} coeffs={[round(x,4) for x in res[3]]}")

    # Numerical optimization over monotone non-increasing h(t)!
    h_dec = np.full(N, 1.89)
    best_dec = eval_decreasing_profile(h_dec, v0)[0]
    for step in [0.2, 0.08, 0.03, 0.01, 0.003]:
        for _ in range(800):
            idx = rng.integers(0, N)
            delta_h = rng.uniform(-step, step)
            h_try = h_dec.copy()
            h_try[idx] = max(0.0, h_try[idx] + delta_h)
            if delta_h > 0:
                h_try[:idx + 1] = np.maximum(h_try[:idx + 1], h_try[idx])
            else:
                h_try[idx:] = np.minimum(h_try[idx:], h_try[idx])
            val = eval_decreasing_profile(h_try, v0)[0]
            if val < best_dec:
                best_dec = val
                h_dec = h_try
    res_dec = eval_decreasing_profile(h_dec, v0)
    print(f"\n  [Monotone-nonincreasing numerical optimum at v0]:")
    print(f"    Bsurf = {res_dec[0]:.8f} (gap {res_dec[0]-1/3:+.8f}), u={res_dec[1]:.6f}, r={res_dec[2]:.6f}")
    print(f"    h(t) sampled at t=0,0.25,0.5,0.75,1: {[round(float(h_dec[k]), 4) for k in [0, 10, 20, 30, 39]]}")


if __name__ == "__main__":
    main()
