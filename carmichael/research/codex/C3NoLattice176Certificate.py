#!/usr/bin/env python3
"""Exact rational certificate for candidate C3 exponent 179/528 (n=176).
Zero new analytic theorems over C3-136: updates only the free rational parameters
theta = 21/25, rho = 163813/250000 (rho*cfact > 1), t_42 = 18/25 in (0, 1) for
the smooth (4,2) leading monomial (3,2), and adds delta = 109/5000 to the near grid.
Finite transfer only; analytic determinant, height, and resonance proofs separate."""
from fractions import Fraction as Q
from itertools import combinations

assert __debug__

def vec(*a): return tuple(map(Q, a))
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def mul(a, k): return tuple(k * x for x in a)
def dot(a, b): return sum(x * y for x, y in zip(a, b))

def solve(rows):
    M = [list(v) + [rhs] for v, rhs in rows]
    for i in range(4):
        p = next((j for j in range(i, 4) if M[j][i]), None)
        if p is None:
            return None
        M[i], M[p] = M[p], M[i]
        s = M[i][i]
        M[i] = [x / s for x in M[i]]
        for j in range(4):
            if i != j:
                s = M[j][i]
                M[j] = [x - s * y for x, y in zip(M[j], M[i])]
    return tuple(r[-1] for r in M)

def verts(rows):
    return sorted({
        v for rs in combinations(rows, 4)
        if (v := solve(rs)) is not None
        and all(dot(f, v) <= rhs for f, rhs in rows)
    })

a, b, c, m = vec(1, 0, 0, 0), vec(0, 1, 0, 0), vec(0, 0, 1, 0), vec(0, 0, 0, 1)
V0 = vec(1, 1, 1, 3)
B1 = add(b, m)
B2 = vec(1, -1, 0, 2)
U = vec(2, 0, 0, Q(2, 3))
V = vec(1, Q(1, 3), Q(1, 3), Q(2, 3))
F = add(c, m)
E = vec(Q(1, 2), Q(-3, 2), 0, Q(5, 2))
R = vec(Q(1, 6), Q(-1, 2), Q(2, 3), Q(3, 2))

z = Q(179, 528)
assert z == Q(1, 3) + Q(1, 176)

base = [
    (mul(a, -1), Q(0)),
    (sub(a, b), Q(0)),
    (sub(b, c), Q(0)),
    (mul(m, -1), Q(0)),
    (V0, Q(1)),
    (mul(B1, -1), -z),
    (mul(B2, -1), -z),
]

theta = Q(21, 25)
rho = Q(163813, 250000)
cfact = (theta + 1) ** 2 / 2 - Q(1, 6)
assert cfact == Q(5723, 3750) and rho * cfact > 1

t42 = Q(18, 25)
# Verify (3,2) is the STRICTLY unique leading monomial on the projected (4,2) Newton polygon
# {(ip, jp) : ip >= 0, jp >= 0, jp <= 2, ip + jp <= 5} for t = t42 in (0, 1).
for ip in range(6):
    for jp in range(3):
        if ip + jp <= 5 and (ip, jp) != (3, 2):
            assert 3 * t42 + 2 > ip * t42 + jp
assert 3 * t42 * t42 >= 0

pad = Q(1, 100000)
loss = Q(3, 1000000)
split = Q(1, 125)

def pj(i, j, t, Hx, J, u, W):
    assert i * t * t + (j - J) * t >= 0
    return (i * W * t * t + j * u + (i * u + j * W - Hx - J * W) * t) / (i * t + j) ** 2

