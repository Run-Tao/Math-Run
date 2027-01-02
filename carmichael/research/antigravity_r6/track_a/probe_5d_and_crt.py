"""Phase 1 deep probe:
1. Full 5D polytope analysis of Codex 26 (including g2=g3 faces) and exact comparison
   of all natural triple/pair bounds against L_tgt = X / Q^2.
2. Exact algebraic verification of the full-equation triple congruence
   s + m1*q0 + lambda*a1*(a2+a3) == R0 (mod lcm(a1,a2,a3))
   and measurement of relaxed-vs-full survival rates on synthetic boxes.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm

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

def analyze_5d_polytope():
    # Variables: (x, y, z, w, g) where g <= g2 and g <= g3 (in two branches: U-branch or V-branch)
    # Wait: g3 = max(u_g, v_g), so g <= g3 means EITHER g <= u_g OR g <= v_g.
    base_ineqs = [
        ("x>=0",       (-1, 0, 0, 0, 0), F(0)),
        ("x<=y",       (1, -1, 0, 0, 0), F(0)),
        ("y<=z",       (0, 1, -1, 0, 0), F(0)),
        ("w>=0",       (0, 0, 0, -1, 0), F(0)),
        ("g>=0",       (0, 0, 0, 0, -1), F(0)),
        ("V0<=1",      (1, 1, 1, 3, 0),  F(1)),
        ("M<=Q",       (0, -1, -1, 1, 0), F(0)),
        ("B1>=1/3",    (0, -1, 0, -1, 0), F(-1, 3)),
        ("B2>=1/3",    (-1, 1, 0, -2, 0), F(-1, 3)),
        ("R>=1/3",     (F(-1,6), F(1,2), F(-2,3), F(-3,2), 0), F(-1, 3)),
        ("g<=g2",      (-1, F(-1,2), F(-1,2), F(-1,2), 1), F(-1, 3)),
    ]
    branches = [
        ("Branch g<=u_g", ("g<=u_g", (-2, 0, 0, F(-2,3), 1), F(-1, 3))),
        ("Branch g<=v_g", ("g<=v_g", (F(-3,2), F(-1,2), F(-1,2), -1, 1), F(-1, 2))),
    ]
    all_pos_verts = {}
    for bname, extra in branches:
        ineqs = base_ineqs + [extra]
        verts = set()
        for comb in combinations(range(len(ineqs)), 5):
            A_mat = [ineqs[i][1] for i in comb]
            b_vec = [ineqs[i][2] for i in comb]
            sol = solve_nxn(A_mat, b_vec)
            if sol is None:
                continue
            if all(sum(row[j]*sol[j] for j in range(5)) <= rhs for _, row, rhs in ineqs):
                verts.add(sol)
        pos = [v for v in verts if v[4] > 0]
        print(f"=== {bname}: {len(verts)} total vertices, {len(pos)} with g > 0 ===")
        for v in sorted(pos, key=lambda t: -t[4]):
            x, y, z, w, g = v
            q = y + z
            k = w - x
            h = x + w - y
            t = 2*x + w - q
            L_tgt = 1 - 2*q
            a2t2 = 2*x + 2*t
            qt2a = q + 2*t - x
            # Check lcm(a1,a2,a3) >= A^3 / G^3 vs M, C, Q:
            L123_min = 3*x - 3*g
            print(f"  g={g} ({float(g):.5f}) | (x,y,z,w)=({x},{y},{z},{w})")
            print(f"    Q={q}, K={k}, H={h}, T={t} | 3x-w={3*x-w}, 3x-z={3*x-z}, 3x-Q={3*x-q}, 3x-3g-z={L123_min-z}, 3x-3g-w={L123_min-w}")
            print(f"    L_tgt={L_tgt} | A2T2-tgt={a2t2-L_tgt} | QT2/A-tgt={qt2a-L_tgt} | QK3-tgt={q+3*k-L_tgt} | M3-tgt={3*w-L_tgt}")
            # Also check Codex 26's bound on A^2 M / G^2? No, check A^2 T^2 vs Q T^2 / A
            all_pos_verts[v[:4]] = max(all_pos_verts.get(v[:4], F(0)), g)

    # Check minimum over ALL surviving points (g >= 0) of key exponent gaps:
    print("\n=== Extrema across ALL surviving (x,y,z,w) with g >= 0 ===")
    # Collect all 4D vertices of the union of the two branches (with g>=0)
    four_d_verts = set()
    for bname, extra in branches:
        ineqs = base_ineqs + [extra]
        for comb in combinations(range(len(ineqs)), 5):
            sol = solve_nxn([ineqs[i][1] for i in comb], [ineqs[i][2] for i in comb])
            if sol is not None and all(sum(row[j]*sol[j] for j in range(5)) <= rhs for _, row, rhs in ineqs):
                four_d_verts.add(sol)
    for label, fn in [
        ("3x - z (A^3/C)", lambda x,y,z,w,g: 3*x - z),
        ("3x - w (A^3/M)", lambda x,y,z,w,g: 3*x - w),
        ("3x - Q (A^3/Q)", lambda x,y,z,w,g: 3*x - (y+z)),
        ("3x - 3g - z (lcm_min/C)", lambda x,y,z,w,g: 3*x - 3*g - z),
        ("3x - 3g - w (lcm_min/M)", lambda x,y,z,w,g: 3*x - 3*g - w),
        ("2x - z (A^2/C)", lambda x,y,z,w,g: 2*x - z),
        ("2x - w (A^2/M)", lambda x,y,z,w,g: 2*x - w),
        ("x + y - w (AB/M)", lambda x,y,z,w,g: x + y - w),
        ("A2T2 - L_tgt", lambda x,y,z,w,g: 6*x + 2*w - 1),
        ("QT2/A - L_tgt", lambda x,y,z,w,g: 3*x + y + z + 2*w - 1),
        ("g", lambda x,y,z,w,g: g),
        ("K = w - x", lambda x,y,z,w,g: w - x),
        ("H = x + w - y", lambda x,y,z,w,g: x + w - y),
        ("T = 2x + w - y - z", lambda x,y,z,w,g: 2*x + w - y - z),
        ("M/Q = w - y - z", lambda x,y,z,w,g: w - y - z),
    ]:
        vals = [(fn(*v), v) for v in four_d_verts]
        mn, vmn = min(vals, key=lambda p: p[0])
        mx, vmx = max(vals, key=lambda p: p[0])
        print(f"  {label:28s}: min = {str(mn):8s} ({float(mn):+.4f}), max = {str(mx):8s} ({float(mx):+.4f})")

def test_congruence_and_survival():
    print("\n=== Testing exact triple congruence & relaxed-vs-full survival (b<c<=100, pairwise coprime a_i) ===")
    relaxed_triples = 0
    full_triples = 0
    checked_cong = 0
    # Also check: among relaxed triples with m_i in (0, q) and m_i < M_cut:
    for b in range(5, 85):
        for c in range(b+1, 100):
            if gcd(b, c) != 1:
                continue
            q, s = b*c, b+c
            # Impose a modest M_cut = q // 2 so M < Q genuinely
            M_cut = q // 2
            rel_sols = []
            full_set = set()
            for a in range(2, b):
                if gcd(a, q) != 1:
                    continue
                m0 = (-pow(a, -1, q) - pow(s, -1, q)) % q
                if 0 < m0 < M_cut:
                    rel_sols.append((a, m0))
                    if (m0 * q + s) % a == 0:
                        full_set.add(a)
            for (a1, m1), (a2, m2), (a3, m3) in combinations(rel_sols, 3):
                if gcd(a1, a2) != 1 or gcd(a1, a3) != 1 or gcd(a2, a3) != 1:
                    continue
                relaxed_triples += 1
                if a1 in full_set and a2 in full_set and a3 in full_set:
                    full_triples += 1
                    # Verify exact congruence s + m1*q0 + lam*a1*(a2+a3) == R0^(0) mod (a1*a2*a3)
                    t12 = (a1*a2*(m2-m1) + a1 - a2) // q
                    t13 = (a1*a3*(m3-m1) + a1 - a3) // q
                    t23 = (a2*a3*(m3-m2) + a2 - a3) // q
                    # Reconstruct q0 mod a1*a2*a3 from q*tij == ai-aj mod ai*aj (wait: gcd(tij, ai*aj) can divide!)
                    # Even without dividing, check directly for q = q0 + lam*A123 where q0 = q % A123:
                    A123 = a1 * a2 * a3
                    q0 = q % A123
                    lam = (q - q0) // A123
                    # Note: q0*t12 == a1-a2 mod a1*a2, so d12_0 is an integer!
                    d12_0, r1 = divmod(q0 * t12 - a1 + a2, a1 * a2)
                    d13_0, r2 = divmod(q0 * t13 - a1 + a3, a1 * a3)
                    assert r1 == 0 and r2 == 0
                    # Check R0^(0) mod a1, a2, a3:
                    # mod a1: 0
                    # mod a2: -d12_0 * q0
                    # mod a3: -d13_0 * q0
                    lhs = s + m1 * q0 + lam * a1 * (a2 + a3)
                    assert lhs % a1 == 0
                    assert (lhs + d12_0 * q0) % a2 == 0
                    assert (lhs + d13_0 * q0) % a3 == 0
                    checked_cong += 1
    print(f"Pairwise-coprime relaxed triples (M<Q/2): {relaxed_triples}")
    print(f"Full-equation triples among them:         {full_triples} (ratio {full_triples/max(1,relaxed_triples):.6f})")
    print(f"Exact CRT congruence verified on:         {checked_cong}/{full_triples}")

if __name__ == "__main__":
    analyze_5d_polytope()
    test_congruence_and_survival()
