#!/usr/bin/env python3
"""Exact finite certificate for the balanced-cell subdivision transfer.

Checks integer determinant-column counts and linear inequalities on the
five-vertex domain. Does NOT verify the analytic counting proof.
Python 3 standard library only. Run without -O.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import comb

if not __debug__:
    raise SystemExit("Run without -O so assertions are enabled.")

def C(n,k):
    return comb(n,k) if n >= k >= 0 else 0

def sums(p,D):
    N=C(D+p,p)
    S=p*C(D+p,p+1)
    J=0
    for j in range(1,2*D//5+1):
        r=(2*D-5*j)//2
        n=C(r+p-1,p-1)
        N+=n
        S+=(p-1)*C(r+p-1,p)
        J+=j*n
    d=0
    while C(d+p,p)<N:
        d+=1
    B=p*C(d-1+p,p+1)+d*(N-C(d-1+p,p))
    return N,S,J,B,B-S-2*J

assert sums(3,200)==(1906981,258845870,10933840,319429544,38715994)
assert sums(2,10)==(84,486,33,644,92)
plane_degree_sum=2*C(12,3)
plane_val=sum(C(10-3*j+2,2) for j in range(1,4))
assert (plane_degree_sum,plane_val)==(440,54)

def vec(a): return tuple(map(Q,a))
def plus(a,b): return tuple(x+y for x,y in zip(a,b))
def minus(a,b): return tuple(x-y for x,y in zip(a,b))
def scale(k,a): return tuple(k*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def solve(rows):
    m=[list(a)+[b] for a,b in rows]
    for i in range(4):
        p=next((j for j in range(i,4) if m[j][i]),None)
        if p is None: return None
        m[i],m[p]=m[p],m[i]
        d=m[i][i]
        m[i]=[x/d for x in m[i]]
        for j in range(4):
            if j!=i:
                d=m[j][i]
                m[j]=[x-d*y for x,y in zip(m[j],m[i])]
    return tuple(r[-1] for r in m)

a,b,c,m=map(vec,[(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)])
Y=vec((1,1,1,3)); B1=plus(b,m); B2=vec((1,-1,0,2))
U=vec((2,0,0,Q(2,3))); F=plus(c,m)
R=vec((Q(1,6),Q(-1,2),Q(2,3),Q(3,2)))
L2=plus(a,scale(Q(2,3),F))
Z=minus(F,scale(3,a))
l=scale(Q(1,4),Z)
K=minus(m,a)
z=Q(12,35); gcap=Q(1,500); old_pad=Q(1,1000)
rows=[(vec((-1,0,0,0)),0),(vec((1,-1,0,0)),0),
      (vec((0,1,-1,0)),0),(vec((0,0,0,-1)),0),(Y,1)]
rows.extend((scale(-1,w),-z) for w in [B1,B2,U,R,L2])
vertices=sorted({v for rs in combinations(rows,4)
                 if (v:=solve(rs)) is not None
                 and all(dot(a,v)<=b for a,b in rows)})
expected=[
    (Q(4,35),Q(1,7),Q(1,7),Q(1,5)),
    (Q(8,75),Q(26,175),Q(17,105),Q(34,175)),
    (Q(26,245),Q(36,245),Q(39,245),Q(48,245)),
    (Q(42,395),Q(82,553),Q(63,395),Q(108,553)),
    (Q(108,1015),Q(30,203),Q(162,1015),Q(198,1015))
]
assert vertices==sorted(expected)
for v in vertices:
    av,fv=dot(a,v),dot(F,v)
    lv=dot(l,v)
    theta=av-gcap; kappa=dot(K,v)+gcap
    sstar=dot(c,v)-dot(B2,v)-3*fv+4*z-Q(5,2)*old_pad
    margin3=38715994*theta-258845870*lv-10933840*kappa
    margin2=92*theta-486*lv-33*kappa
    marginplane=54*sstar-440*lv
    newbound=(9*av+5*fv)/8
    rank2=2*av+fv/3
    largeg=dot(L2,v)-gcap
    assert dot(Z,v)>=0 and theta>0
    assert all(x>0 for x in [margin3,margin2,marginplane])
    assert all(x<=z for x in [newbound,rank2,largeg,3*av])
    print("vertex",*(str(x) for x in v))
    print("bounds",newbound,rank2,largeg)
    print("strict determinant margins",margin3,margin2,marginplane)
print("All finite exact certificates passed.")


# Independent range audit for extending the analytic and original lattice
# estimates to z=12/35.  Uses the conventions in the companion manuscript.
L1=scale(3,a)
E=vec((Q(1,2),Q(-3,2),0,Q(5,2)))
V=vec((1,Q(1,3),Q(1,3),Q(2,3)))
widths=[minus(b,a),minus(c,a),minus(m,b)]
r0=minus(a,scale(Q(1,3),F))
base=rows[:5]+[(scale(-1,w),-z) for w in (B1,B2)]
def verts(rs):
    return sorted({x for cs in combinations(rs,4)
                   if (x:=solve(cs)) is not None
                   and all(dot(f,x)<=v for f,v in rs)})
def extrema(vs,f):
    t=[dot(f,x) for x in vs]
    return min(t),max(t)
old_union=sorted({x for O in (U,V)
                  for x in verts(base+[(scale(-1,O),-z)])})
analytic=(extrema(old_union,a)[0],
          extrema(old_union,minus(b,m))[1],
          extrema(old_union,minus(minus(F,E),scale(3,a)))[1])
assert analytic==(Q(1,10),-Q(1,35),-Q(11,40))
print("Old-union margins (min alpha, max beta-mu, max F-E-3alpha):",*analytic)
expected_rows=[
    (5,Q(1,35),Q(1,70),Q(113,2800),-Q(1,70),Q(748,2835)),
    (6,Q(1,35),Q(13,567),Q(1297,25200),-Q(38,945),Q(442,1575)),
    (1,Q(1,35),Q(1,35),Q(233,2800),-Q(2,35),Q(9,35)),
    (1,Q(1,35),Q(1,35),Q(233,2800),-Q(2,35),Q(9,35))
]
ix=0
for O in (U,V):
    for f,condition in ((E,minus(F,E)),(R,minus(E,F))):
        # Raw E>=F, optimized E<=F.
        P=verts(base+[(scale(-1,O),-z),(scale(-1,f),-z),(condition,0)])
        mw=min(extrema(P,w)[0] for w in widths)
        minors=min(extrema(P,minus(minus(minus(a,scale(2,r0)),w1),w2))[0]
                   for w1,w2 in combinations(widths,2))
        adaptive=min(extrema(P,minus(minus(minus(c,w),B2),scale(3,F)))[0]
                     +4*z-Q(5,2)*old_pad for w in widths[:2])
        ha2=extrema(P,vec((-1,-1,0,1)))[1]
        strip=max(extrema(P,m)[1],
                  extrema(P,plus(m,scale(2,plus(r0,widths[1]))))[1])
        ans=(len(P),mw,minors,adaptive,ha2,strip)
        assert ans==expected_rows[ix]
        assert mw>0 and minors>0 and adaptive>0 and ha2<0 and strip<z
        print("Old branch",ix,":",*ans)
        ix+=1
print("All earlier technical-range inequalities passed.")

