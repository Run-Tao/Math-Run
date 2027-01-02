"""Codex 34. Two-jet improvement of the lattice transfer.
Shares the audited domain and width functions of check_lattice_transfer.py.
Standard library. Run python -I -B check_two_jet_transfer.py.
"""
from pathlib import Path
from runpy import run_path
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("assertions required")
previous=run_path(str(Path(__file__).with_name("check_lattice_transfer.py")))
TH,P,HUGE,EMIT,ZERO,ONE,corner,region_check,width,integral_rows=(
    previous[k] for k in "TH P HUGE EMIT ZERO ONE corner region_check width integral_rows".split())
SIMPLE=F(1,3)+F(1,274)
BASELINE=F(206842485,613688768)

def binding(z,u,th=TH,p=P):
    a,b,c,m=v=corner(z)
    cx=(th*th+th+F(1,3))/2
    cf=cx+th/2+F(1,6)
    D,B,K=2*(a+b),b+c,m-a
    J=D+K-B
    t=(cx*u+(th/2+F(1,3))*J-(th/2+F(1,6))*D)/cf
    l,j=3,4
    H=j*K+7*u+2*b-7*(c-a)
    cap=(((2*p-1)*l+j*p*p)*u+(l+j)*J-l*D
          -(2*p-1)*(H-j*K))/(l+j*p)**2
    return a+b+c-u+2*t-z,a+b+c-u+t+cap-z

def pin(th=TH,p=P):
    A,B=binding(ZERO,ZERO,th,p)
    du,dv=(x-y for x,y in zip(binding(ZERO,ONE,th,p),(A,B)))
    dz,dw=(x-y for x,y in zip(binding(ONE,ZERO,th,p),(A,B)))
    assert du>0>dv and du*dw-dv*dz<0
    z=(dv*A-du*B)/(du*dw-dv*dz)
    u=-(A+dz*z)/du
    assert binding(z,u,th,p)==(0,0)
    return z,u,du,dv,du*dw-dv*dz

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
                    if tag==(7,4,4,0):
                        basic+=(4*K+min(4*D-6*(B-u),7*u+2*b-7*ca),)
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
                    for p in (P,F(3,2)):
                        pn,pd=p.numerator,p.denominator
                        g=(2*pn-pd)*pd
                        dl=(pd*l+pn*j)**2
                        # A height loss of j*Delta is covered by 2*Delta in pair count.
                        assert g*j<2*dl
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

if __name__=="__main__":
    check_jets()
    zstar,u,du,dv,dz=pin()
    print("limit",zstar,"width",u,"slopes",du,dv,dz)
    assert zstar==F(4000870140,11872675367) and F(1,3)<zstar<SIMPLE<BASELINE
    assert width(corner(zstar),zstar,ZERO)[0]==u
    for z,pad in [(SIMPLE,F(1,1000000)),(zstar,ZERO)]:
        print("target",z,"gain vs 30",BASELINE-z)
        for cut in (False,True):
            V=region_check(z,cut)
            assert corner(z) in V
            slack=check(V,z,pad)
            if pad:
                assert slack>F(1,10000000)
            else:
                assert slack==0
    print("PASS. Exact exponent transfer only.")
