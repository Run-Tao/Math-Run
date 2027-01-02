import csv
import math
import cmath
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import numpy as np

print("=== ROUND 6 INSPIRER PHASE 1 PROBE SUITE ===\n")

# ----------------------------------------------------------------------
# PROBE A: Track A (Codex 26 L(G)) — Exact Identities, Polytope LP, & Tier Comparison
# ----------------------------------------------------------------------
print("--- PROBE A: Track A (Codex 26 L(G) Identities & Polytope Audit) ---")

# A1. Check exact identities on c3_1e14.csv and synthetic full-equation solutions
csv_path = str(__import__("pathlib").Path(__file__).resolve().parents[3] / "empirical" / "c3_1e14.csv")
fibers_csv = defaultdict(list)
with open(csv_path, newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        a = int(row["a"]); b = int(row["b"]); c = int(row["c"])
        m = int(row["m"]); k = int(row["k"]); h = int(row["h"])
        # Verify E1 equation and h = a*k - m
        assert k * a * b * c == m * (a * b + a * c + b * c) + a + b + c
        assert h == a * k - m
        fibers_csv[(b, c)].append((a, m, k, h))

# Also generate synthetic full-equation integer solutions (no primality needed) for small (b,c)
fibers_syn = defaultdict(list)
for b in range(2, 45):
    for c in range(b + 1, 60):
        if math.gcd(b, c) != 1:
            continue
        q = b * c
        s = b + c
        for a in range(1, b):
            if math.gcd(a, q) != 1:
                continue
            # Solve m*(a*s + q) + a + s == 0 (mod a*q) => wait: m*a*s + a + s == 0 (mod q), m*q + s == 0 (mod a)
            # First m mod q: m == -inv(a, q) - inv(s, q) (mod q)
            m0 = (-pow(a, -1, q) - pow(s, -1, q)) % q
            if m0 == 0:
                continue
            # Check m0*q + s == 0 (mod a)
            if (m0 * q + s) % a != 0:
                continue
            m = m0
            num = m * (a * s + q) + a + s
            assert num % (a * q) == 0
            k = num // (a * q)
            h = a * k - m
            assert h * q == (a * m + 1) * s + a
            fibers_syn[(b, c)].append((a, m, k, h))

def verify_fiber_identities(fibers, label):
    pair_cnt = 0
    triple_cnt = 0
    coprime_triple_cnt = 0
    for (b, c), lst in fibers.items():
        if len(lst) < 2:
            continue
        q = b * c
        s = b + c
        for (a1, m1, k1, h1), (a2, m2, k2, h2) in combinations(lst, 2):
            num = a1 * a2 * (m2 - m1) + a1 - a2
            assert num % q == 0
            t12 = num // q
            # Identity 1: t12 = h1*(a2*m2+1) - h2*(a1*m1+1)
            assert t12 == h1 * (a2 * m2 + 1) - h2 * (a1 * m1 + 1)
            # Identity 2: s*t12 = a1*h2 - a2*h1
            assert s * t12 == a1 * h2 - a2 * h1
            # Identity 3: discriminant identity
            assert (a1 * h2 - a2 * h1) ** 2 - 4 * t12 * (a1 * a2 * (m2 - m1) + a1 - a2) == ((c - b) * t12) ** 2
            pair_cnt += 1
        if len(lst) >= 3:
            for (a1, m1, k1, h1), (a2, m2, k2, h2), (a3, m3, k3, h3) in combinations(lst, 3):
                # 3x3 determinant = 0
                det3 = (
                    h1 * ((a2 * m2 + 1) * a3 - (a3 * m3 + 1) * a2)
                    - (a1 * m1 + 1) * (h2 * a3 - h3 * a2)
                    + a1 * (h2 * (a3 * m3 + 1) - h3 * (a2 * m2 + 1))
                )
                assert det3 == 0
                triple_cnt += 1
                if math.gcd(a1, a2) == 1 and math.gcd(a1, a3) == 1 and math.gcd(a2, a3) == 1:
                    coprime_triple_cnt += 1
                    # Verify Z = m1*q + s mod a1*a2*a3
                    Z = m1 * q + s
                    d12 = m2 - m1
                    d13 = m3 - m1
                    assert Z % a1 == 0
                    assert (Z + q * d12) % a2 == 0
                    assert (Z + q * d13) % a3 == 0
    print(f"  [{label}] Verified {pair_cnt} pairs, {triple_cnt} triples ({coprime_triple_cnt} pairwise coprime): 0 failures.")

verify_fiber_identities(fibers_csv, "c3_1e14.csv")
verify_fiber_identities(fibers_syn, "synthetic M<Q")

# A2. Exact Fraction Polytope Vertex Enumeration for Codex 26
# Variables: (x, y, z, w) = log_X(A, B, C, M)
# Surviving box constraints from Codex 26 §2:
#   0 <= x <= y <= z
#   V0 = x + y + z + 3w <= 1
#   w <= y + z   (M <= Q)
#   B1 = y + w >= 1/3
#   B2 = x - y + 2w >= 1/3
#   R  = x/6 - y/2 + 2z/3 + 3w/2 >= 1/3
# Plus either U = 2x + 2w/3 >= 1/3 OR V = x + (y+z+2w)/3 >= 1/3.

def solve_4x4(A_mat, b_vec):
    # Exact Gaussian elimination with Fractions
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
    # form: a*x + b*y + c*z + d*w <= rhs
    ((-1, 0, 0, 0), Fraction(0)),                        # x >= 0
    ((1, -1, 0, 0), Fraction(0)),                        # x <= y
    ((0, 1, -1, 0), Fraction(0)),                        # y <= z
    ((1, 1, 1, 3), Fraction(1)),                         # V0 <= 1
    ((0, -1, -1, 1), Fraction(0)),                       # w <= y+z
    ((0, -1, 0, -1), Fraction(-1, 3)),                   # B1 >= 1/3
    ((-1, 1, 0, -2), Fraction(-1, 3)),                   # B2 >= 1/3
    ((Fraction(-1, 6), Fraction(1, 2), Fraction(-2, 3), Fraction(-3, 2)), Fraction(-1, 3)),  # R >= 1/3
]

