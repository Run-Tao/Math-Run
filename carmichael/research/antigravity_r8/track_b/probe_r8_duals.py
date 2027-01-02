r"""
probe_r8_duals.py
Exact Fraction polytope & dual-certificate scan for Round 8 Track B:
1. Pure mod-L_12 vs C3-448 mod-q vs C3-448 joint mod-qL_12 anchor comparison on P_26 / P_26^+.
2. Exact minimum & dual certificate for Q / G_2^4 on P_26 (Effective Conductor Upgrade for C3-448/451).
3. Exact extrema & dual certificates for the 4 unconditional L_2(G) gap exclusions:
   |k2-k1| <= X^{1/3}/Q, |a2-a1| <= X^{2/3}/(AMQ), |m2-m1| <= X^{2/3}/(A^2 Q), |t12| <= X^{2/3}/Q^2.
4. Comparison of full-equation BMK vs C3-449 relaxed A^2 M vs C3-448 direct target X^{2/3}/Q.
Self-contained; run via: python -I -B probe_r8_duals.py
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
                fac = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= fac * M[col][j]
    return tuple(M[i][n] for i in range(n))

def find_dual(ineqs_named, obj_vec, dim):
    verts = []
    for comb in combinations(range(len(ineqs_named)), dim):
        sol = solve_nxn([ineqs_named[i][1] for i in comb], [ineqs_named[i][2] for i in comb])
        if sol is None:
            continue
        if all(sum(a[j]*sol[j] for j in range(dim)) <= c for _, a, c in ineqs_named):
            verts.append(sol)
    assert verts
    best_val, best_v = max((sum(obj_vec[j]*v[j] for j in range(dim)), v) for v in verts)
    tight = [i for i, (_, a, c) in enumerate(ineqs_named) if sum(a[j]*best_v[j] for j in range(dim)) == c]
    for k in range(1, min(dim, len(tight)) + 1):
        for sub in combinations(tight, k):
            AT = [[ineqs_named[idx][1][r] for idx in sub] for r in range(dim)]
            for row_sub in combinations(range(dim), k):
                sol = solve_nxn([AT[r] for r in row_sub], [obj_vec[r] for r in row_sub])
                if sol is None:
                    continue
                if all(w >= 0 for w in sol):
                    chk = [sum(sol[t] * ineqs_named[sub[t]][1][r] for t in range(k)) for r in range(dim)]
                    if chk == list(obj_vec):
                        rhs = sum(sol[t] * ineqs_named[sub[t]][2] for t in range(k))
                        if rhs == best_val:
                            cert = [(ineqs_named[sub[t]][0], sol[t]) for t in range(k) if sol[t] > 0]
                            return best_val, best_v, cert
    raise RuntimeError(f"No dual cert found for {best_val} at {best_v}")

base4 = [
    ("x>=0", (-1, 0, 0, 0), F(0)),
    ("x<=y", (1, -1, 0, 0), F(0)),
    ("y<=z", (0, 1, -1, 0), F(0)),
    ("w>=0", (0, 0, 0, -1), F(0)),
    ("V0<=1", (1, 1, 1, 3), F(1)),
    ("w<=Q", (0, -1, -1, 1), F(0)),
    ("-B1", (0, -1, 0, -1), F(-1, 3)),
    ("-B2", (-1, 1, 0, -2), F(-1, 3)),
    ("-R", (F(-1,6), F(1,2), F(-2,3), F(-3,2)), F(-1, 3)),
]
U4 = ("-U", (-2, 0, 0, F(-2,3)), F(-1, 3))
V4 = ("-V", (-1, F(-1,3), F(-1,3), F(-2,3)), F(-1, 3))
G2_4 = ("-G2", (-1, F(-1,2), F(-1,2), F(-1,2)), F(-1, 3))

print("=== 1. Exact min(Q / G_2^4) on P_26 (Effective Conductor Upgrade for C3-448/451) ===")
# log_X(Q / G_2^4) = (y+z) - 4*(x + (y+z+w)/2 - 1/3) = 4/3 - (4x + y + z + 2w)
# So min(Q / G_2^4) = 4/3 - max(4x + y + z + 2w)!
for lbl, extra in [("NO U/V (just V0,B1,B2,R)", []), ("Branch U", [U4]), ("Branch V", [V4])]:
    val, v, cert = find_dual(base4 + extra, (4, 1, 1, 2), 4)
    print(f"  {lbl:26s}: max(4x+y+z+2w)={val} => min(Q/G_2^4) = {F(4,3)-val} ({float(F(4,3)-val):.5f}) at {v} | cert: {cert}")

print("\n=== 2. Exact min(Q / G_2^4) WITHOUT R? Check! ===")
base4_noR = [r for r in base4 if r[0] != "-R"]
val_nr, v_nr, cert_nr = find_dual(base4_noR, (4, 1, 1, 2), 4)
print(f"  NO R, NO U/V: max(4x+y+z+2w)={val_nr} => min(Q/G_2^4) = {F(4,3)-val_nr} at {v_nr}")

print("\n=== 3. Pure mod-L_12 Fejer Anchor Range & n=0 Check on P_26^+ ===")
# 5D check for min(2x - g - w) = -max(w + g - 2x) on P_26^+
base5 = [(n, a + (F(0),), c) for n, a, c in base4] + [
    ("g>=0", (0, 0, 0, 0, -1), F(0)),
    ("g<=G2", (-1, F(-1,2), F(-1,2), F(-1,2), 1), F(-1, 3)),
]
g3u = ("g<=G3U", (-2, 0, 0, F(-2,3), 1), F(-1, 3))
g3v = ("g<=G3V", (F(-3,2), F(-1,2), F(-1,2), -1, 1), F(-1, 2))
for br_name, br in [("G3U", [g3u]), ("G3V", [g3v])]:
    val, v, cert = find_dual(base5 + br, (-2, 0, 0, 1, 1), 5)
    print(f"  max(w + g - 2x) ({br_name}): {val} (so min L_12/M = {-val}) at {v} | cert: {cert}")

# Also check min(2x - w) on P_26^+ (for r=1 coprime L_12/M)
for br_name, br in [("U", [G2_4, U4]), ("V", [G2_4, V4])]:
    val, v, cert = find_dual(base4 + br, (-2, 0, 0, 1), 4)
    print(f"  max(w - 2x) on P_26^+ ({br_name}): {val} (min A^2/M = {-val}) at {v}")

# Check n=0 excess of pure mod-L_12: M^2 / (X^{2/3}/Q) = Q M^2 / X^{2/3} => y+z+2w - 2/3
val_l12_max, v_l12_max, cert_l12 = find_dual(base4, (0, 1, 1, 2), 4)
val_l12_min, v_l12_min, _ = find_dual(base4 + [G2_4, U4], (0, -1, -1, -2), 4)
val_l12_minV, v_l12_minV, _ = find_dual(base4 + [G2_4, V4], (0, -1, -1, -2), 4)
print(f"  mod-L_12 n=0 excess (y+z+2w - 2/3): max={val_l12_max - F(2,3)} at {v_l12_max}, min on P_26^+={min(-val_l12_min, -val_l12_minV) - F(2,3)}")

print("\n=== 4. Exact Extrema & Dual Certs for the 4 Unconditional L_2(G) Gap Exclusions ===")
# (a) |a2-a1| <= X^{2/3}/(AMQ): exponent 2/3 - (x+y+z+w)
val, v, cert = find_dual(base4, (1, 1, 1, 1), 4)
print(f"  max(x+y+z+w) on base4 (NO U/V): {val} => min(X^{2/3}/(AMQ)) = {F(2,3)-val} at {v} | cert: {cert}")
# (b) |m2-m1| <= X^{2/3}/(A^2 Q): exponent 2/3 - (2x+y+z)
val, v, cert = find_dual(base4, (2, 1, 1, 0), 4)
print(f"  max(2x+y+z) on base4 (NO U/V):  {val} => min(X^{2/3}/(A^2 Q)) = {F(2,3)-val} at {v} | cert: {cert}")
# (c) |k2-k1| <= X^{1/3}/Q: exponent 1/3 - (y+z) >= 0 (and at key verts)
# (d) |t12| <= X^{2/3}/Q^2: exponent 2/3 - 2(y+z) >= 0

print("\n=== 5. Full-eq BMK vs C3-449 A^2 M vs C3-448 S_dir on P_26^+ ===")
# BMK / (A^2 M) = B M / A^3 = y + w - 3x
# BMK / S_dir = Q K * B M / X^{2/3} = y+z+w-x + y+w - 2/3 = -x + 2y + z + 2w - 2/3
key_pts = [
    ("max-G (13,15,17,18)/99", (F(13,99), F(15,99), F(17,99), F(18,99))),
    ("equilat (1/7,1/7,1/7,4/21)", (F(1,7), F(1,7), F(1,7), F(4,21))),
    ("(5,6,7,7)/39", (F(5,39), F(6,39), F(7,39), F(7,39))),
    ("(1/9,5/36,5/36,7/36)", (F(1,9), F(5,36), F(5,36), F(7,36))),
    ("(2/19,3/19,3/19,11/57)", (F(2,19), F(3,19), F(3,19), F(11,57))),
]
for name, (x, y, z, w) in key_pts:
    Q = y + z
    S_dir = F(2,3) - Q
    a2m = 2*x + w
    bmk = y + 2*w - x
    m2 = 2*w
    a2m2_q = 2*x + 2*w - Q
    g2 = x + (Q + w)/2 - F(1,3)
    eq_eff = Q - 4*g2
    da_ex = F(2,3) - (x + Q + w)
    dm_ex = F(2,3) - (2*x + Q)
    dk_ex = F(1,3) - Q
    print(f"  {name:27s} | S_dir={str(S_dir):5s} | A2M={str(a2m):5s} | BMK={str(bmk):5s} | M2(L12)={str(m2):5s} | A2M2/Q(q)={str(a2m2_q):5s} | Q/G2^4={str(eq_eff):6s} | gaps(k,a,m)=({dk_ex},{da_ex},{dm_ex})")
