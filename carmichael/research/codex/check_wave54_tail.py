"""Finite scale checks and exact reciprocity for C3-Codex-25."""
from fractions import Fraction as F
from math import gcd
assert __debug__


def scale(a,b,c,h,d=0):
    q = b+c
    return q+h, 2*a-d+F(2*q+h,3), a+q+F(h-d,3)


def checks():
    hb = scale(16,24,24,16)
    assert hb == (64,F(208,3),F(208,3))
    assert max(hb)/160-F(69,160) == F(1,480)
    assert max(scale(16,24,24,16,1)) == 69
    v = scale(5,8,8,6)
    assert v == (22,F(68,3),23)
    for left,right in ((F(0),F(63,2)), (F(33),F(48))):
        for r in (left,right):
            assert 32+2*r/3+min(16,48-r) <= 69
    for r in (F(63,2),F(33)):
        assert 32+2*r/3+min(16,48-r) == 69
    assert (max(hb)-16)/160 == (max(v)-6)/51 == F(1,3)
    print("HB / restricted HB / v78:", max(hb)/160,
          F(max(scale(16,24,24,16,1)),160), F(max(v),51))


def cases():
    count = nonunit = tail = actual = 0
    for a in range(2,27):
        for b in range(a+1,42):
            for c in range(b+1,63):
                q, s = b*c, b+c
                if gcd(a*s,q) != 1:
                    continue
                r = (pow(a,-1,q)+pow(s,-1,q)) % q
                u = r-q if 2*r>q else r
                left = -F(pow(q,-1,a),a)+F(pow(b*b,-1,s),s)
                right = F(u,q)-F(a+s,a*s*q)
                assert (left-right).denominator == 1
                assert (a*s*u-a-s) % q == 0
                count += 1
                nonunit += gcd(a,s)>1
                h = 7
                if abs(u)*h > q:
                    tail += 1
                    assert 0 < F(q,abs(u)) < h
                m = (-(a+s)*pow(q+a*s,-1,a*q)) % (a*q)
                if 0 < 2*m < q:
                    assert u == -m
                    actual += 1
    assert nonunit and tail and actual
    print("Triples / gcd(a,s)>1 / far at H=7 / m in (0,q/2):",
          count, nonunit, tail, actual)


if __name__ == "__main__":
    checks()
    cases()