def enum_vertices(extra_ineqs):
    ineqs = base_ineqs + extra_ineqs
    verts = set()
    for comb in combinations(range(len(ineqs)), 4):
        A_m = [ineqs[i][0] for i in comb]
        b_v = [ineqs[i][1] for i in comb]
        sol = solve_4x4(A_m, b_v)
        if sol is None:
            continue
        ok = True
        for coeffs, rhs in ineqs:
            val = sum(Fraction(coeffs[j]) * sol[j] for j in range(4))
            if val > rhs:
                ok = False
                break
        if ok:
            verts.add(sol)
    return sorted(verts)

def g_vals(pt):
    x, y, z, w = pt
    g2 = x + (w + y + z) / 2 - Fraction(1, 3)
    u = 2 * x + Fraction(2, 3) * w
    v = x + (y + z + 2 * w) / 3
    g3 = max(u - Fraction(1, 3), Fraction(3, 2) * (v - Fraction(1, 3)))
    g = max(Fraction(0), min(g2, g3))
    # Also check Q*T^2/A - (1 - 2Q) = 3x + y + z + 2w - 1 = 3V - 1
    # And A^2*T^2 - (1 - 2Q) = 6x + 2w - 1 = 3U - 1
    # And A^2 - M = 2x - w
    return g, g2, g3, u, v, 2 * x - w

verts_V = enum_vertices([((-1, Fraction(-1, 3), Fraction(-1, 3), Fraction(-2, 3)), Fraction(-1, 3))]) # V >= 1/3
verts_U_only = enum_vertices([
    ((-2, 0, 0, Fraction(-2, 3)), Fraction(-1, 3)), # U >= 1/3
    ((1, Fraction(1, 3), Fraction(1, 3), Fraction(2, 3)), Fraction(1, 3)), # V <= 1/3
])

