"""Codex 40. Exact finite cross-factor and centered-kernel checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("assertions required")


def rows(c):
    for a,y in product(range(3,15),repeat=2):
        d,L,H = y-a,a*y,a+y
        if d==0:
            continue
        for b in range(3,12):
            q = b*c
            if gcd(b,c)>1 or gcd(q,L)>1:
                continue
            u = (d*pow(L,-1,q)+q//2)%q-q//2
            if not 0 < abs(u) <= 22:
                continue
            t,e = divmod(L*u-d,q)
            assert e==0 and t
            x = (pow(L,-1,c)*(t*b+H*u)+u*pow(b,-1,c))%c
            yield (a,y,d,L,H,b,u,x)


def graph_check(c, data, kernel, collapse):
    freq = Counter((d*u if collapse else (d,u)) for a,y,d,L,H,b,u,x in data)
    energy = sum(n*n for n in freq.values())
    all_cost = F()
    levels = sorted(freq)
    k = len(levels)
    for v in range(c):
        # A directed cycle and a non-injective second map.
        edges = {(i,(i+v)%k) for i in range(k)}
        edges.update((i,(2*i+v+1)%k) for i in range(k))
        left = max(Counter(i for i,j in edges).values())
        right = max(Counter(j for i,j in edges).values())
        val = sum(freq[levels[i]]*freq[levels[j]] for i,j in edges)
        assert val**2 <= left*right*energy**2
        all_cost += abs(kernel[v])*val
    assert all_cost**2 <= 4*2*3*energy**2
    return energy


def check():
    totals = Counter()
    for c in range(13,30):
        data = list(rows(c))
        totals["rows"] += len(data)
        m = 5
        kernel = [F(max(0,m-min(v,c-v)),m**2)-F(1,c) for v in range(c)]
        assert sum(kernel)==0 and sum(map(abs,kernel))<=2
        totals["pair energy"] += graph_check(c,data,kernel,False)
        totals["product energy"] += graph_check(c,data,kernel,True)
        for r,w in product(data,repeat=2):
            a,y,d,L,H,b,u,x = r
            ap,yp,dp,Lp,Hp,bp,up,xp = w
            v = (xp-x+c//2)%c-c//2
            assert abs(v)<=c//2
            for sign in (1,-1):
                shift = up-sign*u
                R = dp*L-sign*d*Lp-shift*L*Lp
                assert R%c==0 and (R+c*L*Lp)%c==0
                if R==0:
                    assert shift==0
                    assert (sign*d*ap-L)*(sign*d*yp+L)==-L**2
                    totals["zero resultant"] += 1
                if abs(v)<=2 and abs(shift)<=3 and abs(dp-d)<=4 and b!=bp:
                    totals["short cross factor"] += 1
            if (d,u)!=(dp,up) or a==ap:
                continue
            h = gcd(c,d)
            n = c//h
            n1 = gcd(n,ap-a)
            n2 = n//n1
            assert d*(ap-a)*(ap+a+d)%c==0
            assert d*(ap-a)*(ap+a+d)!=0
            assert (ap+a+d)%n2==0 and H%gcd(n1,n2)==0
            assert lcm(n1,n2)>=c//gcd(c,d*H)
            totals["off diagonal"] += 1
            if b!=bp:
                totals["off diagonal cross factor"] += 1
    assert totals["off diagonal cross factor"] and totals["short cross factor"]
    assert 26+18==44 and 3*13+18-17==40
    assert 26+24+1-5==26+23+2-5==26+19+1==46
    assert 13+11==24 and 13+10==23
    print(dict(totals))
    print("PASS. Finite checks, no asymptotic covariance bound.")


if __name__ == "__main__":
    check()
