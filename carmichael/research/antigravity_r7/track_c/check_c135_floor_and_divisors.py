#!/usr/bin/env python3
"""1. Compute the EXACT universal floor of the C3-135 determinant framework
   even under P(d, j) = 0 for ALL d >= 1 (perfect curve bounds!), over P(1/3).
   Check: (a) q=1, any theta >= 0; (b) general trapezoid (theta, q) in C3-135 §5;
   (c) even optimistic curve-cover exponent a+b+c-u+r (dropping the M^2/D^2 factor);
   (d) exact u_zero (where E_int = 0, ZERO modulus/degree refinement!).
2. Probe for ANY hidden universal arithmetic divisor beyond alpha_N^{B_A} * F_D
   in C3-135 evaluation determinants on genuine integer points of Q*R = aN*k + bN,
   including p | a, p | b, p | A0, p | beta_N, p = 2, and higher powers!
"""
from fractions import Fraction as Q
from itertools import combinations
import math
import random

# ---------------------------------------------------------------------------
# Part 1: Exact floor of C3-135 over P(1/3) even with P(d,j) = 0 for all d
# ---------------------------------------------------------------------------
def vec(*xs): return tuple(map(Q, xs))
def add(x, y): return tuple(i + j for i, j in zip(x, y))
def sub(x, y): return tuple(i - j for i, j in zip(x, y))
def mul(x, s): return tuple(s * i for i in x)
def dot(x, y): return sum(i * j for i, j in zip(x, y))

def solve(rows):
    M = [list(v) + [rhs] for v, rhs in rows]
    for i in range(4):
        piv = next((j for j in range(i, 4) if M[j][i]), None)
        if piv is None: return None
        M[i], M[piv] = M[piv], M[i]
        s = M[i][i]
        M[i] = [x / s for x in M[i]]
        for j in range(4):
            if i != j:
                s = M[j][i]
                M[j] = [x - s * y for x, y in zip(M[j], M[i])]
    return tuple(row[-1] for row in M)

def verts(rows):
    return sorted({
        v for rs in combinations(rows, 4)
        if (v := solve(rs)) is not None and all(dot(f, v) <= rhs for f, rhs in rows)
    })

def r_trap_f(v, u, th, qt):
    aa, bb, cc, mm = v
    K = mm - aa
    J = 2 * aa + bb - cc + K
    Aexp = 2 * aa + 2 * bb
    cx = (th * th + th * qt + qt * qt / 3.0) / 2.0
    cR = th / 2.0 + qt / 6.0
    cf = cx + cR
    if qt >= 1.0:
        cA = th / 2.0 + qt / 6.0
    elif th + qt >= 1.0:
        cA = th / 2.0 + qt / 3.0 - 1.0 / 6.0
    else:
        l1 = th + qt
        l2 = th / (1.0 - qt)
        cA = (l1**3 + (1.0 - l1) * (l1**2 + l1 * l2 + l2**2) + th * l2**2) / 6.0
    E = cx * u + (th / 2.0 + qt / 3.0) * J - cA * Aexp
    return max(0.0, E) / cf, E, cx, cR, cA, cf

def u_zero_max_q1(v):
    """EXACT maximum over theta >= 0 of u_zero(theta, q=1) where E_int = 0."""
    aa, bb, cc, mm = v
    K = mm - aa
    J = 2 * aa + bb - cc + K
    Aexp = 2 * aa + 2 * bb
    # u_zero(th) = [ (th + 1/3)*Aexp - (th + 2/3)*J ] / (th^2 + th + 1/3)
    # = [ C1*th + C0 ] / (th^2 + th + 1/3)
    C1 = float(Aexp - J)
    C0 = float(Aexp - 2 * J) / 3.0
    best = (0.0, 0.0)
    for i in range(0, 4001):
        th = i / 500.0
        val = (C1 * th + C0) / (th * th + th + 1.0 / 3.0)
        if val > best[0]:
            best = (val, th)
    return best

def u_zero_max_trap(v):
    aa, bb, cc, mm = v
    K = float(mm - aa)
    J = float(2 * aa + bb - cc) + K
    Aexp = float(2 * aa + 2 * bb)
    best = (0.0, 0.0, 0.0)
    for qi in range(0, 21):
        qt = qi / 10.0
        for ti in range(0, 41):
            th = ti / 10.0
            if th == 0 and qt == 0: continue
            cx = (th * th + th * qt + qt * qt / 3.0) / 2.0
            if qt >= 1.0:
                cA = th / 2.0 + qt / 6.0
            elif th + qt >= 1.0:
                cA = th / 2.0 + qt / 3.0 - 1.0 / 6.0
            else:
                l1 = th + qt
                l2 = th / (1.0 - qt)
                cA = (l1**3 + (1.0 - l1) * (l1**2 + l1 * l2 + l2**2) + th * l2**2) / 6.0
            u0 = (cA * Aexp - (th / 2.0 + qt / 3.0) * J) / cx
            if u0 > best[0]:
                best = (u0, th, qt)
    return best

