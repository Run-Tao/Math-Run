#!/usr/bin/env python3
"""
Exact LP verification and sensitivity analysis for Heath-Brown (2007),
'Carmichael numbers with three prime factors', Hardy-Ramanujan J. 30, 6-12.

Verifies:
  1. All three branches of Heath-Brown's dyadic-box LP (with exact rational dual certificates).
  2. Exact extremal bottleneck vertex (alpha, beta, gamma, mu) = (1/10, 3/20, 3/20, 1/5) -> z = 7/20.
  3. Sensitivity analysis: exact new global exponent z < 7/20 when a hypothetical saving delta > 0
     is achieved on Bound 1 (BM), Bound 2 (M^2 A / B), or Bound 3c (A^{1/2} B C).
"""

from fractions import Fraction
import sys

try:
    from scipy.optimize import linprog
    HAS_SCIPY = True
except ImportError:
    HAS_SCIPY = False


def verify_exact_dual_certificate(name, c_branch, dual_weights, vertex):
    """
    Verify both primal feasibility of `vertex = (alpha, beta, gamma, mu, z)`
    and exact rational dual optimality of `dual_weights = (w_ab, w_bc, w_vol, w_b1, w_b2, w_b3)`.

    Constraints (all <=):
      (ab)  alpha - beta <= 0
      (bc)  beta - gamma <= 0
      (vol) alpha + beta + gamma + 3*mu <= 1
      (b1)  z - beta - mu <= 0
      (b2)  z - 2*mu - alpha + beta <= 0
      (b3)  z - c0*alpha - c1*beta - c2*gamma - c3*mu <= 0
    """
    a, b, g, m, z = vertex
    c0, c1, c2, c3 = c_branch

    # 1. Primal feasibility check
    assert a >= 0 and b >= 0 and g >= 0 and m >= 0
    assert a <= b <= g, f"{name}: ordering violated"
    assert a + b + g + 3 * m <= 1, f"{name}: volume violated"
    assert z <= b + m, f"{name}: Bound 1 violated"
    assert z <= 2 * m + a - b, f"{name}: Bound 2 violated"
    assert z <= c0 * a + c1 * b + c2 * g + c3 * m, f"{name}: Bound 3 violated"

    # 2. Dual feasibility check: A^T w >= (0, 0, 0, 0, 1) and w >= 0
    w_ab, w_bc, w_vol, w_b1, w_b2, w_b3 = dual_weights
    assert all(w >= 0 for w in dual_weights), f"{name}: negative dual weight"

    lhs_a = w_ab + w_vol - w_b2 - c0 * w_b3
    lhs_b = -w_ab + w_bc + w_vol - w_b1 + w_b2 - c1 * w_b3
    lhs_g = -w_bc + w_vol - c2 * w_b3
    lhs_m = 3 * w_vol - w_b1 - 2 * w_b2 - c3 * w_b3
    lhs_z = w_b1 + w_b2 + w_b3

    assert lhs_a >= 0, f"{name}: dual alpha failed ({lhs_a})"
    assert lhs_b >= 0, f"{name}: dual beta failed ({lhs_b})"
    assert lhs_g >= 0, f"{name}: dual gamma failed ({lhs_g})"
    assert lhs_m >= 0, f"{name}: dual mu failed ({lhs_m})"
    assert lhs_z == 1, f"{name}: dual z failed ({lhs_z})"

    # 3. Strong duality: primal z == dual objective w_vol * 1
    assert z == w_vol, f"{name}: duality gap z={z} vs w_vol={w_vol}"
    print(f"[EXACT RATIONAL CERT PASS] {name:24s} | max z = {str(z):>5s} ({float(z):.6f}) "
          f"| vertex = ({a}, {b}, {g}, {m})")


