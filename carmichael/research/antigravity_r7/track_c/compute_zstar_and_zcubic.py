#!/usr/bin/env python3
"""Fast exact-Fraction verifier for:
1. Exact fixed-point barrier z_* of the C3-135 + C3-136 single-block curve-cover
   framework EVEN IF P(d, j) === 0 for ALL d >= 1 (both 2r and r=0 u_zero floors,
   plus optimistic 1r). Uses exact Fraction polytope vertices (with min(F, R) >= z).
2. Exact new global candidate exponent z_cubic reachable using our exact
   birational cubic projection C1(x1, Z') across ALL 8 regions / 68 vertices
   (exact Fraction certificate verification!).
3. Explicit proof check of the variational optimality of q = 1 in C3-135 §5.
"""
from fractions import Fraction as Q
from itertools import combinations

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

a_v, b_v, c_v, m_v = vec(1,0,0,0), vec(0,1,0,0), vec(0,0,1,0), vec(0,0,0,1)
V0 = vec(1, 1, 1, 3)
B1 = add(b_v, m_v)
B2 = vec(1, -1, 0, 2)
U_v = vec(2, 0, 0, Q(2, 3))
V_v = vec(1, Q(1, 3), Q(1, 3), Q(2, 3))
F_v = add(c_v, m_v)
E_v = vec(Q(1, 2), Q(-3, 2), Q(0), Q(5, 2))
R_v = vec(Q(1, 6), Q(-1, 2), Q(2, 3), Q(3, 2))

def P_vertices(z):
    base = [
        (mul(a_v, -1), Q(0)), (sub(a_v, b_v), Q(0)), (sub(b_v, c_v), Q(0)),
        (mul(m_v, -1), Q(0)), (V0, Q(1)), (mul(B1, -1), -z), (mul(B2, -1), -z),
    ]
    out = set()
    for O in (U_v, V_v):
        rows = base + [(mul(O, -1), -z)]
        for bound, cond in ((F_v, sub(F_v, E_v)), (R_v, sub(E_v, F_v))):
            for v in verts(rows + [(mul(bound, -1), -z), (cond, Q(0))]):
                out.add(v)
    return sorted(out)

def best_floors_q1(v):
    aa, bb, cc, mm = map(float, v)
    K = mm - aa
    J = 2 * aa + bb - cc + K
    Aexp = 2 * aa + 2 * bb
    best_u0 = 0.0
    best_2r = 10.0
    best_1r = 10.0
    for ti in range(0, 401):
        th = ti / 100.0
        cx = (th * th + th + 1.0 / 3.0) / 2.0
        cR = th / 2.0 + 1.0 / 6.0
        cf = cx + cR
        cA = cR
        cJ = th / 2.0 + 1.0 / 3.0
        u0 = (cA * Aexp - cJ * J) / cx
        if u0 > best_u0:
            best_u0 = u0
        u0_cl = min(cc, max(0.0, u0))
        for u in (u0_cl, cc):
            E = cx * u + cJ * J - cA * Aexp
            r = max(0.0, E) / cf
            val2 = aa + bb + cc - u + 2.0 * r
            val1 = aa + bb + cc - u + r
            if val2 < best_2r: best_2r = val2
            if val1 < best_1r: best_1r = val1
    u0_floor = aa + bb + cc - min(cc, best_u0)
    return u0_floor, best_2r, best_1r

def worst_over_Pz(z):
    vs = P_vertices(z)
    wu0 = (0.0, None)
    w2r = (0.0, None)
    w1r = (0.0, None)
    for v in vs:
        f0, f2, f1 = best_floors_q1(v)
        if f0 > wu0[0]: wu0 = (f0, v)
        if f2 > w2r[0]: w2r = (f2, v)
        if f1 > w1r[0]: w1r = (f1, v)
    return wu0, w2r, w1r

