"""Rational certificate. Run with python -I -B from any working directory."""
from fractions import Fraction as F
from math import prod
import json

UNIT = 10**6
T = 218750
LEVEL = 1900
ALPHA = F(190, UNIT)


def cells():
    for a in range(249500, 249999, 2):
        b, c = a + 2, 524400 - a
        d = (2999980 - LEVEL - b) // 10
        if c < d and b < 250000:
            yield a, b, c, d


def exponents():
    gaps = [[UNIT]*4 for _ in range(4)]
    for a, b, c, d in cells():
        for i, (lo, hi, A, B, C) in enumerate([
            (1, 86000, 0, b, d+LEVEL),
            (250000, 260000, b, d, LEVEL),
            (260000, d+1, b+LEVEL, d, 0),
            (d+1, 360000, d, b, LEVEL),
        ]):
            if i in (1, 2):
                rho = max(max(0, UNIT//2-2*B)+max(0, 2*(hi+B+C)-UNIT), T-B)
            else:
                rho = min(T, T//2 + max(UNIT//4-B, 0))
            g = [lo-A, UNIT-hi-A-B-C, UNIT-2*hi-B-2*C,
                 2*UNIT-hi-A-5*B-2*C-rho]
            assert min(g) > 0
            gaps[i] = list(map(min, gaps[i], g))
        assert a+c == 524400 and b+d+LEVEL+2 < 527000
        assert b+10*d+LEVEL <= 2999980
        assert 3*527000 + b + 1 + 20 < 2*UNIT
        assert 4*527000 - a + 1 + 40 < 2*UNIT
    k, w, theta = F('.25'), F('.36'), F('.527')
    loss = [(F(5, 3)*k+theta+F(13, 32)-1-w),
            (2*k+2*theta+F(13, 32)-2), theta-w-F('.17')]
    assert max(loss) <= -F('.003')
    assert F(1)+F('.39')+F('.526')+F(7,64) > 2
    assert F(1)+F('.39')+F('.526')+F(7,96) < 2
    return dict(slacks_in_millionths=gaps, H7_exponents=list(map(str, loss)))


def mass(delta, slopes):
    # Sorted coordinates with four nonnegative successive gaps.
    slopes = list(map(F, slopes))
    p = [F(1, 5)**5]
    for i, r in enumerate(slopes, 1):
        a = (1-(5-i)*delta/r)/5
        b = (1+i*delta/r)/5
        assert 0 < a <= b
        p.append(a**i*b**(5-i))
    return delta**4/(5*prod(slopes)*min(p)), p


def dickman(n, grid=16):
    # u rho(u) = integral_{u-1}^u rho. Upper sums from left endpoints.
    r = [F(1)]*(grid+1)
    for i in range(grid+1, n*grid+1):
        r.append(sum(r[i-grid:i])/i)
    return r[-1]


def floor12(x):
    return str(F(x*10**12//1, 10**12))


def certify():
    # gamma > H_1000 - log(1001); certify exp(-gamma) < .562.
    h = sum(F(1, i) for i in range(1, 1001))
    term = partial = F(1)
    for j in range(1, 32):
        term *= h/j
        partial += term
    assert partial * F('.562') > 1001
    E = list(cells())
    assert len(E) == 225
    H = sum(F((b-a)*(d-c), a*c) for a,b,c,d in E)
    M = sum(F((b-a)*(d-c)*UNIT, b*d*(UNIT-a-c)) for a,b,c,d in E)
    assert M > F('.00000278625') and H < F('.00000132646')
    m5, vertices = mass(F('.04'), ['.6', '1.2', '.8', '.4'])
    core, p = mass(F('.0172'), ['.4', '.8', '1.2', '.6'])
    assert m5 < F('.007561') and core < F('.000243')
    rho = dickman(9)
    assert rho < F('.000000002354')
    # Source mass of R is at most 1/.0855 < 12 from Buchstab.
    weight_cost = (1+24*12)*rho
    u = F('.00000143')
    B = F('.562')*H/ALPHA
    budget = (M-u)/B
    assert budget > F('.0003456')
    assert m5+weight_cost < F('.0076')
    assert core + weight_cost < F('.000244')
    # If the bad five-prime tuple sum vanishes, it costs only its baseline.
    assert M-u-B*(core + weight_cost) > F('.0000004')
    return dict(exponents=exponents(), cells=len(E), first=E[0], last=E[-1],
                H_upper_rounded_up='0.00000132646', M_lower_floor=floor12(M),
                m5_upper=str(m5), vertices=list(map(str, vertices)),
                core_upper=str(core), core_vertices=list(map(str, p)),
                rho9_upper_rounded_up='0.000000002354',
                model_budget_lower_floor=floor12(budget),
                conditional_exclusion_gap_floor=floor12(M-u-B*(core+weight_cost)))


if __name__ == '__main__':
    print(json.dumps(certify(), indent=2))
