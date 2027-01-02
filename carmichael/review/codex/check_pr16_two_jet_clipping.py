"""Dot independent clipping reproduction for Note 34, adapted from Note 30.
Reuses the simplex clipping and finite differences of check_curve_quotient.py.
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


def coeff(i,j,r,p,q):
    # Differences are polynomials of degree <=2 on multiples of q.
    def diff(t):
        d,n=(p-q)*t,q*t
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
    assert cost>=max(R,k-b,u/30,k/30)
    values=[u,k,d,B,J,b,c,c-a,cost]
    mult=lcm(*(e.denominator for e in values))
    return [int(e*mult)*10 for e in values]


def verify(z,eta):
    vs=clip(z,True)|clip(z,False)
    pts=[scaled(v,z,eta) for v in vs]
    types=0
    eq=set()
    for i,j in product(range(1,30),range(2,30)):
        for r in range(1,min(i,j)+1):
            size,x,y,shift,mul=coeff(i,j,r,49,25)
            assert shift==(i-r)*625 and 0<mul*j<2*size
            req=[x*u+y*J-shift*d-mul*(j*d-r*B)-size*w
                 for u,k,d,B,J,b,c,ca,w in pts]
            for f in ({j,r} if r<j else {j}):
                types+=1
                def fits(height):
                    slack=[]
                    for v,t in zip(pts,req):
                        gap=mul*height(*v)-t
                        if gap<0:
                            return False
                        slack.append(gap)
                    if min(slack)==0:
                        eq.add((i,j,r,f))
                    return True
                def lattice(u,k,d,B,J,b,*rest):
                    return i*u+r*b-j*max(0,b-k)//2
                def root(u,k,d,B,*rest):
                    return f*k+r*d-i*(B-u)
                if fits(lambda u,*v:i*u) or fits(lambda u,k,d,B,*v:j*k+(0 if f==j else B)):
                    continue
                if fits(root) or fits(lattice): continue
                if f==j and i==2*r-1 and j==r and r in (3,4):
                    def jet(u,k,d,B,J,b,c,ca,w):
                        return j*k+min(r*d-(i-1)*(B-u),i*u+2*b-i*ca)
                    if fits(jet):continue
                    if r==3 and fits(lambda *v:(4*jet(*v)+lattice(*v))//5):continue
                if (i,j,r)==(5,3,3) and fits(lambda *v:(4*root(*v)+lattice(*v))//5):
                    continue
                if f<j and r>=2:
                    # A minimum of three affine heights is concave on the box.
                    if fits(lambda u,k,d,B,*v:j*k+B+min(
                            B,2*(r-1)*u,(r-1)*d-(2*r-3)*(B-u))):
                        continue
                assert i==2*r and f==j
                for n in range(i+1):
                    if n<i:
                        assert fits(lambda u,k,d,B,*v:j*k+r*d-n*(B-u))
                    else:
                        assert fits(lambda u,k,d,B,J,b,c,*v:j*k+n*u+r*(c-u))
                        # An independent chart only for the large 4,2,2 subcase.
                        p,q=(3,2) if (i,j,r)==(4,2,2) else (49,25)
                        N,X,Y,T,U=coeff(i,j,r,p,q)
                        for u,k,d,B,J,b,c,ca,w in pts:
                            H=j*k+n*u+b-2*r*ca
                            assert X*u+Y*J-T*d-U*(H+j*d-r*B)<N*w
    assert types==16646
    assert eq==({(7,4,4,4)} if not eta else set())
    print(z,"clipped U,V union",len(vs),"types",types,"curve equalities",sorted(eq))


def lattice_tests():
    from math import gcd
    total=0
    for a in range(2,21):
        for b in range(a+1,34):
            if gcd(a,b)>1:
                continue
            L=a+b
            v=a*b
            for Y in (1,2,3,L,L+1):
                Y=min(Y,L)
                # Basis in scaled Euclidean coordinates. Gauss reduction.
                x,y=(L,0),(pow(v,-1,L),Y)
                dot=lambda X,Y:sum(t*u for t,u in zip(X,Y))
                while True:
                    if dot(x,x)>dot(y,y): x,y=y,x
                    s=dot(x,x)
                    if 2*abs(dot(x,y))<=s: break
                    q=(2*dot(x,y)+s)//(2*s)
                    y=tuple(u-q*t for t,u in zip(x,y))
                assert abs(x[0]*y[1]-y[0]*x[1])==L*Y
                assert 3*dot(x,x)*dot(y,y)<=4*(L*Y)**2
                # Include s=0 and vectors with common content.
                for h in range(-2,4):
                    w,t=x[0]+h*y[0],x[1]+h*y[1]
                    assert t%Y==0
                    s=t//Y
                    assert (v*w-s)%L==0 and (a*a*w+s)%L==0
                    D,E=v*v,L*L-v
                    assert (D*w+E*s)%L==0
                    for j,r in ((2,1),(3,3),(4,4)):
                        T=sum((D*w+E*s)**i*L**max(0,r-i)*s**(j-i)
                              for i in range(j+1))
                        assert T%(L**r)==0
                    total+=1
    print("homogeneous vector samples",total)


if __name__=="__main__":
    verify(Q(277,822),Q(1,1000000))
    verify(Q(4000870140,11872675367),Q(0))
    print("PASS. Arithmetic only.")

