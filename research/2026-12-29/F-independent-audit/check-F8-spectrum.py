"""F8 cross-check: independent angular integral for Legendre primitive modes,
spectrum generated in the binomial basis, and three-term PGF recurrence."""
from fractions import Fraction as F
from math import factorial as fac, comb
from functools import lru_cache
def C(n,j):return comb(n,j) if 0<=j<=n else 0
@lru_cache(None)
def B(k,m,n):
    # Unsymmetrized labeled compositions by a convolution, not using Legendre theory.
    if not k:return F(m==0 and n==0)
    return sum(F(fac(x+y-1),fac(x)*fac(y))*B(k-1,m-x,n-y)
               for x in range(1,m+1) for y in range(1,n+1))
def gram(k,m,n):
    return B(k,m,n)*F(fac(m)*fac(n),fac(m+n-1)*fac(k))
def primitive(n):
    # t^i coefficient for shifted Legendre: (-1)^(n+i) C(n,i)C(n+i,i).
    return {j+1:F((-1)**(n+j)*comb(n,j)*comb(n+j,j),j+1) for j in range(n+1)}
def gen(n,z):
    b=z
    W=F(0)
    for r in range(n+1):
        W+=b*comb(n,r)*comb(n+r,r)
        b*=F(z-r-1,r+2)
    return W
def run():
    count=0
    for n in range(7):
        a=primitive(n)
        for m in range(7):
            b=primitive(m)
            raw=[]
            for k in range(1,min(m,n)+2):
                raw.append(sum(x*y*gram(k,i,j) for i,x in a.items() for j,y in b.items()))
            if n!=m:assert all(x==0 for x in raw)
            for z in [F(1,2),F(1),F(3,2),F(2),F(7,3)]:
                got=sum(v*z**(k+1) for k,v in enumerate(raw))
                exp=gen(n,z)/F(2*n+1) if m==n else 0
                assert got==exp
                count+=1
    rc=0
    for n in range(1,71):
        for z in [F(-7,3),F(1,2),F(1),F(3,2),F(7,3),F(4)]:
            assert (n+1)*(n+2)*gen(n+1,z)==2*(2*n+1)*z*gen(n,z)+n*(n-1)*gen(n-1,z)
            rc+=1
    # Purely integer binomial-basis coefficient verification of recurrence incl endpoints.
    a=lambda n,r:C(n,r)*C(n+r,r) if r>=0 else 0
    co=0
    for n in range(1,121):
        for r in range(n+2):
            assert (n+1)*(n+2)*a(n+1,r)==2*(2*n+1)*(r+1)*(a(n,r)+a(n,r-1))+n*(n-1)*a(n-1,r)
            co+=1
    print("PASS",count,"exact independent labeled-composition/Legendre angular Gram tests")
    print("PASS",rc,"rational PGF recurrence instances;",co,"exact binomial-basis coefficient identities")
run()
