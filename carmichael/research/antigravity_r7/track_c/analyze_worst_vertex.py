#!/usr/bin/env python3
"""Diagnostic script: exact Fraction decomposition of the PR11 worst vertex
(155/1232, 1/7, 1/7, 725/3696) and the C3-136 vertex (22/175, 1/7, 1/7, 103/525),
including ALL curve types (d,j), trapezoid determinants (theta, q), and
the total curve-cover budget alpha + beta + gamma - u + r + max(r, P).
"""
from fractions import Fraction as Q

def r_trap(v, u, theta=Q(21, 25), q_trap=Q(1)):
    aa, bb, cc, mm = v
    K = mm - aa
    cx = (theta * theta + theta * q_trap + q_trap * q_trap / 3) / 2
    cR = theta / 2 + q_trap / 6
    cf = cx + cR
    if q_trap >= 1:
        cA = theta / 2 + q_trap / 6
    elif theta + q_trap >= 1:
        cA = theta / 2 + q_trap / 3 - Q(1, 6)
    else:
        l1 = theta + q_trap
        l2 = theta / (1 - q_trap)
        cA = (l1**3 + (1 - l1) * (l1**2 + l1 * l2 + l2**2) + theta * l2**2) / 6
    J_exp = 2 * aa + bb - cc + K
    E_tq = cx * u + (theta / 2 + q_trap / 3) * J_exp - cA * (2 * aa + 2 * bb)
    r = max(Q(0), E_tq) / cf
    return r, E_tq, cf, cA, cx, cR

