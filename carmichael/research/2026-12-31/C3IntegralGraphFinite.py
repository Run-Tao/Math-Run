#!/usr/bin/env python3
"""Finite integer checks for integral graph basis and common-modulus factorial divisibility.
Not a formal proof of determinant method or asymptotic bounds."""
from math import factorial, gcd
from fractions import Fraction as F
from functools import reduce
from operator import mul

def det(A):
    A=[list(r) for r in A]; n=len(A); old=1; sign=1
    for i in range(n-1):
        j=next((j for j in range(i,n) if A[j][i]),None)
        if j is None: return 0
        if j!=i: A[i],A[j]=A[j],A[i]; sign=-sign
        p=A[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                x=A[j][k]*p-A[j][i]*A[i][k]
                assert x%old==0
                A[j][k]=x//old
            A[j][i]=0
        old=p
    return sign*A[-1][-1]

def points(a,b,n,step=1):
    # Sample exactly integral graph tuples; no primality or Carmichael claim.
    A=a+b; a2=a*a*b*b; b2=a*a+a*b+b*b
    sc=b+5; ans=[]; c=1
    while len(ans)<n:
        c+=1
        if gcd(c,a*b)!=1: continue
        s=b+c; x=s-sc; Q=A*s-b*b
        if gcd(Q,a2)!=1: continue
        if x%step: continue
        y=(-b2*pow(a2,-1,Q))%Q+(1+len(ans)**2)*Q
        U=(a2*y+b2)//Q
        if U%step: continue
        assert a2*y+b2==Q*U
        assert (U+a*a*y+1)%A==0
        h=(U+a*a*y+1)//A
        ell=2
        w=h-ell*y
        L=a*a*s-ell*Q
        assert Q*w-L*y-s-a==0
        ans.append((x,y,w,U))
    return ans

def check(a,b,d,D,q,step=1):
    A=a+b; a2=a*a*b*b
    idx=[(i,m) for m in range(D+1) for i in range(d+int(q*m)+1)]
    n=len(idx); X=points(a,b,n,step)
    ER=det([[x**i*U**m for i,m in idx] for x,y,w,U in X])
    assert ER!=0
    m0={i:min(m for j,m in idx if j==i) for i,m in idx}
    S=sum(i+m-m0[i] for i,m in idx)
    Ffac=reduce(mul,(factorial(i)*factorial(m-m0[i]) for i,m in idx),1)
    assert ER%(Ffac*step**S)==0
    ell={D-m+i for i,m in idx}
    BA=sum(k*(k-1)//2 for l in ell for k in [sum(D-m+i==l for i,m in idx)])
    assert ER%(a2**BA)==0
    if q==1:
        normal=[(i,m,0) for m in range(D+1) for i in range(d+1)]
        normal += [(0,m-j,j) for m in range(D+1) for j in range(1,m+1)]
        EN=det([[x**i*y**k*w**j for i,k,j in normal] for x,y,w,U in X])
        R=d*D*(D+1)//2; T=D*(D+1)*(D+2)//6
        assert abs(EN)*a2**(R+T)==A**R*abs(ER)
        assert BA==R+T
    return n,S,BA

for a,b in [(2,3),(3,5),(4,9)]:
    for d,D,q in [(1,2,F(1)),(2,3,F(1)),(1,3,F(1,2)),(1,3,F(3,2)),(2,2,F(0))]:
        t=check(a,b,d,D,q)
        print(a,b,d,D,q,t)
# Class test: coprime step chosen so infinitely many c and y are available.
print("Common residue class",check(2,3,1,2,F(1),5))
print("All finite integer determinant checks passed.")
