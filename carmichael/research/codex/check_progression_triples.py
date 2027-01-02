"""Codex 37. All-face enumeration for the progression deletion. Log_Z units.
Only finite calculations are certified. Run with normal Python assertions.
"""
from fractions import Fraction as F
from itertools import combinations
from math import lcm

if not __debug__:
    raise RuntimeError("assertions required")

H = F(108, 25)
T = 80


def solve(rows):
    m = [list(map(F, r)) for r in rows]
    for i in range(4):
        k = next((j for j in range(i, 4) if m[j][i]), None)
        if k is None:
            return None
        m[k], m[i] = m[i], m[k]
        m[i] = [x / m[i][i] for x in m[i]]
        for j in range(4):
            if j != i:
                m[j] = [x - m[j][i]*y for x, y in zip(m[j], m[i])]
    return tuple(r[-1] for r in m)


def vertices(first):
    # All rows have sign >=, with right side in column five.
    rows = [
        (1,0,0,0,0), (-1,1,0,0,0), (0,-1,1,0,0), (0,0,0,1,0),
        (-1,-1,-1,-3,-99), (0,1,0,1,33), (1,-1,0,2,33),
        (1,-3,4,9,198), (2,1,1,1,66+2*H),
        (6,0,0,2,99+3*H) if first else (3,1,1,2,99+2*H)]
    v = set()
    for active in combinations(rows, 4):
        x = solve(active)
        if x and all(sum(a*b for a,b in zip(r, x)) >= r[4] for r in rows):
            v.add(x)
    return v


def parameters(v, h):
    a,b,c,m = v
    k, u, q = m-a, a-h, b+c
    j, d = q+k, 2*q
    assert 0 < u < a <= b <= c and 0 < k < c and m < q and c+k < 4*b
    s = max(F(0), (133*u+110*j-85*d)/218)
    w = 33-q-s
    assert w > max(s, k-c, max(u, k)/T)
    return u, k, q, c, j, d, w, s


def verify(vs, h):
    pr = [parameters(v, h) for v in sorted(vs)]
    scale = 2*lcm(*(v.denominator for pt in pr for v in pt))
    pts = [tuple(int(x*scale) for x in pt) for pt in pr]
    # Each type uses one and the same height at ALL the vertices.
    # On the full domain k<c so that the lattice expression is affine.
    n = 0
    best = (1000*scale, 1, ())
    for i in range(1, T):
        for j in range(2, T):
            for r in range(1, min(i,j)+1):
                ell = i-r
                den = (ell+2*j)**2
                for f in ((j,r) if r<j else (j,)):
                    n += 1
                    slack = [10**40]*4
                    for u,k,q,c,J,d,w,s in pts:
                        need = ((3*ell+4*j)*u+(ell+j)*J-ell*d
                                -3*((j-r)*q-j*k)-den*w)
                        hs = (i*u, j*k+(q if f<j else 0),
                              i*u+r*c-j*((c-k)//2), f*k+r*d-i*(q-u))
                        for t, ht in enumerate(hs):
                            val = 3*ht-need
                            if val < slack[t]:
                                slack[t] = val
                    gap = max(slack)
                    assert gap > 0, (i,j,r,f,gap)
                    if gap*best[1] < best[0]*den:
                        best = (gap, den, (i,j,r,f,slack.index(gap)))
    print("h", h, "vertices", len(vs), "types", n)
    print("curve slack", F(best[0], scale*best[1]), "type + index", best[2])
    print("min W-R", min(w-s for *_,w,s in pr),
          "tail slack", min(t[6]-max(t[0],t[1])/T for t in pr))
    return pr


if __name__ == "__main__":
    u, v = vertices(True), vertices(False)
    print("branch counts", len(u), len(v))
    assert u or v
    pr = verify(u | v, H)
    assert min(t[6]-t[7] for t in pr) == F(29,250)
    vs = {tuple(map(F, (13,15,17,18)))}
    a, = verify(vs, F(47,25))
    assert a[0] == F(278,25)
    assert 2*a[-1] == F(2724,2725)
    print("cap surface", a[-1], "cap block", 2*a[-1])
    print("PASS. The separated noncollinear estimate is open.")