def eval_all_curves(v, u, delta, near, theta=Q(21, 25), q_trap=Q(1), t42=Q(18, 25)):
    aa, bb, cc, mm = v
    K = mm - aa
    W = K + max(Q(0), u + 2 * aa - 2 * cc)
    r, E_tq, cf, cA, cx, cR = r_trap(v, u, theta, q_trap)

    def pj(i, j, t, Hx, J0):
        val = (i * W * t * t + j * u + (i * u + j * W - Hx - J0 * W) * t) / (i * t + j) ** 2
        return max(Q(0), val)

    items = {}
    items["d>=9_u/9"] = u / 9
    items["d>=9_K/9"] = K / 9
    items["d7_K/7"] = K / 7
    items["d7_u16_K12"] = u / 16 + K / 12
    items["d8_K/8"] = K / 8
    items["d8_u20_K12"] = u / 20 + K / 12
    items["j1_rat"] = max(Q(0), K - bb)
    items["d6_K/6"] = K / 6
    items["d6_j4_deg01_a"] = (6 * u + 2 * K - bb - cc) / 36
    items["d6_j4_deg01_b"] = (5 * u + 2 * K - 2 * aa - bb + cc) / 36
    items["d4_j2_sing_p2"] = (2 * u + 2 * K - 4 * aa - 2 * bb + 2 * cc) / 16
    items["d4_j2_const"] = (4 * u + 2 * K - 2 * aa - 2 * bb) / 16
    items["d4_j2_sing_deg1"] = (3 * u + 2 * K - 4 * aa - 3 * bb + cc) / 16

    qb = [pj(3, 2, t42, Hx, 2) for Hx in (2 * u + 2 * aa + 2 * bb - cc, u + bb + 2 * cc)]
    items["d4_j2_sm_old_A"] = qb[0]
    items["d4_j2_sm_old_B"] = qb[1]
    if near:
        items["d4_j2_sm_near"] = pj(3, 2, t42, u + bb + 2 * cc + delta, 2)
    for idx, Hx in enumerate((2 * (bb + cc), u + 2 * (aa + bb))):
        for i, j in ((4, 1), (5, 0)):
            items[f"d4_j2_deg1_sm_{idx}_{i}{j}"] = pj(i, j, Q(3, 4), Hx, 2)

    items["d5_j23_sing"] = (2 * u + 3 * K - 4 * aa - bb + 3 * cc) / 25
    items["d6_j2_sing_deg4_a"] = (2 * u + 4 * K - bb - 4 * aa + 4 * cc) / 36
    items["d6_j2_sing_deg4_b"] = (3 * u + 4 * K - cc) / 36
    items["d6_j23_sing_other"] = (3 * u + 4 * K - 4 * aa - bb + 3 * cc) / 36
    items["d6_j4_sm"] = pj(5, 4, Q(3, 4), 2 * u + 3 * (bb + cc), 4)

    for d, j in ((5, 2), (6, 2), (6, 3)):
        for i in range(d - j, d + 1):
            tau = j if i == d - j else 0
            H = tau * K + (i - 1) * (2 * aa + 2 * bb + K) - i * (bb + cc - u)
            for dd in range(i, i + j):
                items[f"proj2_d{d}_j{j}_i{i}_dd{dd}"] = max(Q(0), (dd * (K + W) - H) / dd ** 2)

    for idx, Hx in enumerate((2 * u + 2 * aa + 3 * bb, u + 2 * bb + 3 * cc)):
        items[f"d5_j3_sm_{idx}"] = pj(4, 3, Q(3, 4), Hx, 3)
    items["d5_j3_const"] = (5 * u + 2 * K - 2 * aa - 2 * bb) / 25
    for idx, Hx in enumerate((3 * (bb + cc), u + 2 * aa + 3 * bb + cc)):
        for i, j in ((5, 2), (6, 1), (7, 0)):
            items[f"d5_j3_deg1_sm_{idx}_{i}{j}"] = pj(i, j, Q(3, 4), Hx, 3)

    for d in range(2, 9):
        for j in range(2, d + 1):
            if (d, j) == (4, 2) or (d >= 5 and j < d - 1):
                continue
            H = min(bb + cc + j * K, 2 * aa + 2 * bb - (bb + cc - u) * (d - j) + j * K)
            items[f"ord_d{d}_j{j}"] = max(Q(0), (d * (u + K) - H) / d ** 2)

    for d in (7, 8):
        items[f"d{d}_jm2_a"] = ((d - 2) * u + 2 * K - bb - 2 * aa + 2 * cc) / d ** 2
        items[f"d{d}_jm2_b"] = ((d - 1) * u + 2 * K - cc) / d ** 2
        items[f"d{d}_jm2_c"] = (d * u + 2 * K - bb - cc) / d ** 2
        items[f"d{d}_jm2_d"] = ((d - 1) * u + 2 * K - 2 * aa - bb + cc) / d ** 2

    top_P = sorted(items.items(), key=lambda kv: kv[1], reverse=True)
    P_max = max(Q(0), top_P[0][1])
    ord_total = aa + bb + cc - u + r + max(r, P_max)
    rare_total = aa + cc + 2 * delta + r + max(Q(0), max(qb))
    return dict(r=r, K=K, W=W, P_max=P_max, ord_total=ord_total, rare_total=rare_total,
                top_P=top_P[:15], qb=qb, cf=cf, cA=cA, E_tq=E_tq)

v176 = (Q(155, 1232), Q(1, 7), Q(1, 7), Q(725, 3696))
aa, bb, cc, mm = v176
u176 = Q(98333, 10**6)
d176 = Q(109, 5000)
res = eval_all_curves(v176, u176, d176, True)
print("=== PR11 WORST VERTEX (155/1232, 1/7, 1/7, 725/3696) ===")
print(f"alpha={float(aa):.8f}, beta={float(bb):.8f}, gamma={float(cc):.8f}, mu={float(mm):.8f}")
print(f"K={float(res['K']):.8f}, u={float(u176):.8f}, delta={float(d176):.8f}, W={float(res['W']):.8f}")
print(f"alpha+beta+gamma-u = {float(aa+bb+cc-u176):.8f}  (alpha+beta = {float(aa+bb):.8f})")
print(f"r (exact, no rho slack) = {float(res['r']):.8f}")
print(f"P_max = {float(res['P_max']):.8f}")
print(f"ord_total  = {float(res['ord_total']):.8f}  (target 1/3 = {1/3:.8f}, gap = {float(res['ord_total']-Q(1,3)):+.8f})")
print(f"rare_total = {float(res['rare_total']):.8f}  (gap to 1/3 = {float(res['rare_total']-Q(1,3)):+.8f})")
print(f"qb (old smooth 4,2) = {[float(x) for x in res['qb']]}")
print("\nTop 15 curve exponents P at u=0.098333, delta=0.0218:")
for name, val in res["top_P"]:
    print(f"  {name:28s}: {float(val):.8f}")

