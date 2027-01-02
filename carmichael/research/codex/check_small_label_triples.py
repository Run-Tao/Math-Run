"""Codex 31. Rational transposed fibre bounds, with all height cases.
Use exponent units log_Z. Only the finite consequences are tested.
"""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("assertions required")


def block(A,B,C,M,u,show=False):
    D=2*(B+C)
    Q=B+C
    K=M-A
    J=Q+K
    assert 0<u<A<=B<=C and 0<K<C and M<Q and Q+u>=3*A
    th=F(4,5)
    p=F(7,4)
    cx=(th*th+th+F(1,3))/2
    cf=cx+th/2+F(1,6)
    surf=max(F(0),(cx*u+(th/2+F(1,3))*J-(th/2+F(1,6))*D)/cf)
    huge=max(u,K)/24
    best=(F(0),())
    count=0
    for i,j in product(range(1,24),range(2,24)):
        for r in range(1,min(i,j)+1):
            l=i-r
            for f in ([j,r] if j>r else [j]):
                count+=1
                # Minimise over actual degrees of the highest surviving column.
                bounds=[i*u,j*K+(Q if f<j else 0)]
                if f<j and r>=2:
                    bounds.append(j*K+Q+min([Q]+[
                        max(e*u,(r-1)*D-e*(Q-u)) for e in range(i)]))
                def specialised(n):
                    h=max(n*u,r*D-n*(Q-u))
                    if n==2*r:
                        h=max(h,n*u+min(C,(2*r if f==j else 1)*(A-u)))
                    return f*K+h
                bounds.append(min(specialised(n) for n in range(i+1)))
                H=max(bounds)
                cap=(((2*p-1)*l+j*p*p)*u+(l+j)*J-l*D
                     -(2*p-1)*(H+(j-r)*Q-j*K))/(l+j*p)**2
                best=max(best,(cap,(i,j,r,f,H)))
    val=surf+max(surf,huge,best[0])
    if show:
        print("types",count,"surface",surf,"large",huge)
        print("peak curve",best,"block",val,"near pair",B+M+val,
              "cluster triple",B+M+2*val)
    return val


if __name__=="__main__":
    u=F(111,10)
    a,b,c,m=map(F,(13,15,17,18))
    v=block(a,b,c,m,u,True)
    assert v==F(1063,1090)
    assert b+m+v<66-b-c and b+m+2*v<99-2*(b+c)
    assert b+c+v<33
    # Cutoff G2^2=A^2 M Q / X^(2/3).
    assert 2*a+m+b+c-66==10
    assert u>10
    assert F(99,3)-b-c==1
    # A width beyond the surface threshold fails with these parameters.
    assert block(a,b,c,m,F(56,5))>1
    print("PASS. The far separated moment is open.")