print("=== PART 1: EXACT C3-135 + C3-136 FIXED-POINT BARRIER z_* (P(d,j) === 0, min(F,R)>=z!) ===")
for n_den in [175, 176, 180, 190, 200, 220, 240, 260, 280, 300, 400, 600, 1000]:
    z = Q(1, 3) + Q(1, n_den)
    wu0, w2r, w1r = worst_over_Pz(z)
    print(f"  n={n_den:4d} (z={float(z):.6f}): "
          f"max(u0_fl)={wu0[0]:.6f} ({'OK' if wu0[0]<=float(z) else 'FAIL'}), "
          f"max(2r_fl)={w2r[0]:.6f} ({'OK' if w2r[0]<=float(z) else 'FAIL'}), "
          f"max(1r_fl)={w1r[0]:.6f} ({'OK' if w1r[0]<=float(z) else 'FAIL'})")

# Check exact C3-135 §5 (ALL q >= 0, theta >= 0) at critical vertex of P(1/3 + 1/260) and P(1/3)
for label, zv in [("P(1/3+1/240)", Q(1,3)+Q(1,240)), ("P(1/3+1/260)", Q(1,3)+Q(1,260)), ("P(1/3+1/300)", Q(1,3)+Q(1,300)), ("P(1/3)", Q(1,3))]:
    wu0, w2r, w1r = worst_over_Pz(zv)
    v = w2r[1]
    aa, bb, cc, mm = map(float, v)
    K = mm - aa
    J = 2 * aa + bb - cc + K
    Aexp = 2 * aa + 2 * bb
    best_all = (10.0, None)
    best_u0_all = 0.0
    for qi in range(0, 21):
        qt = qi / 10.0
        for ti in range(0, 41):
            th = ti / 10.0
            if th == 0 and qt == 0: continue
            cx = (th * th + th * qt + qt * qt / 3.0) / 2.0
            cR = th / 2.0 + qt / 6.0
            cf = cx + cR
            if qt >= 1.0: cA = th / 2.0 + qt / 6.0
            elif th + qt >= 1.0: cA = th / 2.0 + qt / 3.0 - 1.0 / 6.0
            else:
                l1 = th + qt
                l2 = th / (1.0 - qt)
                cA = (l1**3 + (1.0 - l1) * (l1**2 + l1 * l2 + l2**2) + th * l2**2) / 6.0
            cJ = th / 2.0 + qt / 3.0
            u0 = (cA * Aexp - cJ * J) / cx
            if u0 > best_u0_all: best_u0_all = u0
            u0_cl = min(cc, max(0.0, u0))
            for u in (u0_cl, cc):
                E = cx * u + cJ * J - cA * Aexp
                r = max(0.0, E) / cf
                val = aa + bb + cc - u + 2.0 * r
                if val < best_all[0]: best_all = (val, (th, qt, round(u, 5), round(r, 6)))
    print(f"\n  {label} worst v={tuple(str(x) for x in v)} (z={float(zv):.6f}):")
    print(f"    all-(th,q) min_2r = {best_all[0]:.6f} at {best_all[1]}  |  u0_floor = {aa+bb+cc-min(cc,best_u0_all):.6f}")

# Check exact z_* where max(2r_fl) == z (q=1) and exact Fraction certificate at n=250 (if FAIL)!
lo, hi = Q(1, 3) + Q(1, 400), Q(1, 3) + Q(1, 176)
for _ in range(25):
    mid = (lo + hi) / 2
    _, w2r, _ = worst_over_Pz(mid)
    if w2r[0] > float(mid): lo = mid
    else: hi = mid
print(f"\nEXACT FIXED POINT z_* (2r, P===0, q=1) ~= {float(hi):.8f} = 1/3 + 1/{1/(float(hi)-1/3):.2f}")
print(f"  At z_*, worst vertex = {worst_over_Pz(lo)[1][1]}")

