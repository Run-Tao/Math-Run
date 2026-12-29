"""Exact finite checks for F7, independent of the coefficient-sum enumerator."""
from fractions import Fraction as F
from math import factorial,comb
def partitions(M):
    def f(r,m,parts):
        if r==0: yield tuple(parts)
        for j in range(m,r+1):yield from f(r-j,j,parts+[j])
    yield from f(M,1,[])
def positive_beta(m,M,s):
    if m==0:return s
    if m==M:return F(0)
    def tail(n,a):return sum(comb(n,j)*s**j*(1-s)**(n-j) for j in range(a,n+1))
    return s*tail(M-1,m)-F(m,M)*tail(M,m+1)
def run(M):
    E=[[0 for c in range(M+1)]for b in range(M+1)]
    for p in partitions(M):
        d=1
        for z in set(p):
            q=p.count(z);d*=z**q*factorial(q)
        sz=factorial(M)//d
        f=[1]
        for z in p:
            g=f+[0]*z
            for j,v in enumerate(f):g[j+z]-=v
            f=g
        A=[sum(h*max(b-j,0) for j,h in enumerate(f)) for b in range(M+1)]
        for b,a in enumerate(A):
            for c,cc in enumerate(A):
                E[b][c]+=sz*a*cc
    assert all(E[b][c]==factorial(M)*min(b,c) for b in range(M+1) for c in range(M+1))
    ps=[comb(M,b) for b in range(M+1)]
    mean2=F(sum(min(b,c)*p*q for b,p in enumerate(ps)for c,q in enumerate(ps)),4**M)
    assert mean2==F(M,2)*(1-F(comb(2*M,M),4**M))
    for s in (F(0),F(1,5),F(1,2),F(3,4),F(1)):
        for a in range(M+1):
            binpos=sum(comb(M,b)*s**b*(1-s)**(M-b)*max(0,b-a) for b in range(M+1))
            assert binpos==M*positive_beta(a,M,s)
    return (M+1)**2,5*(M+1)
if __name__=='__main__':
    a=b=0
    for M in range(1,19):
        aa,bb=run(M);a+=aa;b+=bb
    print("PASS",a,"exact full permutation/cutoff mixed second moments, M=1..18")
    print("PASS",b,"exact Binomial hinge/Beta posterior identities, including both endpoint shapes and thresholds")
    print("PASS 18 exact midpoint second moments; finite validations are not a proof of the limiting theorem")
