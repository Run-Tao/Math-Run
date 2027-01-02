"""Exact global certificate for Notes 27-29. Standard library only.
Run python -I -B check_integral_transfer.py, optionally with --emit for
a complete listing of vertices and the short list of refined types.
This is a finite transfer. It cannot verify the analytic input theorems.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm
import sys

if not __debug__:
    raise RuntimeError("run without -O")
ZERO = F(0)
ONE = F(1)
BASELINE = F(179,528)
SIMPLE = F(29,86)
TH = F(43,50)
P = F(43,25)
CX = (TH**2 + TH + F(1,3))/2
CF = CX + TH/2 + F(1,6)
HUGE = 22
EMIT = "--emit" in sys.argv

# All rows stand for row . (alpha,beta,gamma,mu) <= rhs.
# Vertex enumeration uses integer cofactors, including lower dimensional faces.
def det3(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) -
            a[1]*(b[0]*c[2]-b[2]*c[0]) +
            a[2]*(b[0]*c[1]-b[1]*c[0]))


def det(a,b,c,d):
    return sum((-1)**j * a[j] * det3(*(w[:j]+w[j+1:] for w in (b,c,d)))
               for j in range(4))


def vertices(rows):
    out = set()
    den = lcm(*(v.denominator for _,v in rows))
    data = [(w,int(rhs*den)) for w,rhs in rows]
    for selected in combinations(data,4):
        cols, rhs = zip(*selected)
        matrix = tuple(zip(*cols))
        D = det(*matrix)
        if not D:
            continue
        num = tuple(det(*matrix[:j], rhs, *matrix[j+1:]) for j in range(4))
        if D < 0:
            D, num = -D, tuple(-v for v in num)
        if all(sum(x*y for x,y in zip(w,num))<=D*b for w,b in data):
            out.add(tuple(F(v,D*den) for v in num))
    return sorted(out)


def base(z,branch):
    return [((-1,0,0,0),0),((1,-1,0,0),0),((0,1,-1,0),0),
            ((0,0,0,-1),0),((1,1,1,3),1),
            ((0,-1,0,-1),-z),((-1,1,0,-2),-z),
            (((-6,0,0,-2) if branch=="U" else (-3,-1,-1,-2)),-3*z)]


def regions(z,cut):
    for branch in ("U","V"):
        rows = base(z,branch)
        # Test on the parent, before either square-sieve cut.
        v = vertices(rows)
        assert v
        for a,b,c,m in v:
            assert a>0 and m>b and 2*a>b and b>a
            assert m>=c and b+c<=1-2*z and a+ b+c>m
            assert 2*c-a+3*b-3*m <= 3*a
        for sign in ("F","R"):
            # F <= E iff -a+3b+2c-3m <= 0
            d = ([((-1,3,2,-3),0),((0,0,-1,-1),-z)] if sign=="F"
                 else [((1,-3,-2,3),0),((-1,3,-4,-9),-6*z)])
            if not cut:
                yield branch+sign,rows+d
                continue
            # S <= T then S >= T. Multiply each new exponent by four.
            yield branch+sign+"0",rows+d+[((-1,1,1,-1),0),((-5,5,0,-8),-4*z)]
            yield branch+sign+"1",rows+d+[((1,-1,-1,1),0),((-1,1,-4,-4),-4*z)]


def sieve(v):
    a,b,c,m = v
    return 3*m/4 + 5*(a+m-b)/4 + max(ZERO,c-a-m+b)


def region_check(z,cut):
    counts = {}
    bag = set()
    active = 0
    for key,rows in regions(z,cut):
        vs = vertices(rows)
        counts[key] = len(vs)
        bag.update(vs)
        for a,b,c,m in vs:
            V0 = a+b+c+3*m
            y = (a-3*b+5*m)/2
            f = m+c
            assert 0<=a<=b<=c and V0<=1
            assert min(b+m,a-b+2*m)>=z
            assert (2*a+2*m/3 if key[0]=="U" else a+(b+c+2*m)/3)>=z
            assert (z<=f<=y if key[1]=="F" else y<=f and 2*f+y>=3*z)
            if cut:
                assert (c<=a+m-b if key[2]=="0" else c>=a+m-b)
                assert sieve((a,b,c,m))>=z
                active += int(sieve((a,b,c,m))==z)
    if cut:
        assert active>0
    print("  ", "with 411" if cut else "without 411", counts, "distinct",len(bag))
    return sorted(bag)


def chart(v):
    a,b,c,m = v
    t = (TH/2+F(1,3))*(m-a) - TH*(b+c)/2 + (a-c)/3
    return t/CF, CX/CF


def width(v,z,pad):
    a,b,c,m = v
    h,slope = chart(v)
    assert 2*slope>1
    u = min(c-F(1,10000),(z-a-b-c-2*h)/(2*slope-1))-pad
    r = max(ZERO,h+slope*u)
    budget = z-a-b-c+u-r
    assert 0<u<c and m>a and a+b+c>m and budget>=r
    assert budget-(m-a-b)>=F(1,1000)
    assert max(u,m-a)/HUGE <= budget
    return u,r,budget


def corner(z):
    return (F(1,7)-3*(z-F(1,3)),F(1,7),F(1,7),z-F(1,7))


def binding(z,u):
    a,b,c,m = v = corner(z)
    h,s = chart(v)
    t = h+s*u
    # i=6, j=r=3, n0=6, the height branch zeta != leading coefficient
    H = 6*u+b-6*(c-a)+3*(m-a)
    D,B,K = 2*(a+b),b+c,m-a
    l = j = 3
    P6 = (((2*P-1)*l+j*P**2)*u + (l+j)*(D+K-B) - l*D
          - (2*P-1)*(H-j*K))/(l+j*P)**2
    return a+b+c-u+2*t-z,a+b+c-u+t+P6-z


def pin():
    # Positive combination kills u. Solve the remaining affine equality in z.
    A,B = binding(ZERO,ZERO)
    du,dv = (x-y for x,y in zip(binding(ZERO,ONE),(A,B)))
    dz,dw = (x-y for x,y in zip(binding(ONE,ZERO),(A,B)))
    assert du>0>dv and du*dw-dv*dz<0
    z = (dv*A-du*B)/(du*dw-dv*dz)
    u = -(A+dz*z)/du
    assert binding(z,u)==(0,0) and F(1,3)<z<SIMPLE<BASELINE
    assert corner(z) in region_check(z,True)
    assert width(corner(z),z,ZERO)[0]==u
    print("  opposing slopes",du,dv,"combined z coefficient",du*dw-dv*dz)
    print("  exact fixed-budget pin",z,"u",u,"corner",*corner(z))
    return z


def integral_rows(V,z,pad):
    rows=[]
    for v in V:
        a,b,c,m=v
        u,r,w=width(v,z,pad)
        B,D,K=b+c,2*a+2*b,m-a
        # Integer units for the numerator of P-w*(l+j*p)^2.
        vals=(u,B,D,K,D+K-B,b,c,c-a,w,w-r)
        unit=lcm(*(x.denominator for x in vals))
        rows.append(tuple(int(x*unit) for x in vals)+(unit,))
        if EMIT:
            print("  width",*v,u,r,w)
    return rows


def verify_types(V,z,pad):
    rows=integral_rows(V,z,pad)
    # Use the SAME lower height on all vertices for each curve type.
    # f=j (flag 0) or r<=f<j (flag 1, replace f by r).
    pn,pd=P.numerator,P.denominator
    g=(2*pn-pd)*pd
    records=[]
    refined=[]
    def certify(tag,heights,data,dl):
        # score is (P - budget) in rational exponent units.
        # Any of the supplied height formulas is a global minorant in this case.
        best=None
        for name,hs in heights:
            peak=None
            for ix,((need,unit),H) in enumerate(zip(data,hs,strict=True)):
                num=need-g*H
                if num>0:
                    break
                den=unit*dl
                if peak is None or num*peak[1]>peak[0]*den:
                    peak=(num,den,ix)
            else:
                q=(F(peak[0],peak[1]),name,peak[2])
                if best is None or q<best:
                    best=q
        if best is not None:
            records.append((best[0],tag,best[1],V[best[2]]))
        return best is not None

    kinds=0
    for i,j in product(range(1,HUGE),range(2,HUGE)):
        for r in range(1,min(i,j)+1):
            l=i-r
            dl=(pd*l+pn*j)**2
            data=[(((g*l+j*pn**2)*u+pd**2*((l+j)*J-l*D)
                  -g*((j-r)*B-j*K)-w*dl),unit)
                  for u,B,D,K,J,b,c,ca,w,wr,unit in rows]
            for short in range(1 if j==r else 2):
                kinds+=1
                tag=(i,j,r,short)
                f=r if short else j
                plain=[("x",[i*u for u,*_ in rows]),
                       ("y",[j*K+short*B for u,B,D,K,*_ in rows]),
                       ("root",[f*K+r*D-i*(B-u) for u,B,D,K,*_ in rows])]
                if certify(tag,plain,data,dl):
                    continue
                refined.append(tag)
                # For the remaining types partition by degree of the actual
                # highest specialized coefficient. All refinements are affine.
                cases={"low":[],"high":[],"large":[],"small":[]}
                for u,B,D,K,J,b,c,ca,w,wr,unit in rows:
                    cases["low"].append(f*K+r*D-(2*r-1)*(B-u))
                    cases["high"].append(f*K+(2*r+1)*u)
                    delta=b-2*r*ca
                    if tag==(4,2,2,0):
                        delta=F(4,5)*delta  # max(0,delta) dominates this tangent
                    cases["large"].append(f*K+2*r*u+delta)
                    cases["small"].append(f*K+2*r*u+(1 if short else r)*(c-u))
                for name,values in cases.items():
                    if (name!="low" and i<2*r) or (name=="high" and i==2*r):
                        continue
                    assert certify(tag,[(name,values)],data,dl),(tag,name)
    if EMIT:
        print("  refined types",refined)
    peak=max(records)
    surface=min(F(row[-2],row[-1]) for row in rows)
    large=min(F(HUGE*w-max(u,K),HUGE*unit)
              for u,B,D,K,J,b,c,ca,w,wr,unit in rows)
    print("  types",kinds,"refined",len(refined),"tests",len(records))
    print("  max curve minus budget",peak)
    print("  surface and large-degree slacks",surface,large)
    assert peak[0]<=0 and surface>=0 and large>=0
    return min(-peak[0],surface,large)


def main():
    assert SIMPLE==F(1,3)+F(1,258)
    assert sieve((F(1,10),F(3,20),F(3,20),F(1,5)))==F(27,80)
    assert sieve(tuple(F(x,51) for x in (5,8,8,10)))==F(23,68)
    assert sieve(corner(BASELINE))==F(5485,14784)>BASELINE
    for z,pad in [(SIMPLE,F(1,100000)),(pin(),ZERO)]:
        print("target",z,"gain over PR11",BASELINE-z)
        for cut in (False,True):
            V=region_check(z,cut)
            slack=verify_types(V,z,pad)
            if pad:
                assert slack>F(1,1000000)
            else:
                assert slack==0
    print("PASS. Finite transfer only.")


if __name__=="__main__":
    main()
