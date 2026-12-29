"""Exact certificates for the angular P1--P3 optimization. Python stdlib only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial as fac, prod
import json

SCALE = 10**23
N = 4096
D0, D1 = F('.5243'), F('.5245')
COEFF = (10, 20, 16, 12, 8, 4)


def scaled_atanh2(p, q):
    """Lower bound in units 1/SCALE, error < 27 units, 0 <= p/q <= 1/3."""
    assert 0 <= 3*p <= q
    a, b, v = p, q, 0
    for i in range(1, 52, 2):
        v += (2*SCALE*a)//(i*b)
        a *= p*p
        b *= q*q
    return v


LOG2 = scaled_atanh2(1, 3)


def log_bounds(a, b):
    """Enclose SCALE*log(a/b), 1 <= a/b < 16."""
    assert b <= a < 16*b
    k = 0
    while a >= 2*b:
        k += 1
        b *= 2
    lo = k*LOG2 + scaled_atanh2(a-b, a+b)
    return lo, lo + 27*(k+1)


def outward(bounds, places=13):
    unit = 10**places
    def show(x):
        return f'{x//unit}.{x%unit:0{places}d}'
    a, b = bounds
    assert 0 <= a <= b
    return [show(a*unit//1), show(-((-b*unit)//1))]


def f3(d):
    """Enclose 2*mu3(max coordinate <= 1-d) by composite Simpson."""
    assert D0 <= d <= D1 and N % 2 == 0
    length = F(2, 3)-d
    den = 3*d.denominator*N
    step = 2*d.denominator-3*d.numerator
    s0 = s1 = 0
    for i in range(N+1):
        p = den//3 + i*step
        lo, hi = log_bounds(p, den-2*p)
        wt = 1 if i in (0, N) else (4 if i % 2 else 2)
        div = p*(den-p)
        s0 += wt*((lo*den*den)//div)
        s1 += wt*(-((-hi*den*den)//div))
    factor = 2*length/(3*N*SCALE)
    err = 2*10**9*length**5/(180*N**4)
    return factor*s0-err, factor*s1+err


def chamber7(d):
    """Bounds on mu7(x1+x2 >= d/2) via the first quadratic moment."""
    assert D0 <= d <= D1
    t = 4-7*d
    v = [[F(t,c)*(-(7-j) if i < j else j) for i in range(7)]
         for j,c in enumerate(COEFF, 1)]
    assert all(sum(row) == 0 and min(row) >= -F(1,5) and max(row) <= F(1,2)
               for row in v)
    def norm2(row):
        return sum(x*x for x in row)
    assert max(map(norm2,v)) < F(3,10)
    eq = (sum(map(norm2,v)) + norm2(map(sum, zip(*v)))) / 56
    main = t**6*7**6 / (fac(6)*prod(COEFF))
    return main*(1+eq/3), main*(1+F(10,13)*eq)


def geometry():
    assert F(2*SCALE*9, 8*53*3**53) < 1
    def deriv(j):
        return 3 if j == 0 else fac(j-1)*(3**j+42**j)
    m4 = sum(comb(4,j)*deriv(j)*fac(4-j)*(3**(5-j)+2**(5-j))
             for j in range(5))
    assert m4 < 10**9
    assert tuple(2*(2*(7-j) - 7*(j==1))
                 for j in range(1,7)) == COEFF
    # Minimum pair on B7, minimum triple on B7, maximum fourth-smallest.
    u = F('.18')
    assert 1-5*(1-D0)/3 > u > (1-D0)/3
    assert 1-4*(1-D0)/3 > D1/2
    assert 1-F(3,2)*(1-D0) > D1/2 > (1-D0)/2
    lo = (3*D0-1)/5
    hi = 1-3*D0/2
    assert 1-2*hi > D1
    boosts = [m*(1-j*lo)*(hi-lo)**(6-j)/(fac(7-j)*lo**(7-j))
              for j,m in enumerate((10,4,1),1)]
    assert all(x<y for x,y in zip(boosts, map(F,('.052','.125','.154'))))
    log_hi = F(log_bounds(4757,486)[1], SCALE)
    assert 1+log_hi+boosts[0] < F('3.34') < F(1000,277)
    return dict(fourth_derivative_upper=m4,
                projection_upper=[outward((b,b),8)[1] for b in boosts])


def capacities():
    out = {}
    for s in ('.5243','.5243979655','.5243979657','.5243981534','.5243981567','.5245'):
        d = F(s)
        x,y = f3(d)
        a,b = chamber7(d)
        low, high = x+20*a,y+20*b
        if d <= F('.5243979655'):
            assert x>1
        else:
            assert y<1
        if d <= F('.5243981534'):
            assert low > 1
        else:
            assert high < 1
        if d == D0:
            assert high < F('1.0018')
        out[s] = {'f3':outward((x,y)), 'mu7':outward((a,b),16),
                  'capacity':outward((low,high))}
    return out


def subsets(xs, size=None):
    for k in range(len(xs)+1) if size is None else (size,):
        yield from combinations(xs,k)


def ramp(xs,t):
    return sum((-1)**len(s)*max(t-sum(s),0) for s in subsets(xs))


def packet(xs):
    """Direct inclusion-exclusion, retaining multiplicities at coincident angles."""
    k = len(xs)
    r = k//2
    yield (-1)**r, xs
    for j in range(r+1):
        for s in subsets(xs,j):
            yield (-1)**(j+1)*comb(2*r-j,r-j), s+(1-sum(s),)


def moments(xs,ts):
    return sum(c*prod(ramp(y,t) for t in ts) for c,y in packet(xs))


def signs():
    d, u = D0/2, F('.18')
    assert moments((F(1,7),)*7,tuple(map(F,('.35','.15','.15')))) == -F(27,19600)
    assert moments((F(1,5),)*5,(F('.21'),)*3) == -F(3,50000)
    probe = (d,u,u)
    examples = []
    for k in (3,5,7):
        x = (F(1,k),)*k
        assert moments(x,probe) == 0
        assert (moments(x,(d,)*3) < 0) == (k==5)
    for a in (117,120,123,127,130,131,132,140):
        x = (F(a,1000),)*2 + ((1-F(2*a,1000))/5,)*5
        assert sum(x[-3:]) <= 1-D0
        diff = moments(x,probe)
        expect = -sum(max(0,d-x[i]-x[j])*max(0,u-x[k])*max(0,u-x[l])
                      for i,j in combinations(range(7),2)
                      for k,l in product(range(7),repeat=2) if len({i,j,k,l})==4)
        assert diff == expect and (diff<0) == (2*x[0]<d)
        examples.append([a,str(diff)])
    return examples


def markers():
    r0,r1,q0,q1 = map(F,('.275','.286','.452','.473'))
    t0,t1 = 1-r1-q1,1-r0-q0
    tau,gamma,kappa,K = F('.213'),F('.065'),F('.004'),1000
    assert 1-D0 < F('.49') and 1-3*D0/2 < F('.270')
    assert gamma < tau < t0 <= t1 < tau+gamma-kappa
    assert r1+tau < F('.5') and q1 < 1-D1 and t0 > F('.24')
    assert (tau+gamma-kappa)//gamma==4 and K*kappa==4
    assert sum(F(4**i,fac(i)) for i in range(3)) > 8
    assert t1 < r0 < r1 < q0 and 1-3*D0/2 < r0
    assert 100*(1+K*tau) < (K*tau)**3/6
    projected = (r1-r0)*(q1-q0)/(r1*q1*t1)
    assert F('.99')*(projected-F('.0009')) > F('.0053')
    # C27's first box, two-high fiber in both PR5 models.
    a,b,c = map(F,('.105','.183','.223'))
    band, left, right = F('.00001'),F('.2401'),F('.2444')
    s0,s1 = 1-a-b-c-3*band,1-a-b-c+3*band
    assert F('.48') < s0 < s1 < F('.5') and 2*right<s0 and s1-left<F('.25')
    assert F('.04') < a-band and F('.20') < c-band < c+band < F('.235')
    # Bounding J and Delta_3^(3) independently on this fiber.
    c0,c1 = 1-s1,1-s0
    jmax = c1*(3*F('.24')-c0)**2/(12*F('.04')*F('.23')*F('.235'))
    assert c0-F('.04')-F('.24') > F('.23')
    # x_* >= .235, s=c-x_* >= .251, y_lo>=.04, log < log(6) < 1.8
    assert c0-(F('.5')-left) > F('.251')
    assert c1-F('.235') < F('.28')
    assert F(log_bounds(6,1)[1],SCALE) < F('1.8')
    dmax = F('1.5')*c1*(F('.5')-left-F('.235'))*F('1.8')/(F('.235')*F('.251'))
    hmin = (1-dmax)/jmax
    assert dmax < 1 and hmin*(right-left)/F('.25')**2 > F('.02')
    # Each digit specifies the group receiving that marker (0=A, 1=B, 2=C).
    margins = []
    t = F(7,32)
    eta = F('.001')
    for low,high,assign in [('.19','.24','201'),('.24','.295','210'),
                            ('.295','.35','001'),('.35','.3801','010')]:
        v = F(high)
        A,B,C = [sum((x+band for x,i in zip((a,b,c),assign) if i==g),F(0))
                 for g in '012']
        C += eta
        margins.append(min(F(low)-A,1-2*v-B-2*C,2-t-v-A-5*B-2*C,
                           2-(1+2*t)*v-A-(5-2*t)*B-(2+2*t)*C))
    assert min(margins) == F('.00698')
    assert c1+eta < (1-F('.19'))*F(2,3)
    return dict(double_mass_lower=outward((projected,projected))[0],
                triple_J_upper=outward((jmax,jmax))[1],
                triple_delta_upper=outward((dmax,dmax))[1],
                triple_h_lower=outward((hmin,hmin))[0],
                F24_margin_by_row=list(map(str,margins)))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run without -O')
    print(json.dumps(dict(geometry=geometry(), mixed=signs(), markers=markers(),
                          capacities=capacities()), indent=2))
