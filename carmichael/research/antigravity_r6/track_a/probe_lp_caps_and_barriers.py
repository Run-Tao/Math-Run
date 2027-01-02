"""Exact Fraction LP analysis of:
1. Universal caps on d = gcd(h, am), d_* = gcd(a^2 k, a+s), gcd(m,k), and gcd(a, F(b,c)).
2. Exact comparison of our new full-equation triple bound B*M*K^2 = B*M^3/A^2 vs Codex 24.
3. Exact regions for:
   - Unconditional Jensen lower bound on S_3^{diff} (A*M > Q): x + w - y - z > 0.
   - Fejer n=0 barrier on A^2 T^2 / (Q/M) > X/Q^2: 6x + 3w - y - z > 1.
   - Fejer CS-diagonal barrier Q^{1/2} (S_3^{diff})^{1/2} > X/Q^2.
"""
from fractions import Fraction as F
from itertools import combinations

def solve_nxn(A, b):
    n = len(b)
    M = [[F(A[i][j]) for j in range(n)] + [F(b[i])] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        div = M[col][col]
        M[col] = [x / div for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[col][c] for c in range(n + 1)]
    return tuple(M[i][n] for i in range(n))

def enumerate_verts(ineqs, dim):
    verts = set()
    for comb in combinations(range(len(ineqs)), dim):
        sol = solve_nxn([ineqs[i][1] for i in comb], [ineqs[i][2] for i in comb])
        if sol is not None and all(sum(r[j]*sol[j] for j in range(dim)) <= rhs for _, r, rhs in ineqs):
            verts.add(sol)
    return verts

def run_lp_analysis():
    # 4D surviving domain of Codex 26 (before G):
    # x>=0, x<=y, y<=z, w>=0, V0<=1, M<=Q, B1>=1/3, B2>=1/3, R>=1/3, max(U,V)>=1/3
    base4 = [
        ("x>=0",     (-1, 0, 0, 0), F(0)),
        ("x<=y",     (1, -1, 0, 0), F(0)),
        ("y<=z",     (0, 1, -1, 0), F(0)),
        ("w>=0",     (0, 0, 0, -1), F(0)),
        ("V0<=1",    (1, 1, 1, 3),  F(1)),
        ("M<=Q",     (0, -1, -1, 1), F(0)),
        ("B1>=1/3",  (0, -1, 0, -1), F(-1, 3)),
        ("B2>=1/3",  (-1, 1, 0, -2), F(-1, 3)),
        ("R>=1/3",   (F(-1,6), F(1,2), F(-2,3), F(-3,2)), F(-1, 3)),
    ]
    brU = enumerate_verts(base4 + [("U>=1/3", (-2, 0, 0, F(-2,3)), F(-1, 3))], 4)
    brV = enumerate_verts(base4 + [("V>=1/3", (-1, F(-1,3), F(-1,3), F(-2,3)), F(-1, 3))], 4)
    all4 = brU | brV

    # Also 5D with g <= min(g2, g3):
    base5 = [(n, r + (0,), rhs) for n, r, rhs in base4] + [
        ("g>=0",  (0, 0, 0, 0, -1), F(0)),
        ("g<=g2", (-1, F(-1,2), F(-1,2), F(-1,2), 1), F(-1, 3)),
    ]
    v5U = enumerate_verts(base5 + [("g<=u_g", (-2, 0, 0, F(-2,3), 1), F(-1, 3))], 5)
    v5V = enumerate_verts(base5 + [("g<=v_g", (F(-3,2), F(-1,2), F(-1,2), -1, 1), F(-1, 2))], 5)
    all5 = v5U | v5V

    # 1. Exact universal cap for d = gcd(h, am) = gcd(h, a^2 k):
    # We have B2/D = AM^2/(BD) and B3/D = CM/D.
    # So maximize delta subject to delta <= B2 - 1/3 AND delta <= B3 - 1/3 over (x,y,z,w) in surviving domain!
    print("=== 1. Exact universal cap on d = gcd(h, am) = gcd(h, a^2 k) (using B2/D & B3/D) ===")
    d_ineqs = [(n, r + (0,), rhs) for n, r, rhs in base4] + [
        ("d>=0",      (0, 0, 0, 0, -1), F(0)),
        ("d<=B2-1/3", (-1, 1, 0, -2, 1), F(-1, 3)),
        ("d<=B3-1/3", (0, 0, -1, -1, 1), F(-1, 3)),
    ]
    # Test BOTH on full surviving domain (with U>=1/3 or V>=1/3) AND WITHOUT R>=1/3!
    for label, use_R in [("With R>=1/3 (Codex 26 domain)", True), ("WITHOUT R>=1/3 (elementary + V2.1 only)", False)]:
        sub_base = d_ineqs if use_R else [t for t in d_ineqs if t[0] != "R>=1/3"]
        vdU = enumerate_verts(sub_base + [("U>=1/3", (-2, 0, 0, F(-2,3), 0), F(-1, 3))], 5)
        vdV = enumerate_verts(sub_base + [("V>=1/3", (-1, F(-1,3), F(-1,3), F(-2,3), 0), F(-1, 3))], 5)
        vd = vdU | vdV
        mx_d, vmx_d = max((v[4], v) for v in vd)
        print(f"  {label}: max delta(d) = {mx_d} ({float(mx_d):.6f}) at (x,y,z,w)={vmx_d[:4]}")

    # Also cap on d_* = gcd(a^2 k, a+s) using ONLY B3/D = CM/D:
    print("\n=== 2. Exact universal cap on d_* = gcd(a^2 k, a+s) (using B3/D = CM/D only) ===")
    mx_b3, vmx_b3 = max((v[2] + v[3] - F(1,3), v) for v in all4)
    print(f"  With R>=1/3: max (CM - 1/3) = {mx_b3} ({float(mx_b3):.6f}) at {vmx_b3}")
    # Also WITHOUT R>=1/3:
    base4_noR = [t for t in base4 if t[0] != "R>=1/3"]
    all4_noR = enumerate_verts(base4_noR + [("U>=1/3", (-2, 0, 0, F(-2,3)), F(-1, 3))], 4) | \
               enumerate_verts(base4_noR + [("V>=1/3", (-1, F(-1,3), F(-1,3), F(-2,3)), F(-1, 3))], 4)
    mx_b3_noR, vmx_b3_noR = max((v[2] + v[3] - F(1,3), v) for v in all4_noR)
    print(f"  WITHOUT R>=1/3: max (CM - 1/3) = {mx_b3_noR} ({float(mx_b3_noR):.6f}) at {vmx_b3_noR}")

    # 3. Compare new full-equation bound BMK^2 = B*M^3/A^2 vs Codex 24's A^2 T^2 and Q T^2 / A:
    print("\n=== 3. Full-equation triple bound BMK^2 = B*M^3/A^2 vs Codex 24 ===")
    for v in sorted([t for t in all5 if t[4] > 0], key=lambda t: -t[4]):
        x, y, z, w, g = v
        q = y + z
        L_tgt = 1 - 2*q
        a2t2 = 6*x + 2*w - 2*q
        qt2a = 3*x + 2*w - q
        bmk2 = y + 3*w - 2*x
        am4_ab = 4*w - x - y # B2 * K^2
        # Check Fejer n=0 term: (M/Q)*max(A2T2, QT2/A) vs L_tgt
        fejer_n0_a2t2 = a2t2 + w - q - L_tgt
        fejer_n0_qt2a = qt2a + w - q - L_tgt
        # Check CS-diag: (Q + max(A2T2, QT2/A))/2 vs L_tgt
        cs_diag_a2t2 = (q + a2t2)/2 - L_tgt
        cs_diag_qt2a = (q + qt2a)/2 - L_tgt
        # Check Jensen AM/Q:
        am_q = x + w - q
        print(f"  g={str(g):7s} v=({x},{y},{z},{w}):")
        print(f"    excess over L_tgt: A2T2={str(a2t2-L_tgt):7s} | QT2/A={str(qt2a-L_tgt):7s} | BMK2={str(bmk2-L_tgt):7s} | B2K2={str(am4_ab-L_tgt):7s}")
        print(f"    Fejer n=0 (H1=Q/M): A2T2->{str(fejer_n0_a2t2):7s}, QT2/A->{str(fejer_n0_qt2a):7s} | CS-diag: {str(cs_diag_a2t2):7s}, {str(cs_diag_qt2a):7s} | AM/Q={am_q}")

    # 4. Exact max of g on the subregion where A*M <= Q (where Jensen doesn't force mu >= 1):
    print("\n=== 4. Subregion analysis: A*M >= Q (unconditional Jensen) vs A*M <= Q ===")
    for name, extra_am in [("AM >= Q (Jensen forces mu>=1)", (-1, 1, 1, -1, 0)), ("AM <= Q (mu<=1)", (1, -1, -1, 1, 0))]:
        vU = enumerate_verts(base5 + [("g<=u_g", (-2, 0, 0, F(-2,3), 1), F(-1, 3)), ("AM", extra_am, F(0))], 5)
        vV = enumerate_verts(base5 + [("g<=v_g", (F(-3,2), F(-1,2), F(-1,2), -1, 1), F(-1, 2)), ("AM", extra_am, F(0))], 5)
        vv = vU | vV
        mx_g, vmx = max((t[4], t) for t in vv)
        # Also max excess of QT2/A over L_tgt
        mx_ex, vex = max((3*t[0]+t[1]+t[2]+2*t[3]-1, t) for t in vv)
        print(f"  {name}: max g = {mx_g} ({float(mx_g):.5f}) at {vmx[:4]} | max(QT2/A - L_tgt) = {mx_ex} at {vex[:4]}")

    # 5. Check Fejer n=0 barrier (min of CS-diag over ALL g > 0):
    print("\n=== 5. Check CS-diagonal Q^{1/2}*(QT2/A)^{1/2} - L_tgt over ALL surviving points with QT2/A >= L_tgt ===")
    # Minimize (Q + QT2/A)/2 - L_tgt = (3x + 4y + 4z + 2w)/2 - 1 over Branch V (V>=1/3) and Branch U (U>=1/3):
    for bname, extra in [("Branch U (U>=1/3)", ("U>=1/3", (-2, 0, 0, F(-2,3)), F(-1, 3))),
                         ("Branch V (V>=1/3)", ("V>=1/3", (-1, F(-1,3), F(-1,3), F(-2,3)), F(-1, 3)))]:
        vv = enumerate_verts(base4 + [extra, ("g2>=0", (-1, F(-1,2), F(-1,2), F(-1,2)), F(-1, 3))], 4)
        # Check min of CS-diag on max(A2T2, QT2/A):
        vals = [((v[1]+v[2] + max(6*v[0]+2*v[3]-2*(v[1]+v[2]), 3*v[0]+2*v[3]-(v[1]+v[2])))/2 - (1 - 2*(v[1]+v[2])), v) for v in vv]
        mn, vmn = min(vals)
        print(f"  {bname}: min(CS_diag - L_tgt) = {mn} ({float(mn):+.6f}) at {vmn}")

if __name__ == "__main__":
    run_lp_analysis()
