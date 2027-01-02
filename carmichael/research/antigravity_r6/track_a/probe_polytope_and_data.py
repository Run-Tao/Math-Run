"""Phase 1 probe: exact vertex enumeration of Codex 26 surviving polytope
and empirical inspection of fibers with >=3 solutions in c3_1e14.csv
and small-box genuine integer solutions.
"""
import csv
from fractions import Fraction as F
from itertools import combinations
from math import gcd
import os

def solve_4x4(A, b):
    """Exact Gaussian elimination over Q for 4x4 system."""
    M = [[F(A[i][j]) for j in range(4)] + [F(b[i])] for i in range(4)]
    for col in range(4):
        piv = None
        for r in range(col, 4):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        div = M[col][col]
        M[col] = [x / div for x in M[col]]
        for r in range(4):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[col][c] for c in range(5)]
    return tuple(M[i][4] for i in range(4))

def enumerate_polytope():
    # Variables: (x, y, z, w) = log_X(A, B, C, M)
    # Inequalities A_row . v <= rhs
    ineqs = [
        ("x>=0",       (-1, 0, 0, 0), F(0)),
        ("x<=y",       (1, -1, 0, 0), F(0)),
        ("y<=z",       (0, 1, -1, 0), F(0)),
        ("w>=0",       (0, 0, 0, -1), F(0)),
        ("V0<=1",      (1, 1, 1, 3),  F(1)),
        ("M<=Q",       (0, -1, -1, 1), F(0)),
        ("B1>=1/3",    (0, -1, 0, -1), F(-1, 3)),
        ("B2>=1/3",    (-1, 1, 0, -2), F(-1, 3)),
        ("R>=1/3",     (F(-1,6), F(1,2), F(-2,3), F(-3,2)), F(-1, 3)),
        # Also g2 >= 0: x + (y+z+w)/2 >= 1/3
        ("g2>=0",      (-1, F(-1,2), F(-1,2), F(-1,2)), F(-1, 3)),
    ]
    # Note: surviving domain also has max(U, V) >= 1/3, which is union of two half-spaces:
    # Branch U: 2x + 2w/3 >= 1/3
    # Branch V: x + (y+z+2w)/3 >= 1/3
    for name, extra in [
        ("Branch U (2x+2w/3 >= 1/3)", ("U>=1/3", (-2, 0, 0, F(-2,3)), F(-1, 3))),
        ("Branch V (x+(y+z+2w)/3 >= 1/3)", ("V>=1/3", (-1, F(-1,3), F(-1,3), F(-2,3)), F(-1, 3))),
    ]:
        all_ineqs = ineqs + [extra]
        verts = set()
        for comb in combinations(range(len(all_ineqs)), 4):
            A_mat = [all_ineqs[i][1] for i in comb]
            b_vec = [all_ineqs[i][2] for i in comb]
            sol = solve_4x4(A_mat, b_vec)
            if sol is None:
                continue
            if all(sum(row[j]*sol[j] for j in range(4)) <= rhs for _, row, rhs in all_ineqs):
                verts.add(sol)
        print(f"=== {name}: {len(verts)} vertices ===")
        for v in sorted(verts):
            x, y, z, w = v
            q = y + z
            g2 = x + (q + w)/2 - F(1,3)
            u_g = 2*x + F(2,3)*w - F(1,3)
            v_g = F(3,2)*(x + (q + 2*w)/3 - F(1,3))
            g3 = max(u_g, v_g)
            g = max(F(0), min(g2, g3))
            # T = A^2 M / Q
            t_exp = 2*x + w - q
            # H = A M / B
            h_exp = x + w - y
            # K = M / A
            k_exp = w - x
            # Codex 24 L(1) terms:
            L_term1 = 2*x + 2*t_exp  # A^2 T^2
            L_term2 = q + 2*t_exp - x  # Q T^2 / A
            L_target = 1 - 2*q  # X / Q^2
            # Excess over target:
            ex1 = L_term1 - L_target
            ex2 = L_term2 - L_target
            # Check A^3 vs Q, A^3 vs C, etc.
            print(f"  (x,y,z,w)=({x},{y},{z},{w}) | Q={q}, g2={g2}, g3={g3}, G={g}")
            print(f"     K={k_exp}, H={h_exp}, T={t_exp}, 3x-Q={3*x-q}, 3x-z={3*x-z}")
            print(f"     L_tgt={L_target} | A2T2={L_term1} (ex={ex1}) | QT2/A={L_term2} (ex={ex2})")