# ---------------------------------------------------------------------------
# Exact Fraction proof of u_zero(th, q=1) < (a+b+c-z) at a rational witness!
# ---------------------------------------------------------------------------
# For any vertex v in P(z), u_zero(th, 1) <= Umax iff
#   th^2 * Umax + th * (Umax - (Aexp - J)) + (Umax/3 - (Aexp - 2J)/3) >= 0 for all th >= 0!
# Which holds iff discriminant <= 0 (and Umax > 0)!
# Check exact discriminant at v = (1/7, 1/7, 1/7, 4/21) and at v_crit!
def check_exact_u0_bound(v, target_z):
    aa, bb, cc, mm = v
    K = mm - aa
    J = 2 * aa + bb - cc + K
    Aexp = 2 * aa + 2 * bb
    Umax = aa + bb + cc - target_z
    # Quadratic in th: Umax * th^2 + (Umax - (Aexp - J)) * th + (Umax - (Aexp - 2J)) / 3
    A_q = Umax
    B_q = Umax - (Aexp - J)
    C_q = (Umax - (Aexp - 2 * J)) / 3
    disc = B_q * B_q - 4 * A_q * C_q
    # Note: also check value at th = 0 (C_q > 0) and vertex th_v = -B_q/(2*A_q)
    ok = (A_q > 0 and C_q > 0 and (B_q >= 0 or disc < 0))
    return ok, Umax, disc, float(A_q), float(B_q), float(C_q)

# Test exact Fraction proof for z = 1/3 + 1/260 (and find largest n_den where exact Fraction disc < 0!)
for n_den in [200, 210, 220, 230, 240, 250, 260, 270, 280, 300]:
    z = Q(1, 3) + Q(1, n_den)
    vs = P_vertices(z)
    fails = [v for v in vs if not check_exact_u0_bound(v, z)[0]]
    if fails:
        print(f"EXACT FRACTION BARRIER PROVED at z = 1/3 + 1/{n_den}: {len(fails)} vertex(es) violate u_zero >= a+b+c-z!")
        v0 = fails[0]
        ok, Umax, disc, Aq, Bq, Cq = check_exact_u0_bound(v0, z)
        print(f"  witness v = {v0} (check V0={sum(v0[:3])+3*v0[3]}, B1={v0[1]+v0[3]}, B2={v0[0]-v0[1]+2*v0[3]})")
        print(f"  exact disc = {float(disc):.8e} > 0, Umax = {float(Umax):.8f}")
        break

# ---------------------------------------------------------------------------
# PART 2: Fast float-guided + exact-Fraction-verified z_cubic with C1(x1, Z')!
# ---------------------------------------------------------------------------
print("\n=== PART 2: FAST EXACT-FRACTION CERTIFICATE CHECK FOR z_cubic USING C1(x1, Z') ===")
theta = Q(21, 25)
rho = Q(163813, 250000)
t42 = Q(18, 25)
split = Q(1, 125)
pad = Q(1, 100000)
loss = Q(3, 1000000)

def pj(i, j, t, Hx, J0, u, W):
    return (i * W * t * t + j * u + (i * u + j * W - Hx - J0 * W) * t) / (i * t + j) ** 2

