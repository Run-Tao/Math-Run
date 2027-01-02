r"""
Exact Fraction dual-certificate finder & verifier for all Track B Round 7 linear bounds.
Self-contained; run via: python -I -B find_dual_certs.py
"""
from fractions import Fraction
from itertools import combinations

F = Fraction

def solve_nxn(A, b):
    n = len(b)
    M = [[F(A[i][j]) for j in range(n)] + [F(b[i])] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= pv
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= f * M[col][j]
    return tuple(M[i][n] for i in range(n))

def find_dual(ineqs_named, obj_vec, dim):
    """
    Find nonnegative weights w_i >= 0 on rows (name, a_i, c_i) satisfying a_i . x <= c_i
    such that sum w_i a_i = obj_vec, minimizing sum w_i c_i.
    Uses vertex enumeration on the primal to find the max, then solves on tight rows!
    """
    # Primal vertices
    verts = []
    for comb in combinations(range(len(ineqs_named)), dim):
        sol = solve_nxn([ineqs_named[i][1] for i in comb], [ineqs_named[i][2] for i in comb])
        if sol is None:
            continue
        if all(sum(a[j]*sol[j] for j in range(dim)) <= c for _, a, c in ineqs_named):
            verts.append(sol)
    assert verts, "Empty polytope!"
    best_val, best_v = max((sum(obj_vec[j]*v[j] for j in range(dim)), v) for v in verts)
    # Find tight constraints at best_v
    tight = [i for i, (_, a, c) in enumerate(ineqs_named) if sum(a[j]*best_v[j] for j in range(dim)) == c]
    # Try subsets of tight of size <= dim
    for k in range(1, min(dim, len(tight)) + 1):
        for sub in combinations(tight, k):
            # Solve A^T w = obj_vec (dim equations, k unknowns)
            # Pick k independent rows of A^T
            AT = [[ineqs_named[idx][1][r] for idx in sub] for r in range(dim)]
            for row_sub in combinations(range(dim), k):
                sol = solve_nxn([AT[r] for r in row_sub], [obj_vec[r] for r in row_sub])
                if sol is None:
                    continue
                if all(w >= 0 for w in sol):
                    # Check all dim coords
                    chk = [sum(sol[t] * ineqs_named[sub[t]][1][r] for t in range(k)) for r in range(dim)]
                    if chk == list(obj_vec):
                        rhs = sum(sol[t] * ineqs_named[sub[t]][2] for t in range(k))
                        if rhs == best_val:
                            cert = [(ineqs_named[sub[t]][0], sol[t]) for t in range(k) if sol[t] > 0]
                            return best_val, best_v, cert
    raise RuntimeError(f"Could not find dual cert for best_val={best_val} at {best_v}")

# === 4D P_26 certificates ===
base4_noR = [
    ("x>=0", (-1, 0, 0, 0), F(0)),
    ("x<=y", (1, -1, 0, 0), F(0)),
    ("y<=z", (0, 1, -1, 0), F(0)),
    ("w>=0", (0, 0, 0, -1), F(0)),
    ("V0<=1", (1, 1, 1, 3), F(1)),
    ("w<=Q", (0, -1, -1, 1), F(0)),
    ("-B1", (0, -1, 0, -1), F(-1, 3)),
    ("-B2", (-1, 1, 0, -2), F(-1, 3)),
]
R4 = ("-R", (F(-1,6), F(1,2), F(-2,3), F(-3,2)), F(-1, 3))
U4 = ("-U", (-2, 0, 0, F(-2,3)), F(-1, 3))
V4 = ("-V", (-1, F(-1,3), F(-1,3), F(-2,3)), F(-1, 3))
base4_R = base4_noR + [R4]

print("=== 1. Dual certs on P_26 (4D) ===")
# max G_2 = x + (y+z+w)/2 - 1/3  <=> max (2x + y + z + w)/2 - 1/3
for br_name, br in [("Branch U", [U4]), ("Branch V", [V4])]:
    val, v, cert = find_dual(base4_R + br, (1, F(1,2), F(1,2), F(1,2)), 4)
    print(f"  max G_2+1/3 ({br_name}): {val} (G_2 <= {val - F(1,3)}) at {v} | cert: {cert}")
# Also without U/V (just V0, B1, B2, R, order)!
val, v, cert = find_dual(base4_R, (1, F(1,2), F(1,2), F(1,2)), 4)
print(f"  max G_2+1/3 (NO U/V!): {val} (G_2 <= {val - F(1,3)}) at {v} | cert: {cert}")

# Check min(w - x) = -max(x - w) WITHOUT R!
val, v, cert = find_dual(base4_noR, (1, 0, 0, -1), 4)
print(f"  max(x - w) (NO R, NO U/V): {val} (so w >= x always!) at {v} | cert: {cert}")

# Check max(6x + w - y) and max(3x + z + w) on P_26 (archimedean phase removal)
for name, obj in [("6x+w-y", (6, -1, 0, 1)), ("3x+z+w", (3, 0, 1, 1)), ("3x+y+z+2w-1 (CS_a2 V)", (F(3,2), F(3,2), F(3,2), 1))]:
    val_u, vu, cu = find_dual(base4_R + [U4], obj, 4)
    val_v, vv, cv = find_dual(base4_R + [V4], obj, 4)
    print(f"  max({name:21s}): U={val_u} ({float(val_u):.5f}), V={val_v} ({float(val_v):.5f})")

# Wait: check CS_a2(V) = x + (Q + 2T - x)/2 - (1 - 2Q)
# Q + 2T - x = y+z + 4x + 2w - 2y - 2z - x = 3x - y - z + 2w
# x + (3x - y - z + 2w)/2 - (1 - 2y - 2z) = (5/2)x + (3/2)y + (3/2)z + w - 1
val_u, vu, _ = find_dual(base4_R + [U4], (F(5,2), F(3,2), F(3,2), 1), 4)
val_v, vv, _ = find_dual(base4_R + [V4], (F(5,2), F(3,2), F(3,2), 1), 4)
print(f"  max(CS_a2(V) + 1): U={val_u} (excess={val_u-1} at {vu}), V={val_v} (excess={val_v-1} at {vv})")

# === 2. Dual certs in 5D for L_123/M >= X^{2/33} and A/G >= X^{4/99} ===
print("\n=== 2. Dual certs in 5D for P_26 (L_123/M >= X^{2/33}, A/G >= X^{4/99}) ===")
base5_g = [(n, a + (F(0),), c) for n, a, c in base4_R] + [
    ("g>=0", (0, 0, 0, 0, -1), F(0)),
    ("g<=G2", (-1, F(-1,2), F(-1,2), F(-1,2), 1), F(-1, 3)),
]
g3u = ("g<=G3U", (-2, 0, 0, F(-2,3), 1), F(-1, 3))
g3v = ("g<=G3V", (F(-3,2), F(-1,2), F(-1,2), -1, 1), F(-1, 2))
for obj_name, obj in [("max(w+3g-3x) = -(L123/M)", (-3, 0, 0, 1, 3)), ("max(g-x) = -(A/G)", (-1, 0, 0, 0, 1))]:
    for br_name, br in [("G3U", [g3u]), ("G3V", [g3v])]:
        val, v, cert = find_dual(base5_g + br, obj, 5)
        print(f"  {obj_name:26s} ({br_name}): {val} at {v} | cert: {cert}")

# === 3. Dual certs for g_b (WITHOUT R -> 2/31, WITH R -> 6/97) and g_c (WITHOUT R -> 1/13) ===
print("\n=== 3. Dual certs for g_b = gcd(b, a+c) ===")
base5_gb_noR = [(n, a + (F(0),), c) for n, a, c in base4_noR] + [
    ("g>=0", (0, 0, 0, 0, -1), F(0)),
    ("-ABM/D", (-1, -1, 0, -1, 1), F(-1, 3)),
    ("-BM2/(AD)", (1, -1, 0, -2, 1), F(-1, 3)),
    ("-P_bc", (-1, F(-1,2), F(-1,2), F(-1,2), F(1,2)), F(-1, 3)),
]
R5 = ("-R", (F(-1,6), F(1,2), F(-2,3), F(-3,2), 0), F(-1, 3))
U5 = ("-U", (-2, 0, 0, F(-2,3), 0), F(-1, 3))
V5 = ("-V", (-1, F(-1,3), F(-1,3), F(-2,3), 0), F(-1, 3))
ac_le = ("w<=AC", (-1, 0, -1, 1, 0), F(0))
ac_ge = ("w>=AC", (1, 0, 1, -1, 0), F(0))
ac_pair = ("-P_ac", (F(-1,2), -1, F(-1,2), F(-1,2), 1), F(-1, 3))
U_ac = ("-U_ac", (0, -2, 0, F(-2,3), 1), F(-1, 3))
V_ac = ("-V_ac", (F(-1,3), -1, F(-1,3), F(-2,3), F(2,3)), F(-1, 3))
lift_gb1 = ("-ABC/D", (-1, -1, -1, 0, 1), F(-1, 3))
lift_gb2 = ("-BM/D2", (0, -1, 0, -1, 2), F(-1, 3))

for tag, extra in [("NO R", []), ("WITH R", [R5])]:
    print(f"  -- g_b ({tag}), M < AC --")
    for uvn, uv in [("U", U5), ("V", V5)]:
        for acn, ac in [("U_ac", U_ac), ("V_ac", V_ac)]:
            val, v, cert = find_dual(base5_gb_noR + extra + [ac_le, ac_pair, uv, ac], (0, 0, 0, 0, 1), 5)
            print(f"    ({uvn},{acn}): max g_b = {val} ({float(val):.5f}) | cert: {cert}")
    print(f"  -- g_b ({tag}), M >= AC --")
    for uvn, uv in [("U", U5), ("V", V5)]:
        for lfn, lf in [("ABC/D", lift_gb1), ("BM/D2", lift_gb2)]:
            val, v, cert = find_dual(base5_gb_noR + extra + [ac_ge, uv, lf], (0, 0, 0, 0, 1), 5)
            print(f"    ({uvn},{lfn}): max g_b = {val} | cert: {cert}")

print("\n=== 4. Dual certs for g_c = gcd(c, a+b) (WITHOUT R -> 1/13!) ===")
base5_gc_noR = [(n, a + (F(0),), c) for n, a, c in base4_noR] + [
    ("g>=0", (0, 0, 0, 0, -1), F(0)),
    ("-ACM/D", (-1, 0, -1, -1, 1), F(-1, 3)),
    ("-CM2/(AD)", (1, 0, -1, -2, 1), F(-1, 3)),
    ("-P_bc", (-1, F(-1,2), F(-1,2), F(-1,2), F(1,2)), F(-1, 3)),
]
ab_le = ("w<=AB", (-1, -1, 0, 1, 0), F(0))
ab_ge = ("w>=AB", (1, 1, 0, -1, 0), F(0))
ab_pair = ("-P_ab", (F(-1,2), F(-1,2), -1, F(-1,2), 1), F(-1, 3))
lift_gc1 = ("-ABC/D", (-1, -1, -1, 0, 1), F(-1, 3))
lift_gc2 = ("-CM/D2", (0, 0, -1, -1, 2), F(-1, 3))

print("  -- g_c (NO R), M < AB --")
for uvn, uv in [("U", U5), ("V", V5)]:
    val, v, cert = find_dual(base5_gc_noR + [ab_le, ab_pair, uv], (0, 0, 0, 0, 1), 5)
    print(f"    ({uvn}): max g_c = {val} ({float(val):.5f}) | cert: {cert}")
print("  -- g_c (NO R), M >= AB --")
for uvn, uv in [("U", U5), ("V", V5)]:
    for lfn, lf in [("ABC/D", lift_gc1), ("CM/D2", lift_gc2)]:
        val, v, cert = find_dual(base5_gc_noR + [ab_ge, uv, lf], (0, 0, 0, 0, 1), 5)
        print(f"    ({uvn},{lfn}): max g_c = {val} | cert: {cert}")
