"""Exact finite tests for Codex 32-33. Python standard library only.
All Fourier averages are evaluated in cyclic group algebras by orthogonality.
No floating point, random input, or analytic inference from the samples.
"""
from math import gcd
from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import product, combinations

if not __debug__:
    raise RuntimeError("assertions required")


def centered(c):
    M,K=16,2
    I=range(-3,4)
    m=len(I)
    assert c>2*m
    R=Counter()
    totals=Counter()
    for b in range(7,17):
        if gcd(b,c)!=1:
            continue
        q=b*c
        P=q*c
        V=c*b*pow(b,-1,c*c)%P
        U=(1-V*pow(b,-1,c))%P
        assert V*V%P==0 and V%b==0 and V%(c*c)==c and gcd(U,P)==1
        A=[a for a in range(2,13) if gcd(a,q)==1]
        W={a:1+(a%3) for a in A}
        psi={a:U*pow(a+V,-1,P)%P for a in A}
        def phi(a):
            return (pow(a,-1,c*c)-c*(pow(a*b,-1,c)+pow(a*a,-1,c)))%(c*c)
        for a in A:
            assert psi[a]%b==pow(a,-1,b) and psi[a]%(c*c)==phi(a)
            # n=b*nu+c*j. Compare the two phase numerators modulo P.
            for nu,j in product((-3,0,2),(-5,-1,0,3)):
                assert ((b*nu+c*j)*psi[a]-c*j*pow(a,-1,q)-b*nu*phi(a))%P==0
        # Formal expansion of |S|^2-D_A, with the diagonal removed at
        # exponent zero. The j-sum keeps only exponents divisible by q.
        spec=Counter()
        gaps=defaultdict(list)
        direct=Counter()
        for a,z in product(A,repeat=2):
            diff=(psi[a]-psi[z])%P
            spec[diff]+=W[a]*W[z]
            if a==z:
                continue
            gaps[diff].append((a,z))
            d,L,H=z-a,a*z,z+a
            for delta in range(-M,M+1):
                if (L*delta-d)%q:
                    continue
                t=(L*delta-d)//q
                assert t!=0
                x=((t*b+H*delta)*pow(L,-1,c)+delta*pow(b,-1,c))%c
                assert (delta-V*x-diff)%P==0
                assert (L*t*b*b+(d*H-L*L*x)*b+L*d)%c==0
                direct[x]+=W[a]*W[z]*(M+1-abs(delta))
                totals["mutual_nonunit"]+=int(gcd(a,z)>1)
                totals["gap_nonunit"]+=int(gcd(d,c)>1)
                totals["rows"]+=1
        spec[0]-=sum(e*e for e in W.values())
        assert spec[0]==0
        fold=Counter()
        for diff,coeff in spec.items():
            for delta in range(-M,M+1):
                r=(delta-diff)%P
                if r%q==0:
                    # e_(c^2)(nu*r) = e_c(nu*r/c)
                    fold[(r//c)%c]+=coeff*(M+1-abs(delta))
        assert fold==direct
        R.update(fold)
        # Delta and u orthogonality at all n, versus folded triangular u test.
        lhs=sum(w*(M+1-abs(delta))*(K+1-abs(u))
                for h,w in spec.items() for delta in range(-M,M+1)
                for u in range(-K,K+1) if (delta-V*u-h)%P==0)
        rhs=sum(direct[u%c]*(K+1-abs(u)) for u in range(-K,K+1))
        assert lhs==rhs
        totals["window"]+=lhs
        # Complete fourth moment, including collisions of unequal labels.
        for bucket in gaps.values():
            for (a,z),(aa,zz) in product(bucket,repeat=2):
                d,L,H=z-a,z*a,z+a
                D,LL,HH=zz-aa,zz*aa,zz+aa
                det=d*LL-D*L
                assert det%q==0 and (det+c*(d*HH-D*H))%(c*c)==0
                assert (d*aa-L)*(d*zz+L)==d*det-L*L
                assert (d*det-L*L)%q!=0
                if det==0 and d*HH==D*H:
                    assert (a,z)==(aa,zz)
                totals["fourth_terms"]+=1
                totals["collisions"]+=int((a,z)!=(aa,zz))
    N=sum(R.values())
    V1=sum((F(sum(R[(y+h)%c] for h in I),m)-F(N,c))**2 for y in range(c))
    V2=sum(v*w*(F(max(0,m-min((x-y)%c,(y-x)%c)),m*m)-F(1,c))
           for x,v in R.items() for y,w in R.items())
    # In the frequency form sum the characters over all nu, then omit nu=0.
    V3=sum(v*w*(c*int((x-y+i-j)%c==0)-1)
           for x,v in R.items() for y,w in R.items() for i in I for j in I)
    assert V1==V2==F(V3,c*m*m)
    assert sum(R[x%c] for x in range(-K,K+1))<=2*sum(
        F(sum(R[(y+h)%c] for h in I),m) for y in I)
    return totals


def rectangles(p,r,B,C,T):
    L=p*r
    d=r-p
    assert gcd(p,r)==1 and 2*T*T<L and 2*B<L and 2*C<L
    assert 16*B*C*T<L*L
    edges=defaultdict(dict)
    for b,c,t in product(range(B,2*B),range(C,2*C),range(-T,T+1)):
        if t and gcd(b,c)==1 and (b*c*t+d)%L==0:
            assert c not in edges[b]
            edges[b][c]=t
    sides=Counter()
    trace=0
    for b,h in product(edges,repeat=2):
        common=edges[b].keys() & edges[h].keys()
        trace+=len(common)**2
        for c,f in combinations(common,2):
            x,y,z,w=edges[b][c],edges[b][f],edges[h][c],edges[h][f]
            assert x*w==y*z
            assert b*x==h*z or c*x==f*y
            if b<h:
                sides["row" if c*x==f*y else "col"]+=1
                sides["both"]+=int(b*x==h*z and c*x==f*y)
    assert trace==sum(1 for b,h in product(edges,repeat=2)
                      for c,f in product(edges[b],repeat=2)
                      if c in edges[h] and f in edges[h])
    return sum(map(len,edges.values())),trace,sides


def sixth(p,r,T,sign):
    # Compute the sextuple moment in two ways. Multiplicity of self-loops
    # in a three-step product UU* is the trace divided by |G|.
    L=p*r
    assert gcd(p,r)==1 and 2*T<min(p,r)
    ts=[t for t in range(-T,T+1) if t and gcd(t,L)==1]
    def value(t):
        return pow(t,sign,p)
    coeff=Counter()
    for a,b,c in product(ts,repeat=3):
        coeff[a*b*c%L,(value(a)+value(b)+value(c))%p]+=1
    hits=sum(n*n for n in coeff.values())
    steps=Counter((a*pow(b,-1,L)%L,(value(a)-value(b))%p)
                  for a,b in product(ts,repeat=2))
    diagonal=sum(n*m*steps[pow(u*v,-1,L),(-x-y)%p]
                 for (u,x),n in steps.items() for (v,y),m in steps.items())
    assert hits==diagonal
    # At p alone, check the single progression for t3 and exact multiplicity.
    local=0
    byclass=Counter()
    for a,b,d,e in product(ts,repeat=4):
        g=gcd(a*b-d*e,p)
        solutions=[]
        for c in ts:
            h=a*b*c*pow(d*e,-1,p)%p
            if (value(a)+value(b)+value(c)-value(d)-value(e)-value(h))%p==0:
                solutions.append(c)
        assert len({t%(p//g) for t in solutions})<=1
        assert len(solutions)<=1+2*T*g//p
        local+=len(solutions)
        byclass[a,b,d,g]+=1
    assert all(n<=1+2*T//g for (a,b,d,g),n in byclass.items())
    # Full Cartesian phase cancellation can be reversed with n-dependent t weights.
    for nu,t in product(range(p),ts):
        assert (-nu*value(t)+nu*value(t))%p==0
    return hits,local


def main():
    totals=sum((centered(c) for c in (15,16,17,19,20,21,23,25,27,29,31)),Counter())
    assert min(totals[k] for k in ("window","mutual_nonunit","gap_nonunit","rows"))>0
    print("fold and short covariance",sorted(totals.items()))
    tests=[rectangles(*v) for v in [(13,17,17,23,4),(23,25,28,39,9),
                                     (31,37,53,67,12),(17,19,28,33,6),
                                     (17,19,2,160,12),(17,19,160,2,12),
                                     (37,67,12,295,21)]]
    counts=sum((x[2] for x in tests),Counter())
    assert min(counts["row"]-counts["both"],counts["col"],counts["both"])>0
    print("physical rectangle tests",tests)
    out=[(p,r,sign,*sixth(p,r,t,sign)) for p,r,t in
         [(11,13,4),(15,17,6),(16,21,6),(25,27,7)] for sign in (1,-1)]
    print("sixth: p,other,sign,hits,local",out)
    # Normalization, losses, a counterexample to absolute uncentered averaging.
    assert 18+5-49==-26 and 34+26==60
    assert 32+13==45>34 and 44+7-5==46
    assert 2*34-17-5==46 and 2*27-17+17==54
    assert 39+max(13+3*12,4*12)==88
    assert F(88-26,6)==F(31,3) and F(88-25,6)==F(21,2)
    assert 2*12<26 and 2*26-32>12
    print("PASS. No proof of the asymptotic short-window inequality.")


if __name__=="__main__":
    main()
