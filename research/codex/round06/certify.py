"""Exact exponent, sieve and model arithmetic for P6. No numerical AP input."""
from fractions import Fraction as F
from itertools import product,combinations
from math import factorial
from pathlib import Path
import json
import runpy

MU=10**6
T=218750
OLD=runpy.run_path(str(Path(__file__).resolve().parents[1]/'round01'/'verify.py'))
OLD_BANDS=((1,86000),(248800,252000),(277100,362000))
BANDS=((1,96000),(246950,251000),(278600,375050))
CUT=F(25,2)
LEVEL=200
D=F('.524398')


def cells():
    for a in range(246000,246900,50):
        b=a+50
        c=524400-a
        d=min(278500,(1639100-b)//5,1265100-4*b)
        if d>c:
            yield a,b,c,d


def p6():
    worst=[[MU]*4 for _ in BANDS]
    for a,b,c,d in cells():
        # 5B+sigma(B) is increasing. Use the upper endpoint.
        for j,((l,h),(A,B,C)) in enumerate(zip(BANDS,(
                (0,b,d+LEVEL),(b,d,LEVEL),(d,b,LEVEL)))):
            rho=min(T,T//2+max(MU//4-B,0))
            g=[l-A,MU-h-A-B-C,MU-2*h-B-2*C,2*MU-h-A-5*B-2*C-rho]
            assert g[0]>=1 and min(g[1:])>=70
            worst[j]=[min(x,y) for x,y in zip(worst[j],g)]
        assert a+c>=524400 and b<249000<251000<c
        H=526000
        assert b+d+LEVEL+30<H
        assert 3*H+b+1+20<2*MU
        assert 4*H-a+1+40<2*MU
        assert 3*H+24<2*MU
    assert len(list(cells()))==17 and 2*(T//2)==T
    assert 95500+6<96000 and 11*95500>MU
    assert 3*96000>278600 and 8*375050>3*MU
    assert 2*(278600-96000)<375050 and 7*278600<2*MU
    return dict(bands=BANDS,slack=worst,rectangles=list(cells()))


def old_obstruction():
    # Original (P), with e=1 and v=1/4. Even the three easiest
    # necessary inequalities cannot hold for any of these assignments.
    v=MU//4
    ans={}
    for i,j in product(range(3),repeat=2):
        q=[0,0,0]
        q[i]+=246000
        q[j]+=277600
        a,b,c=q
        slack=[v-a,MU-2*v-b-2*c,2*MU-v-a-5*b-2*c-T]
        assert min(slack)<0
        ans['ABC'[i]+'ABC'[j]]=min(slack)
    return ans


def pattern_examples():
    # Exact rational witnesses. The entries are in units of 10^-3.
    # Consider all subset sums. A gap does not imply an AP error.
    pats=[[230,230,270,270],[200]*5,[135]*4+[230,230],
          [127]*4+[128,128,236],[124]*7+[132],[91]*7+[181,182],
          [91]*9+[181],[90]+[91]*10]
    ans={}
    survives=[]
    for p in pats:
        assert sum(p)==1000 and min(p)>85
        ss={1000*sum(t) for j in range(1,len(p)+1) for t in combinations(p,j)}
        assert not any(l<=u<=h for u in ss for l,h in OLD_BANDS), (p,sorted(ss))
        if not any(l<=u<=h for u in ss for l,h in BANDS):
            survives.append(len(p))
        ans[str(len(p))]=p
    assert survives==[4,5]
    return dict(old_witnesses=ans,still_missing=survives)


def model():
    # Upper slack in P1--P3; outward lower bound in the marker rectangle.
    marked=hiH=0
    for a,b,c,d in cells():
        assert 0<a<b<c<d<MU-b-d and 2*c>d
        assert max(b,d,MU-a-c)<=MU*(1-F('.5244'))
        assert min(a,c)>213550
        marked+=F((b-a)*(d-c)*MU,b*d*(MU-a-c))
        hiH+=F((b-a)*(d-c),a*c)
        assert MU-b-d>16*CUT
    unused=(OLD['f3'](D)[1]+20*OLD['chamber7'](D)[1]-1)/2
    assert 0<unused<F('0.00000143')
    assert marked-unused>F('.00000851')
    assert LEVEL==16*CUT
    # omega and f both between f(16) and F(16) on this range
    # after multiplication of omega by exp(Euler).
    loss=hiH*F(MU,CUT)/factorial(15)
    needed=marked-unused-loss
    assert needed>F('.00000851')
    def bounds(t):
        return OLD['outward']((t,t),17)
    return dict(D_lower=str(D),box_lower=bounds(marked),unused_upper=bounds(unused),
                relative_error=bounds(F(1,factorial(15))),
                sieve_gap_upper=bounds(loss),forced_deficit_lower=bounds(needed))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    print(json.dumps(dict(exponent_unit=MU,bands=p6(),old=old_obstruction(),
                          gaps=pattern_examples(),model=model()),indent=2))