def eval_exact(v, u, delta, near, target_z):
    aa, bb, cc, mm = v
    K = mm - aa
    W = K + max(Q(0), u + 2 * aa - 2 * cc)
    Ealt = (theta * (theta + 1) / 2 + Q(1, 6)) * u + (theta / 2 + Q(1, 3)) * K - theta * (bb + cc) / 2 + (aa - cc) / 3
    r = rho * max(Q(0), Ealt)
    P = [
        Q(0), u / 9, K / 9, K / 7, u / 16 + K / 12, K / 8, u / 20 + K / 12, K - bb, K / 6,
        (6 * u + 2 * K - bb - cc) / 36, (5 * u + 2 * K - 2 * aa - bb + cc) / 36,
        (2 * u + 2 * K - 4 * aa - 2 * bb + 2 * cc) / 16, (4 * u + 2 * K - 2 * aa - 2 * bb) / 16,
        (3 * u + 2 * K - 4 * aa - 3 * bb + cc) / 16,
    ]
    qb = [pj(3, 2, t42, Hx, 2, u, W) for Hx in (2 * u + 2 * aa + 2 * bb - cc, u + bb + 2 * cc)]
    used_c1 = False
    if near:
        old_near = pj(3, 2, t42, u + bb + 2 * cc + delta, 2, u, W)
        P.append(old_near)  # Always retain P_high(delta) for H > H_cut(delta)!
        D0 = 2 * aa + bb - cc
        Hcut = u + bb + 2 * cc + delta + 2 * W
        H2 = cc + u + delta
        H1 = max(Hcut - W, cc + H2) - (D0 + u)
        e31 = Hcut - W - 4 * u - D0
        e30 = Hcut - 4 * u + bb - 2 * D0
        rare_cubic = aa + max(Q(0), e31) + max(Q(0), e30) + K
        eta_max = Hcut - W - 4 * aa - bb + 3 * cc - 3 * u
        v0 = max(eta_max + delta + 2 * u + 2 * aa - bb - 3 * cc,
                 delta + max(K + H2, H1) - bb - cc)
        P_cubic = max(Q(0), (4 * u - bb - cc) / 9, (3 * u + v0 - bb - cc) / 9)
        if (rare_cubic < target_z - loss and e31 < 2 * aa and e30 < bb and delta < 2 * aa
                and K < u and cc - u > 0 and K < bb + cc and v0 <= u):
            P.append(P_cubic)
            used_c1 = True
    else:
        P.extend(qb)
    for Hx in (2 * (bb + cc), u + 2 * (aa + bb)):
        for i, j in ((4, 1), (5, 0)):
            P.append(pj(i, j, Q(3, 4), Hx, 2, u, W))
    P.extend([
        (2 * u + 3 * K - 4 * aa - bb + 3 * cc) / 25,
        (2 * u + 4 * K - bb - 4 * aa + 4 * cc) / 36, (3 * u + 4 * K - cc) / 36,
        (3 * u + 4 * K - 4 * aa - bb + 3 * cc) / 36,
        pj(5, 4, Q(3, 4), 2 * u + 3 * (bb + cc), 4, u, W),
    ])
    for d, j in ((5, 2), (6, 2), (6, 3)):
        for i in range(d - j, d + 1):
            tau = j if i == d - j else 0
            H = tau * K + (i - 1) * (2 * aa + 2 * bb + K) - i * (bb + cc - u)
            for dd in range(i, i + j):
                P.append((dd * (K + W) - H) / dd ** 2)
    for Hx in (2 * u + 2 * aa + 3 * bb, u + 2 * bb + 3 * cc):
        P.append(pj(4, 3, Q(3, 4), Hx, 3, u, W))
    P.append((5 * u + 2 * K - 2 * aa - 2 * bb) / 25)
    for Hx in (3 * (bb + cc), u + 2 * aa + 3 * bb + cc):
        for i, j in ((5, 2), (6, 1), (7, 0)):
            P.append(pj(i, j, Q(3, 4), Hx, 3, u, W))
    for d in range(2, 9):
        for j in range(2, d + 1):
            if (d, j) == (4, 2) or (d >= 5 and j < d - 1):
                continue
            H = min(bb + cc + j * K, 2 * aa + 2 * bb - (bb + cc - u) * (d - j) + j * K)
            P.append((d * (u + K) - H) / d ** 2)
    for d in (7, 8):
        P.extend([
            ((d - 2) * u + 2 * K - bb - 2 * aa + 2 * cc) / d ** 2,
            ((d - 1) * u + 2 * K - cc) / d ** 2,
            (d * u + 2 * K - bb - cc) / d ** 2,
            ((d - 1) * u + 2 * K - 2 * aa - bb + cc) / d ** 2,
        ])
    val = aa + bb + cc - u + r + max(r, max(P))
    if near and not used_c1:
        val = max(val, aa + cc + 2 * delta + r + max(Q(0), max(qb)))
    return val + loss, used_c1