print("\n=== TOP CURVE EXPONENTS AS u INCREASES FROM 0.098 TO 1/7 (theta=21/25, q=1) ===")
for u in [Q(98, 1000), Q(105, 1000), Q(110, 1000), Q(115, 1000), Q(120, 1000), Q(130, 1000), Q(1, 7)]:
    rr = eval_all_curves(v176, u, d176, True)
    perfect = aa + bb + cc - u + 2 * rr["r"]
    p_cur = rr["ord_total"]
    # Without smooth (4,2)
    top_no42 = [(k, v) for k, v in rr["top_P"] if not k.startswith("d4_j2_sm")]
    print(f"u={float(u):.4f}: r={float(rr['r']):.6f}, P_max={float(rr['P_max']):.6f} ({rr['top_P'][0][0]:20s}), "
          f"2nd={float(top_no42[0][1]):.6f} ({top_no42[0][0]:16s}), P=0 tot={float(perfect):.6f}, cur tot={float(p_cur):.6f}")

print("\n=== C3-135 TRAPEZOID (theta, q) OPTIMIZATION FOR P=0 BUDGET: a+b+c-u+2r(u) ===")
for u in [Q(98333, 10**6), Q(110, 1000), Q(120, 1000), Q(130, 1000), Q(1, 7)]:
    best = (Q(10), None)
    for qn in [0, 1, 2, 5, 8, 10, 12, 15, 20, 30, 50, 100]:
        qt = Q(qn, 10)
        for tn in range(0, 41):
            th = Q(tn, 10)
            if th == 0 and qt == 0:
                continue
            r, E_tq, cf, cA, cx, cR = r_trap(v176, u, th, qt)
            tot = aa + bb + cc - u + 2 * r
            if tot < best[0]:
                best = (tot, (float(th), float(qt), float(r), float(cA), float(cf), float(cx-cR)))
    print(f"u={float(u):.5f}: best P=0 tot={float(best[0]):.6f} (gap {float(best[0]-Q(1,3)):+.6f}) "
          f"at (th,q,r,cA,cf,cx-cR)={best[1]}")

print("\n=== FULL CHECK: AT u=1/7, COMPARE r(th,q) ON (0,1), (0,0.5), (0.5,1), (1,1), (0.84,1) ===")
for th, qt in [(Q(0), Q(1)), (Q(0), Q(1,2)), (Q(1,2), Q(1)), (Q(1), Q(1)), (Q(21,25), Q(1)),
               (Q(0), Q(2)), (Q(1,5), Q(4,5)), (Q(2,5), Q(3,5)), (Q(1,10), Q(9,10)),
               (Q(1), Q(1,2)), (Q(1,2), Q(1,2)), (Q(1,4), Q(3,4))]:
    r, E_tq, cf, cA, cx, cR = r_trap(v176, Q(1, 7), th, qt)
    print(f"th={float(th):.2f}, q={float(qt):.2f}: cx={float(cx):.4f}, cR={float(cR):.4f}, cA={float(cA):.4f}, "
          f"r={float(r):.6f}, a+b+c-u+2r={float(aa+bb+cc-Q(1,7)+2*r):.6f}, a+b+c-u+r={float(aa+bb+cc-Q(1,7)+r):.6f}")

