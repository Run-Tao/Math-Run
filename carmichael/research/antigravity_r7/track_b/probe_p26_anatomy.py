"""
Exact Fraction polytope map of Codex 26 surviving domain P_26.
Computes all vertices of P_26 (Branches U and V, with G = min(G2, G3))
and exact extrema of all natural full-equation parameters and candidate bounds.
Self-contained; run via: python -I -B probe_p26_anatomy.py
"""
from fractions import Fraction
from itertools import combinations

def solve_4x4(A, b):
    """Exact Gaussian elimination over Q for 4x4 linear system A x = b."""
    M = [[Fraction(A[i][j]) for j in range(4)] + [Fraction(b[i])] for i in range(4)]
    for col in range(4):
        piv = None
        for r in range(col, 4):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, 5):
            M[col][j] /= pv
        for r in range(4):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                for j in range(col, 5):
                    M[r][j] -= f * M[col][j]
    return tuple(M[i][4] for i in range(4))

def enum_vertices(ineqs):
    """Enumerate all vertices of {x in Q^4 : a.x <= c for (a, c) in ineqs}."""
    verts = set()
    for comb in combinations(range(len(ineqs)), 4):
        A = [ineqs[i][0] for i in comb]
        b = [ineqs[i][1] for i in comb]
        sol = solve_4x4(A, b)
        if sol is None:
            continue
        ok = True
        for a, c in ineqs:
            if sum(a[j] * sol[j] for j in range(4)) > c:
                ok = False
                break
        if ok:
            verts.add(sol)
    return sorted(verts)

F = Fraction
# Coordinates: (x, y, z, w) = log_X(A, B, C, M)
# Base constraints of P_26:
base_ineqs = [
    ((-1, 0, 0, 0), F(0)),          # x >= 0
    ((1, -1, 0, 0), F(0)),          # x <= y
    ((0, 1, -1, 0), F(0)),          # y <= z
    ((0, 0, 0, -1), F(0)),          # w >= 0
    ((1, 1, 1, 3), F(1)),           # V0 = x+y+z+3w <= 1
    ((0, -1, -1, 1), F(0)),         # w <= y+z (M <= Q)
    ((0, -1, 0, -1), F(-1, 3)),     # B1 = y+w >= 1/3
    ((-1, 1, 0, -2), F(-1, 3)),     # B2 = x-y+2w >= 1/3
    ((F(-1,6), F(1,2), F(-2,3), F(-3,2)), F(-1, 3)),  # R >= 1/3
]

# Branch U: U = 2x + 2w/3 >= 1/3
branch_U = base_ineqs + [((-2, 0, 0, F(-2,3)), F(-1, 3))]
# Branch V: V = x + (y+z+2w)/3 >= 1/3
branch_V = base_ineqs + [((-1, F(-1,3), F(-1,3), F(-2,3)), F(-1, 3))]

vU = enum_vertices(branch_U)
vV = enum_vertices(branch_V)
all_verts = sorted(set(vU) | set(vV))

print(f"Branch U vertices: {len(vU)}, Branch V vertices: {len(vV)}, Union: {len(all_verts)}")

def g_vals(v):
    x, y, z, w = v
    g2 = x + (y + z + w) / 2 - F(1, 3)
    g3u = 2*x + 2*w/3 - F(1, 3)
    g3v = (x + (y + z + 2*w)/3 - F(1, 3)) * F(3, 2)
    g3 = max(g3u, g3v)
    g = max(F(0), min(g2, g3))
    return g, g2, g3, g3u, g3v

print("\nAll vertices of P_26 (sorted by G desc):")
for v in sorted(all_verts, key=lambda u: -g_vals(u)[0]):
    x, y, z, w = v
    g, g2, g3, g3u, g3v = g_vals(v)
    K = w - x
    H = x + w - y
    Q = y + z
    L_tgt = 1 - 2*Q
    # Format fractions compactly
    s = f"({x}, {y}, {z}, {w})"
    print(f"  {s:36s} | G={str(g):6s} ({float(g):.5f}) | K={str(K):6s} ({float(K):.5f}) | H={str(H):6s} | Q={str(Q):6s} | L_tgt={str(L_tgt):6s}")

