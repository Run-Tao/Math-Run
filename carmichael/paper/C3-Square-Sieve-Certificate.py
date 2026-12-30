#!/usr/bin/env python3
"""Exact rational finite certificate for C3 square-sieve extension.
Every polytope lies in the nonnegative box cut by volume <= 1.
Each extremum of every linear expression is attained at one of its vertices.
Enumerates all 4-active constraints via exact Fractions; no floating-point or optimizer.
"""
from fractions import Fraction as F
from itertools import combinations
def row(a,b):return tuple(map(F,a)),F(b)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def solve(rows):
    m=[list(a)+[b] for a,b in rows]
    for i in range(4):
        p=next((j for j in range(i,4) if m[j][i]),None)
        if p is None:return None
        m[i],m[p]=m[p],m[i]
        v=m[i][i];m[i]=[x/v for x in m[i]]
        for j in range(4):
            if i!=j:
                v=m[j][i];m[j]=[x-v*y for x,y in zip(m[j],m[i])]
    return tuple(row[-1] for row in m)
def vertices(rows):
    return sorted(set(v for cs in combinations(rows,4)
           if (v:=solve(cs)) is not None and all(dot(a,v)<=b for a,b in rows)))
def ex(vs,f):return min(dot(f,x) for x in vs),max(dot(f,x) for x in vs)
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def scale(k,x):return tuple(k*y for y in x)
a=(1,0,0,0); c=(0,0,1,0); m=(0,0,0,1)
widths=((-1,1,0,0),(-1,0,1,0),(0,-1,0,1))
r0=(1,0,-F(1,3),-F(1,3))
hb2=(1,-1,0,2); mc=(0,0,1,1)
eta=F(1,1000)

def certify(target,sigma):
    base=[row((-1,0,0,0),0),row((1,-1,0,0),0),row((0,1,-1,0),0),row((0,0,0,-1),0),
          row((1,1,1,3),1),row((0,-1,0,-1),-target),row((-1,1,0,-2),-target)]
    old=[row((-2,0,0,-F(2,3)),-target),
         row((-1,-F(1,3),-F(1,3),-F(2,3)),-target)]
    new=[row((-3,0,0,0),-target),
         row((-1,0,-F(2,3),-F(2,3)),-target)]
    old_union=sorted(set(v for b in old for v in vertices(base+[b])))
    new_union=sorted(set(v for b in new for v in vertices(base+[b])))

    assert min(ex(old_union,w)[0] for w in widths)>0
    gap=min(ex(old_union,sub(sub(sub(a,scale(2,r0)),i),j))[0] for i,j in combinations(widths,2))
    assert gap>0
    # HB2 and MC >= target in the old union, so adaptive powers
    # G=X^(HB2-target+eta), S0=X^(2*(MC-target)+eta).
    # Need gamma - max(widths) - log G - 3/2 log S0 > 0.
    assert ex(old_union,hb2)[0]>=target
    assert ex(old_union,mc)[0]>=target
    vcoef=add(hb2,scale(3,mc))
    gap_adaptive=min(ex(old_union,sub(sub(c,w),vcoef))[0]+4*target for w in widths)
    assert gap_adaptive>F(5,2)*eta
    strip=max(ex(old_union,m)[1],ex(old_union,add(m,scale(2,add(r0,widths[1]))))[1])
    assert strip<target

    assert ex(new_union,(0,1,0,-1))[1]<0    # A/H exponent
    assert ex(new_union,(-1,0,0,1))[0]>0   # K exponent
    pH=ex(new_union,(-F(1,2),F(3,2),1,-F(3,2)))[0]
    pC=ex(new_union,(F(1,2),F(1,2),0,-F(1,2)))[0]
    assert min(pH,pC)>0                  # ratio A C/((H+C)sqrt H)

    # square sieve: Main F=CM, error E=P^sigma * K(H+C)sqrt H.
    errH=(F(1,2),-F(3,2),0,F(5,2))  # K H^(3/2)
    errC=(-F(1,2),-F(1,2),1,F(3,2)) # K C H^(1/2)
    boundH=scale(F(1,sigma+1),add(scale(sigma,mc),errH))
    boundC=scale(F(1,sigma+1),add(scale(sigma,mc),errC))
    maxH=ex(new_union,boundH)[1];maxC=ex(new_union,boundC)[1]
    assert maxH<=target and maxC<=target
    print(f"target {target}, auxiliary-error power {sigma}")
    print("old branch vertices",len(old_union),"new branch vertices",len(new_union))
    print("strict minors margin",gap,"adaptive CRT margin",gap_adaptive,"zero-strip count exponent",strip)
    print("P0 numerator strict exponent margin",min(pH,pC))
    print("square-sieve exponents",maxH,maxC)
    print("all exact rational checks passed.\n")
certify(F(10,29),4)
certify(F(32,93),2)

