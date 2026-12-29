"""Integer enclosure of the two Buchstab bounds; no floating-point assertions."""
from array import array
import json

Q = 10**16
M = 10**6           # exponent unit 1/M
G = 200_000         # integration mesh for the delay equations
Z = 111_200
H0 = 555_500
STEP = 2


def ceil(n, d):
    return -((-n)//d)


def pretty(n):  # denominator Q, handles negative values
    return ('-' if n<0 else '') + f'{abs(n)//Q}.{abs(n)%Q:016d}'


def tables(g):
    # Upper enclosure for s*F(s)*exp(-Euler); lower for s*f(s)*exp(-Euler).
    # The increments enclose monotone numerators and monotone denominators separately.
    a = array('Q', [2*Q]) * (5*g+1)
    b = array('Q', [0]) * (5*g+1)
    au, bl = a[:], b[:]
    for j in range(2*g, 5*g):
        v = j-g
        b[j+1] = b[j] + ceil(au[v+1],v)
        bl[j+1] = bl[j] + a[v]//(v+1)
        if j>=3*g:
            a[j+1] = a[j] + bl[v]//(v+1)
            au[j+1] = au[j] + ceil(b[v+1],v)
    return au,bl


def ln_hi(x,y):
    """Upper bound on Q*log(x/y), 1<=x/y<=2, by 21 terms and the geometric tail."""
    assert y <= x <= 2*y
    a, b = x-y,x+y
    p, q = a,b
    v = 0
    for j in range(1,42,2):
        v += ceil(2*Q*p,j*q)
        p *= a*a
        q *= b*b
    return v+ceil(2*Q*p*9,43*q*8)


def check_packing():
    # Exponents in millionths, allowing the fully specified rounding buffers.
    # H from the text, B_0 is the maximum possible size of the pinned middle group.
    for H,B in [(555560,222260),(555150,221310)]:
        assert 7*M+32*(2*H+3*B) < 32*1999000
        assert 78*H+68*B < 32*1920000
    assert max(Z,4*555560-2*M)+10 <= 222260
    assert 2*555150-M + (555000-224000)//3 + 20 <= 221310
    assert 555150+194500+249980+100 < M
    assert 249980+5 < 249990
    assert 444500+555150+100 < M
    assert 194500 > 166667
    assert 444500+3*194500 > M
    assert 2*444500+194500 > M
    assert 4*249990+12 < M
    assert 249990 < 2*194500 and 400000 < 444500
    assert 9*555150 + 6*500000 < 8*M
    assert 555150+249990+12 < M
    assert 3*555150+2*12 < 2*M
    assert 2*249990 < 555150


def cells(step=STEP,g=G):
    assert all(a%step==0 for a in (Z,197900,224000,249980,250000))
    uu,ll = tables(g)
    start_l = ll[g*H0//Z]*M//H0
    start_u = ceil(uu[ceil(g*H0,Z)]*M,H0)
    cap = start_u
    supply = start_l
    sections = {}
    costs = [0,0,0]
    for a in range(Z,250000,step):
        b=a+step
        if b<=224000:
            h=min((M+a)//2-30,890625-ceil(3*b,2)-50)
            H=h+10
            B=b+2
            assert H<598000 and 2*H-M<a and h>2*b
            assert 7*M+32*(2*H+3*B) <= 32*1999940
            assert 78*H+68*B < 32*1920000
            assert H+333335 < 940000
            section=0
        elif b<=249980:
            h=555000
            section=1
        else:
            h=499900
            section=2
        t=h-b
        assert 0<t<=5*a
        # Upper final sieve only needs z<=r. We use z=N^min(a,t/3).
        j=max(3*g,ceil(g*t,a))
        penalty=ceil(uu[j]*M*step,t*a)
        supply -= penalty
        costs[section] += penalty
        if b<=197900:
            # Actual lower sieve extends up to the mark r (exclusive).
            assert t>2*b
            cap -= ll[g*t//b]*M*step//(t*b)
        if b in (197900,224000,249980,250000):
            sections[str(b)] = pretty(supply)
    return start_l, start_u, cap, supply, list(map(pretty,costs)), sections


def mu3_upper(grid=240000):
    # Integral from 1/4 to 1/3 of log((1-2x)/x)/(x(1-x)), a decreasing integrand.
    assert grid%12==0
    return sum(ceil(grid*ln_hi(grid-2*j,j),j*(grid-j))
               for j in range(grid//4,grid//3))


def proof():
    check_packing()
    lo,hi,cap,rough,costs,partial = cells()
    mu3=mu3_upper()
    assert cap < 3439358*Q//10**6
    assert rough > 8907708*Q//10**7
    assert mu3 < 1472284*Q//10**7
    answers={}
    for U in (264400,268000,270000,271000,271200,271300,271400,271500,271600):
        # mu2 on [1/4,U) is log(3U/(1-U)).
        m=ln_hi(3*U,M-U)
        d=rough-ceil(cap*(mu3+m),Q)
        if U==270000:
            assert 10**7*d > 267420*Q
        if U==271500:
            assert 10**7*d > 6129*Q
        if U==271600:
            assert d<0  # this particular lower enclosure has lost positivity
        answers[str(U)]={'mu2_upper':pretty(m),'lower':pretty(d)}
    return dict(units=str(Q),step=STEP,ode_grid=G,initial_sift_lower=pretty(lo),
                initial_sift_upper=pretty(hi),angular_cap_upper=pretty(cap),
                raw_rough_lower=pretty(rough),buchstab_upper_losses=costs,
                partial_lower=partial,mu3_upper=pretty(mu3),supply=answers)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions must be enabled')
    print(json.dumps(proof(),indent=2))