def solve_lp_scipy(c_branch, d1=0.0, d2=0.0, d3=0.0):
    """
    Solve max z s.t.
      0 <= alpha <= beta <= gamma, mu >= 0, alpha+beta+gamma+3*mu <= 1
      z <= beta + mu - d1
      z <= 2*mu + alpha - beta - d2
      z <= c0*alpha + c1*beta + c2*gamma + c3*mu - d3
    """
    c = [0.0, 0.0, 0.0, 0.0, -1.0]
    A_ub = [
        [ 1.0, -1.0,  0.0,  0.0, 0.0],
        [ 0.0,  1.0, -1.0,  0.0, 0.0],
        [ 1.0,  1.0,  1.0,  3.0, 0.0],
        [ 0.0, -1.0,  0.0, -1.0, 1.0],
        [-1.0,  1.0,  0.0, -2.0, 1.0],
        [-c_branch[0], -c_branch[1], -c_branch[2], -c_branch[3], 1.0],
    ]
    b_ub = [0.0, 0.0, 1.0, -d1, -d2, -d3]
    bounds = [(0.0, 1.0)] * 5
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")
    if not res.success:
        raise RuntimeError(f"LP failed: {res.message}")
    return res.x


def main():
    print("=== 1. Exact Rational Primal-Dual Verification of Heath-Brown (2007) ===")
    # Branch 3a: M * A  (alpha + mu)
    # Dual: z = (1/3)*b1 + (1/3)*b2 + (1/3)*b3? Check:
    # b1: b+m, b2: 2m+a-b, b3: a+m -> w_b1=1/3, w_b2=1/3, w_b3=1/3 gives (2/3)a + 0*b + 0*g + (4/3)m? Wait:
    # Check exact weights for M*A: we want w_vol = 1/3, w_b1 + w_b2 + w_b3 = 1:
    # w_b1 = 1/3, w_b2 = 1/3, w_b3 = 1/3 -> m coeff = 1/3 + 2/3 + 1/3 = 4/3 > 1 (need <= 3*w_vol = 1).
    # Instead: w_b1 = 1/2, w_b2 = 0, w_b3 = 1/2 -> (1/2)a + (1/2)b + m <= (1/3)(a+b+g+3m) since a<=b<=g -> (a+b)/2 <= (a+b+g)/3!
    # Check: w_ab = 1/6? lhs_a = 1/6 + 1/3 - 1/2 = 0; lhs_b = -1/6 + w_bc + 1/3 - 1/2 = w_bc - 1/3 = 0 => w_bc = 1/3; lhs_g = -1/3 + 1/3 = 0!
    verify_exact_dual_certificate(
        "Branch 3a: M*A",
        c_branch=(Fraction(1), Fraction(0), Fraction(0), Fraction(1)),
        dual_weights=(Fraction(1, 6), Fraction(1, 3), Fraction(1, 3),
                      Fraction(1, 2), Fraction(0), Fraction(1, 2)),
        vertex=(Fraction(1, 6), Fraction(1, 6), Fraction(1, 6), Fraction(1, 6), Fraction(1, 3)),
    )

    # Branch 3b: A^{3/2} * (BC)^{1/2}  -> max z = 11/32 at (1/8, 5/32, 5/32, 3/16)
    # Tight bounds: vol, b=g, b1, b2, b3. Solve:
    # w_b1 + w_b2 + w_b3 = 1
    # m: w_b1 + 2*w_b2 = 3*w_vol
    # a: w_b2 + (3/2)*w_b3 = w_vol
    # b+g: w_b1 - w_b2 + w_b3 = 2*w_vol (since w_bc >= 0 eliminates b-g)
    # From b+g: (1 - w_b2) - w_b2 = 1 - 2*w_b2 = 2*w_vol => w_b2 = (1 - 2*w_vol)/2
    # Wait: w_vol = 11/32 => w_b2 = (1 - 11/16)/2 = 5/32.
    # m: w_b1 = 33/32 - 10/32 = 23/32.
    # w_b3 = 1 - 23/32 - 5/32 = 4/32 = 1/8.
    # Check a: w_b2 + (3/2)w_b3 = 5/32 + 6/32 = 11/32 = w_vol!
    # Check g: -w_bc + w_vol - (1/2)w_b3 = 0 => w_bc = 11/32 - 2/32 = 9/32.
    # Check b: w_bc + w_vol - w_b1 + w_b2 - (1/2)w_b3 = 9/32 + 11/32 - 23/32 + 5/32 - 2/32 = 0!
    verify_exact_dual_certificate(
        "Branch 3b: A^(3/2)(BC)^.5",
        c_branch=(Fraction(3, 2), Fraction(1, 2), Fraction(1, 2), Fraction(0)),
        dual_weights=(Fraction(0), Fraction(9, 32), Fraction(11, 32),
                      Fraction(23, 32), Fraction(5, 32), Fraction(1, 8)),
        vertex=(Fraction(1, 8), Fraction(5, 32), Fraction(5, 32), Fraction(3, 16), Fraction(11, 32)),
    )

    # Branch 3c: A^{1/2} * B * C  -> max z = 7/20 at (1/10, 3/20, 3/20, 1/5)
    # w_vol = 7/20:
    # m: w_b1 + 2*w_b2 = 21/20
    # sum: w_b1 + w_b2 + w_b3 = 1
    # a: w_b2 + (1/2)w_b3 = 7/20
    # From sum & m: w_b2 - w_b3 = 1/20 => w_b3 = w_b2 - 1/20.
    # Plug into a: (3/2)w_b2 - 1/40 = 14/40 => w_b2 = 15/60 = 1/4 = 5/20.
    # Then w_b3 = 4/20 = 1/5, w_b1 = 11/20.
    # Check g: w_bc = w_vol - w_b3 = 7/20 - 4/20 = 3/20.
    # Check b: w_bc + w_vol - w_b1 + w_b2 - w_b3 = (3 + 7 - 11 + 5 - 4)/20 = 0!
    verify_exact_dual_certificate(
        "Branch 3c: A^(1/2)*B*C",
        c_branch=(Fraction(1, 2), Fraction(1), Fraction(1), Fraction(0)),
        dual_weights=(Fraction(0), Fraction(3, 20), Fraction(7, 20),
                      Fraction(11, 20), Fraction(1, 4), Fraction(1, 5)),
        vertex=(Fraction(1, 10), Fraction(3, 20), Fraction(3, 20), Fraction(1, 5), Fraction(7, 20)),
    )

    print("\n=== 2. Dual Sensitivity at the 7/20 Bottleneck ===")
    print("At (alpha, beta, gamma, mu) = (1/10, 3/20, 3/20, 1/5), the exact dual weights are:")
    print("  Bound 1 (BM)       : 11/20 = 0.55  => saving delta on Bound 1 reduces z by 0.55 * delta")
    print("  Bound 2 (M^2 A/B)  :  1/4  = 0.25  => saving delta on Bound 2 reduces z by 0.25 * delta")
    print("  Bound 3c (A^.5 BC) :  1/5  = 0.20  => saving delta on Bound 3c reduces z by 0.20 * delta")
    print("  (until Branch 3b at 11/32 = 0.34375 becomes active!)")

    if HAS_SCIPY:
        print("\n=== 3. SciPy Cross-Check & Hypothetical Saving Simulation ===")
        c3c = [0.5, 1.0, 1.0, 0.0]
        for label, d1, d2, d3 in [
            ("Baseline Heath-Brown (2007)", 0.0, 0.0, 0.0),
            ("Save 0.02 on Bound 3c (A^.5 BC)", 0.0, 0.0, 0.02),
            ("Save 0.05 on Bound 3c (A^.5 BC)", 0.0, 0.0, 0.05),
            ("Save 0.02 on Bound 2 (M^2 A/B)", 0.0, 0.02, 0.0),
            ("Save 0.01 on Bound 1 (BM)", 0.01, 0.0, 0.0),
        ]:
            a, b, g, m, z = solve_lp_scipy(c3c, d1=d1, d2=d2, d3=d3)
            z_global = max(z, 11.0 / 32.0 if d1 == 0 and d2 == 0 else z)
            print(f"  {label:34s}: Branch 3c max z = {z:.6f} "
                  f"(vertex: a={a:.4f}, b={b:.4f}, g={g:.4f}, m={m:.4f})")
    else:
        print("\n[Note] scipy not installed; exact rational primal-dual verification above is complete.")


if __name__ == "__main__":
    main()
