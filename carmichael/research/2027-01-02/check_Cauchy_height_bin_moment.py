#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, factorial, prod
from collections import defaultdict


def det_matrix(matrix):
    M=[list(map(F,row)) for row in matrix]
    n=len(M); out=F(1)
    for i in range(n):
        piv=next((j for j in range(i,n) if M[j][i]),None)
        if piv is None:return F(0)
        if piv!=i:
            M[piv],M[i]=M[i],M[piv];out=-out
        v=M[i][i]; out*=v
        for j in range(i+1,n):
            t=M[j][i]/v
            for k in range(i+1,n):
                M[j][k]-=t*M[i][k]
            M[j][i]=0
    return out


def Q(a,b,p): return a*b+p*(a+b)
def vp(x,p):
    if not x:return float("inf")
    t=0
    u=abs(x.numerator);v=x.denominator
    while u%p==0:u//=p;t+=1
    while v%p==0:v//=p;t-=1
    return t


def cauchy_formula(aa,bb,p):
    n=len(aa)
    return F(p**(n*(n-1))*
        prod(aa[j]-aa[i] for i in range(n) for j in range(i+1,n))*
        prod(bb[j]-bb[i] for i in range(n) for j in range(i+1,n)),
        prod(Q(a,b,p) for a in aa for b in bb))


def check_minors():
    nm=0; ns=0; nr=0
    primes={2,3,5,7,11,13,17,19,23}
    for p in range(2,25):
        aa=[a for a in range(1,12) if gcd(a,p)==1][:5]
        bb=[b for b in range(2,15) if gcd(b,p)==1][:5]
        for k in range(1,min(len(aa),len(bb))+1):
            for a0 in combinations(aa,k):
                for b0 in combinations(bb,k):
                    M=[[F(1,Q(a,b,p)) for b in b0] for a in a0]
                    d=det_matrix(M)
                    assert d==cauchy_formula(a0,b0,p)
                    nm+=1
                    if p in primes and len(set(a%p for a in a0))==k and len(set(b%p for b in b0))==k:
                        assert vp(d,p)==k*(k-1)
                        ns+=1
        for a in aa:
            for b in bb:
                D=F(1,Q(a,b,p))
                for r in range(1,8):
                    Dr=sum(F(p**(2*h),((a+p)*(b+p))**(h+1)) for h in range(r))
                    residual=D-Dr
                    assert residual==D*F(p*p,(a+p)*(b+p))**r
                    assert residual.numerator%p**(2*r)==0 and gcd(residual.denominator,p)==1
                    nr+=1
    return nm,ns,nr


def check_height():
    k=0
    for p in (5,7,11,13,17,19,23,29,31,37):
        for a in (2,3,5,7,11,13):
            if a>=p:continue
            bb=[b for b in range(1,p) if gcd(a,b)==1]
            ds=[Q(a,b,p) for b in bb]
            L=lcm(*ds)
            H=max(bb)-min(bb)
            diffs=[prod(b2-b1 for b2 in bb if b2!=b1) for b1 in bb]
            assert all(factorial(H)%abs(d)==0 for d in diffs)
            left=F((a+p)**(len(bb)-1),prod(ds))
            right=sum(F(1,q*d) for q,d in zip(ds,diffs))
            assert left==right
            assert L*factorial(H)%prod(ds)==0
            assert gcd(*(L//q for q in ds))==1
            k+=1
    return k


def centered(x,m): return (x+m//2)%m-m//2
def phases(a,b,p):
    rb=(pow(a,-1,b*p)+pow(b+p,-1,b*p))%(b*p)
    ra=(pow(b,-1,a*p)+pow(a+p,-1,a*p))%(a*p)
    x,y=pow(a,-1,p*p),pow(b,-1,p*p)
    d=(x+y-p*(x*x+x*y+y*y))%(p*p)
    return F(rb,b*p),F(ra,a*p),F(d,p*p)


def check_joint_bin_codegrees():
    fixed_a=0;fixed_b=0;rect=0;bins=0
    for p in (5,7,8,9,11,13,15,17,19,23,25,27):
        aa=range(2,min(p,9));bb=range(2,min(p,13))
        J,N=3,2
        grids=defaultdict(set)
        for a in aa:
            for b in bb:
                if gcd(a,b)*gcd(a,p)*gcd(b,p)!=1:
                    continue
                x,y,z=phases(a,b,p)
                grids[(int(J*x),int(N*z))].add((a,b))
        # Count each ordered same-bin physical pair exactly once.
        ca=defaultdict(set);cb=defaultdict(set)
        for z,edges in grids.items():
            bins+=1
            for a1,b1 in edges:
                for a2,b2 in edges:
                    if a1!=a2 and b1==b2:
                        b=b1; delta=centered(pow(a1,-1,b*p)-pow(a2,-1,b*p),b*p)
                        assert (a1*a2*delta-(a2-a1))!=0
                        assert (a1*a2*delta-(a2-a1))%b==0
                        assert (delta-pow(a1,-1,p)+pow(a2,-1,p))%p==0
                        assert clock_distance(phases(a1,b,p)[0]-phases(a2,b,p)[0])<=F(1,J)
                        assert abs(delta)<=F(b*p,J)
                        ca[a1,a2].add((z,b,delta))
                        fixed_a+=1
                    if b1!=b2 and a1==a2:
                        a=a1;delta=centered(pow(b1,-1,a*p)-pow(b2,-1,a*p),a*p)
                        assert (b1*b2*delta-(b2-b1))!=0
                        assert (b1*b2*delta-(b2-b1))%a==0
                        assert (delta-pow(b1,-1,p)+pow(b2,-1,p))%p==0
                        e1=phases(a,b1,p);e2=phases(a,b2,p)
                        rest=abs(F(a+b1+p,a*b1*p*p)-F(a+b2+p,a*b2*p*p))
                        assert clock_distance(e1[1]-e2[1])<=F(1,J)+F(1,N)+rest
                        cb[b1,b2].add((z,a,delta))
                        fixed_b+=1
                    if a1!=a2 and b1!=b2 and (a1,b2) in edges and (a2,b1) in edges:
                        rect+=1
            # S4 identity by direct edge rectangles, including repeated labels.
            cc=defaultdict(int)
            for a1,b1 in edges:
                for a2,b2 in edges:
                    if b1==b2:cc[(a1,a2)]+=1
            s4=sum(v*v for v in cc.values())
            brute=sum(1 for a1,b1 in edges for a2,b2 in edges
                if (a1,b2) in edges and (a2,b1) in edges)
            assert s4==brute
        assert all(len({b for z,b,delta in vals})==len(vals) for vals in ca.values())
        assert all(len({a for z,a,delta in vals})==len(vals) for vals in cb.values())
    return fixed_a,fixed_b,rect,bins


def clock_distance(x):
    y=x-int(x)
    return min(abs(y),abs(y+1),abs(y-1))


if __name__=="__main__":
    print("Cauchy minors, prime-unit valuations, exact remainders:",check_minors())
    print("LCM/partial fraction/primitive coefficient charts:",check_height())
    print("Actual joint-bin same-b, same-a, strict rectangles, bins:",check_joint_bin_codegrees())
    print("PASS: exact finite identities, not asymptotic estimates.")

