"""Exact finite conductor and additive projection checks for Codex 13."""

from fractions import Fraction as F
from functools import cache
from math import gcd, lcm
from pathlib import Path
from runpy import run_path

# Access the adjacent exact projection routines even under isolated Python.
helpers = run_path(str(Path(__file__).with_name("check_centered_pairs.py")))
divisors, mu, primitive = (helpers[x] for x in ("divisors", "mu", "primitive"))


@cache
def units(t):
    return tuple(x for x in range(t) if gcd(x,t) == 1)


def weight(t,u):
    return F(len(units(u)),len(units(t)))


def classes(t):
    # Orthogonality of exact conductor projections on the units, including 2-powers.
    def projector(f,x,y):
        return sum(mu(f//u)*weight(t,u) for u in divisors(f) if (x-y) % u == 0)
    checks = 0
    for f in divisors(t):
        for g in divisors(t):
            for y in units(t):
                entry = sum(projector(f,1,x)*projector(g,x,y) for x in units(t))
                assert entry == (projector(f,1,y) if f==g else 0)
                checks += 1
    return checks


def chart(t,z,A,B,j,H):
    data = {}
    for a in range(A,2*A):
        if gcd(a,t)>1:
            continue
        for u in divisors(t):
            I = [l for l in range(-j*t//2, -j*t//2+j*t)
                 if gcd(l,a*t)==1 and (z*l-a)%u==0]
            vals = tuple(sum((q*l-t)%a==0 for l in I) for q in range(a))
            modes = {d:primitive(vals,d) for d in divisors(a)}
            assert all(sum(modes[d][q%d] for d in modes)==a*vals[q] for q in range(a))
            data[a,u] = vals,modes
    checks = removed = kept = 0
    for q in range(B*B, B*B+7):
        P, high, common, truncated = {}, {}, {}, {}
        for u in divisors(t):
            P[u] = weight(t,u)*sum(v[q%a] for (a,b),(v,_) in data.items() if b==u)
            blocks = [(d,weight(t,u)*F(seq[q%d],a)) for (a,b),(_,m) in data.items()
                      if u==b for d,seq in m.items()]
            high[u] = sum(y for d,y in blocks if d>j*t//u)
            common[u] = sum(y for d,y in blocks if d>j)
            for f in divisors(t):
                if f%u:
                    continue
                k = t//f
                cost = B**2*H**2*k**3
                truncated[f,u] = sum(y for d,y in blocks if d>j*t//u and d**4>cost)
                assert high[u]-truncated[f,u] == sum(y for d,y in blocks
                                                      if d>j*t//u and d**4<=cost)
                removed += sum(y!=0 and d>j*t//u and d**4<=cost for d,y in blocks)
                kept += sum(y!=0 and d>j*t//u and d**4>cost for d,y in blocks)
                assert f*k**3 <= t*(t//u)**2
        for values in (P, high, common):
            exact = {f:sum(mu(f//u)*values[u] for u in divisors(f)) for f in divisors(t)}
            for u in divisors(t):
                assert values[u] == sum(exact[f] for f in divisors(u))
                checks += 1
        nonprincipal = common[t]-common[1]
        residual = small = middle = low = F(0)
        for f in divisors(t):
            if f==1:
                continue
            for u in divisors(f):
                sign = mu(f//u)
                low += sign*(common[u]-high[u])
                if f*f<=t*H:  # lambda = 1 here
                    small += sign*high[u]
                else:
                    middle += sign*(high[u]-truncated[f,u])
                    residual += sign*truncated[f,u]
        assert nonprincipal == low+small+middle+residual
    return checks,removed,kept


def main():
    print("Exact projector entries:",sum(classes(t) for t in range(1,25)))
    cases = [(t,z,13,17,2,1) for t in (5,6,8,9,10,12,15,16,18,20,24) for z in units(t)]
    total = [sum(col) for col in zip(*(chart(*c) for c in cases))]
    assert all(total)
    print("Charts:",len(cases),"inversion checks:",total[0])
    print("Nonzero intermediate and longer terms (including repetitions):",*total[1:])
    budgets = 0
    for t in range(1,401):
        for f in divisors(t):
            k = t//f
            for u in divisors(f):
                for v in divisors(f):
                    assert f*k**3 <= t*(t//u)*(t//v)
                    assert lcm(u,v) <= f
                    budgets += 1
    print("Mixed normalization checks:",budgets)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
