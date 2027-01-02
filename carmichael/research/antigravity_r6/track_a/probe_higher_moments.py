"""Test higher moments S_r (r=3,4,5,6,...) on Codex 26 surviving polytope
and check exact geometry of Branch U vs Branch V, plus empirical distribution
of Y_{bc} and pairwise-coprime triples.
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

def test_higher_moments():
    # Surviving polytope of Codex 26:
    # Check if S_r (r>=4) for pairwise-coprime r-tuples:
    #   S_r <= A^2 T^{r-1} + Q T^{r-1} / A^{r-2}
    #   Holder: N <= Q + A^2 M^{1-1/r} + A Q^{1/r} M^{1-1/r}
    # beats 1/3 at ANY point of Codex 26's surviving polytope!
    # Surviving polytope has:
    #   0 <= x <= y <= z, w >= 0, x+y+z+3w <= 1, w <= y+z,
    #   y+w >= 1/3, x-y+2w >= 1/3, R >= 1/3, g2 >= 0,
    #   AND max(U, V) >= 1/3.
    # For S_r to beat 1/3 at a point, we need BOTH:
    #   U_r := 2x + (1 - 1/r)*w < 1/3
    #   V_r := x + (y+z)/r + (1 - 1/r)*w < 1/3
    # Notice U_r > U_3 = 2x + (2/3)*w for r >= 4 (since w > 0)!
    # So U_r < 1/3 ALREADY requires U_3 < 1/3!
    # Therefore, any point pruned by S_r (r>=4) MUST be in Branch V with U_3 < 1/3 and V_3 >= 1/3!
    base = [
        ("x>=0",     (-1, 0, 0, 0), F(0)),
        ("x<=y",     (1, -1, 0, 0), F(0)),
        ("y<=z",     (0, 1, -1, 0), F(0)),
        ("w>=0",     (0, 0, 0, -1), F(0)),
        ("V0<=1",    (1, 1, 1, 3),  F(1)),
        ("M<=Q",     (0, -1, -1, 1), F(0)),
        ("B1>=1/3",  (0, -1, 0, -1), F(-1, 3)),
        ("B2>=1/3",  (-1, 1, 0, -2), F(-1, 3)),
        ("R>=1/3",   (F(-1,6), F(1,2), F(-2,3), F(-3,2)), F(-1, 3)),
        ("g2>=0",    (-1, F(-1,2), F(-1,2), F(-1,2)), F(-1, 3)),
        ("V3>=1/3",  (-1, F(-1,3), F(-1,3), F(-2,3)), F(-1, 3)),
        ("U3<=1/3",  (2, 0, 0, F(2,3)), F(1, 3)),
    ]
    verts = set()
    for comb in combinations(range(len(base)), 4):
        sol = solve_nxn([base[i][1] for i in comb], [base[i][2] for i in comb])
        if sol is not None and all(sum(r[j]*sol[j] for j in range(4)) <= rhs for _, r, rhs in base):
            verts.add(sol)
    print(f"=== Subregion (V3 >= 1/3 AND U3 <= 1/3): {len(verts)} vertices ===")
    for v in sorted(verts):
        x, y, z, w = v
        q = y + z
        u3 = 2*x + F(2,3)*w
        v3 = x + (q + 2*w)/3
        u4 = 2*x + F(3,4)*w
        v4 = x + (q + 3*w)/4
        u5 = 2*x + F(4,5)*w
        v5 = x + (q + 4*w)/5
        g2 = x + (q+w)/2 - F(1,3)
        g3 = max(u3 - F(1,3), F(3,2)*(v3 - F(1,3)))
        g = max(F(0), min(g2, g3))
        print(f"  v=({x},{y},{z},{w}) | g={g} | U3-1/3={u3-F(1,3)}, V3-1/3={v3-F(1,3)} | U4-1/3={u4-F(1,3)}, V4-1/3={v4-F(1,3)}")

    # Check if there exists ANY point in Branch V with max(U4, V4) < 1/3 AND V3 > 1/3!
    # Minimize max(U4, V4) over {V3 >= 1/3, all base except U3<=1/3}:
    print("\n=== Checking if ANY surviving point (V3 > 1/3) has U_r < 1/3 for r=4,5 ===")
    for r in [4, 5, 6]:
        # Minimize U_r over Branch V (V3 >= 1/3)
        brV = base[:-1] # remove U3<=1/3
        vV = set()
        for comb in combinations(range(len(brV)), 4):
            sol = solve_nxn([brV[i][1] for i in comb], [brV[i][2] for i in comb])
            if sol is not None and all(sum(row[j]*sol[j] for j in range(4)) <= rhs for _, row, rhs in brV):
                vV.add(sol)
        vals = [(2*v[0] + F(r-1, r)*v[3] - F(1,3), v) for v in vV]
        mn, vmn = min(vals)
        print(f"  r={r}: min(U_r - 1/3) over Branch V = {mn} ({float(mn):+.6f}) at {vmn}")

if __name__ == "__main__":
    test_higher_moments()