# Check key linear combinations on all_verts (since P_26 = P_U U P_V, linear extrema are attained at vertices of P_U or P_V)
exprs = {
    "x (A)": lambda x,y,z,w: x,
    "y (B)": lambda x,y,z,w: y,
    "z (C)": lambda x,y,z,w: z,
    "w (M)": lambda x,y,z,w: w,
    "K = w-x (M/A)": lambda x,y,z,w: w - x,
    "H = x+w-y (AM/B)": lambda x,y,z,w: x + w - y,
    "Q = y+z (BC)": lambda x,y,z,w: y + z,
    "AB = x+y": lambda x,y,z,w: x + y,
    "AC = x+z": lambda x,y,z,w: x + z,
    "MK = 2w-x": lambda x,y,z,w: 2*w - x,
    "KH = 2w-y (M^2/B)": lambda x,y,z,w: 2*w - y,
    "A^2/B = 2x-y": lambda x,y,z,w: 2*x - y,
    "B/A = y-x": lambda x,y,z,w: y - x,
    "C/B = z-y": lambda x,y,z,w: z - y,
    "C/A = z-x": lambda x,y,z,w: z - x,
    "M/C = w-z": lambda x,y,z,w: w - z,
    "AB/M = x+y-w": lambda x,y,z,w: x + y - w,
    "Q/M = y+z-w": lambda x,y,z,w: y + z - w,
    "p = x+w (AM)": lambda x,y,z,w: x + w,
    "q_pr = y+w (BM)": lambda x,y,z,w: y + w,
    "r_pr = z+w (CM)": lambda x,y,z,w: z + w,
    "AM2/B = x-y+2w": lambda x,y,z,w: x - y + 2*w,
    "T = 2x+w-y-z": lambda x,y,z,w: 2*x + w - y - z,
    "L_tgt = 1-2y-2z": lambda x,y,z,w: 1 - 2*y - 2*z,
    "BMK2 - L_tgt = 3y+2z+3w-2x-1": lambda x,y,z,w: 3*y + 2*z + 3*w - 2*x - 1,
    "A^3 - L_tgt = 3x+2y+2z-1": lambda x,y,z,w: 3*x + 2*y + 2*z - 1,
    "A^2*K - L_tgt = x+2y+2z+w-1": lambda x,y,z,w: x + 2*y + 2*z + w - 1,
    "K^3 - L_tgt = 3w-3x+2y+2z-1": lambda x,y,z,w: 3*w - 3*x + 2*y + 2*z - 1,
    "K - G_2 = w-x - (x+(y+z+w)/2-1/3)": lambda x,y,z,w: (w - x) - (x + (y+z+w)/2 - F(1,3)),
    "K - G": None,
}

print("\nExact extrema over P_26 = P_U U P_V:")
for name, fn in exprs.items():
    if fn is None:
        # Check K - G on vertices of the refined regions where G is piecewise linear
        continue
    vals = [(fn(*v), v) for v in all_verts]
    mn_val, mn_v = min(vals)
    mx_val, mx_v = max(vals)
    print(f"  {name:35s} : min={str(mn_val):8s} ({float(mn_val):+.5f}) at {mn_v} | max={str(mx_val):8s} ({float(mx_val):+.5f}) at {mx_v}")

# Refined check for K - G (since G is piecewise linear, split on g2<=g3u, g2<=g3v, g3u<=g3v, g2>=0, g3>=0)
# Actually let's check min(K - G) by solving in 5D (x,y,z,w,g) with g <= g2 and (g <= g3u or g <= g3v)
def solve_5x5(A, b):
    M = [[Fraction(A[i][j]) for j in range(5)] + [Fraction(b[i])] for i in range(5)]
    for col in range(5):
        piv = next((r for r in range(col, 5) if M[r][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, 6):
            M[col][j] /= pv
        for r in range(5):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                for j in range(col, 6):
                    M[r][j] -= f * M[col][j]
    return tuple(M[i][5] for i in range(5))

def enum_5d(ineqs):
    verts = set()
    for comb in combinations(range(len(ineqs)), 5):
        sol = solve_5x5([ineqs[i][0] for i in comb], [ineqs[i][1] for i in comb])
        if sol is None:
            continue
        if all(sum(a[j]*sol[j] for j in range(5)) <= c for a, c in ineqs):
            verts.add(sol)
    return sorted(verts)

base5 = [(a + (F(0),), c) for a, c in base_ineqs] + [
    ((0, 0, 0, 0, -1), F(0)), # g >= 0
    ((-1, F(-1,2), F(-1,2), F(-1,2), 1), F(-1, 3)), # g <= g2
]
# Sub-polytope 1: g <= g3u
p5_u = base5 + [((-2, 0, 0, F(-2,3), 1), F(-1, 3))]
# Sub-polytope 2: g <= g3v
p5_v = base5 + [((F(-3,2), F(-1,2), F(-1,2), -1, 1), F(-1, 2))]
v5 = sorted(set(enum_5d(p5_u)) | set(enum_5d(p5_v)))
print(f"\n5D (x,y,z,w,g) vertices: {len(v5)}")
for label, fn in [
    ("max g", lambda x,y,z,w,g: g),
    ("min (K - g)", lambda x,y,z,w,g: (w - x) - g),
    ("max (K - g)", lambda x,y,z,w,g: (w - x) - g),
    ("min (A/K - g) = 2x-w-g", lambda x,y,z,w,g: 2*x - w - g),
]:
    vals = [(fn(*v), v) for v in v5]
    if label.startswith("min"):
        val, pt = min(vals)
    else:
        val, pt = max(vals)
    print(f"  {label:28s}: {str(val):8s} ({float(val):+.5f}) at {pt}")
