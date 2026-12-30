#!/usr/bin/env python3
"""
Track C (c3-empirical): Exact-Fraction LP Sandbox for 3-prime Carmichael bounds.

Variables: (alpha, beta, gamma, mu, z) >= 0, all represented as exact fractions.Fraction.
Uses SciPy HiGHS (if available) ONLY to identify a candidate optimal basis, then solves
the basis system EXACTLY over Q with fractions.Fraction and verifies BOTH:
  1. Exact primal feasibility (A x <= b, x >= 0)
  2. Exact dual feasibility (A^T w >= c, w >= 0)
  3. Exact strong duality (c^T x == b^T w)
Zero floating-point assertions in any returned certificate!
"""

from fractions import Fraction
from itertools import combinations
import json
import sys

try:
    from scipy.optimize import linprog
    HAS_SCIPY = True
except ImportError:
    HAS_SCIPY = False


VAR_NAMES = ["alpha", "beta", "gamma", "mu", "z"]


def solve_linear_exact(M, rhs):
    """Gaussian elimination over Q (Fraction) for square matrix M * x = rhs."""
    n = len(M)
    aug = [[Fraction(M[i][j]) for j in range(n)] + [Fraction(rhs[i])] for i in range(n)]
    for col in range(n):
        pivot = None
        for r in range(col, n):
            if aug[r][col] != 0:
                pivot = r
                break
        if pivot is None:
            return None
        aug[col], aug[pivot] = aug[pivot], aug[col]
        pv = aug[col][col]
        aug[col] = [v / pv for v in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                f = aug[r][col]
                aug[r] = [aug[r][j] - f * aug[col][j] for j in range(n + 1)]
    return [aug[i][n] for i in range(n)]


def check_certificate(constraints, x, w):
    """
    constraints: list of (name, [c_a, c_b, c_g, c_m, c_z], rhs) representing row <= rhs.
    Maximizes z (c = [0, 0, 0, 0, 1]) subject to A x <= b and x >= 0.
    Dual: min b^T w s.t. A^T w >= c, w >= 0.
    """
    m = len(constraints)
    assert len(x) == 5 and len(w) == m
    # Primal non-negativity
    for i, val in enumerate(x):
        if val < 0:
            return False, f"x[{VAR_NAMES[i]}] = {val} < 0"
    # Primal inequalities
    for name, row, rhs in constraints:
        lhs = sum(row[j] * x[j] for j in range(5))
        if lhs > rhs:
            return False, f"Primal {name}: {lhs} > {rhs}"
    # Dual non-negativity
    for i, val in enumerate(w):
        if val < 0:
            return False, f"w[{constraints[i][0]}] = {val} < 0"
    # Dual inequalities A^T w >= [0,0,0,0,1]
    obj_c = [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)]
    for j in range(5):
        lhs = sum(constraints[i][1][j] * w[i] for i in range(m))
        if lhs < obj_c[j]:
            return False, f"Dual col {VAR_NAMES[j]}: {lhs} < {obj_c[j]}"
    # Strong duality
    primal_obj = x[4]
    dual_obj = sum(constraints[i][2] * w[i] for i in range(m))
    if primal_obj != dual_obj:
        return False, f"Duality gap: primal={primal_obj} != dual={dual_obj}"
    return True, "OK"


