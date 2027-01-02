import math
import cmath
from fractions import Fraction
from itertools import combinations

print("=== ROUND 6 INSPIRER PHASE 1B FOLLOW-UP PROBES ===\n")

# ----------------------------------------------------------------------
# 1. Exact Codex 26 Polytope Max gamma WITH piecewise kinks (G2 = G3)
# ----------------------------------------------------------------------
print("--- 1. Codex 26 Exact Max gamma with Kink Hyperplanes ---")
def solve_4x4(A_mat, b_vec):
    M = [[Fraction(A_mat[i][j]) for j in range(4)] + [Fraction(b_vec[i])] for i in range(4)]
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
        M[col] = [val / pv for val in M[col]]
        for r in range(4):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[col][c] for c in range(5)]
    return tuple(M[i][4] for i in range(4))

base_ineqs = [
    ((-1, 0, 0, 0), Fraction(0)),
    ((1, -1, 0, 0), Fraction(0)),
    ((0, 1, -1, 0), Fraction(0)),
    ((1, 1, 1, 3), Fraction(1)),
    ((0, -1, -1, 1), Fraction(0)),
    ((0, -1, 0, -1), Fraction(-1, 3)),
    ((-1, 1, 0, -2), Fraction(-1, 3)),
    ((Fraction(-1, 6), Fraction(1, 2), Fraction(-2, 3), Fraction(-3, 2)), Fraction(-1, 3)),
]

# Piecewise linear branches for gamma = min(G2, max(U-1/3, 3/2*(V-1/3))):
# G2 = x + y/2 + z/2 + w/2 - 1/3
# G3a = U - 1/3 = 2x + 2w/3 - 1/3
# G3b = 3/2*(V - 1/3) = 3x/2 + y/2 + z/2 + w - 1/2
# Notice G3a >= G3b <=> x/2 - y/2 - z/2 - w/3 + 1/6 >= 0 <=> 3x - 3y - 3z - 2w >= -1
# To maximize min(G2, G3) over a region R, solve LP in 5 vars (x,y,z,w,g) with g <= G2 and (g <= G3a or g <= G3b)!
def solve_5x5(A_mat, b_vec):
    M = [[Fraction(A_mat[i][j]) for j in range(5)] + [Fraction(b_vec[i])] for i in range(5)]
    for col in range(5):
        piv = None
        for r in range(col, 5):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [val / pv for val in M[col]]
        for r in range(5):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[col][c] for c in range(6)]
    return tuple(M[i][5] for i in range(5))

def max_gamma_on(extra_4d):
    best_g = Fraction(-1)
    best_pt = None
    # Two branches: g <= G3a, or g <= G3b
    g3_branches = [
        ("G3a(U)", ((-2, 0, 0, Fraction(-2, 3), 1), Fraction(-1, 3))),
        ("G3b(V)", ((Fraction(-3, 2), Fraction(-1, 2), Fraction(-1, 2), -1, 1), Fraction(-1, 2))),
    ]
    g2_ineq = ((-1, Fraction(-1, 2), Fraction(-1, 2), Fraction(-1, 2), 1), Fraction(-1, 3))
    g0_ineq = ((0, 0, 0, 0, -1), Fraction(0))
    for bname, g3_ineq in g3_branches:
        ineqs5 = [(c + (0,), rhs) for c, rhs in base_ineqs + extra_4d] + [g2_ineq, g3_ineq, g0_ineq]
        for comb in combinations(range(len(ineqs5)), 5):
            sol = solve_5x5([ineqs5[i][0] for i in comb], [ineqs5[i][1] for i in comb])
            if sol is None:
                continue
            if all(sum(Fraction(c[j]) * sol[j] for j in range(5)) <= rhs for c, rhs in ineqs5):
                if sol[4] > best_g:
                    best_g = sol[4]
                    best_pt = (bname, sol[:4])
    return best_g, best_pt