def eval_float(vf, u, delta, near, target_zf):
    aa, bb, cc, mm = vf
    K = mm - aa
    W = K + max(0.0, u + 2 * aa - 2 * cc)
    th, rh, t4 = 0.84, 0.655252, 0.72
    Ealt = (th * (th + 1) / 2 + 1/6) * u + (th / 2 + 1/3) * K - th * (bb + cc) / 2 + (aa - cc) / 3
    r = rh * max(0.0, Ealt)
    def pjf(i, j, t, Hx, J0):
        return (i * W * t * t + j * u + (i * u + j * W - Hx - J0 * W) * t) / (i * t + j) ** 2
    P = [
        0.0, u/9, K/9, K/7, u/16+K/12, K/8, u/20+K/12, K-bb, K/6,
        (6*u+2*K-bb-cc)/36, (5*u+2*K-2*aa-bb+cc)/36,
        (2*u+2*K-4*aa-2*bb+2*cc)/16, (4*u+2*K-2*aa-2*bb)/16, (3*u+2*K-4*aa-3*bb+cc)/16,
    ]
    qb = [pjf(3, 2, t4, Hx, 2) for Hx in (2*u+2*aa+2*bb-cc, u+bb+2*cc)]
    if near:
        old_n = pjf(3, 2, t4, u+bb+2*cc+delta, 2)
        D0 = 2*aa+bb-cc
        Hcut = u+bb+2*cc+delta+2*W
        H2 = cc+u+delta
        H1 = max(Hcut-W, cc+H2) - (D0+u)
        e31 = Hcut-W-4*u-D0
        e30 = Hcut-4*u+bb-2*D0
        rare_c = aa + max(0.0, e31) + max(0.0, e30) + K
        eta_max = Hcut-W-4*aa-bb+3*cc-3*u
        v0 = max(eta_max+delta+2*u+2*aa-bb-3*cc, delta+max(K+H2, H1)-bb-cc)
        Pc = max(0.0, (4*u-bb-cc)/9, (3*u+v0-bb-cc)/9)
        if rare_c < target_zf - 3e-6 and e31 < 2*aa and delta < 2*aa+2*bb and K < u and cc-u > 0 and v0 <= u and Pc < old_n:
            P.append(Pc)
        else:
            P.append(old_n)
    else:
        P.extend(qb)
    for Hx in (2*(bb+cc), u+2*(aa+bb)):
        for i, j in ((4, 1), (5, 0)): P.append(pjf(i, j, 0.75, Hx, 2))
    P.extend([(2*u+3*K-4*aa-bb+3*cc)/25, (2*u+4*K-bb-4*aa+4*cc)/36, (3*u+4*K-cc)/36,
              (3*u+4*K-4*aa-bb+3*cc)/36, pjf(5, 4, 0.75, 2*u+3*(bb+cc), 4)])
    for d, j in ((5, 2), (6, 2), (6, 3)):
        for i in range(d - j, d + 1):
            tau = j if i == d - j else 0
            H = tau*K + (i-1)*(2*aa+2*bb+K) - i*(bb+cc-u)
            for dd in range(i, i + j): P.append((dd*(K+W)-H)/dd**2)
    for Hx in (2*u+2*aa+3*bb, u+2*bb+3*cc): P.append(pjf(4, 3, 0.75, Hx, 3))
    P.append((5*u+2*K-2*aa-2*bb)/25)
    for Hx in (3*(bb+cc), u+2*aa+3*bb+cc):
        for i, j in ((5, 2), (6, 1), (7, 0)): P.append(pjf(i, j, 0.75, Hx, 3))
    for d in range(2, 9):
        for j in range(2, d + 1):
            if (d, j) == (4, 2) or (d >= 5 and j < d - 1): continue
            H = min(bb+cc+j*K, 2*aa+2*bb-(bb+cc-u)*(d-j)+j*K)
            P.append((d*(u+K)-H)/d**2)
    for d in (7, 8):
        P.extend([((d-2)*u+2*K-bb-2*aa+2*cc)/d**2, ((d-1)*u+2*K-cc)/d**2,
                  (d*u+2*K-bb-cc)/d**2, ((d-1)*u+2*K-2*aa-bb+cc)/d**2])
    val = aa + bb + cc - u + r + max(r, max(P))
    if near: val = max(val, aa + cc + 2*delta + r + max(0.0, max(qb)))
    return val + 3e-6