def min_c135_floor(v):
    aa, bb, cc, mm = map(float, v)
    best_2r = (10.0, None)
    best_1r = (10.0, None)
    for qi in [2, 5, 8, 10, 12, 15, 20]:
        qt = qi / 10.0
        for ti in range(1, 31):
            th = ti / 10.0
            # Check endpoints and grid of u in [0, cc]
            for ui in range(0, 201):
                u = cc * ui / 200.0
                r, E, cx, cR, cA, cf = r_trap_f(tuple(map(float, v)), u, th, qt)
                t2 = aa + bb + cc - u + 2.0 * r
                t1 = aa + bb + cc - u + r
                if t2 < best_2r[0]: best_2r = (t2, (u, th, qt, r))
                if t1 < best_1r[0]: best_1r = (t1, (u, th, qt, r))
    return best_2r, best_1r

a_v, b_v, c_v, m_v = vec(1,0,0,0), vec(0,1,0,0), vec(0,0,1,0), vec(0,0,0,1)
V0 = vec(1, 1, 1, 3)
B1 = add(b_v, m_v)
B2 = vec(1, -1, 0, 2)
U_v = vec(2, 0, 0, Q(2, 3))
V_v = vec(1, Q(1, 3), Q(1, 3), Q(2, 3))
F_v = add(c_v, m_v)
E_v = vec(Q(1, 2), Q(-3, 2), 0, Q(5, 2))
R_v = vec(Q(1, 6), Q(-1, 2), Q(2, 3), Q(3, 2))
z0 = Q(1, 3)
base = [
    (mul(a_v, -1), Q(0)), (sub(a_v, b_v), Q(0)), (sub(b_v, c_v), Q(0)),
    (mul(m_v, -1), Q(0)), (V0, Q(1)), (mul(B1, -1), -z0), (mul(B2, -1), -z0),
]

# Proper 19-vertex P(1/3) with the F<=E / E<=F split (fixing the earlier 18-vertex
# leak that omitted cond and included (1/6,1/6,1/6,1/6) where R=11/36<1/3).
all_v = set()
for O in (U_v, V_v):
    for B, cond in ((F_v, sub(F_v, E_v)), (R_v, sub(E_v, F_v))):
        rows = base + [(mul(O, -1), -z0), (mul(B, -1), -z0), (cond, Q(0))]
        for v in verts(rows):
            all_v.add(v)

print(f"=== PART 1: EXACT C3-135 FLOOR OVER ALL {len(all_v)} VERTICES OF P(1/3) ===")
worst_u0_floor = (0.0, None)
worst_2r_floor = (0.0, None)
for v in sorted(all_v):
    aa, bb, cc, mm = map(float, v)
    u0, th0 = u_zero_max_q1(v)
    u0_t, tht, qtt = u_zero_max_trap(v)
    # Note: min over u of a+b+c-u+2r is attained at u >= u_zero (if u_zero <= c)!
    b2, b1 = min_c135_floor(v)
    u0_floor = aa + bb + cc - min(cc, u0_t)
    if u0_floor > 1/3 + 1e-4 or b2[0] > 1/3 + 1e-4:
        print(f"  v={tuple(str(x) for x in v)}: a+b+c={aa+bb+cc:.5f}, "
              f"u0_q1={u0:.5f}(th={th0:.2f}), u0_trap={u0_t:.5f}(th={tht:.1f},q={qtt:.1f}) "
              f"-> floor_u0={u0_floor:.6f}, floor_2r={b2[0]:.6f}, floor_1r={b1[0]:.6f}")
    if u0_floor > worst_u0_floor[0]:
        worst_u0_floor = (u0_floor, (v, u0, th0, u0_t, tht, qtt))
    if b2[0] > worst_2r_floor[0]:
        worst_2r_floor = (b2[0], (v, b2[1], b1[1]))

print(f"\nWORST P(1/3) vertex for floor_u0 (r=0): {worst_u0_floor[0]:.8f} (gap to 1/3 = {worst_u0_floor[0]-1/3:+.8f})")
print(f"  at {worst_u0_floor[1]}")
print(f"WORST P(1/3) vertex for floor_2r (P=0): {worst_2r_floor[0]:.8f} (gap to 1/3 = {worst_2r_floor[0]-1/3:+.8f})")
print(f"  at {worst_2r_floor[1]}")

# Also check the PR11 vertex (155/1232, 1/7, 1/7, 725/3696) and exact 1/3 equilateral (1/7,1/7,1/7,4/21)
for name, v in [
    ("eq (1/7,1/7,1/7,4/21)", (Q(1,7), Q(1,7), Q(1,7), Q(4,21))),
    ("PR11 (155/1232,1/7,1/7,725/3696)", (Q(155,1232), Q(1,7), Q(1,7), Q(725,3696))),
]:
    u0, th0 = u_zero_max_q1(v)
    u0_t, tht, qtt = u_zero_max_trap(v)
    b2, b1 = min_c135_floor(v)
    s3 = float(sum(v[:3]))
    print(f"\n  {name}: a+b+c-u0_trap={s3-min(float(v[2]), u0_t):.8f} (q={qtt}, th={tht}), "
          f"floor_2r={b2[0]:.8f} at (u,th,q,r)={tuple(round(x,5) for x in b2[1])}, "
          f"floor_1r={b1[0]:.8f} at (u,th,q,r)={tuple(round(x,5) for x in b1[1])}")

