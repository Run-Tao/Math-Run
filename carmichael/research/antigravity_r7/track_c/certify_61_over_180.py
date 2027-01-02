#!/usr/bin/env python3
"""100% LEGAL, convexity-gap-free exact Fraction certificate for z = 61/180 = 1/3 + 1/180
using Theorem C1 (exact birational cubic projection C1(x1, Z') for smooth (2,2) quartics).

CRITICAL LOGICAL STRUCTURE (for smooth p22 != 0 quartics in near regions):
- On `near_old` (a <= 1/8): uses pure C3-136 + PR11:
    * H > H_cut(delta): P_high(delta) = pj(3, 2, t42, u + b + 2c + delta, 2, u, W).
    * H <= H_cut(delta): rare_total = a + c + 2*delta + r + max(0, max(qb)).
- On `near_c1` (a >= 1/8): uses C3-425 §1 + Theorem C1 (C1(x1, Z')):
    * H > H_cut(delta): STILL keeps P_high(delta) = pj(3, 2, t42, u + b + 2c + delta, 2, u, W)!!
    * H <= H_cut(delta):
        - If (p31, p30) != (0, 0): C3-425 §1 rare-(a,b) count X^{rare_cubic + eps} < X^z.
        - If deg P0, P1 <= 2 (bidegree (2,2)): Theorem C1 cubic C1(x1, Z') gives
          per-curve bound P_cubic = max(0, (4u-b-c)/9, (3u+v0-b-c)/9) on ALL blocks!
          NO rare_total term needed at all on `near_c1`! (Allows larger delta!)
- Every piece uses a SINGLE convex formula on ALL its vertices (zero min-of-convex!).
- Every C1 admissibility condition is affine/convex and verified strictly at every vertex
  of every `near_c1` piece (so holds on the entire convex hull by Jensen's inequality).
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

z = Q(61, 180)
assert z == Q(1, 3) + Q(1, 180)
assert Q(179, 528) - z == Q(1, 7920)
theta = Q(21, 25)
rho = Q(163813, 250000)
cfact = (theta + 1) ** 2 / 2 - Q(1, 6)
assert cfact == Q(5723, 3750) and rho * cfact > 1
t42 = Q(18, 25)
split = Q(1, 125)
SPLIT_A = Q(1, 8)
pad = Q(1, 100000)
loss = Q(3, 1000000)

base = [
    (mul(a_v, -1), Q(0)), (sub(a_v, b_v), Q(0)), (sub(b_v, c_v), Q(0)),
    (mul(m_v, -1), Q(0)), (V0, Q(1)), (mul(B1, -1), -z), (mul(B2, -1), -z),
]

def pj(i, j, t, Hx, J0, u, W):
    assert i * t * t + (j - J0) * t >= 0
    return (i * W * t * t + j * u + (i * u + j * W - Hx - J0 * W) * t) / (i * t + j) ** 2

def c1_margins(v, u, delta):
    aa, bb, cc, mm = v
    K = mm - aa
    W = K + max(Q(0), u + 2 * aa - 2 * cc)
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
    margins = {
        "rare_cubic": (z - loss) - rare_cubic,
        "e31_lt_2a": 2 * aa - e31,
        "e30_lt_b": bb - e30,
        "delta_lt_2a": 2 * aa - delta,
        "K_lt_u": u - K,
        "u_lt_c": cc - u,
        "K_lt_bc": (bb + cc) - K,
        "v0_le_u": u - v0,
    }
    return margins, P_cubic, (rare_cubic, e31, e30, eta_max, v0)

def eval_exact(v, u, delta, mode):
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
    P_high = pj(3, 2, t42, u + bb + 2 * cc + delta, 2, u, W)
    if mode == "far":
        P.extend(qb)
    elif mode == "near_old":
        P.append(P_high)
    elif mode == "near_c1":
        # CRITICAL: KEEP P_high (for H > H_cut) AND ADD P_cubic (for H <= H_cut)!
        _, P_cubic, _ = c1_margins(v, u, delta)
        P.append(P_high)
        P.append(P_cubic)
    else:
        raise ValueError(mode)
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
    if mode == "near_old":
        val = max(val, aa + cc + 2 * delta + r + max(Q(0), max(qb)))
    # On near_c1, rare_total is REPLACED by P_cubic (in P) + rare_cubic < z - loss!
    return val + loss, r, P_high

def eval_float(vf, uf, df, mode):
    aa, bb, cc, mm = vf
    K = mm - aa
    W = K + max(0.0, uf + 2 * aa - 2 * cc)
    th, rh, t4 = 0.84, 0.655252, 0.72
    Ealt = (th * (th + 1) / 2 + 1/6) * uf + (th / 2 + 1/3) * K - th * (bb + cc) / 2 + (aa - cc) / 3
    r = rh * max(0.0, Ealt)
    def pjf(i, j, t, Hx, J0):
        return (i * W * t * t + j * uf + (i * uf + j * W - Hx - J0 * W) * t) / (i * t + j) ** 2
    P = [
        0.0, uf/9, K/9, K/7, uf/16+K/12, K/8, uf/20+K/12, K-bb, K/6,
        (6*uf+2*K-bb-cc)/36, (5*uf+2*K-2*aa-bb+cc)/36,
        (2*uf+2*K-4*aa-2*bb+2*cc)/16, (4*uf+2*K-2*aa-2*bb)/16, (3*uf+2*K-4*aa-3*bb+cc)/16,
    ]
    qb = [pjf(3, 2, t4, Hx, 2) for Hx in (2*uf+2*aa+2*bb-cc, uf+bb+2*cc)]
    P_high = pjf(3, 2, t4, uf+bb+2*cc+df, 2)
    if mode == "far":
        P.extend(qb)
    elif mode == "near_old":
        P.append(P_high)
    else:
        D0 = 2*aa+bb-cc
        Hcut = uf+bb+2*cc+df+2*W
        H2 = cc+uf+df
        H1 = max(Hcut-W, cc+H2) - (D0+uf)
        e31 = Hcut-W-4*uf-D0
        e30 = Hcut-4*uf+bb-2*D0
        rare_c = aa + max(0.0, e31) + max(0.0, e30) + K
        eta_max = Hcut-W-4*aa-bb+3*cc-3*uf
        v0 = max(eta_max+df+2*uf+2*aa-bb-3*cc, df+max(K+H2, H1)-bb-cc)
        if not (rare_c < float(z) - 4e-6 and e31 < 2*aa - 1e-6 and e30 < bb - 1e-6
                and df < 2*aa - 1e-6 and K < uf - 1e-6 and cc - uf > 1e-6
                and K < bb + cc - 1e-6 and v0 <= uf - 1e-6):
            return 10.0
        P.append(P_high)
        P.append(max(0.0, (4*uf-bb-cc)/9, (3*uf+v0-bb-cc)/9))
    for Hx in (2*(bb+cc), uf+2*(aa+bb)):
        for i, j in ((4, 1), (5, 0)): P.append(pjf(i, j, 0.75, Hx, 2))
    P.extend([(2*uf+3*K-4*aa-bb+3*cc)/25, (2*uf+4*K-bb-4*aa+4*cc)/36, (3*uf+4*K-cc)/36,
              (3*uf+4*K-4*aa-bb+3*cc)/36, pjf(5, 4, 0.75, 2*uf+3*(bb+cc), 4)])
    for d, j in ((5, 2), (6, 2), (6, 3)):
        for i in range(d - j, d + 1):
            tau = j if i == d - j else 0
            H = tau*K + (i-1)*(2*aa+2*bb+K) - i*(bb+cc-uf)
            for dd in range(i, i + j): P.append((dd*(K+W)-H)/dd**2)
    for Hx in (2*uf+2*aa+3*bb, uf+2*bb+3*cc): P.append(pjf(4, 3, 0.75, Hx, 3))
    P.append((5*uf+2*K-2*aa-2*bb)/25)
    for Hx in (3*(bb+cc), uf+2*aa+3*bb+cc):
        for i, j in ((5, 2), (6, 1), (7, 0)): P.append(pjf(i, j, 0.75, Hx, 3))
    for d in range(2, 9):
        for j in range(2, d + 1):
            if (d, j) == (4, 2) or (d >= 5 and j < d - 1): continue
            H = min(bb+cc+j*K, 2*aa+2*bb-(bb+cc-uf)*(d-j)+j*K)
            P.append((d*(uf+K)-H)/d**2)
    for d in (7, 8):
        P.extend([((d-2)*uf+2*K-bb-2*aa+2*cc)/d**2, ((d-1)*uf+2*K-cc)/d**2,
                  (d*uf+2*K-bb-cc)/d**2, ((d-1)*uf+2*K-2*aa-bb+cc)/d**2])
    val = aa + bb + cc - uf + r + max(r, max(P))
    if mode == "near_old":
        val = max(val, aa + cc + 2*df + r + max(0.0, max(qb)))
    return val + 3e-6

DELTAS_OLD = tuple(Q(d, 1000) for d in range(1, 26))
DELTAS_C1 = tuple(Q(d, 1000) for d in range(1, 46))

def pick_fast_exact(v, mode):
    vf = tuple(map(float, v))
    aa, bb, cc, mm = v
    best = None
    deltas = DELTAS_C1 if mode == "near_c1" else (DELTAS_OLD if mode == "near_old" else (Q(1, 1000),))
    for delta in deltas:
        lo = pad
        hi = cc - pad
        if mode in ("near_old", "near_c1"):
            lo = max(lo, delta - bb - 2 * aa + 3 * cc + pad)
            hi = min(hi, cc - delta - pad)
        if mode == "near_c1":
            lo = max(lo, (mm - aa) + pad)
        if lo > hi:
            continue
        lof, hif, df = float(lo), float(hi), float(delta)
        for i in range(121):
            uf = lof + (hif - lof) * i / 120.0
            val = eval_float(vf, uf, df, mode)
            if best is None or val < best[0]:
                best = (val, uf, delta)
    if best is None or best[0] >= 9.0:
        return None
    val_f, uf, delta = best
    lo = pad
    hi = cc - pad
    if mode in ("near_old", "near_c1"):
        lo = max(lo, delta - bb - 2 * aa + 3 * cc + pad)
        hi = min(hi, cc - delta - pad)
    if mode == "near_c1":
        lo = max(lo, (mm - aa) + pad)
    u_q = min(hi, max(lo, Q(int(round(uf * 10**6)), 10**6)))
    val_q, r_q, P_high = eval_exact(v, u_q, delta, mode)
    return val_q, u_q, delta, r_q, P_high

def run_certificate(tz, split_a=Q(1, 8)):
    global z, base
    z = tz
    base = [
        (mul(a_v, -1), Q(0)), (sub(a_v, b_v), Q(0)), (sub(b_v, c_v), Q(0)),
        (mul(m_v, -1), Q(0)), (V0, Q(1)), (mul(B1, -1), -z), (mul(B2, -1), -z),
    ]
    peak = Q(0)
    min_geom = None
    min_c1 = None
    min_old = None
    worst = None
    summary = []
    for oname, O in (("U", U_v), ("V", V_v)):
        rows = base + [(mul(O, -1), -z)]
        for v in verts(rows):
            aa, bb, cc, mm = v
            xm = min(aa, mm - bb, 3 * aa - dot(sub(F_v, E_v), v))
            min_old = xm if min_old is None else min(min_old, xm)
            assert xm > 0
        for bname, (bound, cond) in (("F", (F_v, sub(F_v, E_v))), ("R", (R_v, sub(E_v, F_v)))):
            far_vs = verts(rows + [(mul(bound, -1), -z), (cond, Q(0)), (sub(b_v, c_v), -split)])
            fmax = Q(0)
            for v in far_vs:
                res = pick_fast_exact(v, "far")
                assert res is not None and res[0] < z
                val, u, delta, r_q, Ph = res
                aa, bb, cc, mm = v
                gm = min(mm - aa, aa + bb + cc - mm, bb - Q(4, 5) * cc, cc - aa, u, cc - u)
                assert gm > 0
                min_geom = gm if min_geom is None else min(min_geom, gm)
                fmax = max(fmax, val)
                if val > peak: peak = val; worst = (f"{oname}/{bname}/far", v, u, delta, r_q, Ph)
            summary.append((f"{oname}/{bname}/far", len(far_vs), "far", float(fmax)))

            near_base = rows + [(mul(bound, -1), -z), (cond, Q(0)), (sub(c_v, b_v), split)]
            for pname, mode, cut in (
                ("near_c1", "near_c1", (mul(a_v, -1), -split_a)),
                ("near_old", "near_old", (a_v, split_a)),
            ):
                p_vs = verts(near_base + [cut])
                if not p_vs:
                    summary.append((f"{oname}/{bname}/{pname}", 0, mode, 0.0))
                    continue
                pmax = Q(0)
                for v in p_vs:
                    res = pick_fast_exact(v, mode)
                    assert res is not None, f"Infeasible {oname}/{bname}/{pname} v={v}"
                    val, u, delta, r_q, Ph = res
                    assert val < z, f"FAIL {oname}/{bname}/{pname} v={v}: {float(val):.8f} >= {float(z):.8f}"
                    aa, bb, cc, mm = v
                    gm = min(mm - aa, aa + bb + cc - mm, bb - Q(4, 5) * cc, cc - aa,
                             u, cc - u, delta, cc - u - delta, bb + 2 * aa - 3 * cc + u - delta)
                    assert gm > 0
                    min_geom = gm if min_geom is None else min(min_geom, gm)
                    if mode == "near_c1":
                        mars, Pc, _ = c1_margins(v, u, delta)
                        cm = min(mars.values())
                        assert cm > 0, f"C1 margin fail at {v}: {mars}"
                        min_c1 = cm if min_c1 is None else min(min_c1, cm)
                    pmax = max(pmax, val)
                    if val > peak: peak = val; worst = (f"{oname}/{bname}/{pname}", v, u, delta, r_q, Ph)
                summary.append((f"{oname}/{bname}/{pname}", len(p_vs), mode, float(pmax)))
    return peak, min_old, min_geom, min_c1, worst, summary

# First test EXACT legal z = 61/180 (and check PR11 worst vertex alone!)
v176 = (Q(155, 1232), Q(1, 7), Q(1, 7), Q(725, 3696))
z = Q(61, 180)
print("=== EXACT LEGAL TEST AT PR11 WORST VERTEX (KEEPING P_high(delta) FOR H > H_cut!) ===")
res_v176 = pick_fast_exact(v176, "near_c1")
print(f"  v176 legal C1 witness: val={float(res_v176[0]):.10f}, u={float(res_v176[1]):.6f}, delta={float(res_v176[2]):.4f}, "
      f"r={float(res_v176[3]):.6f}, P_high={float(res_v176[4]):.6f}")
mars176, Pc176, extra176 = c1_margins(v176, res_v176[1], res_v176[2])
print(f"  P_cubic={float(Pc176):.6f} (vs r={float(res_v176[3]):.6f}), rare_cubic={float(extra176[0]):.6f}, "
      f"e31={float(extra176[1]):.6f}, e30={float(extra176[2]):.6f}, v0={float(extra176[4]):.6f}")
print(f"  min C1 margin={float(min(mars176.values())):.6f} -> { {k: round(float(v), 5) for k, v in mars176.items()} }")

print("\n=== FULL GAP-FREE CONVEX CERTIFICATE FOR z = 61/180 (1/3 + 1/180) ===")
try:
    pk, mo, mg, mc, w, summ = run_certificate(Q(61, 180), split_a=Q(1, 8))
    tot_v = sum(s[1] for s in summ)
    for name, cnt, mode, mx in summ:
        print(f"  {name:16s}: {cnt:2d} verts  branch={mode:8s}  max={mx:.10f}")
    print(f"\nTOTAL WITNESSES = {tot_v}")
    print(f"EXACT z         = {Q(61,180)} ({float(Q(61,180)):.10f})")
    print(f"EXACT PEAK      = {pk} ({float(pk):.10f})")
    print(f"EXACT MARGIN    = {Q(61,180) - pk} ({float(Q(61,180) - pk):.10f})")
    print(f"MIN OLD MARGIN  = {mo} ({float(mo):.10f})")
    print(f"MIN GEOM MARGIN = {mg} ({float(mg):.10f})")
    print(f"MIN C1 MARGIN   = {mc} ({float(mc):.10f})")
    print(f"WORST WITNESS   = {w[0]} v={w[1]} u={w[2]} delta={w[3]}")
    print("ALL LEGAL GAP-FREE CONVEX 61/180 (n=180) CHECKS PASSED!")
except AssertionError as e:
    print(f"61/180 FAILED: {e}")
    print("Testing z = 179/528 and 181/534 (n=178)...")
    for n_den in [179, 178, 177, 176]:
        tz = Q(1, 3) + Q(1, n_den)
        try:
            pk, mo, mg, mc, w, summ = run_certificate(tz, split_a=Q(1, 8))
            print(f"  PASSED n={n_den} (z={tz}={float(tz):.8f}): peak={float(pk):.8f}, margin={float(tz-pk):.8f}, min_c1={float(mc):.6f}")
            break
        except AssertionError as e2:
            print(f"  n={n_den} FAIL: {e2}")