def certify_full_interval(target):
    base=[row((-1,0,0,0),0),row((1,-1,0,0),0),row((0,1,-1,0),0),row((0,0,0,-1),0),
          row((1,1,1,3),1),row((0,-1,0,-1),-target),row((-1,1,0,-2),-target)]
    old=[row((-2,0,0,-F(2,3)),-target),
         row((-1,-F(1,3),-F(1,3),-F(2,3)),-target)]
    new=[row((-3,0,0,0),-target),
         row((-1,0,-F(2,3),-F(2,3)),-target)]
    Vo=sorted(set(v for b in old for v in vertices(base+[b])))
    Vn=sorted(set(v for b in new for v in vertices(base+[b])))
    assert min(ex(Vo,w)[0] for w in widths)>0
    gap=min(ex(Vo,sub(sub(sub(a,scale(2,r0)),i),j))[0] for i,j in combinations(widths,2))
    assert gap>0
    assert ex(Vo,hb2)[0]>=target and ex(Vo,mc)[0]>=target
    adaptive=min(ex(Vo,sub(sub(c,w),add(hb2,scale(3,mc))))[0]+4*target for w in widths)
    assert adaptive>F(5,2)*eta
    strip=max(ex(Vo,m)[1],ex(Vo,add(m,scale(2,add(r0,widths[1]))))[1])
    assert strip<target
    assert ex(Vn,(0,1,0,-1))[1]<0     # A/H
    assert ex(Vn,(-2,2,1,-2))[1]<0    # C/H²
    Hmore=row((-1,1,1,-1),0)
    Cmore=row((1,-1,-1,1),0)
    VH=sorted(set(v for b in new for v in vertices(base+[b,Hmore])))
    VC=sorted(set(v for b in new for v in vertices(base+[b,Cmore])))
    assert ex(VH,(-F(1,2),F(3,2),1,-F(3,2)))[0]>0
    assert ex(VC,(0,1,F(1,2),-1))[0]>0
    F_H=(F(1,6),-F(1,2),F(2,3),F(3,2))
    F_C=(0,-F(1,3),F(5,6),F(4,3))
    maxH=ex(VH,F_H)[1];maxC=ex(VC,F_C)[1]
    assert maxH<=target and maxC<=target
    print("full-interval target",target,"margin minors",gap,"margin adaptive CRT",adaptive)
    print("full-interval exponent maxima",maxH,maxC,"all checks passed")
certify_full_interval(F(11,32))

def certify_uniform_period(target):
    base=[row((-1,0,0,0),0),row((1,-1,0,0),0),row((0,1,-1,0),0),row((0,0,0,-1),0),
          row((1,1,1,3),1),row((0,-1,0,-1),-target),row((-1,1,0,-2),-target)]
    old=[row((-2,0,0,-F(2,3)),-target),
         row((-1,-F(1,3),-F(1,3),-F(2,3)),-target)]
    new=[row((-3,0,0,0),-target),
         row((-1,0,-F(2,3),-F(2,3)),-target)]
    raw=(F(1,2),-F(3,2),0,F(5,2)) # K H^(3/2)
    opt=(F(1,6),-F(1,2),F(2,3),F(3,2)) # (CM)^2/3 (KH^1.5)^1/3
    old_union=sorted(set(v for b in old for v in vertices(base+[b])))
    assert ex(old_union,a)[0]>0
    assert ex(old_union,(0,1,0,-1))[1]<0 # A/H
    assert ex(old_union,sub(sub(mc,raw),scale(3,a)))[1]<0 # Popt<A
    count=0
    for i,oldb in enumerate(old):
        for j,f in enumerate([raw,opt]):
            # P optimum smaller than 1: use polylog P and raw error; else optimize.
            sense=sub(mc,raw) if j==0 else sub(raw,mc)
            cs=base+[oldb,row(scale(-1,f),-target),row(sense,0)]
            vs=vertices(cs)
            print("uniform period target",target,"old branch",i,"sieve branch",j,"vertices",len(vs))
            if not vs:continue
            assert min(ex(vs,w)[0] for w in widths)>0
            gap=min(ex(vs,sub(sub(sub(a,scale(2,r0)),x),y))[0] for x,y in combinations(widths,2))
            assert gap>0
            assert ex(vs,hb2)[0]>=target and ex(vs,mc)[0]>=target
            # D=0 and I!=0 line lengths O(B/A); permit larger C/A.
            adaptive=min(ex(vs,sub(sub(c,x),add(hb2,scale(3,mc))))[0]+4*target for x in widths[:2])
            assert adaptive>F(5,2)*eta
            assert ex(vs,(-1,-1,0,1))[1]<0 # H/a^2; vertical lines unique
            assert max(ex(vs,m)[1],ex(vs,add(m,scale(2,add(r0,widths[1]))))[1])<target
            print("minors gap",gap,"CRT margin",adaptive)
            for cap,form in zip(new,[(3,0,0,0),(1,0,F(2,3),F(2,3))]):
                live=vertices(cs+[cap])
                if live:
                    assert ex(live,form)[1]<=target
                    count+=len(live)
                    print("remaining equality vertices",live)
    print("All uniform-period exact checks passed; equality vertices",count)
certify_uniform_period(F(58,169))