g_all, pt_all = max_gamma_on([])
g_V, pt_V = max_gamma_on([((-1, Fraction(-1, 3), Fraction(-1, 3), Fraction(-2, 3)), Fraction(-1, 3))])
g_Uo, pt_Uo = max_gamma_on([
    ((-2, 0, 0, Fraction(-2, 3)), Fraction(-1, 3)),
    ((1, Fraction(1, 3), Fraction(1, 3), Fraction(2, 3)), Fraction(1, 3)),
])
# Also what if Term 1 (U) were eliminated completely (leaving ONLY G3b(V))?
def max_gamma_V_only():
    g2_ineq = ((-1, Fraction(-1, 2), Fraction(-1, 2), Fraction(-1, 2), 1), Fraction(-1, 3))
    g3b_ineq = ((Fraction(-3, 2), Fraction(-1, 2), Fraction(-1, 2), -1, 1), Fraction(-1, 2))
    g0_ineq = ((0, 0, 0, 0, -1), Fraction(0))
    ineqs5 = [(c + (0,), rhs) for c, rhs in base_ineqs] + [g2_ineq, g3b_ineq, g0_ineq]
    best_g, best_pt = Fraction(-1), None
    for comb in combinations(range(len(ineqs5)), 5):
        sol = solve_5x5([ineqs5[i][0] for i in comb], [ineqs5[i][1] for i in comb])
        if sol is None:
            continue
        if all(sum(Fraction(c[j]) * sol[j] for j in range(5)) <= rhs for c, rhs in ineqs5):
            if sol[4] > best_g:
                best_g, best_pt = sol[4], sol[:4]
    return best_g, best_pt

g_Vonly, pt_Vonly = max_gamma_V_only()
print(f"  Full Codex 26 polytope:         max gamma = {g_all} ({float(g_all):.6f}) via {pt_all}")
print(f"  Region V >= 1/3:                max gamma = {g_V} ({float(g_V):.6f}) via {pt_V}")
print(f"  Region (U >= 1/3, V <= 1/3):    max gamma = {g_Uo} ({float(g_Uo):.6f}) via {pt_Uo}")
print(f"  If Term 1 (U) killed (V only):  max gamma = {g_Vonly} ({float(g_Vonly):.6f}) at {pt_Vonly}")
print()

# ----------------------------------------------------------------------
# 2. Clean Fejer-Anchored F_n(q) Test at Larger A (non-degenerate triple counts per q!)
# ----------------------------------------------------------------------
print("--- 2. Clean Fejer-Anchored F_n(q) Test (multiple triples per q) ---")
# At HB: A ~ H, Q ~ A^3, R = Q/H ~ A^2. Note: balls in [A, 2A) coprime to q ~ A * phi(q)/q.
# With window width 2*2R = 4Q/A, expected near neighbors per a1 is 4 * (len(a_list)/A) ~ 2-3!
# So per q, expected S3_diff(q) ~ len(a_list) * (4*phi(q)/q)^2 ~ 5*len(a_list)!
# Let's test A = 16, 24, 32, 48 on prime pairs (b,c) ~ A^{1.5} (so phi(q)/q ~ 1, zero parity thinning!).
def primes_in(lo, hi):
    out = []
    for n in range(max(2, lo), hi):
        ok = True
        for d in range(2, int(math.isqrt(n)) + 1):
            if n % d == 0:
                ok = False
                break
        if ok:
            out.append(n)
    return out