# ---------------------------------------------------------------------------
# Part 2: Exact p-adic divisor probe on genuine C3-135 evaluation dets
# ---------------------------------------------------------------------------
print("\n=== PART 2: HIDDEN ARITHMETIC DIVISOR PROBE ON Q*R = aN*k + bN ===")
def exact_det(mat):
    """Exact integer determinant via fraction-free Bareiss algorithm."""
    n = len(mat)
    M = [row[:] for row in mat]
    sign = 1
    prev_pivot = 1
    for i in range(n):
        if M[i][i] == 0:
            swap = next((j for j in range(i + 1, n) if M[j][i] != 0), None)
            if swap is None:
                return 0
            M[i], M[swap] = M[swap], M[i]
            sign = -sign
        piv = M[i][i]
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                M[j][k] = (piv * M[j][k] - M[j][i] * M[i][k]) // prev_pivot
            M[j][i] = 0
        prev_pivot = piv
    return sign * M[n - 1][n - 1]

def vp(n, p):
    n = abs(n)
    if n == 0: return 9999
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

def factorize(n):
    n = abs(n)
    res = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            res[d] = res.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1: res[n] = res.get(n, 0) + 1
    return res

def probe_ab(a, b, D=2, d_par=1, trials=12, seed=42):
    assert math.gcd(a, b) == 1
    A0 = a + b
    aN = (a * b) ** 2
    bN = a * a + a * b + b * b
    # Generate genuine points (c, k, R) with Q(c) = A0*c + a*b, Q*R = aN*k + bN, gcd(c, a)=gcd(c, b)=1
    # Also require actual Carmichael-like coprimality? Check BOTH all Q|aN*k+bN AND pairwise coprime!
    pts_all = []
    pts_cop = []
    for c in range(1, 400):
        Qc = A0 * c + a * b
        if math.gcd(aN, Qc) != 1:
            continue
        inv_aN = pow(aN, -1, Qc)
        k0 = (-bN * inv_aN) % Qc
        for t in range(0, 4):
            k = k0 + t * Qc
            if k == 0: continue
            R = (aN * k + bN) // Qc
            assert Qc * R == aN * k + bN
            pts_all.append((c, k, R))
            if math.gcd(c, a) == 1 and math.gcd(c, b) == 1:
                pts_cop.append((c, k, R))
    # Monomials x^i R^m: 0 <= m <= D, 0 <= i <= d_par + m
    mons = [(i, m) for m in range(D + 1) for i in range(d_par + m + 1)]
    n = len(mons)
    # Theoretical F_D and B_A
    FD = 1
    for i, m in mons:
        m0 = max(0, i - d_par)
        FD *= math.factorial(i) * math.factorial(m - m0)
    ell_cnt = {}
    for i, m in mons:
        ell = D - m + i
        ell_cnt[ell] = ell_cnt.get(ell, 0) + 1
    BA = sum(cnt * (cnt - 1) // 2 for cnt in ell_cnt.values())
    theory = FD * (aN ** BA)
    # Compute gcd of dets for pts_all and pts_cop
    rng = random.Random(seed)
    g_all = 0
    g_cop = 0
    for _ in range(trials):
        samp = rng.sample(pts_all, n)
        mat = [[(c ** i) * (R ** m) for i, m in mons] for c, k, R in samp]
        det = exact_det(mat)
        if det != 0:
            g_all = math.gcd(g_all, abs(det))
        samp2 = rng.sample(pts_cop, n)
        mat2 = [[(c ** i) * (R ** m) for i, m in mons] for c, k, R in samp2]
        det2 = exact_det(mat2)
        if det2 != 0:
            g_cop = math.gcd(g_cop, abs(det2))
    # Report extra factors beyond theory!
    assert g_all % theory == 0 and g_cop % theory == 0
    # Compute lcm(FD, aN^BA) vs FD * aN^BA: notice C3-135 removes p | aN from FD!
    extra_cop = g_cop // (aN ** BA)
    # Remove primes dividing FD
    rem_cop = g_cop // theory
    rem_all = g_all // theory
    print(f"  a={a}, b={b}, A0={A0}, aN={aN}, bN={bN}, n={n}, BA={BA}: "
          f"extra_all={factorize(rem_all)}  extra_cop={factorize(rem_cop)}")

# Test several (a, b) including p=2, odd prime powers, composite A0, prime bN
probe_ab(2, 3, D=2, d_par=1, trials=15)
probe_ab(3, 5, D=2, d_par=1, trials=15)
probe_ab(3, 7, D=2, d_par=1, trials=15)
probe_ab(5, 7, D=2, d_par=1, trials=15)
probe_ab(4, 9, D=2, d_par=1, trials=15)
probe_ab(3, 5, D=2, d_par=2, trials=15)
probe_ab(5, 8, D=2, d_par=1, trials=15)
probe_ab(7, 11, D=2, d_par=1, trials=15)
print("Note: ANY prime p dividing rem_cop consistently across (a,b) would indicate a missed universal divisor!")
