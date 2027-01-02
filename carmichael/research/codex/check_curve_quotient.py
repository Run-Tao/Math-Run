"""Independent uncut verification and sample integral quotient determinants.
No imports from the other certificates. Pure Python, all tests exact.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import lcm

if not __debug__:
    raise RuntimeError("assertions required")


def rank(A):
    cols=[]
    for row in A:
        row=list(row)
        for pos,pivot in cols:
            row=[x-row[pos]*y for x,y in zip(row,pivot)]
        for j,x in enumerate(row):
            if x:
                cols.append((j,[a/x for a in row]))
                break
    return len(cols)


def clip(z,U):
    # Start with the five points of the ordered volume simplex.
    o=Q(0)
    V={(o,o,o,o),(o,o,o,Q(1,3)),(o,o,Q(1),o),
       (o,Q(1,2),Q(1,2),o),(Q(1,3),Q(1,3),Q(1,3),o)}
    tests=[lambda a,b,c,m:a,lambda a,b,c,m:b-a,lambda a,b,c,m:c-b,
           lambda a,b,c,m:m,lambda a,b,c,m:1-a-b-c-3*m]
    def gradient(f):
        c=f(o,o,o,o)
        return [f(*(Q(i==j) for j in range(4)))-c for i in range(4)]
    for test in [lambda a,b,c,m:b+m-z,lambda a,b,c,m:a+2*m-b-z,
                 lambda a,b,c,m:2*(c+m)+(m-a)+3*(a+m-b)/2-3*z,
                 lambda a,b,c,m:(6*a if U else 3*a+b+c)+2*m-3*z]:
        nxt={v for v in V if test(*v)>=0}
        for v,w in combinations(V,2):
            f,g=test(*v),test(*w)
            if f*g<0 and rank([gradient(t) for t in tests if t(*v)==t(*w)==0])>=3:
                nxt.add(tuple((f*y-g*x)/(f-g) for x,y in zip(v,w)))
        V=nxt
        tests.append(test)
    assert len(V)==8
    return V


def traces(d,n):
    # Space dimension, x sum, R sum, arithmetic shift count.
    h=n+1
    t=n*h//2
    s=n*h*(2*n+1)//6
    return (h*(d+1)+t,(d*(d+1)*h+(2*d+1)*t+s)//2,
            (d+1)*t+s,d*t+(s+t)//2)


def coeff(i,j,r):
    # Differences are polynomials of degree <=2 on multiples of 25.
    def diff(t):
        d,n=18*t,25*t
        N,X,Y,T=traces(d,n)
        u,v,w,y=traces(d-i+r,n-j)
        return N-u,X-v,Y-w,T-y-j*u,u
    a,b,c=map(diff,(2,3,4))
    return ((b[0]-a[0])**2,)+tuple(c[k]-2*b[k]+a[k] for k in range(1,5))


def scaled(v,z,eta):
    a,b,c,m=v
    k=m-a
    d=2*(a+b)
    B=b+c
    J=d+k-B
    t=Q(43,50)
    x=(t*t+t+Q(1,3))/2
    f=x+t/2+Q(1,6)
    g=(t/2+Q(1,3))*J-(t/2+Q(1,6))*d
    u=min((f*(z-a-B)-2*g)/(2*x-f),c-Q(1,10000))-eta
    R=max(Q(0),(x*u+g)/f)
    cost=z-a-B+u-R
    assert 0<u<c and m<a+B and k>0
    assert cost>=max(R,k-b,u/22,k/22)
    values=[u,k,d,B,J,b,c,c-a,cost]
    mult=lcm(*(e.denominator for e in values))
    return [int(e*mult) for e in values]


def verify(z,eta):
    vs=clip(z,True)|clip(z,False)
    pts=[scaled(v,z,eta) for v in vs]
    types=0
    equal=set()
    for i,j in product(range(1,22),range(2,22)):
        for r in range(1,min(i,j)+1):
            size,x,y,shift,mul=coeff(i,j,r)
            assert shift==(i-r)*625 and mul>0
            # H_F = H + j*D - r*B. Determine how large H must be.
            required=[x*u+y*J-shift*d-mul*(j*d-r*B)-size*w
                      for u,k,d,B,J,b,c,ca,w in pts]
            for f in ({j,r} if r<j else {j}):
                types+=1
                def enough(h):
                    return all(mul*h(*v)>=t for v,t in zip(pts,required))
                if enough(lambda u,*v:i*u):
                    continue
                if enough(lambda u,k,d,B,*v:j*k+(0 if f==j else B)):
                    continue
                if enough(lambda u,k,d,B,*v:f*k+r*d-i*(B-u)):
                    continue
                # Enumerate n0 rather than grouping low and high degrees.
                for n in range(i+1):
                    if n==2*r:
                        for v,t in zip(pts,required):
                            u,k,d,B,J,b,c,ca,w=v
                            shift1=(4 if (i,j,r)==(4,2,2) else 5)*(b-2*r*ca)
                            shift2=5*(r if f==j else 1)*(c-u)
                            cost=mul*(5*(f*k+n*u)+min(shift1,shift2))
                            assert cost>=5*t
                            if cost==5*t:
                                equal.add((i,j,r,f,n))
                    elif n<2*r:
                        assert enough(lambda u,k,d,B,*v:f*k+r*d-n*(B-u))
                    else:
                        assert enough(lambda u,k,*v:f*k+n*u)
    assert types==6370
    assert equal==({(6,3,3,3,6)} if not eta else set())
    print(z,"clipped U,V union",len(vs),"types",types,"curve equalities",sorted(equal))


def det(M):
    div=1
    for k,row in enumerate(M[:-1]):
        pivot=row[k]
        assert pivot
        for v in M[k+1:]:
            for j in range(k+1,len(M)):
                v[j],err=divmod(pivot*v[j]-row[j]*v[k],div)
                assert not err
        div=pivot
    return M[-1][-1]


def examples():
    # a=2,b=3,c0=1. These test the integral chart, with no prime or
    # Carmichael assertion. G=(36y+19)^j-Q^j*(5^j+x), F=36^j*(R^j-5^j-x).
    count=0
    for j in (1,2,3):
        for d,n in product(range(1,4),range(j,j+3)):
            whole=[(h,m) for m in range(n+1) for h in range(d+m+1)]
            sub=[(h,m) for m in range(n-j+1) for h in range(d+m)]
            pivot={(h+1,m) for h,m in sub}
            keep=[q for q in whole if q not in pivot]
            assert len(keep)+len(sub)==len(whole)
            M=[]
            for t in range(1,len(keep)+1):
                R=5+36*7*t
                x=R**j-5**j
                Q0=11+5*x
                assert (Q0*R-19)%36==0
                M.append([x**h*R**m for h,m in sorted(keep,key=lambda v:j*v[0]+v[1])])
            val=abs(det(M))
            # Complementary relation minor is triangular in m,h with
            # diagonal -36^j. Check both the content and the good prime.
            b=sum(min(*q) for q in whole)-sum(min(*q) for q in sub)
            power=b-j*len(sub)
            assert power==n*(n+1)//2+sum((j-t)*(d+n-j+t) for t in range(1,j))
            assert val and val%(36**b * 7**(len(M)*(len(M)-1)//2))==0
            count+=1
    print("integral quotient minors with common good-prime class",count)


if __name__=="__main__":
    examples()
    verify(Q(29,86),Q(1,100000))
    verify(Q(104208155,309034224),Q(0))
    print("PASS. Finite checks only.")