for A in [16, 24, 36, 48]:
    B = int(round(A ** 1.5))
    ps = primes_in(B, 2 * B)
    # Take up to 250 prime pairs (b < c)
    pairs = []
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            pairs.append((ps[i], ps[j]))
            if len(pairs) >= 250:
                break
        if len(pairs) >= 250:
            break
    S3_tot = 0
    abs_F1 = 0.0
    abs_F2 = 0.0
    sig_S1 = 0j
    for b, c in pairs:
        q = b * c
        s = b + c
        R = max(1, q // A)
        invs = sorted((pow(a, -1, q), a) for a in range(A, 2 * A))
        s_inv = pow(s, -1, q)
        F1_q = 0j
        F2_q = 0j
        c_q = 0
        L = len(invs)
        for idx, (r1, a1) in enumerate(invs):
            # Count others within cyclic distance <= 2*R
            near = 0
            for jdx, (r2, a2) in enumerate(invs):
                if jdx == idx:
                    continue
                d = abs(r2 - r1)
                if d > q - d:
                    d = q - d
                if d <= 2 * R:
                    near += 1
            if near >= 2:
                w = near * (near - 1)
                c_q += w
                F1_q += w * cmath.exp(2j * math.pi * r1 / q)
                F2_q += w * cmath.exp(2j * math.pi * 2 * r1 / q)
        S3_tot += c_q
        abs_F1 += abs(F1_q)
        abs_F2 += abs(F2_q)
        sig_S1 += F1_q * cmath.exp(2j * math.pi * s_inv / q)
    avg_cq = S3_tot / max(1, len(pairs))
    print(f"  A={A:2d}, B={B:3d}, #q={len(pairs):3d}, avg c_q={avg_cq:6.1f}: sum|F_1|/S3={abs_F1/S3_tot:.4f}, sum|F_2|/S3={abs_F2/S3_tot:.4f}, |S(1)|/S3={abs(sig_S1)/S3_tot:.4f} (A^-0.5={A**-0.5:.4f})")
print()

# ----------------------------------------------------------------------
# 3. Track C: Gauss-Reduction Bilinear Identity on x^2 + a*t = d1*d2
# ----------------------------------------------------------------------
print("--- 3. Track C: Gauss-Reduction Bilinear Identity 4*alpha*(x+d1) == U*(U+V) (mod t) ---")
def gauss_reduce_with_matrix(A0, B0, C0):
    # Reduce positive-definite binary quadratic form (A0, B0, C0) with disc = B0^2 - 4*A0*C0 < 0
    # Track M in SL_2(Z) such that Q_red(M^{-1} v) = Q(v), i.e., Q(u,v) = Q_red(p*u + r*v, q*u + s*v)
    # Wait: start with M = I, Q = Q_orig. Operations on Q:
    # S: (u,v) -> (-v, u): (A, B, C) -> (C, -B, A)
    # T^k: (u,v) -> (u + k*v, v): (A, B, C) -> (A, B + 2*k*A, A*k^2 + B*k + C)
    # Track Q_orig(u,v) = Q_curr(a*u + b*v, c*u + d*v):
    # Initially Q_curr = Q_orig, (a,b; c,d) = (1,0; 0,1).
    # If Q_new(X, Y) = Q_curr(-Y, X), then Q_curr(x, y) = Q_new(y, -x), so new (a,b; c,d) = (c, d; -a, -b).
    # If Q_new(X, Y) = Q_curr(X + k*Y, Y), then Q_curr(x, y) = Q_new(x - k*y, y), so new (a,b; c,d) = (a - k*c, b - k*d; c, d).
    A, B, C = A0, B0, C0
    p, r, q, s = 1, 0, 0, 1
    while True:
        # Normalize -A < B <= A
        if B <= -A or B > A:
            # Find k such that -A < B + 2*k*A <= A
            k = -((B + A - 1) // (2 * A))
            while B + 2 * k * A > A:
                k -= 1
            while B + 2 * k * A <= -A:
                k += 1
            C = A * k * k + B * k + C
            B = B + 2 * k * A
            p, r = p - k * q, r - k * s
        if A > C or (A == C and B < 0):
            A, B, C = C, -B, A
            p, r, q, s = q, s, -p, -r
        else:
            break
    # Verify Q_orig(u, v) = Q_red(p*u + r*v, q*u + s*v)
    assert p * s - r * q == 1
    assert A * p * p + B * p * q + C * q * q == A0
    assert A * r * r + B * r * s + C * s * s == C0
    assert 2 * A * p * r + B * (p * s + q * r) + 2 * C * q * s == B0
    return (A, B, C), (p, r, q, s)

checked_g = 0
alpha_small = 0
alpha_vals = []
for a in [5, 7, 11, 13]:
    K = a
    T = int(round(a ** 1.5))
    D1 = a ** 3
    for t in range(T, T + 8):
        for k in range(K, 2 * K):
            x = a * a * k - a * t + 1
            R = x * x + a * t
            # Find divisors d1 in [D1//2, 2*D1]
            for d1 in range(max(1, D1 // 2), min(R, 2 * D1) + 1):
                if R % d1 == 0:
                    d2 = R // d1
                    (al, be, ga), (p, r, q, s) = gauss_reduce_with_matrix(d1, 2 * x, d2)
                    assert be * be - 4 * al * ga == -4 * a * t
                    U = 2 * al * p + be * q
                    V = 2 * al * r + be * s
                    assert U * s - V * q == 2 * al
                    assert U * U + 4 * a * t * q * q == 4 * al * d1
                    assert V * V + 4 * a * t * s * s == 4 * al * d2
                    assert U * V + 4 * a * t * q * s == 4 * al * x
                    assert (4 * al * (x + d1) - U * (U + V)) % t == 0
                    checked_g += 1
                    alpha_vals.append(al / math.sqrt(a * t))
                    if al == 1:
                        alpha_small += 1
print(f"  Verified Gauss-reduction bilinear identity on {checked_g} exact (a,t,k,d1) tuples: 0 failures.")
if alpha_vals:
    alpha_vals.sort()
    print(f"  alpha / sqrt(at) quantiles: min={alpha_vals[0]:.3f}, med={alpha_vals[len(alpha_vals)//2]:.3f}, max={alpha_vals[-1]:.3f}, frac(alpha=1)={alpha_small/checked_g:.3f}")
