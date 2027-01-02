r"""
Exact Fraction scan of:
1. All natural bipartite factor graphs (U, V) on P_26 (KST thresholds, density, C4 targets).
2. Exact global pruning thresholds for gcd(b, a+c), gcd(c, a+b), and Delta_a = gcd(a2-a1, a3-a1).
3. Exact LP cap sensitivity for S_2^full(G) <= BMK/G^alpha and S_3^full(G^3) <= BMK^2/G^beta.
4. Check of ABC bound and K >= G_2 dual certificate on P_26.
Self-contained; run via: python -I -B probe_r7_structure_and_lp.py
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

def enum_verts(ineqs, dim):
    verts = set()
    for comb in combinations(range(len(ineqs)), dim):
        sol = solve_nxn([ineqs[i][0] for i in comb], [ineqs[i][1] for i in comb])
        if sol is None:
            continue
        if all(sum(a[j] * sol[j] for j in range(dim)) <= c for a, c in ineqs):
            verts.add(sol)
    return sorted(verts)

# Base P_26 constraints in (x, y, z, w)
base4 = [
    ((-1, 0, 0, 0), F(0)),
    ((1, -1, 0, 0), F(0)),
    ((0, 1, -1, 0), F(0)),
    ((0, 0, 0, -1), F(0)),
    ((1, 1, 1, 3), F(1)),
    ((0, -1, -1, 1), F(0)),
    ((0, -1, 0, -1), F(-1, 3)),
    ((-1, 1, 0, -2), F(-1, 3)),
    ((F(-1,6), F(1,2), F(-2,3), F(-3,2)), F(-1, 3)),
]
vU = enum_verts(base4 + [((-2, 0, 0, F(-2,3)), F(-1, 3))], 4)
vV = enum_verts(base4 + [((-1, F(-1,3), F(-1,3), F(-2,3)), F(-1, 3))], 4)
v_all = sorted(set(vU) | set(vV))

# Also polytope with G > 0 (i.e. g2 >= 0 AND (g3u >= 0 or g3v >= 0))
g2_ineq = ((-1, F(-1,2), F(-1,2), F(-1,2)), F(-1, 3))
vU_pos = enum_verts(base4 + [g2_ineq, ((-2, 0, 0, F(-2,3)), F(-1, 3))], 4)
vV_pos = enum_verts(base4 + [g2_ineq, ((-1, F(-1,3), F(-1,3), F(-2,3)), F(-1, 3))], 4)
v_pos = sorted(set(vU_pos) | set(vV_pos))

print(f"=== 1. Polytope P_26 (G>=0) verts: {len(v_all)} | P_26^+ (G_2>=1, G_3>=1) verts: {len(v_pos)} ===")
print("Check ABC = x+y+z on P_26^+:")
mn_abc = min((v[0]+v[1]+v[2], v) for v in v_pos)
print(f"  min(x+y+z) on P_26^+ = {mn_abc[0]} ({float(mn_abc[0]):.5f}) at {mn_abc[1]}")
mn_ac_m = min((v[0]+v[2]-v[3], v) for v in v_pos)
mn_ab_m = min((v[0]+v[1]-v[3], v) for v in v_pos)
print(f"  min(AC/M = x+z-w) on P_26^+ = {mn_ac_m[0]} ({float(mn_ac_m[0]):.5f}) at {mn_ac_m[1]}")
print(f"  min(AB/M = x+y-w) on P_26^+ = {mn_ab_m[0]} ({float(mn_ab_m[0]):.5f}) at {mn_ab_m[1]}")
mn_a3_q = min((3*v[0]-v[1]-v[2], v) for v in v_pos)
print(f"  min(A^3/Q = 3x-y-z) on P_26^+ = {mn_a3_q[0]} ({float(mn_a3_q[0]):.5f}) at {mn_a3_q[1]}")

# 2. Bipartite factor graphs (U, V) on P_26^+
print("\n=== 2. Bipartite Factor Graphs (U, V) on P_26^+ ===")
# Each entry: (name, u_fn, v_fn, ambient_edge_vol_fn)
graphs = [
    ("(b,c) vs a",      lambda x,y,z,w: y+z,   lambda x,y,z,w: x,       lambda x,y,z,w: x+y+z),
    ("(b,c) vs k",      lambda x,y,z,w: y+z,   lambda x,y,z,w: w-x,     lambda x,y,z,w: y+z+w-x),
    ("(a,b) vs c",      lambda x,y,z,w: x+y,   lambda x,y,z,w: z,       lambda x,y,z,w: x+y+z),
    ("(a,b) vs k",      lambda x,y,z,w: x+y,   lambda x,y,z,w: w-x,     lambda x,y,z,w: y+w),
    ("(a,c) vs k",      lambda x,y,z,w: x+z,   lambda x,y,z,w: w-x,     lambda x,y,z,w: z+w),
    ("(a,k) vs b",      lambda x,y,z,w: w,     lambda x,y,z,w: y,       lambda x,y,z,w: y+w),
    ("(a,k) vs h",      lambda x,y,z,w: w,     lambda x,y,z,w: x+w-y,   lambda x,y,z,w: x-y+2*w),
    ("(a,k) vs s",      lambda x,y,z,w: w,     lambda x,y,z,w: z,       lambda x,y,z,w: z+w),
    ("(b,k) vs a",      lambda x,y,z,w: y+w-x, lambda x,y,z,w: x,       lambda x,y,z,w: y+w),
    ("(m,k) vs a*",     lambda x,y,z,w: 2*w-x, lambda x,y,z,w: 2*x-y,   lambda x,y,z,w: x-y+2*w),
    ("(a,m) vs b",      lambda x,y,z,w: x+w,   lambda x,y,z,w: y,       lambda x,y,z,w: x+y+w),
    ("(a,m) vs k*",     lambda x,y,z,w: x+w,   lambda x,y,z,w: w-y,     lambda x,y,z,w: x-y+2*w),
    ("(k,h) vs a",      lambda x,y,z,w: 2*w-y, lambda x,y,z,w: x,       lambda x,y,z,w: x-y+2*w),
]
for name, uf, vf, ef in graphs:
    max_u = max(uf(*v) for v in v_pos)
    max_kst2 = max(uf(*v)/2 + vf(*v) for v in v_pos)
    min_vol = min(ef(*v) for v in v_pos)
    max_vol = max(ef(*v) for v in v_pos)
    # Check at max-G vertex (13,15,17,18)/99
    mg = (F(13,99), F(15,99), F(17,99), F(18,99))
    u_mg, v_mg, e_mg = uf(*mg), vf(*mg), ef(*mg)
    print(f"  {name:14s} | max|U|={str(max_u):6s} | max(|U|^1/2|V|)={str(max_kst2):7s} ({float(max_kst2):.4f}) | vol=[{str(min_vol):5s},{str(max_vol):5s}] | @maxG: U={str(u_mg):5s} V={str(v_mg):5s} vol={str(e_mg):5s}")

# 3. Exact global pruning thresholds for g_b = gcd(b, a+c) = gcd(b, m) and g_c = gcd(c, a+b) = gcd(c, m)
# WITHOUT R (pure elementary + V2.1 U,V + new g_b bounds) AND WITH R!
print("\n=== 3. Exact Global Pruning Thresholds for g_b = gcd(b, a+c) and g_c = gcd(c, a+b) ===")
# What bounds hold for g_b = gcd(b, a+c) = gcd(b, m) >= D = X^gamma (for ALL boxes M < Q)?
# 1) Elementary:
#    - Fix (b, g_b|b, m div by g_b, k): (b,m,k) fixes (a,c) via (h_b a - bm - 1)(h_b c - bm - 1) = (bm+1)^2 + b h_b -> B*(M/D)*K = B M^2 / (A D)
#    - Fix (a, b, g_b|b, m div by g_b): (a,b,m) fixes c via c | mab+a+b -> A B M / D
#    - Fix (a, b div by g_b, k)? No, g_b not known from a,k. Wait: fix (a, b, g_b|b, k) doesn't save D.
#    - Fix (a, k, h)? No, g_b | m = ak - h -> h = ak (mod g_b) doesn't know g_b without b.
#    - Wait: CAN we save D in B_1 = BM?
#      Fix (a, c): then g_b | (a+c) gives tau(a+c) choices for g_b >= D! Then b | ... wait, (a,c,k) fixes b in tau ways (that's CM, not saving D).
#      What about fix (a, s_ac = a+c, g_b|s_ac, k)? Doesn't save.
#      What about fix (c, m, g_b|m, ...)?
# 2) Fiber-(b,c) pair bound (PROVED above!):
#    g_b | b | q, g_b | (a2-a1), g_b | (m2-m1) => S_2(g_b >= D) <= A^2 M / D
#    => N <= Q + A (M Q / D)^{1/2}  =>  P_b: x + (y+z+w-gamma)/2 >= 1/3
# 3) Fiber-(b,c) triple bound for e != 0 (PROVED above via g_b | e!):
#    On e=0: already <= AM <= X/Q^2 -> Q^{2/3}(AM)^{1/3} <= X^{1/3}!
#    On e!=0: wait, in S_3(g_b >= D) we must handle non-coprime (a_1, a_2, a_3) too OR use Codex 26's low-gcd!
#    Wait: for pairwise-coprime (a1,a2,a3) with g_b >= D, we got A^2 T^2 / D + Q T^2 / (A D^2)
#    => N <= Q + A^2 M^{2/3} / D^{1/3} + A Q^{1/3} M^{2/3} / D^{2/3}!
#    Let's check BOTH with just P_b (pair bound) AND with P_b + triple bound AND with (a,c)-fiber bound (on M < AC)!

base5_noR = [
    ((-1, 0, 0, 0, 0), F(0)),
    ((1, -1, 0, 0, 0), F(0)),
    ((0, 1, -1, 0, 0), F(0)),
    ((0, 0, 0, -1, 0), F(0)),
    ((0, 0, 0, 0, -1), F(0)),
    ((1, 1, 1, 3, 0), F(1)),           # V0 <= 1
    ((0, -1, -1, 1, 0), F(0)),         # w <= y+z
    ((0, -1, 0, -1, 0), F(-1, 3)),     # B1 >= 1/3
    ((-1, 1, 0, -2, 0), F(-1, 3)),     # B2 >= 1/3
    # New elementary bounds for g_b:
    ((-1, -1, 0, -1, 1), F(-1, 3)),    # ABM / D >= 1/3
    ((1, -1, 0, -2, 1), F(-1, 3)),     # BM^2 / (AD) >= 1/3
    # New fiber-(b,c) pair bound for g_b:
    ((-1, F(-1,2), F(-1,2), F(-1,2), F(1,2)), F(-1, 3)),  # x + (y+z+w-gamma)/2 >= 1/3
]
base5_R = base5_noR + [((F(-1,6), F(1,2), F(-2,3), F(-3,2), 0), F(-1, 3))]

for label, b5 in [("g_b WITHOUT R (pair bound only)", base5_noR), ("g_b WITH R (pair bound only)", base5_R)]:
    vu = enum_verts(b5 + [((-2, 0, 0, F(-2,3), 0), F(-1, 3))], 5)
    vv = enum_verts(b5 + [((-1, F(-1,3), F(-1,3), F(-2,3), 0), F(-1, 3))], 5)
    mx = max((v[4], v) for v in set(vu)|set(vv))
    print(f"  {label:38s}: max gamma = {mx[0]} ({float(mx[0]):.5f}) at {mx[1]}")

# Now WITH the (a,c)-fiber pair bound B*sqrt(ACM)/D (valid when M < AC, i.e., w <= x+z; when M >= AC, lift gives N <= BM! Wait: check M >= AC!)
# Wait: if M >= AC, then m equiv -bar b - bar(a+c) mod ac has O(M/(AC)) lifts per (a,b,c) => N <= ABC * M/(AC) = BM! Doesn't beat BM!
#Wait: for g_b | b and g_b | m when M >= AC: b is div by g_b (B/g_b), a+c is div by g_b...
# Let's check with triple bound on (b,c)-fiber: U_b: 2x+2w/3-gamma/3 >= 1/3 OR V_b: x+(y+z+2w)/3-2*gamma/3 >= 1/3
for label, b5 in [("g_b WITHOUT R (pair+triple)", base5_noR), ("g_b WITH R (pair+triple)", base5_R)]:
    vu = enum_verts(b5 + [((-2, 0, 0, F(-2,3), F(1,3)), F(-1, 3))], 5)
    vv = enum_verts(b5 + [((-1, F(-1,3), F(-1,3), F(-2,3), F(2,3)), F(-1, 3))], 5)
    mx = max((v[4], v) for v in set(vu)|set(vv))
    print(f"  {label:38s}: max gamma = {mx[0]} ({float(mx[0]):.5f}) at {mx[1]}")

# 4. Also check Delta_a = gcd(a2-a1, a3-a1) >= D on L(G) (e != 0, pairwise coprime)
# Bound: S_3 <= A^2 T^2 / D + Q T^2 / (A D) <= X / Q^2
# What D = X^delta makes A^2 T^2 / D <= X/Q^2 AND Q T^2 / (A D) <= X/Q^2?
print("\n=== 4. Required Delta_a = gcd(a2-a1, a3-a1) >= D on P_26^+ to clear X/Q^2 ===")
# A^2 T^2 / (X/Q^2) = 6x + 2w - 1
# Q T^2 / (A * X/Q^2) = 3x + y + z + 2w - 1
mx_u = max((6*v[0] + 2*v[3] - 1, v) for v in v_pos)
mx_v = max((3*v[0] + v[1] + v[2] + 2*v[3] - 1, v) for v in v_pos)
print(f"  max(A^2 T^2 / L_tgt) = {mx_u[0]} ({float(mx_u[0]):.5f}) at {mx_u[1]}")
print(f"  max(Q T^2/(A*L_tgt)) = {mx_v[0]} ({float(mx_v[0]):.5f}) at {mx_v[1]}")

# 5. Check K >= G_2 dual certificate and max of min(B1, B2, R, max(U,V)) on P_26
print("\n=== 5. Exact check of 5D (x,y,z,w,g) with hypothetical S_3^full(G^3) <= BMK^2 / G^beta ===")
# Wait: in Codex 26, G = min(G2, G3). If we also had S_3^full(G^3) <= BMK^2 / G^beta,
# then Q^{2/3} (BMK^2 / G^beta)^{1/3} <= X^{1/3} <=> G >= (Q^{2/3} (BMK^2)^{1/3} / X^{1/3})^{3/beta}
# Wait: let's check max G if G <= min(G2, G3_old, G3_bmk2(beta)) for beta = 1, 2, 3!
base5_g = [(a + (F(0),), c) for a, c in base4] + [
    ((0, 0, 0, 0, -1), F(0)),
    ((-1, F(-1,2), F(-1,2), F(-1,2), 1), F(-1, 3)), # g <= g2
]
for beta in [F(1), F(2), F(3), F(4)]:
    # G <= G3_bmk2(beta): (2y+2z)/3 + (y+3w-2x)/3 - (beta/3)*g >= 1/3
    # <=> -2x + 3y + 2z + 3w - beta*g >= 1  <=> 2x - 3y - 2z - 3w + beta*g <= -1
    bmk2_ineq = ((2, -3, -2, -3, beta), F(-1))
    # G <= G3_old means (U - g >= 1/3 OR V - 2g/3 >= 1/3), AND G <= G3_bmk2 means bmk2_ineq
    # Wait: G3 = min(G3_old, G3_bmk2) if we take the MIN of the two S_3 bounds!
    # So g <= G3 means BOTH (g <= G3_old) AND (g <= G3_bmk2)!
    p_u = base5_g + [((-2, 0, 0, F(-2,3), 1), F(-1, 3)), bmk2_ineq]
    p_v = base5_g + [((F(-3,2), F(-1,2), F(-1,2), -1, 1), F(-1, 2)), bmk2_ineq]
    verts = set(enum_verts(p_u, 5)) | set(enum_verts(p_v, 5))
    mx = max((v[4], v) for v in verts)
    print(f"  S_3(G^3) <= BMK^2 / G^{str(beta):2s} : max G = {mx[0]} ({float(mx[0]):.5f}) at {mx[1][:4]}")
