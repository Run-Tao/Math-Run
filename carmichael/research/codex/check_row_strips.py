"""Exact finite checks for Codex 11. Run with python -I -B, assertions on."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm


def reduced(a, b, c, m, k):
    """Reduce the C3-155 form and simultaneously transport all three vectors."""
    u = a*b*k - m*(a+b) - 1
    v = a*c*k - m*(a+c) - 1
    d = pow(u, -1, a)
    A = u
    B = m + 2*((1-d*u)//a)
    C, rem = divmod(v + d*d*u - d*(m*a+2), a*a)
    assert rem == (c-b*d) % a == 0
    tri = [(1, 0), (d, a), ((c-b*d)//a, -b)]
    norms = (u, v, b*c*k - m*(b+c) - 1)
    while True:
        assert A > 0 and B*B-4*A*C == -3*m*m-4*k
        assert tuple(A*i*i+B*i*j+C*j*j for i, j in tri) == norms
        t = (A+B)//(2*A)
        B, C = B-2*t*A, C-t*B+t*t*A
        tri = [(i+t*j, j) for i, j in tri]
        if A <= C:
            assert abs(B) <= A
            return A, [j for i, j in tri]
        A, B, C = C, -B, A
        tri = [(j, -i) for i, j in tri]


def bez(u, v):
    if v == 0:
        return (1 if u > 0 else -1), 0
    h, j = bez(v, u % v)
    return j, h - (u//v)*j


def check(a, b, c, m, k, r, x, y, z):
    assert gcd(x, y, z) == 1 and a*z+b*y == c*x
    Q = a*b + a*c + b*c
    C1 = b*b*y*y+c*c*x*x-b*c*x*y
    W = (x+z)**2 + (x+z)*(y-z) + (y-z)**2
    H = (x-y+z)**2+4*x*y
    S, P = -x+y+z, x*y*z
    assert H > 0 and 3*H+S*S == 4*W
    assert C1 == b*c*x*y+a*a*z*z == a*c*x*z+b*b*y*y == -a*b*y*z+c*c*x*x
    assert r*Q-k*C1 == W > 0
    assert (a+b+c)*z == c*(x+z)-b*(y-z)
    h = gcd(z, y)
    p, q = bez(z//h, y//h)
    e, f = (-y//h, z//h, 0), (x*p, x*q, h)
    assert tuple(e[i]*f[j]-e[j]*f[i] for i,j in ((1,2),(2,0),(0,1))) == (z,y,-x)

    def disc(t):
        def val(v):
            i, j, l = v
            return t*(i*j+j*l+l*i)-k*((j*y)**2+(l*x)**2-j*l*x*y)
        u, v = val(e), val(f)
        D = (val(tuple(i+j for i,j in zip(e,f)))-u-v)**2-4*u*v
        assert D == H*t*t+2*S*P*k*t-3*(P*k)**2
        return D

    D = disc(r)
    assert D > 0 and H*D == (H*r+S*P*k)**2-4*W*(P*k)**2
    assert H*r+S*P*k > 0
    for t in (r-1, r//2):
        E = disc(t)
        if E > 0:
            assert (D-E)**2 >= 16*k*k*P*P*W*(r-t)**2
    refs = (k*x*y, k*x*z, -k*y*z)
    dif = (x+y, x+z, y-z)
    for t, s in zip(refs, dif):
        assert disc(t) == (t*s)**2
        assert t < 0 or s != 0
        assert abs(t*Q-k*C1) <= W+abs(r-t)*Q
    g = gcd(r,k)
    ds = [gcd(r-t, i) for t,i in zip(refs,(a,b,c))]
    d = ds[0]*ds[1]*ds[2]
    assert W % lcm(g,d) == 0
    assert d == lcm(*ds)
    assert all(gcd(e[j],f[j],ds[j]) == 1 for j in range(3))
    return S*P < 0, 0 in dif, gcd(g,d)>1, D, W


def endpoints(a, b, c, m, expected):
    h = (a+b+c)/2
    target = m+(a+b+c)/3
    k = m-a
    x, z = h-c, h-a
    old_D = (7*target-2*k-b-c)/5
    D = (8*target-2*k-4*b)/5
    old_U = a-h/3
    U = 2*target-k-b-c-2*z-x
    assert (old_D,D,old_U,U) == expected
    assert k+h <= target and D == (18*m+14*a-4*b+8*c)/15
    assert U == m+3*a-b-5*h/3


def main():
    total = skipped = negative = degenerate = overlap = 0
    for a,b,c in combinations(range(1, 53), 3):
        abc, Q = a*b*c, a*b+a*c+b*c
        if gcd(abc,Q)>1:
            continue
        for k in range((a+b+c)*pow(abc,-1,Q) % Q, 1801, Q):
            m, rem = divmod(k*abc-a-b-c,Q)
            assert rem == 0
            if m <= 0:
                continue
            r, row = reduced(a,b,c,m,k)
            if 0 in row:
                skipped += 1
                continue
            neg, deg, over, _, _ = check(a,b,c,m,k,r,*row)
            total += 1
            negative += neg
            degenerate += deg
            overlap += over
    print("Reduced rows, c <= 52 and k <= 1800, no primality filter")
    print("nonzero rows:", total, "excluded zero coordinates:", skipped)
    print("SP < 0:", negative, "degenerate references:", degenerate, "overlaps:", overlap)
    assert total and negative
    # Include non-reduced primitive rows to stress signs and overlapping labels.
    counts = [0]*4
    for a,b,c in combinations(range(1, 15), 3):
        abc, Q = a*b*c, a*b+a*c+b*c
        if gcd(abc,Q)>1:
            continue
        k = (a+b+c)*pow(abc,-1,Q) % Q + Q
        m = (k*abc-a-b-c)//Q
        for x in range(-8,9):
            for y in range(-8,9):
                z, rem = divmod(c*x-b*y,a)
                if rem or not x*y*z or gcd(x,y,z)>1:
                    continue
                W = (x+z)**2+(x+z)*(y-z)+(y-z)**2
                r, rem = divmod(W+k*(b*c*x*y+a*a*z*z),Q)
                assert rem == 0
                neg, deg, over, _, _ = check(a,b,c,m,k,r,x,y,z)
                counts = [n+i for n,i in zip(counts,(1,neg,deg,over))]
    print("Additional primitive rows (total, SP < 0, degenerate, overlap):", *counts)
    assert all(counts)
    endpoints(*map(F, (4,5,5,7)), (F(197,15),F(202,15),F(5,3),F(7,3)))
    for j in range(101):
        d = F(j,100)
        endpoints(3-d,F(3),F(3),4+d/3,
                  (F(41,5)-8*d/15,F(42,5)-8*d/15,F(3,2)-5*d/6,F(5,2)-11*d/6))
    print("Exact exponent checks: 102 boxes")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