def check_csv():
    path = str(__import__("pathlib").Path(__file__).resolve().parents[3] / "empirical" / "c3_1e14.csv")
    fibers = {}
    with open(path, "r") as f:
        r = csv.DictReader(f)
        for row in r:
            a, b, c = int(row["a"]), int(row["b"]), int(row["c"])
            m, k, h = int(row["m"]), int(row["k"]), int(row["h"])
            fibers.setdefault((b, c), []).append((a, m, k, h))
    print("\n=== c3_1e14.csv fiber multiplicities ===")
    dist = {}
    for bc, lst in fibers.items():
        dist[len(lst)] = dist.get(len(lst), 0) + 1
    print("Fiber size distribution:", sorted(dist.items()))
    for bc, lst in sorted(fibers.items()):
        if len(lst) >= 3:
            b, c = bc
            q, s = b*c, b+c
            gcds = [gcd(lst[i][0], lst[j][0]) for i in range(len(lst)) for j in range(i+1, len(lst))]
            print(f"  (b,c)={bc}, q={q}, s={s}, n={len(lst)}, a_list={[t[0] for t in lst]}, pair_gcds={gcds}")

def small_box_triples():
    print("\n=== Small-box genuine integer solutions (b<c<=120, a<b, m<q) ===")
    coprime_triples = []
    all_triples = 0
    for b in range(5, 100):
        for c in range(b+1, 120):
            if gcd(b, c) != 1:
                continue
            q, s = b*c, b+c
            sols = []
            for a in range(2, b):
                if gcd(a, q) != 1:
                    continue
                # Full equation: m*(q+a*s) + (a+s) = 0 mod (a*q)
                # Note gcd(q+a*s, a*q) = gcd(q, a)*gcd(a*s, q) = 1 since (a,q)=1 and (s,q)=1!
                m = (-(a+s) * pow(q + a*s, -1, a*q)) % (a*q)
                if 0 < m < q:
                    k = (m*(q + a*s) + a + s) // (a*q)
                    h = a*k - m
                    assert h*q == (a*m + 1)*s + a
                    sols.append((a, m, k, h))
            if len(sols) >= 3:
                for (a1,m1,k1,h1), (a2,m2,k2,h2), (a3,m3,k3,h3) in combinations(sols, 3):
                    all_triples += 1
                    # Verify exact identities!
                    for (ai,mi,ki,hi), (aj,mj,kj,hj) in [((a1,m1,k1,h1),(a2,m2,k2,h2)),
                                                        ((a1,m1,k1,h1),(a3,m3,k3,h3)),
                                                        ((a2,m2,k2,h2),(a3,m3,k3,h3))]:
                        tij, rem = divmod(ai*aj*(mj - mi) + ai - aj, q)
                        assert rem == 0 and tij != 0
                        assert ai*hj - aj*hi == s * tij
                        assert hi*(aj*mj + 1) - hj*(ai*mi + 1) == tij
                    if gcd(a1,a2)==1 and gcd(a1,a3)==1 and gcd(a2,a3)==1:
                        coprime_triples.append((b, c, q, s, (a1,m1,k1,h1), (a2,m2,k2,h2), (a3,m3,k3,h3)))
    print(f"Total unordered triples: {all_triples}, pairwise-coprime triples: {len(coprime_triples)}")
    for item in coprime_triples[:10]:
        b, c, q, s, t1, t2, t3 = item
        a1,m1,k1,h1 = t1
        a2,m2,k2,h2 = t2
        a3,m3,k3,h3 = t3
        t12 = (a1*a2*(m2-m1)+a1-a2)//q
        t13 = (a1*a3*(m3-m1)+a1-a3)//q
        t23 = (a2*a3*(m3-m2)+a2-a3)//q
        print(f"  (b,c)=({b},{c}) q={q} s={s} | a=({a1},{a2},{a3}) m=({m1},{m2},{m3}) k=({k1},{k2},{k3}) h=({h1},{h2},{h3}) t=({t12},{t13},{t23})")

if __name__ == "__main__":
    enumerate_polytope()
    check_csv()
    small_box_triples()