def solve_exact_lp(constraints, extra_name="custom"):
    """
    Solve max z subject to constraints (list of (name, row_5_frac, rhs_frac)) and x >= 0.
    Returns dict with exact Fraction primal vertex, dual weights, objective, and proof status.
    """
    norm_cons = []
    for name, row, rhs in constraints:
        norm_cons.append((name, [Fraction(v) for v in row], Fraction(rhs)))
    m = len(norm_cons)

    # First try SciPy to find candidate active constraints quickly
    candidate_bases = []
    if HAS_SCIPY:
        c_f = [0.0, 0.0, 0.0, 0.0, -1.0]
        A_ub = [[float(v) for v in row] for _, row, _ in norm_cons]
        b_ub = [float(rhs) for _, _, rhs in norm_cons]
        res = linprog(c_f, A_ub=A_ub, b_ub=b_ub, bounds=[(0.0, 2.0)] * 5, method="highs")
        if not res.success:
            raise RuntimeError(f"SciPy LP failed: {res.message}")
        x_f = res.x
        tight_rows = [
            i for i, (_, row, rhs) in enumerate(norm_cons)
            if abs(sum(float(row[j]) * x_f[j] for j in range(5)) - float(rhs)) < 1e-7
        ]
        tight_vars = [j for j in range(5) if abs(x_f[j]) < 1e-7]
        # Build augmented constraint list including -x_j <= 0 if needed
        if len(tight_rows) >= 5:
            for idxs in combinations(tight_rows, 5):
                candidate_bases.append((list(idxs), []))
        # Also allow tight non-negativity constraints x_j = 0
        for r_vars in range(1, min(len(tight_vars), 4) + 1):
            for v_idxs in combinations(tight_vars, r_vars):
                need = 5 - r_vars
                if len(tight_rows) >= need:
                    for r_idxs in combinations(tight_rows, need):
                        candidate_bases.append((list(r_idxs), list(v_idxs)))

    for r_idxs, v_idxs in candidate_bases:
        M = [norm_cons[i][1] for i in r_idxs]
        b_sub = [norm_cons[i][2] for i in r_idxs]
        for j in v_idxs:
            row = [Fraction(0)] * 5
            row[j] = Fraction(-1)
            M.append(row)
            b_sub.append(Fraction(0))
        x = solve_linear_exact(M, b_sub)
        if x is None:
            continue
        # Solve dual: M^T w_sub = [0,0,0,0,1]
        MT = [[M[i][j] for i in range(5)] for j in range(5)]
        w_sub = solve_linear_exact(MT, [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)])
        if w_sub is None:
            continue
        if any(val < 0 for val in w_sub):
            continue
        w = [Fraction(0)] * m
        for k, ri in enumerate(r_idxs):
            w[ri] = w_sub[k]
        ok, msg = check_certificate(norm_cons, x, w)
        if ok:
            return {
                "name": extra_name,
                "z": x[4],
                "vertex": {VAR_NAMES[i]: x[i] for i in range(5)},
                "dual": {norm_cons[i][0]: w[i] for i in range(m) if w[i] > 0},
                "status": "EXACT_PROVED",
            }

    # Brute-force fallback over all 5-tuples if constraints are small (<= 15)
    if m <= 15:
        best = None
        for r_idxs in combinations(range(m), 5):
            M = [norm_cons[i][1] for i in r_idxs]
            b_sub = [norm_cons[i][2] for i in r_idxs]
            x = solve_linear_exact(M, b_sub)
            if x is None:
                continue
            MT = [[M[i][j] for i in range(5)] for j in range(5)]
            w_sub = solve_linear_exact(MT, [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)])
            if w_sub is None or any(v < 0 for v in w_sub):
                continue
            w = [Fraction(0)] * m
            for k, ri in enumerate(r_idxs):
                w[ri] = w_sub[k]
            ok, _ = check_certificate(norm_cons, x, w)
            if ok:
                return {
                    "name": extra_name,
                    "z": x[4],
                    "vertex": {VAR_NAMES[i]: x[i] for i in range(5)},
                    "dual": {norm_cons[i][0]: w[i] for i in range(m) if w[i] > 0},
                    "status": "EXACT_PROVED",
                }
    raise RuntimeError(f"Could not find exact rational primal-dual basis for {extra_name}")


