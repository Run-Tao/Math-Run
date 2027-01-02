"""Codex 41: verify the separating inequalities, affine heights and row changes."""
from fractions import Fraction as F
from itertools import product
from math import gcd
if not __debug__:
    raise RuntimeError("assertions required")


def check_poly():
    # B(z) less the three possible axis savings at total cost 5.61.
    r = F(187,100)
    b = [F(25,2), F(-70), F(247,2)]
    for cost in [(r,r,r), (0,9*r/2,0), (0,3*r,3*r)]:
        A,B,C = (x-y for x,y in zip(b,cost))
        assert A > 0 and B*B < 4*A*C
        print("positive quadratic", (A,B,C), "4ac-b^2",4*A*C-B*B)
    # The three tangency values are the small positive roots in their ranges.
    assert 112**2 < 12571 < 113**2
    assert 0 < 85-3*F(214,100) and (85-3*F(214,100))**2 < 25*247
    assert (85-3*F(213,100))**2 > 25*247
    assert (95+3*F(216,100))**2 < 100*103 < (95+3*F(217,100))**2


def check_curves():
    # Units 1/200. Coordinates X,Y,rho,lambda denote nonnegative losses.
    vs = [(0,0,0,0)] + [tuple((561 if t==1 else 374)*(i==t)
                               for i in range(4)) for t in range(4)]
    peak = F(10)
    n = 0
    for i,j in product(range(1,30), range(2,30)):
        for r in range(1,min(i,j)+1):
            ell = i-r
            for f in {j,r}:
                n += 1
                budgets = []
                for X,Y,R,L in vs:
                    u,k = 13*200-X-R,5*200-Y-R-L
                    B,J,D = 32*200-R,37*200-L,64*200+Y
                    assert u>0 and k>0
                    # Subtract j*k in advance. The third entry uses the old
                    # physical lattice simultaneously for all shifted variables.
                    H = (i*u-j*k, B if f<j else 0,
                         i*u+(17*r-11*j)*200, (f-j)*k + r*D-i*(B-u))
                    # p=2. Each slack is multiplied by 200*(ell+2*j)^2.
                    need = ((3*ell+4*j)*u+(ell+j)*J-ell*D-3*(j-r)*B
                            -100*(ell+2*j)**2)
                    budgets.append([3*h-need for h in H])
                assert all(all(v>=w for v,w in zip(row,budgets[0]))
                           for row in budgets[1:])
                # Pick one common height, not four independently optimized ones.
                gaps = [min(col) for col in zip(*budgets[1:])]
                slack = F(max(gaps),200*(ell+2*j)**2)
                assert slack>0, (i,j,r,f)
                if slack<peak:
                    peak,key = slack,(i,j,r,f,gaps.index(max(gaps)))
    assert n==16646 and peak==F(161,6400)
    print("types",n,"minimum curve slack",peak,"example",key,"tail",F(1,2)-F(13,30))


def check_rows():
    flags = set()
    n = 0
    # Test the reparametrization on integral graphs, including large-height k.
    for b,c in [(5,9),(7,11),(9,14),(8,13),(11,17),(10,21),(13,23)]:
        q,s = b*c,b+c
        D,E = q*q,s*s-q
        rows = []
        for a in range(1,51):
            if gcd(a,q)>1:
                continue
            Q = q+s*a
            k0 = (-E*pow(D,-1,Q))%Q
            for k in (k0+Q,k0+2*Q):
                N = D*k+E
                assert N%Q==0
                rows.append((a,k,Q,N//Q,N))
        for a,k,Q,R,N in rows:
            for A,K,P,S,M in rows:
                if a==A or k==K:
                    continue
                d,e = gcd(A-a,s*a),gcd(K-k,q)
                W = gcd(N,M)
                assert W==gcd(K-k,N) and (K-k)%(e*W)==0
                t = gcd(W,P)
                l = W//t
                assert gcd(t,s*d)==1 and S%l==0
                # This representative need not be the closest one for the identities.
                shift = ((-q-s*a)*pow(s*d,-1,t))%t if t>1 else 0
                center = a+d*shift
                z = (A-center)//(d*t)
                y = (K-k)//(e*W)
                Q0 = (q+s*center)//t
                assert A==center+d*t*z and P==t*(Q0+s*d*z)
                assert gcd(Q0,s*d)==gcd(s*d,D*e)==gcd(N//W,D*e)==1
                assert (Q0+s*d*z)*(S//l)==D*e*y+N//W
                ys = (-(N//W)*pow(D*e,-1,s))%s
                assert (e*W*ys+k-pow(q,-1,s))%s==0
                for w,v in [(1,q),(s,0),(2,2*q-s)]:
                    assert (w-k*v-ys*e*W*v)%s==0
                for name,val in zip(("d","e","t","l","shift"),(d,e,t,l,int(t>1 and (A-a)%t!=0)+1)):
                    if val>1:
                        flags.add(name)
                n += 1
    assert flags=={"d","e","t","l","shift"}
    print("ordered graph rows",n,"nontrivial",sorted(flags))


if __name__ == "__main__":
    check_poly()
    check_curves()
    check_rows()
    print("PASS. Finite checks only.")