print(f"  Region V >= 1/3: {len(verts_V)} vertices.")
max_g_V = max(g_vals(p)[0] for p in verts_V)
min_2x_w_V = min(g_vals(p)[5] for p in verts_V)
max_g_V_pt = [p for p in verts_V if g_vals(p)[0] == max_g_V][0]
print(f"    max gamma on V>=1/3: {max_g_V} ({float(max_g_V):.6f}) at {max_g_V_pt}")
print(f"    min (2x - w) = log_X(A^2/M) on V>=1/3: {min_2x_w_V} (always >= 0; > 0 iff V>1/3 when V0=1)")

print(f"  Region U >= 1/3, V <= 1/3: {len(verts_U_only)} vertices.")
if verts_U_only:
    max_g_Uo = max(g_vals(p)[0] for p in verts_U_only)
    max_g_Uo_pt = [p for p in verts_U_only if g_vals(p)[0] == max_g_Uo][0]
    min_3x_yz = min(3 * p[0] - p[1] - p[2] for p in verts_U_only)
    print(f"    max gamma on (U>=1/3, V<=1/3): {max_g_Uo} ({float(max_g_Uo):.6f}) at {max_g_Uo_pt}")
    print(f"    min log_X(A^3/Q) on (U>=1/3, V<=1/3): {min_3x_yz} ({float(min_3x_yz):.6f})")

# Check difference-only vs anchored vs full-equation counts on a small box
print("  Empirical 3-tier comparison on small box (B in [12,24), C in [12,24), A in [6,12), M in [4,10)):")
s3_diff = 0
s3_anch = 0
s3_full = 0
n_fibers = 0
for b in range(12, 24):
    for c in range(b + 1, 24):
        if math.gcd(b, c) != 1:
            continue
        q = b * c
        s = b + c
        n_fibers += 1
        # Collect residues r_a = (-inv(a,q)) mod q for a in [6,12) coprime to q
        a_list = [a for a in range(6, 12) if math.gcd(a, q) == 1]
        invs = {a: (-pow(a, -1, q)) % q for a in a_list}
        s_inv = (-pow(s, -1, q)) % q
        # Anchored: m_a = (invs[a] + s_inv) % q in [4, 10)
        anch_a = [a for a in a_list if 4 <= (invs[a] + s_inv) % q < 10]
        full_a = [a for a in anch_a if (((invs[a] + s_inv) % q) * q + s) % a == 0]
        # Ordered distinct triples
        if len(anch_a) >= 3:
            s3_anch += len(anch_a) * (len(anch_a) - 1) * (len(anch_a) - 2)
        if len(full_a) >= 3:
            s3_full += len(full_a) * (len(full_a) - 1) * (len(full_a) - 2)
        # Difference-only: triples (a1,a2,a3) distinct with |diff mod q| <= 6
        for a1 in a_list:
            r1 = invs[a1]
            near = 0
            for a2 in a_list:
                if a2 == a1:
                    continue
                d = (invs[a2] - r1) % q
                if d > q // 2:
                    d = q - d
                if d <= 6:
                    near += 1
            if near >= 2:
                s3_diff += near * (near - 1)
print(f"    Fibers={n_fibers}: S3_diff={s3_diff}, S3_anchored={s3_anch}, S3_full={s3_full}\n")

# ----------------------------------------------------------------------
# PROBE B1: Track B Front 1 — HB 1/480 Gap: r-Moment Curve & Fejer-Anchored F_n(q)
# ----------------------------------------------------------------------
print("--- PROBE B1: Track B Front 1 (HB r-Moment Curve & Fejer-Anchored F_n(q)) ---")
# Exact Fraction check of r-th moment bound at HB:
# A=16, B=24, C=24, Q=48, R=32, T=16 (in units of 1/160)
A_e, Q_e, R_e, T_e = Fraction(16, 160), Fraction(48, 160), Fraction(32, 160), Fraction(16, 160)
for r in range(2, 7):
    # S_r ~ A^2 * T^{r-1} * max(1, Q / A^r)
    s_r = 2 * A_e + (r - 1) * T_e + max(Fraction(0), Q_e - r * A_e)
    n_r = (1 - Fraction(1, r)) * Q_e + Fraction(1, r) * s_r
    print(f"  r={r}: log_X(S_r)={s_r} ({float(s_r)*160:.2f}/160), log_X(N_1(R))={n_r} ({float(n_r)*160:.3f}/160) vs target 53/160")