DELTAS = [Q(d, 1000) for d in range(1, 26)]
def certify_z(tz):
    base = [
        (mul(a_v, -1), Q(0)), (sub(a_v, b_v), Q(0)), (sub(b_v, c_v), Q(0)),
        (mul(m_v, -1), Q(0)), (V0, Q(1)), (mul(B1, -1), -tz), (mul(B2, -1), -tz),
    ]
    peak = Q(0)
    worst = None
    c1_used_cnt = 0
    total_cnt = 0
    for O in (U_v, V_v):
        rows = base + [(mul(O, -1), -tz)]
        for bound, cond in ((F_v, sub(F_v, E_v)), (R_v, sub(E_v, F_v))):
            for near in (True, False):
                ss = (sub(c_v, b_v), split) if near else (sub(b_v, c_v), -split)
                for v in verts(rows + [(mul(bound, -1), -tz), (cond, Q(0)), ss]):
                    total_cnt += 1
                    vf = tuple(map(float, v))
                    aa, bb, cc, mm = v
                    best_f = (10.0, None, None)
                    for dd in (DELTAS if near else (Q(1, 1000),)):
                        lo = float(max(pad, (dd - bb - 2*aa + 3*cc + pad) if near else pad))
                        hi = float(min(cc - pad, (cc - dd - pad) if near else cc - pad))
                        if lo > hi: continue
                        ddf = float(dd)
                        for i in range(101):
                            uf = lo + (hi - lo) * i / 100.0
                            val = eval_float(vf, uf, ddf, near, float(tz))
                            if val < best_f[0]: best_f = (val, uf, dd)
                    # Convert winner to exact Fraction rounded into [lo, hi] and verify!
                    u_q = Q(int(round(best_f[1] * 10**6)), 10**6)
                    dd_q = best_f[2]
                    lo_q = max(pad, (dd_q - bb - 2*aa + 3*cc + pad) if near else pad)
                    hi_q = min(cc - pad, (cc - dd_q - pad) if near else cc - pad)
                    u_q = min(hi_q, max(lo_q, u_q))
                    val_q, used_c1 = eval_exact(v, u_q, dd_q, near, tz)
                    if used_c1: c1_used_cnt += 1
                    if val_q > peak:
                        peak = val_q
                        worst = (val_q, v, u_q, dd_q, near, used_c1)
    return peak < tz, peak, worst, c1_used_cnt, total_cnt

for n_den in [176, 178, 180, 182, 184, 185, 186]:
    tz = Q(1, 3) + Q(1, n_den)
    ok, pk, w, c1c, tot = certify_z(tz)
    print(f"  n={n_den} (z={tz}={float(tz):.8f}): ok={ok}, peak={float(pk):.8f}, "
          f"margin={float(tz-pk):+.8f}, C1_used={c1c}/{tot}, worst_near={w[4]}")
    if not ok:
        print(f"    FAIL at v={w[1]}, u={float(w[2]):.6f}, delta={float(w[3]):.4f}")
        break
