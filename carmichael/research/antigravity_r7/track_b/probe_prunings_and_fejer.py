r"""
Exact Fraction computations for:
1. Global pruning thresholds for g_b = gcd(b, a+c), g_c = gcd(c, a+b), and g_q = gcd(m, bc) = g_b g_c
   (both without R and with R, including symmetric (a,c)/(a,b)-fiber bounds).
2. Exact dual certificate for K >= G_2 on P_26 (and max G_2 on P_26).
3. Mod-L_123 Fejer anchoring n=0 verification and Cauchy-Schwarz diagonal barriers across P_26^+.
Self-contained; run via: python -I -B probe_prunings_and_fejer.py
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

# 4D base of P_26
base4_noR = [
    ((-1, 0, 0, 0), F(0)),
    ((1, -1, 0, 0), F(0)),
    ((0, 1, -1, 0), F(0)),
    ((0, 0, 0, -1), F(0)),
    ((1, 1, 1, 3), F(1)),
    ((0, -1, -1, 1), F(0)),
    ((0, -1, 0, -1), F(-1, 3)),
    ((-1, 1, 0, -2), F(-1, 3)),
]
R_ineq4 = ((F(-1,6), F(1,2), F(-2,3), F(-3,2)), F(-1, 3))
base4_R = base4_noR + [R_ineq4]
U_ineq4 = ((-2, 0, 0, F(-2,3)), F(-1, 3))
V_ineq4 = ((-1, F(-1,3), F(-1,3), F(-2,3)), F(-1, 3))

vP26 = sorted(set(enum_verts(base4_R + [U_ineq4], 4)) | set(enum_verts(base4_R + [V_ineq4], 4)))
g2_ineq4 = ((-1, F(-1,2), F(-1,2), F(-1,2)), F(-1, 3))
vP26_pos = sorted(set(enum_verts(base4_R + [g2_ineq4, U_ineq4], 4)) | set(enum_verts(base4_R + [g2_ineq4, V_ineq4], 4)))

print("=== 1. Extremes of G_2, K - G_2, L_123/M on P_26 ===")
mx_g2 = max((v[0] + (v[1]+v[2]+v[3])/2 - F(1,3), v) for v in vP26)
mn_kg2 = min(((v[3]-v[0]) - (v[0] + (v[1]+v[2]+v[3])/2 - F(1,3)), v) for v in vP26)
print(f"  max G_2 on P_26      = {mx_g2[0]} ({float(mx_g2[0]):.5f}) at {mx_g2[1]}")
print(f"  min (K - G_2) on P_26 = {mn_kg2[0]} ({float(mn_kg2[0]):.5f}) at {mn_kg2[1]}")

# Find exact dual certificate for K >= G_2 on P_26 (i.e. 2x + (y+z-w)/2 <= 1/3)!
# Wait: 4x + y + z - w <= 2/3 using V0<=1, -B1<=-1/3, -B2<=-1/3, -R<=-1/3, x-y<=0, y-z<=0!
# Let's check which constraints are tight at (5/39, 2/13, 7/39, 7/39) AND (13/99, 5/33, 17/99, 2/11) AND (1/7, 1/7, 1/7, 4/21)!
# At (1/7,1/7,1/7,4/21): V0=1, B1=1/3, R=1/3, x=y, y=z; B2=8/21 > 1/3!
# At (13,15,17,18)/99: V0=1, B1=1/3, R=1/3; B2=34/99 > 1/3, x<y<z!
# Wait: ONLY V0, B1, R are tight at BOTH (13,15,17,18)/99 AND (1/7,1/7,1/7,4/21) AND (5,6,7,7)/39!
# Solve c0*V0 + c1*(-B1) + c2*(-R) = (4, 1, 1, -1)? Only 3 unknowns for 4 coords, let's check if it works!
# c0*(1,1,1,3) + c1*(0,-1,0,-1) + c2*(-1/6, 1/2, -2/3, -3/2) = (4, 1, 1, -1) -> wait, 3 eqs:
# x: c0 - c2/6 = 4
# z: c0 - 2*c2/3 = 1  => subtract: c2/2 = 3 => c2 = 6, c0 = 5!
# y: 5 - c1 + 3 = 1 => c1 = 7!
# w: 15 - 7 - 9 = -1 !! EXACT MATCH!!
# RHS: 5*1 - 7*(1/3) - 6*(1/3) = 5 - 13/3 = 2/3 !!
print("  EXACT DUAL CERTIFICATE FOR K >= G_2 (4x + y + z - w <= 2/3):")
# Verify: 5*V0 - 7*B1 - 6*R
lhs = [5*1 - 7*0 - 6*F(1,6), 5*1 - 7*1 - 6*F(-1,2), 5*1 - 7*0 - 6*F(2,3), 5*3 - 7*1 - 6*F(3,2)]
rhs = 5*1 - 7*F(1,3) - 6*F(1,3)
assert lhs == [4, 1, 1, -1] and rhs == F(2, 3), f"Mismatch: {lhs}, {rhs}"
print(f"    5*V0 - 7*B1 - 6*R = {lhs} . (x,y,z,w) <= {rhs}  ==>  G_2 <= K IDENTICALLY on V0<=1, B1>=1/3, R>=1/3!")

# 2. Global pruning for g_b = gcd(b, a+c) = gcd(b, m)
# Note: we must cover BOTH M < AC (w <= x+z) AND M >= AC (w >= x+z)!
# On M < AC:
#   (a,c)-fiber pair bound: B*sqrt(ACM)/D >= X^{1/3}  <=> x/2 + y + z/2 + w/2 - gamma >= 1/3
#   (a,c)-fiber triple bound:
#      U_ac: 2y + 2w/3 - gamma >= 1/3  OR  V_ac: y + (x+z+2w)/3 - 2*gamma/3 >= 1/3
#   Plus (b,c)-fiber pair bound: x + (y+z+w-gamma)/2 >= 1/3
#   Plus elementary bounds: B1=y+w>=1/3, B2=x-y+2w>=1/3, ABM/D>=1/3, BM^2/(AD)>=1/3
#   Plus unrestricted (b,c)-fiber triple bound: U >= 1/3 OR V >= 1/3
# On M >= AC (w >= x+z):
#   Lift bound: N(g_b >= D) <= ABC/D + BM/D^2!
#   Since w >= x+z => ABC <= BM, so max(ABC/D, BM/D^2) <= BM/D => y+w-gamma >= 1/3 (and x+y+z-gamma >= 1/3 if ABC/D dominates, or y+w-2*gamma >= 1/3 if BM/D^2 dominates!)
print("\n=== 2. Exact Global Pruning for g_b = gcd(b, a+c) = gcd(b, m) ===")
base5_noR = [
    ((-1, 0, 0, 0, 0), F(0)),
    ((1, -1, 0, 0, 0), F(0)),
    ((0, 1, -1, 0, 0), F(0)),
    ((0, 0, 0, -1, 0), F(0)),
    ((0, 0, 0, 0, -1), F(0)),
    ((1, 1, 1, 3, 0), F(1)),           # V0 <= 1
    ((0, -1, -1, 1, 0), F(0)),         # w <= y+z (M <= Q)
    ((0, -1, 0, -1, 0), F(-1, 3)),     # B1 >= 1/3
    ((-1, 1, 0, -2, 0), F(-1, 3)),     # B2 >= 1/3
    ((-1, -1, 0, -1, 1), F(-1, 3)),    # ABM/D >= 1/3
    ((1, -1, 0, -2, 1), F(-1, 3)),     # BM^2/(AD) >= 1/3
    ((-1, F(-1,2), F(-1,2), F(-1,2), F(1,2)), F(-1, 3)), # (b,c)-pair: x+(y+z+w-gamma)/2 >= 1/3
]
R_ineq5 = ((F(-1,6), F(1,2), F(-2,3), F(-3,2), 0), F(-1, 3))
U_ineq5 = ((-2, 0, 0, F(-2,3), 0), F(-1, 3))
V_ineq5 = ((-1, F(-1,3), F(-1,3), F(-2,3), 0), F(-1, 3))

# Case M < AC (w <= x+z): add (a,c)-pair AND (a,c)-triple (U_ac OR V_ac)
ac_le = ((-1, 0, -1, 1, 0), F(0)) # w <= x+z
ac_pair = ((F(-1,2), -1, F(-1,2), F(-1,2), 1), F(-1, 3)) # y + (x+z+w)/2 - gamma >= 1/3
U_ac = ((0, -2, 0, F(-2,3), 1), F(-1, 3)) # 2y + 2w/3 - gamma >= 1/3
V_ac = ((F(-1,3), -1, F(-1,3), F(-2,3), F(2,3)), F(-1, 3)) # y + (x+z+2w)/3 - 2g/3 >= 1/3

# Case M >= AC (w >= x+z): lift bound ABC/D >= 1/3 OR BM/D^2 >= 1/3
ac_ge = ((1, 0, 1, -1, 0), F(0)) # w >= x+z
lift_gb1 = ((-1, -1, -1, 0, 1), F(-1, 3)) # ABC/D >= 1/3
lift_gb2 = ((0, -1, 0, -1, 2), F(-1, 3))  # BM/D^2 >= 1/3

for tag, extra in [("WITHOUT R", []), ("WITH R", [R_ineq5])]:
    # M < AC
    verts_lt = set()
    for uv in [U_ineq5, V_ineq5]:
        for ac_uv in [U_ac, V_ac]:
            verts_lt |= set(enum_verts(base5_noR + extra + [ac_le, ac_pair, uv, ac_uv], 5))
    mx_lt = max((v[4], v) for v in verts_lt) if verts_lt else (F(0), None)
    # M >= AC
    verts_ge = set()
    for uv in [U_ineq5, V_ineq5]:
        for lf in [lift_gb1, lift_gb2]:
            verts_ge |= set(enum_verts(base5_noR + extra + [ac_ge, uv, lf], 5))
    mx_ge = max((v[4], v) for v in verts_ge) if verts_ge else (F(0), None)
    print(f"  g_b {tag:9s} | M<AC max={str(mx_lt[0]):8s} ({float(mx_lt[0]):.5f}) at {mx_lt[1]}")
    print(f"                | M>=AC max={str(mx_ge[0]):7s} ({float(mx_ge[0]):.5f}) at {mx_ge[1]}")

# 3. Global pruning for g_c = gcd(c, a+b) = gcd(c, m)
# Elementary bounds for g_c:
#   - Fix (a, c, g_c|c, m div by g_c): (a,c,m) fixes b -> ACM/D >= 1/3
#   - Fix (c, g_c|c, m div by g_c, k): (c,m,k) fixes (a,b) -> C*(M/D)*K = CM^2/(AD) >= 1/3
#   - (b,c)-pair bound: x + (y+z+w-gamma)/2 >= 1/3 (holds identically for g_c | c | q!)
# On M < AB (w <= x+y):
#   - (a,b)-fiber pair bound: C*sqrt(ABM)/D >= X^{1/3} <=> x/2 + y/2 + z + w/2 - gamma >= 1/3
#     (Note: m1=m2 pairs cost <= N, contributing <= AB <= X^{1/3}!)
# On M >= AB (w >= x+y):
#   - Lift bound: N(g_c >= D) <= ABC/D + CM/D^2!
#     (m fixed mod ab AND 0 mod g_c => O(1 + M/(AB*g_c)) lifts per (a,b,c) with g_c|c, g_c|(a+b), giving ABC/D + CM/D^2!)
print("\n=== 3. Exact Global Pruning for g_c = gcd(c, a+b) = gcd(c, m) ===")
base5_gc = [
    ((-1, 0, 0, 0, 0), F(0)),
    ((1, -1, 0, 0, 0), F(0)),
    ((0, 1, -1, 0, 0), F(0)),
    ((0, 0, 0, -1, 0), F(0)),
    ((0, 0, 0, 0, -1), F(0)),
    ((1, 1, 1, 3, 0), F(1)),
    ((0, -1, -1, 1, 0), F(0)),
    ((0, -1, 0, -1, 0), F(-1, 3)),
    ((-1, 1, 0, -2, 0), F(-1, 3)),
    ((-1, 0, -1, -1, 1), F(-1, 3)),    # ACM/D >= 1/3
    ((1, 0, -1, -2, 1), F(-1, 3)),     # CM^2/(AD) >= 1/3
    ((-1, F(-1,2), F(-1,2), F(-1,2), F(1,2)), F(-1, 3)), # (b,c)-pair
]
ab_le = ((-1, -1, 0, 1, 0), F(0))
ab_pair = ((F(-1,2), F(-1,2), -1, F(-1,2), 1), F(-1, 3))
# Also (a,b)-fiber triple bound when M < AB AND C <= AB (Wait: check if C <= AB holds on M < AB + U/V!)
# Actually let's check pair-only first (simpler and avoids C > AB check for S_3^(ab))!
ab_ge = ((1, 1, 0, -1, 0), F(0))
lift_gc1 = ((-1, -1, -1, 0, 1), F(-1, 3)) # ABC/D >= 1/3
lift_gc2 = ((0, 0, -1, -1, 2), F(-1, 3))  # CM/D^2 >= 1/3

for tag, extra in [("WITHOUT R", []), ("WITH R", [R_ineq5])]:
    verts_lt = set()
    for uv in [U_ineq5, V_ineq5]:
        verts_lt |= set(enum_verts(base5_gc + extra + [ab_le, ab_pair, uv], 5))
    mx_lt = max((v[4], v) for v in verts_lt) if verts_lt else (F(0), None)
    verts_ge = set()
    for uv in [U_ineq5, V_ineq5]:
        for lf in [lift_gc1, lift_gc2]:
            verts_ge |= set(enum_verts(base5_gc + extra + [ab_ge, uv, lf], 5))
    mx_ge = max((v[4], v) for v in verts_ge) if verts_ge else (F(0), None)
    print(f"  g_c {tag:9s} | M<AB max={str(mx_lt[0]):8s} ({float(mx_lt[0]):.5f}) at {mx_lt[1]}")
    print(f"                | M>=AB max={str(mx_ge[0]):7s} ({float(mx_ge[0]):.5f}) at {mx_ge[1]}")

# 4. Global pruning for g_q = gcd(m, bc) = g_b * g_c (using ONLY (b,c)-pair bound + B1, B2, R, U/V!)
print("\n=== 4. Global Pruning for g_q = gcd(m, bc) = g_b * g_c (pair bound only) ===")
base5_gq = [
    ((-1, 0, 0, 0, 0), F(0)),
    ((1, -1, 0, 0, 0), F(0)),
    ((0, 1, -1, 0, 0), F(0)),
    ((0, 0, 0, -1, 0), F(0)),
    ((0, 0, 0, 0, -1), F(0)),
    ((1, 1, 1, 3, 0), F(1)),
    ((0, -1, -1, 1, 0), F(0)),
    ((0, -1, 0, -1, 0), F(-1, 3)),
    ((-1, 1, 0, -2, 0), F(-1, 3)),
    ((-1, F(-1,2), F(-1,2), F(-1,2), F(1,2)), F(-1, 3)), # x+(y+z+w-gamma)/2 >= 1/3
]
for tag, extra in [("WITHOUT R", []), ("WITH R", [R_ineq5])]:
    verts = set()
    for uv in [U_ineq5, V_ineq5]:
        verts |= set(enum_verts(base5_gq + extra + [uv], 5))
    mx = max((v[4], v) for v in verts)
    print(f"  g_q {tag:9s} : max gamma = {mx[0]} ({float(mx[0]):.5f}) at {mx[1]}")

# 5. Mod-L_123 Fejer anchoring checks on P_26^+
print("\n=== 5. Mod-L_123 Fejer Anchoring Main Term & CS Barriers on P_26^+ ===")
# Main term: A^3 M^3 / Q^2 <= X/Q^2 <=> 3x+3w <= 1; M^3 G / Q <= X/Q^2 <=> y+z+3w+g <= 1 (holds since g <= x)
# CS diagonals for S_{L123}(n) vs target L_tgt = 1 - 2(y+z):
#   (1) CS outside (b,c): Q^{1/2} (S_3^diff)^{1/2}
#   (2) CS outside (a1,a2,a3): A^{3/2} (S_3^diff)^{1/2}
#   (3) CS outside (a1,a2): A (S_3^diff)^{1/2}
# Compare BOTH with S_3^diff = A^2 T^2 and S_3^diff = Q T^2 / A at key vertices!
key_pts = [
    ("max-G (13,15,17,18)/99", (F(13,99), F(15,99), F(17,99), F(18,99))),
    ("equilat (1/7,1/7,1/7,4/21)", (F(1,7), F(1,7), F(1,7), F(4,21))),
    ("(5,6,7,7)/39", (F(5,39), F(6,39), F(7,39), F(7,39))),
    ("(1/9,5/36,5/36,7/36)", (F(1,9), F(5,36), F(5,36), F(7,36))),
]
for name, (x, y, z, w) in key_pts:
    Q = y + z
    T = 2*x + w - Q
    L_tgt = 1 - 2*Q
    s3_u = 2*x + 2*T
    s3_v = Q + 2*T - x
    n0_u = 3*x + 3*w - 2*Q
    g2 = x + (Q + w)/2 - F(1,3)
    n0_v = 3*w - Q + g2
    cs_q_u = Q/2 + s3_u/2 - L_tgt
    cs_q_v = Q/2 + s3_v/2 - L_tgt
    cs_a3_u = F(3,2)*x + s3_u/2 - L_tgt
    cs_a3_v = F(3,2)*x + s3_v/2 - L_tgt
    cs_a2_u = x + s3_u/2 - L_tgt
    cs_a2_v = x + s3_v/2 - L_tgt
    print(f"  {name:27s} | n0_u-tgt={str(n0_u-L_tgt):7s} n0_v-tgt={str(n0_v-L_tgt):7s} | CS_q(U,V)=({cs_q_u},{cs_q_v}) | CS_a3(U,V)=({cs_a3_u},{cs_a3_v}) | CS_a2(U,V)=({cs_a2_u},{cs_a2_v})")
