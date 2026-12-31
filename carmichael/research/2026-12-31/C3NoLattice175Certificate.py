#!/usr/bin/env python3
"""Exact rational certificate for candidate C3 exponent 178/525 (n=175).
Finite transfer only; analytic determinant, height, and resonance proofs separate."""
from fractions import Fraction as Q
from itertools import combinations
assert __debug__
def vec(*a): return tuple(map(Q,a))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,k): return tuple(k*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def solve(rows):
    M=[list(v)+[rhs] for v,rhs in rows]
    for i in range(4):
        p=next((j for j in range(i,4) if M[j][i]),None)
        if p is None:return None
        M[i],M[p]=M[p],M[i]
        s=M[i][i]; M[i]=[x/s for x in M[i]]
        for j in range(4):
            if i!=j:
                s=M[j][i];M[j]=[x-s*y for x,y in zip(M[j],M[i])]
    return tuple(r[-1] for r in M)
def verts(rows):
    return sorted({v for rs in combinations(rows,4) if (v:=solve(rs)) is not None
        and all(dot(f,v)<=rhs for f,rhs in rows)})
a,b,c,m=vec(1,0,0,0),vec(0,1,0,0),vec(0,0,1,0),vec(0,0,0,1)
V0=vec(1,1,1,3); B1=add(b,m); B2=vec(1,-1,0,2)
U=vec(2,0,0,Q(2,3)); V=vec(1,Q(1,3),Q(1,3),Q(2,3))
F=add(c,m); E=vec(Q(1,2),Q(-3,2),0,Q(5,2)); R=vec(Q(1,6),Q(-1,2),Q(2,3),Q(3,2))
z=Q(178,525); assert z==Q(1,3)+Q(1,175)
base=[(mul(a,-1),Q(0)),(sub(a,b),Q(0)),(sub(b,c),Q(0)),
      (mul(m,-1),Q(0)),(V0,Q(1)),(mul(B1,-1),-z),(mul(B2,-1),-z)]
theta,rho=Q(41,50),Q(671355,1000000)
cfact=(theta+1)**2/2-Q(1,6)
assert cfact==Q(22343,15000) and rho*cfact>1
pad=Q(1,100000); loss=Q(3,1000000); split=Q(1,125)
def pj(i,j,t,Hx,J,u,W):
    assert i*t*t+(j-J)*t>=0
    return (i*W*t*t+j*u+(i*u+j*W-Hx-J*W)*t)/(i*t+j)**2
def bounds(v,u,delta,near):
    a,b,c,m=v
    K=m-a; W=K+max(Q(0),u+2*a-2*c)
    # Alternate integral chart, universal factorial arch.
    Ealt=(theta*(theta+1)/2+Q(1,6))*u+(theta/2+Q(1,3))*K-theta*(b+c)/2+(a-c)/3
    r=rho*max(Q(0),Ealt)
    P=[Q(0),u/9,K/9,K/7,u/16+K/12,K/8,u/20+K/12,K-b,K/6,
       (6*u+2*K-b-c)/36,(5*u+2*K-2*a-b+c)/36,
       (2*u+2*K-4*a-2*b+2*c)/16,(4*u+2*K-2*a-2*b)/16,
       (3*u+2*K-4*a-3*b+c)/16]
    qb=[pj(3,2,Q(3,4),Hx,2,u,W) for Hx in (2*u+2*a+2*b-c,u+b+2*c)]
    if near:
        P.append(pj(3,2,Q(3,4),u+b+2*c+delta,2,u,W))
    else:
        P.extend(qb)
    for Hx in (2*(b+c),u+2*(a+b)):
        for i,j in ((4,1),(5,0)): P.append(pj(i,j,Q(3,4),Hx,2,u,W))
    # Singular d5,d6, and remaining smooth full top d6,j4.
    P.extend([(2*u+3*K-4*a-b+3*c)/25,
              (2*u+4*K-b-4*a+4*c)/36,(3*u+4*K-c)/36,
              (3*u+4*K-4*a-b+3*c)/36,
              pj(5,4,Q(3,4),2*u+3*(b+c),4,u,W)])
    # Smooth second projection, actual x-degree i and residual total degree dd.
    for d,j in ((5,2),(6,2),(6,3)):
        for i in range(d-j,d+1):
            tau=j if i==d-j else 0
            H=tau*K+(i-1)*(2*a+2*b+K)-i*(b+c-u)
            for dd in range(i,i+j): P.append((dd*(K+W)-H)/dd**2)
    # Smooth d5,j3 full and missing leading x2y3 terms.
    for Hx in (2*u+2*a+3*b,u+2*b+3*c):
        P.append(pj(4,3,Q(3,4),Hx,3,u,W))
    P.append((5*u+2*K-2*a-2*b)/25)
    for Hx in (3*(b+c),u+2*a+3*b+c):
        for i,j in ((5,2),(6,1),(7,0)):
            P.append(pj(i,j,Q(3,4),Hx,3,u,W))
    # Ordinary height bounds.
    for d in range(2,9):
        for j in range(2,d+1):
            if (d,j)==(4,2) or (d>=5 and j<d-1): continue
            H=min(b+c+j*K,2*a+2*b-(b+c-u)*(d-j)+j*K)
            P.append((d*(u+K)-H)/d**2)
    # d7,d8 with y-degree d-2: quadratic leading-coefficient congruence.
    for d in (7,8):
        P.extend([((d-2)*u+2*K-b-2*a+2*c)/d**2,
                  ((d-1)*u+2*K-c)/d**2,
                  (d*u+2*K-b-c)/d**2,
                  ((d-1)*u+2*K-2*a-b+c)/d**2])
    # Good-block and nonpersistent budget. Bad blocks count only smooth
    # p22-present quartic factors via the original full-content bound.
    val=a+b+c-u+r+max(r,max(P))
    if near:
        # For actual rare-block curves exponent qb, root factor count r per
        # exceptional block. A negative qb bound is safely clamped to zero.
        val=max(val,a+c+2*delta+r+max(Q(0),max(qb)))
    return val+loss
def pick(v,near):
    a,b,c,m=v
    best=None
    for dd in (range(1,26,2) if near else (1,)):
        delta=Q(dd,1000)
        lo,hi=pad,c-pad
        if near:
            lo=max(lo,delta-b-2*a+3*c+pad)
            hi=min(hi,c-delta-pad)
        l=(10**6*lo).__ceil__(); h=(10**6*hi).__floor__()
        if l>h: continue
        while l<h:
            i=(l+h)//2
            if bounds(v,Q(i,10**6),delta,near)<=bounds(v,Q(i+1,10**6),delta,near):h=i
            else:l=i+1
        u=Q(l,10**6); val=bounds(v,u,delta,near)
        if best is None or val<best[0]:best=(val,u,delta)
    assert best is not None
    return best
peaks=[]; counts=[]; oldmin=None; newmin=None; worst=None
for O in (U,V):
    rows=base+[(mul(O,-1),-z)]
    vb=verts(rows); assert vb
    for v in vb:
        aa,bb,cc,mm=v
        x=min(aa,mm-bb,3*aa-dot(sub(F,E),v))
        oldmin=x if oldmin is None else min(x,oldmin)
        assert x>0
    for bound,cond in ((F,sub(F,E)),(R,sub(E,F))):
        for near in (True,False):
            ss=(sub(c,b),split) if near else (sub(b,c),-split)
            P=verts(rows+[(mul(bound,-1),-z),(cond,Q(0)),ss])
            counts.append(len(P)); assert P
            vals=[]
            for v in P:
                aa,bb,cc,mm=v
                val,u,delta=pick(v,near)
                mar=min(mm-aa,aa+bb+cc-mm,bb-Q(4,5)*cc,cc-aa,u,cc-u)
                if near:mar=min(mar,delta,cc-u-delta,bb+2*aa-3*cc+u-delta)
                assert mar>0 and val<z
                newmin=mar if newmin is None else min(mar,newmin)
                vals.append(val)
                if worst is None or val>worst[0]:worst=(val,v,u,delta,near)
                print("vertex",near,*v,"u",u,"delta",delta,"bound",val)
            peaks.append(max(vals))
assert counts==[8,5,10,11,8,5,10,11]
assert oldmin==Q(3,175) and newmin==Q(9,875000)
peak=max(peaks)
assert peak==Q(37078884167611,109375000000000)
assert z-peak==Q(13347497167,328125000000000)>Q(1,100000)
print("GLOBAL",z,"peak",peak,"margin",z-peak,"oldmin",oldmin,"newmin",newmin,"worst",worst)
print("All exact factorial/resonance checks passed.")
