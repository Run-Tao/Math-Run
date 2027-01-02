"""Exact checks for the phase and scale calculations in C3-Codex-21."""
from fractions import Fraction as F
from itertools import product


def algebra():
    cases = 0
    for n, l, u, v, shift, offset in product(
            (1, 3, 5, 8, 14), (1, 2, 4, 7), (5, 11, 18), (2, 4),
            (F(0), F(1, 7), F(-1, 5)), (F(0), F(1, 3))):
        U, V = u-shift, v-offset
        h = U-V
        A, N = 7, 16
        r = F(l, n+1)
        beta = A*4*r
        D = A*A*N*h/(4*U*V)
        point = 2*r*U*V/(A*4*h)
        assert beta-2*D*point == 0
        assert beta*point-D*point**2 == r*r*U*V/h
        for j in range(1, 5):
            assert U*(U-h)-(U+j)*(U+j-h) == -j*(2*U+j-h)
        # Second derivative of 2n+l-2 sqrt(n(n+l)), with the radical cleared.
        assert (2*n+l)**2-4*n*(n+l) == l*l
        cases += 1
    print("Stationary and coefficient identities:", cases)


def scales():
    count = 0
    for x in [F(i, 28) for i in range(113)]:
        a, n, y = F(3), F(4), F(1)
        second_moment = (n+a, 5*a/2+x/2, n+3*a/2-x/2)
        prefactor = x+max(0, x-y)+n-a-(a+x)/2
        bounds = [prefactor+(n+t)/2 for t in second_moment]
        assert bounds == [n+max(x,y)+x/2+v for v in
                          (0, 3*a/4+x/4-n/2, (a-x)/4)]
        if x >= 1:
            assert bounds == [4+3*x/2, F(17,4)+7*x/4, F(19,4)+5*x/4]
            assert max(bounds) == bounds[1]
        else:
            assert max(bounds) <= 6
        if x <= F(15,7):
            assert max(bounds) <= 8
        if x <= F(17,7):
            assert max(bounds) <= F(17,2)
        count += 1
    print("Exact exponent checks:", count)


if __name__ == "__main__":
    algebra()
    scales()
