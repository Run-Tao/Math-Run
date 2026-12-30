#!/usr/bin/env python3
"""Exact rational certificate: C3-38 subdivision range extended to 302/881.
Verifies finite exponent calculations only; no analytic estimate is proved here.
Run without -O. --lean emits an optional Std-only finite dual certificate.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, lcm, gcd
from functools import reduce
import sys

assert __debug__, "run without -O"

def vec(x): return tuple(map(Q,x))
def add(*v): return tuple(map(sum,zip(*v)))
def mul(c,v): return tuple(c*x for x in v)
def sub(v,w): return add(v,mul(-1,w))
def dot(v,w): return sum(x*y for x,y in zip(v,w))
def solve(A,b):
    n=len(b)
    M=[list(row)+[bb] for row,bb in zip(A,b)]
    for i in range(n):
        p=next((j for j in range(i,n) if M[j][i]),None)
        if p is None:return None
        M[i],M[p]=M[p],M[i]
        fac=M[i][i];M[i]=[x/fac for x in M[i]]
        for j in range(n):
            if j!=i:
                f=M[j][i];M[j]=[x-f*y for x,y in zip(M[j],M[i])]
    return tuple(row[-1] for row in M)
def verts(rows):
    ans=set()
    for inds in combinations(range(len(rows)),4):
        v=solve([rows[i][1][:4] for i in inds],[-rows[i][1][4] for i in inds])
        if v is not None and all(dot(r,v+(Q(1),))>=0 for _,r in rows):
            ans.add(v)
    return sorted(ans)
def point(v,d):return tuple(Q(x,d) for x in v)

a,b,c,m,x=map(vec,( (1,0,0,0,0),(0,1,0,0,0),(0,0,1,0,0),(0,0,0,1,0),(0,0,0,0,1) ))
Y=add(a,b,c,mul(3,m)); B1=add(b,m); B2=add(a,mul(-1,b),mul(2,m))
F=add(c,m); E=add(mul(Q(1,2),a),mul(Q(-3,2),b),mul(Q(5,2),m))
R=mul(Q(1,3),add(E,mul(2,F)))
U=add(mul(2,a),mul(Q(2,3),m)); V=add(a,mul(Q(1,3),add(b,c)),mul(Q(2,3),m))
L1=mul(3,a);L2=add(a,mul(Q(2,3),F)); Z=sub(F,L1)
N=mul(Q(1,8),add(mul(9,a),mul(5,F)))
Rank=add(mul(2,a),mul(Q(1,3),F))
K=sub(m,a); lam=mul(Q(1,4),Z); r=mul(Q(-1,3),Z)
widths=(sub(b,a),sub(c,a),sub(m,b))
t=Q(302,881); gcap=Q(1,500); pad=Q(1,1000)
base=[("nonneg_a",a),("ordered_ab",sub(b,a)),("ordered_bc",sub(c,b)),
      ("nonneg_m",m),("volume",sub(x,Y))]
base += [(name,sub(v,mul(t,x))) for name,v in (("hb1",B1),("hb2",B2),("oldU",U),("sqR",R))]
dense=base+[("oldL2",sub(L2,mul(t,x))),("denseZ",Z)]
expected_base=sorted([point(v,d) for v,d in [
 ((88,113,113,189),881),((706,881,881,1233),6167),((1013,1423,1423,1944),9691),
 ((2114,2869,2869,4077),20263),((94,131,143,171),881)]])
expected_dense=sorted([point(v,d) for v,d in [
 ((302,377,377,529),2643),((3118,3905,3905,5461),27311),((1309,1637,1637,2290),11453),
 ((604,755,755,1057),5286),((94,131,143,171),881),((654,905,981,1209),6167),
 ((1914,2393,2397,3345),16739),((7398,10325,11097,13593),69599),
 ((2718,3775,4077,4983),25549)]])
vb=verts(base);vd=verts(dense)
assert vb==expected_base and vd==expected_dense
def mn(vs,f):return min(dot(v+(Q(1),),f) for v in vs)
def C(n,k):return comb(n,k) if n>=k>=0 else 0
def sums(p,D):
    n=C(D+p,p); S=p*C(D+p,p+1); J=0
    for j in range(1,2*D//5+1):
        rj=(2*D-5*j)//2; nj=C(rj+p-1,p-1)
        n+=nj; S+=(p-1)*C(rj+p-1,p); J+=j*nj
    d=0
    while C(d+p,p)<n:d+=1
    B=p*C(d-1+p,p+1)+d*(n-C(d-1+p,p))
    return n,S,J,B,B-S-2*J
assert sums(3,200)==(1906981,258845870,10933840,319429544,38715994)
assert sums(2,10)==(84,486,33,644,92)
assert 2*C(12,3)==440 and sum(C(12-3*j,2) for j in range(1,4))==54
sstar=add(c,mul(-1,B2),mul(-3,F),mul(4*t-Q(5,2)*pad,x))
theta=sub(a,mul(gcap,x)); kappa=add(K,mul(gcap,x))
D3=add(mul(38715994,theta),mul(-258845870,lam),mul(-10933840,kappa))
D2=add(mul(92,theta),mul(-486,lam),mul(-33,kappa))
Dplane=sub(mul(54,sstar),mul(440,lam))
check_base=[]
for i,u in enumerate(widths,1):check_base.append((f"width_{i}",u,Q(25,881)))
# The third width has better margin; certify the common minimum.
for i,j in combinations(range(3),2):
    check_base.append((f"minor_{i+1}{j+1}",add(a,mul(-2,r),mul(-1,widths[i]),mul(-1,widths[j])),Q(37,2643)))
for i,u in enumerate(widths[:2],1):
    check_base.append((f"crt_{i}",add(c,mul(-1,B2),mul(-3,F),mul(4*t,x),mul(-1,u)),Q(37,881)))
check_base += [("vertical",add(a,b,mul(-1,m)),Q(12,881)),
               ("zero_mu",sub(mul(t,x),m),Q(163,2643)),
               ("zero_resultant",sub(mul(t,x),add(m,mul(2,r),mul(2,widths[1]))),Q(163,2643))]
check_dense=[("theta",theta,Q(320833,3083500)),
             ("gcd_cap",sub(mul(t+gcap,x),L2),t+gcap-Q(910,2643)),
             ("rank_absorbed",sub(N,Rank),Q(0)),
             ("determinant_3D",D3,Q(971345808361,1541750)),
             ("determinant_2D",D2,Q(50437,24668)),
             ("constant_plane",Dplane,Q(2377491,1233400))]
assert min(mn(vb,u) for u in widths)==Q(25,881)
assert min(mn(vb,add(a,mul(-2,r),mul(-1,widths[i]),mul(-1,widths[j]))) for i,j in combinations(range(3),2))==Q(37,2643)
for checks,vs in [(check_base,vb),(check_dense,vd)]:
    for name,f,lower in checks:
        assert mn(vs,f)>=lower,(name,mn(vs,f),lower)
assert mn(vd,D3)==Q(971345808361,1541750)
assert mn(vd,D2)==Q(50437,24668)
assert mn(vd,Dplane)==Q(2377491,1233400)
assert min(mn(vb,f) for name,f,lower in check_base if name.startswith("zero"))==Q(163,2643)
assert Q(37,881)>Q(5,2)*pad
assert t+gcap-Q(910,2643)>0

# Each tuple: J-LHS scaling, constant weights C*Y - sum W_i*T_i,
# and eta-coefficient weights. The vector identity is checked coefficientwise.
# The final lhs is J=F-eta*a.
identities=[
 ("dense_transfer",1,[Y,B1,R,N],[72,-99,-54,-56],[40,-55,-30,-32]),
 ("sparse_transfer",19,[Y,B1,R,mul(-1,Z)],[24,-33,-18,-7],[-8,11,6,-4]),
 ("U1",30,[Y,B1,U,R],[46,-58,-21,-24],[-8,14,-12,12]),
 ("U2",16,[Y,B1,U,B2],[16,-20,-6,-4],[0,2,-9,2]),
 ("V1",5,[Y,B1,V,R],[24,-26,-21,-18],[8,-7,-12,-6]),
 ("V2",7,[Y,B1,V,B2],[9,-10,-6,-3],[3,-1,-9,-1]),
]
for name,j,fs,w0,w1 in identities:
    assert add(*(mul(k,f) for k,f in zip(w0,fs)))==mul(j,F)
    assert add(*(mul(k,f) for k,f in zip(w1,fs)))==mul(-j,a)
    for eta in (Q(0),Q(1,2)):
        w=[Q(u)+eta*v for u,v in zip(w0,w1)]
        assert w[0]>0 and all(k<=0 for k in w[1:]),(name,eta,w)

# Polynomials of eta in increasing-degree coefficient order.
def poly_mul(p,q):
    out=[Q(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):out[i+j]+=a*b
    return tuple(out)
def poly_sub(p,q):
    return tuple((p[i] if i<len(p) else 0)-(q[i] if i<len(q) else 0) for i in range(max(len(p),len(q))))
def cross(f,g):return poly_sub(poly_mul(f[0],g[1]),poly_mul(g[0],f[1]))
def ev(p,e):return sum(v*e**i for i,v in enumerate(p))
new=((72,40),(210,117)); sparse=((24,-8),(70,-17))
u1=((46,-8),(133,-14));u2=((16,0),(46,5))
v1=((24,8),(70,25));v2=((9,3),(26,11))
assert cross(new,u1)==(-84,610,376)==poly_mul((-6,47),(14,8))
assert cross(new,sparse)==(0,448,256)
assert cross(new,v1)==(0,112,64)
assert cross(u1,u2)==(-12,86,-40)==poly_mul((-3,20),(4,-2))
assert cross(v1,v2)==(-6,37,13)==poly_mul((-2,13),(3,1))
assert cross(u2,v2)==(2,-7,-15)==poly_mul((1,-5),(2,3))
assert cross(u1,v1)==(28,-138,-88)
curves=[new,u1,u2,v2]; ends=[Q(0),Q(6,47),Q(3,20),Q(1,5),Q(1,2)]
def fval(f,e):return ev(f[0],e)/ev(f[1],e)
assert all(fval(curves[i],ends[i+1])==fval(curves[i+1],ends[i+1]) for i in range(3))
assert fval(new,Q(0))==Q(12,35) and fval(new,Q(6,47))==t and fval(v2,Q(1,2))==Q(1,3)
assert [1/(fval(f,e)-Q(1,3)) for f,e in zip(curves[:3],ends[1:4])]==[Q(2643,25),Q(561,5),Q(141)]
# Each derivative numerator is negative on its full interval, since curves are Möbius.
assert all(p[1]*q[0]-p[0]*q[1]<0 for p,q in curves)

# Optional emit exact conic duals for Std / omega. Nonnegative linear inequalities
# are homogeneous in (a,b,c,m,X), with original logarithms normalized by X.
def primitive(v):
    d=lcm(*(r.denominator for r in v));w=[int(d*r) for r in v]
    g=reduce(gcd,map(abs,w),0)
    return tuple(z//max(1,g) for z in w)
def dual(rows,target):
    rr=[(name,tuple(map(Q,primitive(v)))) for name,v in rows]+[("hX",x)]
    # Cone generated by <=5 linearly independent rays; domain pointed after X>=0.
    for ids in combinations(range(len(rr)),5):
        c=solve(tuple(zip(*(rr[i][1] for i in ids))),target)
        if c is not None and min(c)>=0:
            out=[(rr[i][0],v) for i,v in zip(ids,c) if v]
            D=lcm(*(v.denominator for _,v in out))
            return [(n,int(D*v)) for n,v in out],D
    raise RuntimeError("no dual",target)
def lin(v):
    z=[]
    for k,n in zip(primitive(v),["a","b","c","m","X"]):
        if not k:continue
        z.append(f"{k}*{n}")
    return " + ".join(z) or "0"
def emit_lean():
    print("import Std\nnamespace C3WingParametric\nset_option maxHeartbeats 2000000")
    for key,rows in [("Base",base),("Dense",dense)]:
        print(f"structure {key} (a b c m X : Int) : Prop where")
        for name,v in rows:print(f"  {name} : 0 ≤ {lin(v)}")
    for key,rows,checks in [("Base",base,check_base),("Dense",dense,check_dense)]:
        for name,f,lower in checks:
            tar=primitive(sub(f,mul(lower,x)))
            dc,D=dual(rows,tuple(map(Q,tar)))
            print(f"theorem {name} (a b c m X : Int) (B : {key} a b c m X) (hX : 0 ≤ X) : 0 ≤ {lin(tar)} := by")
            terms=[]
            for nm,v in dc:
                h=nm if nm=="hX" else f"B.{nm}"
                terms.append(h if v==1 else f"(Int.mul_nonneg (show (0:Int) ≤ {v} by decide) {h})")
            expr=terms[0]
            for u in terms[1:]:expr=f"(Int.add_nonneg {expr} {u})"
            print(f"  have cert := {expr}\n  clear B hX\n  omega\n")
    for name,j,fs,w0,w1 in identities:
        # Verify two raw linear identities (constant and eta coefficient).
        # Coefficients are expanded; exact equality of the unexpanded vector
        # identities was tested above, and Lean additionally verifies their
        # concrete integer-scaled linear expansions.
        for label,ws,form in [("const",w0,mul(j,F)),("eta",w1,mul(-j,a))]:
            D=lcm(*(r.denominator for f in fs+[form] for r in f))
            def raw(v):
                return " + ".join(f"({int(D*r)})*{n}" for r,n in zip(v,["a","b","c","m","X"]) if r) or "0"
            rhs=" + ".join(f"({w})*({raw(f)})" for w,f in zip(ws,fs) if w)
            print(f"theorem {name}_{label} (a b c m X : Int) : ({raw(form)}) = {rhs} := by omega")
    print("end C3WingParametric")
if "--lean" in sys.argv:emit_lean()
else:
    for name,vs,checks in [("base",vb,check_base),("dense",vd,check_dense)]:
        print(name,"vertices:")
        for v in vs:print(" ",*(str(x) for x in v))
        for k,f,lower in checks:print(k,mn(vs,f),">=",lower)
    print("All exact finite and parametric identity certificates passed.")