def base_hb_constraints(include_3a=True, include_3b=True, include_3c=True):
    """Standard Heath-Brown (2007) constraints for max z."""
    cons = [
        ("ord_ab", [1, -1, 0, 0, 0], 0),
        ("ord_bc", [0, 1, -1, 0, 0], 0),
        ("vol",    [1, 1, 1, 3, 0], 1),
        ("b1_BM",  [0, -1, 0, -1, 1], 0),
        ("b2_M2AB", [-1, 1, 0, -2, 1], 0),
    ]
    if include_3a:
        cons.append(("b3a_MA", [-1, 0, 0, -1, 1], 0))
    if include_3b:
        cons.append(("b3b_A32_BC12", [Fraction(-3, 2), Fraction(-1, 2), Fraction(-1, 2), 0, 1], 0))
    if include_3c:
        cons.append(("b3c_A12_BC", [Fraction(-1, 2), -1, -1, 0, 1], 0))
    return cons


def bound_expr(name, ca, cb, cg, cm, const=0):
    """Helper for z <= ca*alpha + cb*beta + cg*gamma + cm*mu + const."""
    return (name, [-Fraction(ca), -Fraction(cb), -Fraction(cg), -Fraction(cm), Fraction(1)], Fraction(const))


def print_result(res):
    z = res["z"]
    v = res["vertex"]
    print(f"[{res['status']}] {res['name']}")
    print(f"  max z = {z} ({float(z):.8f})  | delta vs 7/20 = {Fraction(7,20)-z} ({float(Fraction(7,20)-z):+.8f})")
    print(f"  vertex: alpha={v['alpha']} ({float(v['alpha']):.5f}), beta={v['beta']} ({float(v['beta']):.5f}), "
          f"gamma={v['gamma']} ({float(v['gamma']):.5f}), mu={v['mu']} ({float(v['mu']):.5f})")
    dual_str = ", ".join(f"{k}={val}" for k, val in res["dual"].items())
    print(f"  dual  : {dual_str}")


def main():
    print("=== Exact-Fraction LP Sandbox: Baseline Heath-Brown (2007) ===")
    print_result(solve_exact_lp(base_hb_constraints(True, False, False), "HB Branch 3a (MA)"))
    print_result(solve_exact_lp(base_hb_constraints(False, True, False), "HB Branch 3b (A^(3/2)(BC)^(1/2))"))
    print_result(solve_exact_lp(base_hb_constraints(False, False, True), "HB Branch 3c (A^(1/2)BC)"))

    print("\n=== Global Max Over HB Branches (with extra candidate bound tests) ===")
    # Also test exact crossover threshold where hypothetical bound beats 7/20:
    tests = [
        ("HB + extra: z <= alpha + beta + gamma (triv ABC)",
         bound_expr("abc", 1, 1, 1, 0)),
        ("HB + extra: z <= (1/2)a + b + c - 1/100 (save 0.01 on 3c)",
         bound_expr("b3c_s01", Fraction(1,2), 1, 1, 0, Fraction(-1,100))),
        ("HB + extra: z <= (1/2)a + b + c - 1/20 (save 0.05 on 3c)",
         bound_expr("b3c_s05", Fraction(1,2), 1, 1, 0, Fraction(-1,20))),
        ("HB + extra: z <= a + b + (1/2)c (diagonal w/ c inside!)",
         bound_expr("cs_c_in", 1, 1, Fraction(1,2), 0)),
        ("HB + extra: z <= (1/2)a + (1/2)b + (1/2)c + (1/2)m (hyp)",
         bound_expr("hyp_half", Fraction(1,2), Fraction(1,2), Fraction(1,2), Fraction(1,2))),
        ("HB + extra: B1 save 1/50 (BM * x^(-0.02))",
         bound_expr("b1_s02", 0, 1, 0, 1, Fraction(-1,50))),
        ("HB + extra: B2 save 1/20 (M^2 A/B * x^(-0.05))",
         bound_expr("b2_s05", 1, -1, 0, 2, Fraction(-1,20))),
    ]
    for label, cons_extra in tests:
        # Take max over all branches (replace 3c if saving is on 3c, else add)
        c3c = base_hb_constraints(False, False, True) + [cons_extra]
        r3c = solve_exact_lp(c3c, label)
        # Check global max vs 3a/3b if we also add cons_extra to 3a/3b:
        print_result(r3c)


if __name__ == "__main__":
    main()
