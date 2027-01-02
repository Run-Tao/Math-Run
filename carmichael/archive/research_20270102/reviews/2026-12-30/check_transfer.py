"""Exact coefficient and scale checks. No character-sum estimate is assumed proved."""
from fractions import Fraction as Q

Z = Q(58, 169)


def forms(x):
    a, b, c, m = map(Q, x)
    y = a + b + c + 3*m
    f = c + m
    b1, b2 = b + m, a - b + 2*m
    u, v = 2*a + 2*m/3, a + (b+c)/3 + 2*m/3
    h, k = a + m - b, m - a
    e0 = k + 3*h/2
    return y, b1, b2, u, v, f, e0, (2*f + e0)/3, a + 2*f/3


def verify_forms():
    # These identities are linear in x and affine in eta. Two endpoints
    # on the four coordinate vectors are an exact coefficient comparison.
    for i in range(4):
        x = [int(j == i) for j in range(4)]
        y, b1, b2, u, v, f, _, e, lattice = forms(x)
        assert 79*b1 + 3*u + 45*lattice + 42*e == 58*y
        assert 5*f - 2*x[0] == 5*y - 6*b1 - b2 - 3*u
        assert 2*f - x[0] == 3*y - 3*b1 - b2 - 3*v
        for t in [Q(0), Q(1, 2)]:
            j = f - t*x[0]
            assert (20-2*t)*b1 + (4-2*t)*b2 + (6+9*t)*u + 16*j == 16*y
            assert (10+t)*b1 + (3+t)*b2 + (6+9*t)*v + 7*j == (9+3*t)*y
            assert (58-14*t)*b1 + (21+12*t)*u + (24-12*t)*e + 30*j == (46-8*t)*y
            assert (26+7*t)*b1 + (21+12*t)*v + (18+6*t)*e + 5*j == (24+8*t)*y
            assert min(58-14*t, 21+12*t, 24-12*t, 30) > 0
            assert (58-14*t) + (21+12*t) + (24-12*t) + 30 == 133-14*t
            assert 58*(133-14*t) - 169*(46-8*t) == 60*(9*t-1)
            assert 58*(26+11*t) - 169*(9+3*t) == 131*t-13
            assert 58*(46+5*t) - 169*16 == 2*(145*t-18)


def transfer(t):
    old_u = 16/(46+5*t)
    new_u = (46-8*t)/(133-14*t)
    v = (9+3*t)/(26+11*t)
    new_v = (24+8*t)/(70+25*t)
    return max(old_u, v), min(Z, max(min(old_u, new_u), min(v, new_v)))


def verify_scales():
    y, b1, b2, u, v, f, raw, e, lat = forms((18, 25, 27, 33))
    assert y == 169 and b1 == u == lat == e == 58
    assert (b2, f, raw, (f-raw)/3) == (59, 60, 54, 2)
    assert v < 58 and Q(f-58, 18) == Q(1, 9)
    assert 2*58 - 27 == 89 and 2*33 + 27 == 93
    assert 2*y/3 - 27 == Q(257, 3) and 2*(f-y/3)/18 == Q(11, 27)
    y, b1, b2, u, v, f, raw, e, lat = forms((4, 5, 5, 7))
    assert y == 35 and b1 == f == raw == e == lat == 12
    assert 2*y/3 - 5 == Q(55, 3) and f - y/3 == Q(1, 3)
    assert 2*(f-y/3)/4 == Q(1, 6)
    y, b1, b2, u, v, f, raw, e, lat = forms((2, 3, 4, 4))
    assert y == 21 and b1 == b2 == v == f-1 == 7 and u < 7 < min(e, lat)
    assert 2*y/3 - 4 == 10 and 2*(f-y/3)/2 == 1
    assert transfer(Q(1, 9))[1] == Z
    assert transfer(Q(18, 145))[0] == Z
    old, combined = transfer(Q(3, 25))
    assert combined == Q(1126, 3283) < Z < old
    assert transfer(Q(1, 2))[1] == Q(1, 3)
    for t in (Q(1, 9), Q(3, 25), Q(3, 20), Q(1, 5), Q(1, 2)):
        print("eta =", t, " C3-18 and combined =", *transfer(t))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable exact assertions.")
    verify_forms()
    verify_scales()
    print("Exact identities and scale checks passed. Analytic hypotheses remain open.")