def bounds(v, u, delta, near):
    aa, bb, cc, mm = v
    K = mm - aa
    W = K + max(Q(0), u + 2 * aa - 2 * cc)
    # Alternate integral chart, universal factorial arch (C3-135 §4).
    Ealt = (theta * (theta + 1) / 2 + Q(1, 6)) * u + (theta / 2 + Q(1, 3)) * K - theta * (bb + cc) / 2 + (aa - cc) / 3
    r = rho * max(Q(0), Ealt)
    P = [
        Q(0), u / 9, K / 9, K / 7, u / 16 + K / 12, K / 8, u / 20 + K / 12, K - bb, K / 6,
        (6 * u + 2 * K - bb - cc) / 36, (5 * u + 2 * K - 2 * aa - bb + cc) / 36,
        (2 * u + 2 * K - 4 * aa - 2 * bb + 2 * cc) / 16, (4 * u + 2 * K - 2 * aa - 2 * bb) / 16,
        (3 * u + 2 * K - 4 * aa - 3 * bb + cc) / 16,
    ]
    # Smooth (4,2) with p_2 != 0 using fixed rational filtration weight t42 = 18/25 in (0, 1).
    qb = [pj(3, 2, t42, Hx, 2, u, W) for Hx in (2 * u + 2 * aa + 2 * bb - cc, u + bb + 2 * cc)]
    if near:
        P.append(pj(3, 2, t42, u + bb + 2 * cc + delta, 2, u, W))
    else:
        P.extend(qb)
    # All other pj(...) calls keep t = 3/4 verbatim per C3-136.
    for Hx in (2 * (bb + cc), u + 2 * (aa + bb)):
        for i, j in ((4, 1), (5, 0)):
            P.append(pj(i, j, Q(3, 4), Hx, 2, u, W))
    # Singular d5, d6, and remaining smooth full top d6, j4.
    P.extend([
        (2 * u + 3 * K - 4 * aa - bb + 3 * cc) / 25,
        (2 * u + 4 * K - bb - 4 * aa + 4 * cc) / 36, (3 * u + 4 * K - cc) / 36,
        (3 * u + 4 * K - 4 * aa - bb + 3 * cc) / 36,
        pj(5, 4, Q(3, 4), 2 * u + 3 * (bb + cc), 4, u, W),
    ])
    # Smooth second projection, actual x-degree i and residual total degree dd.
    for d, j in ((5, 2), (6, 2), (6, 3)):
        for i in range(d - j, d + 1):
            tau = j if i == d - j else 0
            H = tau * K + (i - 1) * (2 * aa + 2 * bb + K) - i * (bb + cc - u)
            for dd in range(i, i + j):
                P.append((dd * (K + W) - H) / dd ** 2)
    # Smooth d5, j3 full and missing leading x2y3 terms.
    for Hx in (2 * u + 2 * aa + 3 * bb, u + 2 * bb + 3 * cc):
        P.append(pj(4, 3, Q(3, 4), Hx, 3, u, W))
    P.append((5 * u + 2 * K - 2 * aa - 2 * bb) / 25)
    for Hx in (3 * (bb + cc), u + 2 * aa + 3 * bb + cc):
        for i, j in ((5, 2), (6, 1), (7, 0)):
            P.append(pj(i, j, Q(3, 4), Hx, 3, u, W))
    # Ordinary height bounds.
    for d in range(2, 9):
        for j in range(2, d + 1):
            if (d, j) == (4, 2) or (d >= 5 and j < d - 1):
                continue
            H = min(bb + cc + j * K, 2 * aa + 2 * bb - (bb + cc - u) * (d - j) + j * K)
            P.append((d * (u + K) - H) / d ** 2)
    # d7, d8 with y-degree d-2: quadratic leading-coefficient congruence.
    for d in (7, 8):
        P.extend([
            ((d - 2) * u + 2 * K - bb - 2 * aa + 2 * cc) / d ** 2,
            ((d - 1) * u + 2 * K - cc) / d ** 2,
            (d * u + 2 * K - bb - cc) / d ** 2,
            ((d - 1) * u + 2 * K - 2 * aa - bb + cc) / d ** 2,
        ])
    val = aa + bb + cc - u + r + max(r, max(P))
    if near:
        val = max(val, aa + cc + 2 * delta + r + max(Q(0), max(qb)))
    return val + loss

NEAR_DELTAS = tuple([Q(dd, 1000) for dd in range(1, 26, 2)] + [Q(109, 5000)])

def pick(v, near):
    aa, bb, cc, mm = v
    best = None
    for delta in (NEAR_DELTAS if near else (Q(1, 1000),)):
        lo, hi = pad, cc - pad
        if near:
            lo = max(lo, delta - bb - 2 * aa + 3 * cc + pad)
            hi = min(hi, cc - delta - pad)
        l = (10 ** 6 * lo).__ceil__()
        h = (10 ** 6 * hi).__floor__()
        if l > h:
            continue
        while l < h:
            mid = (l + h) // 2
            if bounds(v, Q(mid, 10 ** 6), delta, near) <= bounds(v, Q(mid + 1, 10 ** 6), delta, near):
                h = mid
            else:
                l = mid + 1
        u = Q(l, 10 ** 6)
        val = bounds(v, u, delta, near)
        if best is None or val < best[0]:
            best = (val, u, delta)
    assert best is not None
    return best

peaks = []
counts = []
oldmin = None
newmin = None
worst = None

for O in (U, V):
    rows = base + [(mul(O, -1), -z)]
    vb = verts(rows)
    assert vb
    for v in vb:
        aa, bb, cc, mm = v
        x = min(aa, mm - bb, 3 * aa - dot(sub(F, E), v))
        oldmin = x if oldmin is None else min(x, oldmin)
        assert x > 0
    for bound, cond in ((F, sub(F, E)), (R, sub(E, F))):
        for near in (True, False):
            ss = (sub(c, b), split) if near else (sub(b, c), -split)
            P_verts = verts(rows + [(mul(bound, -1), -z), (cond, Q(0)), ss])
            counts.append(len(P_verts))
            assert P_verts
            vals = []
            for v in P_verts:
                aa, bb, cc, mm = v
                val, u, delta = pick(v, near)
                mar = min(mm - aa, aa + bb + cc - mm, bb - Q(4, 5) * cc, cc - aa, u, cc - u)
                if near:
                    mar = min(mar, delta, cc - u - delta, bb + 2 * aa - 3 * cc + u - delta)
                assert mar > 0 and val < z
                newmin = mar if newmin is None else min(mar, newmin)
                vals.append(val)
                if worst is None or val > worst[0]:
                    worst = (val, v, u, delta, near)
            peaks.append(max(vals))

assert counts == [8, 5, 10, 11, 8, 5, 10, 11]
assert oldmin == Q(3, 176) and newmin == Q(111, 11000000)
peak = max(peaks)
assert peak == Q(6203609845607873519, 18299531250000000000)
assert z - peak == Q(208513767126481, 18299531250000000000) > Q(1, 100000)

print(f"GLOBAL z={z} ({float(z):.10f})")
print(f"PEAK   ={peak} ({float(peak):.10f})")
print(f"MARGIN ={z - peak} ({float(z - peak):.10f})")
print(f"COUNTS ={counts}  oldmin={oldmin}  newmin={newmin}")
print(f"WORST  ={worst}")
print("All exact 179/528 (n=176) factorial/resonance checks passed.")
