from fractions import Fraction
from itertools import combinations

print("=== PROBE: TRACK A PHASE 2 LP & EARLY-KILL CHECKS ===\n")

def solve_nxn(A_mat, b_vec):
    n = len(b_vec)
    M = [[Fraction(A_mat[i][j]) for j in range(n)] + [Fraction(b_vec[i])] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [val / pv for val in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[col][c] for c in range(n + 1)]
    return tuple(M[i][n] for i in range(n))

# Codex 26 surviving polytope base inequalities (x, y, z, w) = log_X(A, B, C, M)
base_ineqs = [
    ((-1, 0, 0, 0), Fraction(0)),
    ((1, -1, 0, 0), Fraction(0)),
    ((0, 1, -1, 0), Fraction(0)),
    ((1, 1, 1, 3), Fraction(1)),
    ((0, -1, -1, 1), Fraction(0)),
    ((0, -1, 0, -1), Fraction(-1, 3)), # B1 = y + w >= 1/3
    ((-1, 1, 0, -2), Fraction(-1, 3)), # B2 = x - y + 2w >= 1/3
    ((Fraction(-1, 6), Fraction(1, 2), Fraction(-2, 3), Fraction(-3, 2)), Fraction(-1, 3)), # R >= 1/3
]

def enum_verts(extra):
    ineqs = base_ineqs + extra
    vs = set()
    for comb in combinations(range(len(ineqs)), 4):
        sol = solve_nxn([ineqs[i][0] for i in comb], [ineqs[i][1] for i in comb])
        if sol is None:
            continue
        if all(sum(Fraction(c[j]) * sol[j] for j in range(4)) <= rhs for c, rhs in ineqs):
            vs.add(sol)
    return sorted(vs)

# Union of U >= 1/3 and V >= 1/3
vU = enum_verts([((-2, 0, 0, Fraction(-2, 3)), Fraction(-1, 3))])
vV = enum_verts([((-1, Fraction(-1, 3), Fraction(-1, 3), Fraction(-2, 3)), Fraction(-1, 3))])
all_v = sorted(set(vU + vV))

print(f"Total vertices on U>=1/3 ({len(vU)}) U V>=1/3 ({len(vV)}): {len(all_v)} unique.")

# Check QK = y + z + w - x >= 1/3 everywhere!
min_QK = min(y + z + w - x for x, y, z, w in all_v)
print(f"  min(QK = y+z+w-x) on surviving polytope: {min_QK} (ALWAYS >= 1/3!)")
# Check A^3 - (1 - 2Q) = 3x + 2y + 2z - 1 at vertices and at (13,15,17,18)/99
pts_special = [
    ("max-G (13,15,17,18)/99", (Fraction(13,99), Fraction(15,99), Fraction(17,99), Fraction(18,99))),
    ("equilat (1,1,1,4/3)/7",  (Fraction(1,7), Fraction(1,7), Fraction(1,7), Fraction(4,21))),
    ("(5,6,7,7)/39",           (Fraction(5,39), Fraction(6,39), Fraction(7,39), Fraction(7,39))),
]
for label, (x, y, z, w) in pts_special:
    Q = y + z
    K = w - x
    L_tgt = 1 - 2 * Q
    print(f"  [{label}] L_tgt={L_tgt} ({float(L_tgt):.4f}), A^3={3*x} ({float(3*x):.4f}), A^3 - L_tgt = {3*x - L_tgt}, BMK^2={y+w+2*K}, QK={Q+K}")

# Check if adding S_2^{full} <= K * B1 / G^a (for hypothetical saving a = 1, 2) lowers max gamma!
for alpha_save in [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(2)]:
    # Suppose S_2^{full}(G) <= B*M*K / G^{alpha_save}.
    # Then sqrt(Q * B*M*K / G^{alpha_save}) <= X^{1/3} <=> (Q + B + M + K - alpha_save*gamma)/2 <= 1/3
    # <=> gamma >= (Q + B + M + K - 2/3) / alpha_save  (when alpha_save > 0).
    if alpha_save == 0:
        continue
    # Maximize gamma subject to gamma <= G2_old, gamma <= G2_new, gamma <= G3 (two branches)
    best_g = Fraction(-1)
    best_pt = None
    g2_old = ((-1, Fraction(-1,2), Fraction(-1,2), Fraction(-1,2), 1), Fraction(-1,3))
    # G2_new: alpha_save * gamma <= y+z + y+w + (w-x) - 2/3 = -x + 2y + z + 2w - 2/3
    g2_new = ((1, -2, -1, -2, alpha_save), Fraction(-2, 3))
    g0 = ((0, 0, 0, 0, -1), Fraction(0))
    for bname, g3 in [
        ("U", ((-2, 0, 0, Fraction(-2,3), 1), Fraction(-1,3))),
        ("V", ((Fraction(-3,2), Fraction(-1,2), Fraction(-1,2), -1, 1), Fraction(-1,2))),
    ]:
        ineqs5 = [(c + (0,), rhs) for c, rhs in base_ineqs] + [g2_old, g2_new, g3, g0]
        for comb in combinations(range(len(ineqs5)), 5):
            sol = solve_nxn([ineqs5[i][0] for i in comb], [ineqs5[i][1] for i in comb])
            if sol is None:
                continue
            if all(sum(Fraction(c[j]) * sol[j] for j in range(5)) <= rhs for c, rhs in ineqs5):
                if sol[4] > best_g:
                    best_g = sol[4]
                    best_pt = (bname, sol[:4])
    print(f"  Hypothetical S2(G) <= BMK/G^{alpha_save}: max gamma drops 5/99 ({5/99:.5f}) -> {best_g} ({float(best_g):.5f}) at {best_pt}")

# Also check if we replace B1 by min(B1, B2, R) in S2(G) <= N0*K/G^alpha (for alpha = 1)
print("\n  Check min(B1, B2, R) + Q + K - 2/3 at max-G (13,15,17,18)/99:")
x, y, z, w = Fraction(13,99), Fraction(15,99), Fraction(17,99), Fraction(18,99)
B1 = y + w
B2 = x - y + 2*w
R = x/6 - y/2 + 2*z/3 + 3*w/2
Q = y + z
K = w - x
print(f"    B1={B1}, B2={B2}, R={R}, Q+K={Q+K} -> sqrt(Q*min(B1,B2,R)*K) = {(Q+K+min(B1,B2,R))/2} (excess over 1/3 = {(Q+K+min(B1,B2,R))/2 - Fraction(1,3)})")