# Numerical probe of F_n(q) = sum_{a1,a2,a3 dist, |u_i-u_1|<=2R} e_q(n * inv(a1)_q)
print("  Fejer-anchored F_n(q) cancellation test at HB scaling (B=C~A^1.5, H~A, R=Q/H):")
for A in [6, 8, 10, 12]:
    B = int(round(A ** 1.5))
    # Sample/enumerate coprime (b,c) in [B, 2B) with b<c; keep fast
    # For A=12, B=42, pairs ~ 42^2/2 ~ 882 (very fast!)
    S3_diff_val = 0
    abs_F_sum = {1: 0.0, 2: 0.0, 3: 0.0}
    signed_S = {1: 0j, 2: 0j, 3: 0j}
    q_cnt = 0
    step = 1 if B <= 30 else 2
    for b in range(B, 2 * B, step):
        for c in range(b + 1, 2 * B, step):
            if math.gcd(b, c) != 1:
                continue
            q = b * c
            s = b + c
            R = max(1, q // A)  # H ~ A
            q_cnt += 1
            a_list = [a for a in range(A, 2 * A) if math.gcd(a, q) == 1]
            invs = [(a, pow(a, -1, q)) for a in a_list]
            s_inv = pow(s, -1, q)
            # For each a1, count distinct (a2,a3) with |inv(a_i)-inv(a1)|_q <= 2R
            F_q = {1: 0j, 2: 0j, 3: 0j}
            c_q = 0
            for a1, r1 in invs:
                near = 0
                for a2, r2 in invs:
                    if a2 == a1:
                        continue
                    d = (r2 - r1) % q
                    if d > q // 2:
                        d = q - d
                    if d <= 2 * R:
                        near += 1
                if near >= 2:
                    w = near * (near - 1)
                    c_q += w
                    for n in (1, 2, 3):
                        F_q[n] += w * cmath.exp(2j * math.pi * n * r1 / q)
            S3_diff_val += c_q
            for n in (1, 2, 3):
                abs_F_sum[n] += abs(F_q[n])
                signed_S[n] += F_q[n] * cmath.exp(2j * math.pi * n * s_inv / q)
    if S3_diff_val > 0:
        r_abs1 = abs_F_sum[1] / S3_diff_val
        r_abs2 = abs_F_sum[2] / S3_diff_val
        r_sig1 = abs(signed_S[1]) / S3_diff_val
        print(f"    A={A:2d}, B={B:2d}, #q={q_cnt:4d}, S3_diff={S3_diff_val:7d}: sum|F_1|/S3={r_abs1:.4f}, sum|F_2|/S3={r_abs2:.4f}, |S(1)|/S3={r_sig1:.4f} (A^-0.5={A**-0.5:.4f})")
print()

# ----------------------------------------------------------------------
# PROBE B2: Track B Front 2 — M'_{b,c}(n) Exact Collapse, Gauss Spike & SVD
# ----------------------------------------------------------------------
print("--- PROBE B2: Track B Front 2 (M'_{b,c} Exact Collapse, B^{3/2} Spike & SVD) ---")

# 1. Verify exact collapse M'_{b,c}(n) = e(n/(bc(b+c))) * e_{b+c}(n * inv(b^2)_{b+c})
max_err = 0.0
checked = 0
for b in range(5, 60):
    for c in range(b + 1, 60):
        if math.gcd(b, c) != 1:
            continue
        s = b + c
        ic2_b = pow((c * c) % b, -1, b)
        ib2_c = pow((b * b) % c, -1, c)
        ib2_s = pow((b * b) % s, -1, s)
        for n in (1, 2, 3, 5, 7):
            lhs = cmath.exp(2j * math.pi * n * (ic2_b / b + ib2_c / c))
            rhs = cmath.exp(2j * math.pi * n * (1.0 / (b * c * s) + ib2_s / s))
            err = abs(lhs - rhs)
            if err > max_err:
                max_err = err
            checked += 1
print(f"  Exact collapse identity verified on {checked} tuples: max_err = {max_err:.3e}")

# 2. Measure sum_{b,c ~ B, (b,c)=1} M'_{b,c}(n) / B^{3/2} for square vs non-square n
print("  Unweighted sum |T(n)| / B^{3/2} (square n=1,4 vs non-square n=2,3,5):")
for B in [20, 40, 80, 140]:
    vals = {}
    for n in [1, 4, 2, 3, 5]:
        tot = 0j
        # Use exact s = b+c parametrization for speed!
        for s in range(2 * B, 4 * B - 1):
            lo = max(B, s - (2 * B - 1))
            hi = min(2 * B - 1, s - B)
            if lo > hi:
                continue
            for b in range(lo, hi + 1):
                if math.gcd(b, s) != 1:
                    continue
                c = s - b
                ib2_s = pow((b * b) % s, -1, s)
                tot += cmath.exp(2j * math.pi * n * (ib2_s / s + 1.0 / (b * c * s)))
        vals[n] = abs(tot) / (B ** 1.5)
    print(f"    B={B:3d}: n=1:{vals[1]:.4f}, n=4:{vals[4]:.4f} | n=2:{vals[2]:.4f}, n=3:{vals[3]:.4f}, n=5:{vals[5]:.4f}")

# 3. Exact SVD of B x B matrix M'_{b,c}(n) (entries 0 if gcd(b,c)>1)
print("  Exact SVD of M'_{b,c}(n) (sigma_1 / sqrt(B) and sigma_2 / sqrt(B)):")
rng = np.random.default_rng(42)
for B in [30, 60, 100]:
    for n in [1, 2, 3, 4]:
        M = np.zeros((B, B), dtype=np.complex128)
        for i in range(B):
            b = B + i
            for j in range(B):
                c = B + j
                if math.gcd(b, c) == 1:
                    s = b + c
                    ib2_s = pow((b * b) % s, -1, s)
                    M[i, j] = cmath.exp(2j * math.pi * n * (ib2_s / s + 1.0 / (b * c * s)))
        sv = np.linalg.svd(M, compute_uv=False)
        # Compare against Rademacher sign-randomized matrix
        signs = rng.choice([-1.0, 1.0], size=(B, B))
        sv_rand = np.linalg.svd(M * signs, compute_uv=False)
        print(f"    B={B:3d}, n={n}: s1/sqrt(B)={sv[0]/math.sqrt(B):.4f}, s2/sqrt(B)={sv[1]/math.sqrt(B):.4f}, s1/s1_rand={sv[0]/sv_rand[0]:.4f}")

# 4. Prime-power check for K_{p^e}(n, h) = sum_{b mod p^e}^* e_{p^e}(n * inv(b^2) + h*b)
print("  Prime-power check max |K_{p^e}(n, h)| / (gcd(p^e,n)^{1/2} * p^{e/2}):")
for p, max_e in [(2, 5), (3, 4), (5, 3), (7, 2)]:
    for e in range(1, max_e + 1):
        mod = p ** e
        worst = 0.0
        worst_nh = None
        for n in range(1, min(mod, 25)):
            g = math.gcd(mod, n)
            for h in range(0, min(mod, 25)):
                tot = 0j
                for b in range(1, mod):
                    if b % p == 0:
                        continue
                    ib2 = pow((b * b) % mod, -1, mod)
                    tot += cmath.exp(2j * math.pi * ((n * ib2 + h * b) % mod) / mod)
                ratio = abs(tot) / (math.sqrt(g) * math.sqrt(mod))
                if ratio > worst:
                    worst = ratio
                    worst_nh = (n, h)
        print(f"    p^e={p}^{e}={mod:3d}: max ratio={worst:.4f} at (n,h)={worst_nh}")
print()

# ----------------------------------------------------------------------
# PROBE C: Track C — Exact Salie-Conic Dual Check & Exponent Ledger
# ----------------------------------------------------------------------
print("--- PROBE C: Track C (Salie-Conic Dual Verification & Exact Ledger) ---")

def jacobi(a, n):
    a %= n
    res = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                res = -res
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            res = -res
        a %= n
    return res if n == 1 else 0

def kloosterman(u, v, c):
    tot = 0j
    for x in range(1, c):
        if math.gcd(x, c) == 1:
            ix = pow(x, -1, c)
            tot += cmath.exp(2j * math.pi * ((u * x + v * ix) % c) / c)
    return tot

max_salie_err = 0.0
salie_checked = 0
for c in [7, 11, 13, 17, 19, 25, 27, 33]:
    for a in [2, 3, 5]:
        if math.gcd(c, 2 * a) != 1:
            continue
        for t in [1, 2, 4, 5]:
            if math.gcd(c, t) != 1:
                continue
            ia2 = pow((a * a) % c, -1, c)
            for m in [0, 1, 2, 3]:
                for lam in [0, 1, 2, 4]:
                    lhs = 0j
                    for k in range(c):
                        R = (a * a * k - a * t + 1) ** 2 + a * t
                        lhs += cmath.exp(2j * math.pi * (lam * k % c) / c) * kloosterman(m, -R, c)
                    # RHS formula from Track C / our derivation
                    target = (-4 * (a ** 5) * t * m - a * t * lam * lam) % c
                    rhs_inner = 0j
                    for X in range(c):
                        if (X * X) % c == target:
                            rhs_inner += cmath.exp(2j * math.pi * ((ia2 * ((a * t - 1) * lam + X)) % c) / c)
                    rhs = c * jacobi(-a * t, c) * rhs_inner
                    err = abs(lhs - rhs)
                    if err > max_salie_err:
                        max_salie_err = err
                    salie_checked += 1
print(f"  Salie-Conic Dual verified on {salie_checked} tuples (incl. composites/prime powers 25,27,33): max_err = {max_salie_err:.3e}")

# Exact Fraction ledger for Salie-Conic Dual
for name, (a_e, b_e, c_e, m_e) in [
    ("HB 7/20", (Fraction(1, 10), Fraction(3, 20), Fraction(3, 20), Fraction(1, 5))),
    ("v_78",    (Fraction(5, 51), Fraction(8, 51), Fraction(8, 51), Fraction(10, 51))),
]:
    k_e = m_e - a_e
    t_e = a_e + m_e - b_e
    d1_e = 2 * a_e + k_e
    L_e = d1_e - k_e # c / K = a^2
    delta_req = t_e - (a_e + b_e + c_e) / 3
    # Inside sum_{c ~ D1} (1/c) K_{c,t}:
    # Trivial over (c, lam): D1
    # Target: K - delta_req
    # Full 2D sqrt over (c, lam): (K/D1) * sqrt(D1 * L) = K/2
    req_2d_save = d1_e - (k_e - delta_req)
    max_2d_save = (d1_e + L_e) / 2
    # Fixed-c lambda sum: trivial L, PV = D1/2 (gives Weil K*sqrt(D1)), target = D1/2 - delta_req, sqrt(L) = L/2
    # Fraction of (PV - sqrt(L)) needed on lambda-sum alone:
    pv_minus_sqrtL = d1_e / 2 - L_e / 2
    frac_sub_pv = delta_req / pv_minus_sqrtL
    print(f"  [{name}] D1={d1_e}, K={k_e}, L=a^2={L_e}, delta_req={delta_req}:")
    print(f"    2D (c,lam) save needed = {req_2d_save} out of max {max_2d_save} ({float(req_2d_save/max_2d_save)*100:.1f}%)")
    print(f"    Fixed-c sub-PV save needed = {delta_req} out of PV-sqrt(L)={pv_minus_sqrtL} ({float(frac_sub_pv)*100:.1f}%)")

print("\n=== ALL PROBES COMPLETED ===")
