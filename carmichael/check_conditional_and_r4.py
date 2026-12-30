#!/usr/bin/env python3
"""Compute exact conditional exponent z(eta) for Bound 5b' = A^{2 - eta/3} M^{2/3}
and verify the general r-th moment LP bounds for r = 2, 3, 4, 5."""
from fractions import Fraction
import sympy as sp

eta = sp.Symbol('eta', positive=True)
a, b, m, z = sp.symbols('a b m z')
# Active tight equations at the 5b vertex (beta = gamma):
#   a + 2b + 3m = 1
#   z = b + m                   (Bound 1)
#   z = 2m + a - b              (Bound 2)
#   z = (2 - eta/3)*a + (2/3)*m (Improved Bound 5b)
sol = sp.solve([
    a + 2*b + 3*m - 1,
    z - (b + m),
    z - (2*m + a - b),
    z - ((2 - eta/3)*a + sp.Rational(2, 3)*m),
], [a, b, m, z])
print("Exact conditional vertex & exponent z(eta) for |S(h)| << A^{2-eta} T^2:")
for k, v in sol.items():
    print(f"  {k} = {sp.simplify(v)}")

# Find eta where z(eta) hits 9/26 (when 5c becomes tight!)
eta_9_26 = sp.solve(sol[z] - sp.Rational(9, 26), eta)[0]
print(f"  Reaches 9/26 = {float(Fraction(9,26)):.8f} at eta = {eta_9_26} = {float(eta_9_26):.6f}")
for e_val in [sp.Rational(0), sp.Rational(1, 20), sp.Rational(1, 10), sp.Rational(1, 5), eta_9_26]:
    zv = sp.simplify(sol[z].subs(eta, e_val))
    print(f"    eta = {str(e_val):>5s} -> z = {str(zv):>10s} ({float(zv):.8f})")

# Check r=4 bound: S4* << A^2 T^2 (A + T) (1 + Q/A^4)
# For A >= T: A^3 T^2 (1 + Q/A^4) -> Q^{3/4} (A^7 M^2 / Q^2)^{1/4} = A^{7/4} M^{1/2} Q^{1/4}
#                                  and Q^{3/4} (A^3 M^2 / Q)^{1/4} = A^{3/4} M^{1/2} Q^{1/2}
# For T >= A: A^2 T^3 (1 + Q/A^4) -> Q^{3/4} (A^8 M^3 / Q^3)^{1/4} = A^2 M^{3/4}
#                                  and Q^{3/4} (A^4 M^3 / Q^2)^{1/4} = A M^{3/4} Q^{1/4}
from scipy.optimize import linprog

print("\nChecking r=4 branches with B1, B2 (Region I, M <= BC):")
r4_branches = [
    ("r4-1a (A>=T, 1): A^{7/4} M^{1/2} (BC)^{1/4}", [1.75, 0.25, 0.25, 0.50]),
    ("r4-1b (A>=T, Q/A^4): A^{3/4} M^{1/2} (BC)^{1/2}", [0.75, 0.50, 0.50, 0.50]),
    ("r4-2a (T>=A, 1): A^2 M^{3/4}", [2.00, 0.00, 0.00, 0.75]),
    ("r4-2b (T>=A, Q/A^4): A M^{3/4} (BC)^{1/4}", [1.00, 0.25, 0.25, 0.75]),
]
for name, c4 in r4_branches:
    c = [0, 0, 0, 0, -1]
    A_ub = [
        [1, -1, 0, 0, 0],
        [0, 1, -1, 0, 0],
        [1, 1, 1, 3, 0],
        [0, -1, 0, -1, 1],
        [-1, 1, 0, -2, 1],
        [-c4[0], -c4[1], -c4[2], -c4[3], 1],
    ]
    b_ub = [0, 0, 1, 0, 0, 0]
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=[(0, 1)]*5, method="highs")
    print(f"  {name:48s}: max z = {res.x[4]:.8f} at {[round(v, 5) for v in res.x[:4]]}")
