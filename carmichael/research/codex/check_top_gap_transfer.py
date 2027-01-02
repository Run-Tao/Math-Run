"""Finite exact checks for C3-Codex-23. No asymptotic theorem is tested."""
from fractions import Fraction as F


def support():
    count = 0
    for b in (F(1, 101), F(1, 4), F(1), F(7, 5)):
        for root_u in (F(1), F(4, 3), F(5, 4)):
            for root_v in (F(1), F(7, 6), F(6, 5)):
                for r in (F(1, 5), F(3, 5), F(9, 7)):
                    h = 2*r*root_u + b*r*r
                    k = 2*r*root_v + b*r*r
                    assert (root_u+b*r)**2 == root_u**2 + b*h
                    assert (root_v+b*r)**2 == root_v**2 + b*k
                    # Compute z_* with N=1, A=1, G=b and p=b*k.
                    radical_square = (b*r)**2
                    lam = radical_square/b
                    z = (b*k-radical_square)/(2*lam)
                    assert z*r == root_v
                    for w in (F(9, 8), F(5, 3)):
                        a, g = w*z, b*w
                        diff = (a+g)*root_u - a*(root_u+b*r)
                        assert diff == g*(root_u-root_v)
                        count += 1
    return count


def powers():
    count = 0
    for i in range(101):
        delta = F(i, 1000)
        A, B, K, rho = 3-delta, F(3), 1+4*delta/3, -delta
        D = -rho
        for c in (F(0), delta/6, delta/3):
            u_all = B-K/3+4*rho/9+2*c/3
            g_top = A+c+2*rho/3-K/2
            assert g_top == F(5, 2)-7*delta/3+c
            assert u_all >= B-K/3+22*rho/9+2*c/3
            assert g_top > B-K+2*c+13*rho/3
            assert u_all < B and g_top < A
            for u, g in ((u_all, A), (B, g_top), (B, A), (B, F(0))):
                n, y = u+K, u+K-A
                b, ell = g-A, y+g
                assert ell == n+b and ell >= y > D
                assert n+g > 2*D
                assert y >= K/2+rho/3
                assert D+2*(A+n)-(A+n)-2*n == D-y < 0
                low = D + 2*(rho+n+ell) - (A+n+b)
                assert low == rho+y+n+ell
                ratio = -2*rho/3+u-B-c+n+ell+(rho+y)/2-2*n
                assert ratio == -2*rho/3+3*(u-B)/2+K/2-c+b
                if (u, g) in ((B, g_top), (u_all, A)):
                    assert ratio == 0
                elif g == A:
                    assert ratio > 0
                    if not delta:
                        assert ratio == F(1, 2)
                else:
                    assert ratio < 0
                count += 1
    return count


if __name__ == "__main__":
    print("Physical support identities:", support())
    print("Exact adjacent scale checks:", powers())
    print("At balance: top G exponent 5/2, L exponent 7/2, all-gap U exponent 8/3.")
    print("At balance, U=B and G=A: residual exponent 1/2.")
    print("Finite checks only. No analytic or global claim.")