print("\n=== CHECK WHERE E_int = 0 AT (th, q) = (0, 1) AND (21/25, 1) ===")
for th, qt in [(Q(0), Q(1)), (Q(1,10), Q(1)), (Q(1,2), Q(1)), (Q(21,25), Q(1))]:
    r0, E0, cf, cA, cx, cR = r_trap(v176, Q(0), th, qt)
    r1, E1, _, _, _, _ = r_trap(v176, Q(1), th, qt)
    u_zero = -E0 / (E1 - E0)
    print(f"th={float(th):.2f}, q={float(qt):.2f}: E(0)={float(E0):.6f}, slope={float(E1-E0):.6f}, "
          f"u_zero={float(u_zero):.6f}, a+b+c-u_zero={float(aa+bb+cc-u_zero):.6f}")

print("\n=== WAIT: CHECK C3-135 §5 EXACT u=1/7 MINIMUM OVER ALL (theta, q) WITH FINE GRID ===")
# Also check exact C3-135 q >= 1 limit theta -> 0!
# For q >= 1, divide numerator and denominator by q, let s = theta/q >= 0:
# cx/q^2 = (s^2+s+1/3)/2, cR/q = (s/2+1/6)/q... Wait: cx is quadratic in (th, q) while cR, cA are linear!
# So scaling (th, q) -> eps*(th, q) shrinks cx relative to cR, cA!!
# WAIT A SECOND!! CHECK THAT!!
print("\n=== HOLY GRAIL CHECK?? SCALING (theta, q) -> eps*(theta, q) (NO, q>=1 REQUIRED? CHECK q<1!) ===")
for q_num in [1, 2, 5, 10, 20, 50, 100]:
    qt = Q(1, q_num)
    r, E_tq, cf, cA, cx, cR = r_trap(v176, Q(1, 7), Q(0), qt)
    print(f"th=0, q=1/{q_num}: cx={float(cx):.6f}, cR={float(cR):.6f}, cA={float(cA):.6f}, "
          f"E={float(E_tq):.6f}, r={float(r):.6f}")
for q_num in [1, 2, 5, 10]:
    qt = Q(q_num, 1)
    r, E_tq, cf, cA, cx, cR = r_trap(v176, Q(1, 7), Q(0), qt)
    print(f"th=0, q={q_num}: cx={float(cx):.6f}, cR={float(cR):.6f}, cA={float(cA):.6f}, "
          f"E={float(E_tq):.6f}, r={float(r):.6f}")
# Check q = 1, th -> 0 vs q = 10, th = 0 vs q = 0, th = 1!
print("\n=== COMPARE (d, j) = (4, 2) AT u=0.098333, u=0.11, u=1/7 ===")
for u in [Q(98333, 10**6), Q(110, 1000), Q(120, 1000), Q(1, 7)]:
    rr = eval_all_curves(v176, u, Q(0), False, theta=Q(0), q_trap=Q(1))
    print(f"u={float(u):.5f} (th=0,q=1): r={float(rr['r']):.6f}, P_max={float(rr['P_max']):.6f} ({rr['top_P'][0][0]}), "
          f"tot={float(rr['ord_total']):.6f}")

print("\n=== ALSO CHECK C3-136 VERTEX (22/175, 1/7, 1/7, 103/525) ===")
v175 = (Q(22, 175), Q(1, 7), Q(1, 7), Q(103, 525))
r175 = eval_all_curves(v175, Q(3073, 31250), Q(21, 1000), True, theta=Q(41, 50), q_trap=Q(1), t42=Q(3, 4))
print(f"C3-136 vertex: r={float(r175['r']):.8f}, P_max={float(r175['P_max']):.8f} ({r175['top_P'][0][0]}), "
      f"ord={float(r175['ord_total']):.8f}, rare={float(r175['rare_total']):.8f}")
print(f"C3-136 top 8 P: {[(k, round(float(v), 7)) for k, v in r175['top_P'][:8]]}")
print(f"C3-136 at u=1/7, th=0, q=1: r={float(r_trap(v175, Q(1,7), Q(0), Q(1))[0]):.8f}, "
      f"P=0 tot={float(sum(v175[:3])-Q(1,7)+2*r_trap(v175, Q(1,7), Q(0), Q(1))[0]):.8f}")
