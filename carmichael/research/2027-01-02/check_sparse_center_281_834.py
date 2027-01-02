"""Exact four-region transfer certificate for the sparse-window candidate 281/834.
Adapted from PR16 check_lattice_transfer.py and check_two_jet_transfer.py (Run-Tao/Math-Run,
914e14fee30915f6fc8fda9dddc78cf577e356aa). Python 3.10+, standard library.
Run python3 -I -B check_sparse_center_281_834.py. Arithmetic only; no Lean claim.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm
import sys

if not __debug__:
    raise RuntimeError("run without -O")
ZERO = F(0)
ONE = F(1)
BASELINE = F(104208155,309034224)
SIMPLE = F(1,3)+F(1,269)
TH = F(43,50)
P = F(49,25)
CX = (TH**2 + TH + F(1,3))/2
CF = CX + TH/2 + F(1,6)
HUGE = 34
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
    assert max(u,m-a)/HUGE <= budget, (v, budget)
    assert h+slope*u>=0 or z-a-b-c+u>=0
    return u,r,budget


def corner(z):
    return (F(1,7)-3*(z-F(1,3)),F(1,7),F(1,7),z-F(1,7))


def integral_rows(V,z,pad):
    rows=[]
    for v in V:
        a,b,c,m=v
        u,r,w=width(v,z,pad)
        B,D,K=b+c,2*a+2*b,m-a
        # Integer units for the numerator of P-w*(l+j*p)^2.
        vals=(u,B,D,K,D+K-B,b,c,c-a,w,w-r)
        unit=100*lcm(*(x.denominator for x in vals))
        rows.append(tuple(int(x*unit) for x in vals)+(unit,))
        if EMIT:
            print("  width",*v,u,r,w)
    return rows



def check(V,z,pad,verbose=False):
    rows=integral_rows(V,z,pad)
    # Entries below are all integral in the same units within each row.
    # log s <= (beta+k)/2-k < 2 alpha in the shortest-vector count.
    assert all(4*(m-a)>0 and b+(m-a)<4*a for a,b,c,m in V)
    results=[]
    extra=0
    trouble=[]
    for i,j in product(range(1,HUGE),range(2,HUGE)):
        for r in range(1,min(i,j)+1):
            l=i-r
            for short in range(1+(j>r)):
                f=r if short else j
                tag=(i,j,r,short)
                variants=[]
                for u,B,D,K,J,b,c,ca,w,wr,unit in rows:
                    assert (b+K)%2==0
                    basic=(i*u,j*K+short*B,f*K+r*D-i*(B-u),
                           i*u+(r-j)*b+j*((b+min(K,b))//2))
                    # The fourth entry is averaged and clipped at K=beta.
                    if tag in ((7,4,4,0),(9,5,5,0)):
                        # Aggregate admissible sparse-center height, not uniform.
                        assert (9*(2*c-u-b-ca))%10==0 and (49*(c-u))%100==0
                        kappa=min(4*ca,9*(2*c-u-b-ca)//10,49*(c-u)//100)
                        basic+=(j*K+min(r*D-(i-1)*(B-u),i*u+2*b-i*ca+kappa),)
                    if tag==(5,3,3,0):
                        jet=3*K+min(3*D-4*(B-u),5*u+2*b-5*ca)
                        basic+=(jet,(4*jet+basic[3])//5,)
                    if short and r>=2:
                        basic+=(j*K+min(2*B,B+2*(r-1)*u,
                                          B+(r-1)*D-(2*r-3)*(B-u)),)
                    if i>=2*r:
                        det=b-2*r*ca
                        # When the top specialized degree is below 2r use
                        # the congruence at Q=0. Otherwise split high and equal.
                        hs=[f*K+r*D-(2*r-1)*(B-u),
                            f*K+2*r*u+det,
                            f*K+2*r*u+(1 if short else r)*(c-u)]
                        if i>2*r:
                            hs.append(f*K+(2*r+1)*u)
                    else:
                        hs=[]
                    variants.append((basic,hs))
                # One height and one chart must work simultaneously at ALL vertices.
                def fit(branch):
                    for p in ((P,F(3,2),F(71,50)) if tag==(4,2,2,0) and branch==1 else (P,F(3,2))):
                        pn,pd=p.numerator,p.denominator
                        g=(2*pn-pd)*pd
                        dl=(pd*l+pn*j)**2
                        # A height loss of j*Delta is covered by 2*Delta in pair count.
                        assert g*j<2*dl
                        if tag in ((7,4,4,0),(9,5,5,0)): assert 49*g<2*dl  # d-2κ pays c_p·κ
                        worst=None
                        for ix,((u,B,D,K,J,b,c,ca,w,wr,unit),(basic,hs)) in enumerate(zip(rows,variants,strict=True)):
                            need=((g*l+j*pn**2)*u+pd**2*((l+j)*J-l*D)
                                  -g*((j-r)*B-j*K)-w*dl)
                            values=basic if branch<0 else basic+(hs[branch],)
                            scores=[need-g*H for H in values]
                            if worst is None:
                                worst=[(s,unit,ix) for s in scores]
                            else:
                                for k,s in enumerate(scores):
                                    if s*worst[k][1]>unit*worst[k][0]:
                                        worst[k]=(s,unit,ix)
                            if all(s>0 for s,d,t in worst):
                                break
                        else:
                            value,k,idx=min((F(s,d*dl),k,t) for k,(s,d,t) in enumerate(worst))
                            results.append((value,tag,branch,k,p,V[idx]))
                            return True
                    return False
                if fit(-1):continue
                extra+=1
                if not hs:trouble.append((tag,-1))
                for branch in range(len(hs)):
                    if not fit(branch):trouble.append((tag,branch))
    print("uncovered",len(trouble),trouble[:12], "refined",extra,"types",sum(2*min(i,j)-(j<=i) for i in range(1,HUGE) for j in range(2,HUGE)))
    peak=max(results)
    print("worst",peak)
    if verbose:
        print("tightest",sorted(results,reverse=True)[:4])
    assert not trouble and peak[0]<=0
    if EMIT:
        print("exceptions to main chart", [x[1:5] for x in results if x[4]!=P])
        print("refined", [x[1:5] for x in results if x[2]!=-1])
    surface=min(F(row[-2],row[-1]) for row in rows)
    large=min(F(HUGE*w-max(u,K),HUGE*unit) for u,B,D,K,J,b,c,ca,w,wr,unit in rows)
    print("surface",surface,"degree",large)
    return min(-peak[0],surface,large)


def check_jets():
    # P is in the absolute c-coordinate. Test both the Taylor identity
    # and the local divisibilities on the elementary integral generators.
    from math import gcd,comb
    count=0
    for r in range(2,7):
        n=2*r-1
        for a,b in product(range(2,14),range(3,20)):
            if a>=b or gcd(a,b)!=1:
                continue
            v,L=a*b,a+b
            # Linear combinations of v*c^n, and Q^h*c^i*v^max(0,2r-2h-i).
            for sign in (-1,1):
                P=[0]*(n+1)
                P[n]=sign*v
                for h in range(1,r+1):
                    for i in range(n-h+1):
                        z=(3*i-5*h+sign)*v**max(0,2*r-2*h-i)
                        for k in range(h+1):
                            P[i+k]+=z*comb(h,k)*L**k*v**(h-k)
                zeta,e=divmod(sum(x*(-v)**i*L**(n-i)
                                   for i,x in enumerate(P)),v**(n+1))
                xi,f=divmod(sum(i*x*(-v)**(i-1)*L**(n-i)
                                 for i,x in enumerate(P) if i),v**(n-1))
                assert zeta==-sign and not e and not f
                assert (xi+(n-1)*v*zeta-P[n])%(L*L)==0
                count+=1
    print("two-jet tests",count)

def parent_margin_certificate(z):
    for branch in ('U','V'):
        vs=vertices(base(z,branch)); assert len(vs)==5
        mins=[]
        for a,b,c,m in vs:
            row=(m-a,m-b,m-c,b-a,c-a,a+b+c-m,3*a-(c+m-(a-3*b+5*m)/2),2*a-b,a+b+m-c)
            assert min(row)>F(1,100)
            if branch=='U': assert b<=F(1,6) and a>=F(1,16)
            else: assert m<=2*a
            mins.append(row)
        print("parent",branch,len(vs),"global minimum",min(min(t) for t in mins))

def centered_identities():
    # Exact test of the signed identities (not the asymptotic estimate).
    from math import comb
    for n in (3,5,7,9):
        for a,b,c0 in ((3,4,13),(4,5,52),(7,13,36)):
            l,v=a+b,a*b
            V=F(v,l*c0+v); t=-F(l*c0+v,l)
            for sign in (-1,1):
                B=[sign*(7*h-3) if h%2 else 5-h for h in range(n+1)]
                p=B[-1]
                F0=F(l,v)**n*sum(B[h]*t**h for h in range(n+1))
                E=F(l,v)**(n-1)*sum(h*B[h]*t**(h-1) for h in range(1,n+1))
                A=F(l,v)**n*sum(B[h]*t**h for h in range(n))
                A1=F(l,v)**(n-1)*sum(h*B[h]*t**(h-1) for h in range(1,n))
                assert F0==-p/V**n+A and E==n*p/V**(n-1)+A1 and F0
                residue=E+(n-1)*F0-p-F0*((n-1)-n*V+V**n)
                assert residue == A1+n*V*A -V**n*A
    print("center identities PASS: 24 exact expansions")

if __name__=='__main__':
    z=F(281,834); pad=F(1,10**7)
    assert z==F(1,3)+F(1,278)<F(4000870140,11872675367)
    assert sum(2*min(i,j)-(j<=i) for i in range(1,HUGE) for j in range(2,HUGE))==24464
    centered_identities()
    check_jets()
    parent_margin_certificate(z)
    for cut in (False,True):
        V=region_check(z,cut)
        assert len(V)==(37 if cut else 18)
        delta=check(V,z,pad)
        assert delta==F(5547,234470000000)
    print("PASS exact exponent-transfer certificate for",z,"; analytic inputs/center lemma are NOT verified by this script.")

