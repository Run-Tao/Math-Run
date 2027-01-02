"""Independent transfer for Notes 35 and 36. Two supersets and exact lattice tests.
Adapts the clipping and finite differences of Notes 29 and 30.
With --whole, also check all cut and uncut subregions from Note 35.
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
    assert V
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
    a,b,c=map(diff,(37,38,39))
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
    assert cost>=max(R,k-b,u/36,k/36) and b+k<4*a and b>a
    values=[u,k,d,B,J,b,c,c-a,cost]
    mult=lcm(*(e.denominator for e in values))
    return [int(e*mult)*1420 for e in values]


def verify(z,eta,extra,vs,label):
    pts=[scaled(v,z,eta) for v in vs]
    types=0
    eq=set()
    for i,j in product(range(1,36),range(2,36)):
        for r in range(1,min(i,j)+1):
            size,x,y,shift,mul=coeff(i,j,r,23,12)
            assert shift==(i-r)*144 and 0<mul*j<2*size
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
                if f==j and i==2*r-1 and r>=2:
                    def odd(u,k,d,B,J,b,c,ca,w):
                        return j*k+min(r*d-(i-1)*(B-u),i*u+2*b-i*ca+(c-u)//2)
                    if fits(odd) or fits(lambda *v:(4*odd(*v)+lattice(*v))//5):
                        continue
                    if extra and i==9 and r==j==5:
                        def joint(u,k,d,B,J,b,c,ca,w):
                            tau=(b-k)//2
                            gain=10*(2*(c-ca)+b+c-u-9*ca-6*tau)//71
                            return j*k+min(j*d-8*(B-u),i*u+10*tau,
                                           i*u+5*tau+gain)
                        if fits(joint): continue
                if f<j and r>=2:
                    # A minimum of three affine heights is concave on the box.
                    if fits(lambda u,k,d,B,*v:j*k+B+min(
                            B,2*(r-1)*u,(r-1)*d-(2*r-3)*(B-u))):
                        continue
                assert i==2*r and f==j,(i,j,r,f)
                for n in range(i+1):
                    if n<i:
                        assert fits(lambda u,k,d,B,*v:j*k+r*d-n*(B-u))
                    else:
                        assert fits(lambda u,k,d,B,J,b,c,*v:j*k+n*u+r*(c-u))
                        # An independent chart only for the large 4,2,2 subcase.
                        p,q=(5,3) if (i,j,r)==(4,2,2) else (23,12)
                        N,X,Y,T,U=coeff(i,j,r,p,q)
                        for u,k,d,B,J,b,c,ca,w in pts:
                            H=j*k+n*u+b-2*r*ca
                            if (i,j,r)==(4,2,2):
                                H=(4*H+lattice(u,k,d,B,J,b))//5
                            assert X*u+Y*J-T*d-U*(H+j*d-r*B)<N*w
    assert types==29155
    assert eq==({(9,5,5,5)} if not eta else set())
    print(z,label,len(vs),"types",types,"curve equalities",sorted(eq))


def lattice_tests():
    from math import gcd, comb
    cases=0
    # Build and reduce the actual linear-form lattice. K below is a radius.
    for a,b in product(range(2,26),range(4,42)):
        if a>=b or gcd(a,b)>1: continue
        L=a+b
        v=a*b
        for K in (1,2,5):
            rows=[(L,0),(-v,1)]
            def dot(z,w):
                return K*K*z[0]*w[0]+z[1]*w[1]
            while True:
                rows.sort(key=lambda z:dot(z,z))
                left,right=rows
                u,w=dot(left,left),dot(left,right)
                if 2*abs(w)<=u: break
                q=(2*w+u)//(2*u)
                rows[1]=tuple(y-q*x for x,y in zip(left,right))
            (m,s),(n,t)=rows
            det=m*t-n*s
            assert abs(det)==L and gcd(s,t)==1 and (m+v*s)%L==(n+v*t)%L==0
            if not m*n: continue
            # Choose a degree-five form, then recover it via the inverse matrix.
            B=[-2,1,4,0,3,1]
            def form(x,y):
                return sum(z*x**i*y**(5-i) for i,z in enumerate(B))
            P=form(m,n)
            if not P: continue
            for x,y in ((0,1),(1,0),(3,-2),(5,6)):
                c,d=t*x-s*y,-n*x+m*y
                assert form(m*c+s*d,n*c+t*d)==det**5*form(x,y)
            zeta=(-P*pow(v,-1,L))%L or L
            e,f=P*s-zeta*m,P*t-zeta*n
            assert e%L==f%L==0 and (e or f)
            if e:
                assert (det+n*s)//m==t
            else:
                assert (m*t-det)//n==s
            assert all((i*i-a*a)%L==0 for i in range(1,L)
                       if (i*i*s-m)%L==(i*i*t-n)%L==0)
            cases+=1
    assert cases>100
    print("joint reconstruction samples",cases)


def run():
    from pathlib import Path
    from runpy import run_path
    from sys import argv
    if "--whole" in argv:
        region_check=run_path(str(Path(__file__).with_name("check_odd_center_transfer.py")))["region_check"]
    for extra,strict,limit in [(False,Q(281,834),Q(49560377,147097888)),
                               (True,Q(94,279),Q(18612027353,55242899068))]:
        assert limit<strict and strict==Q(1,3)+Q(1,278+int(extra))
        for z,pad in ((strict,Q(1,1000000)),(limit,Q(0))):
            vs=clip(z,True)|clip(z,False)
            verify(z,pad,extra,vs,"clipped")
            if "--whole" in argv:
                for cut in (False,True):
                    verify(z,pad,extra,region_check(z,cut),"new cut" if cut else "old cuts")

if __name__=="__main__":
    lattice_tests()
    run()
    print("PASS. Finite tests only.")
