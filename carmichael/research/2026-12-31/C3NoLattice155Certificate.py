#!/usr/bin/env python3
"""Finite exact certificate for direct 158/465 prism transfer.
Checks rational regions/exponents only, not analytic determinant proof."""
from fractions import Fraction as Q
from itertools import combinations
assert __debug__

def vec(*a): return tuple(map(Q,a))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,k): return tuple(k*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def solve(rows):
    A=[list(f)+[rhs] for f,rhs in rows]
    for i in range(4):
        p=next((j for j in range(i,4) if A[j][i]),None)
        if p is None: return None
        A[i],A[p]=A[p],A[i]
        q=A[i][i]; A[i]=[x/q for x in A[i]]
        for j in range(4):
            if j!=i:
                q=A[j][i]; A[j]=[x-q*y for x,y in zip(A[j],A[i])]
    return tuple(r[-1] for r in A)
def verts(rows):
    return sorted({v for rs in combinations(rows,4)
                   if (v:=solve(rs)) is not None
                   and all(dot(f,v)<=rhs for f,rhs in rows)})

a,b,c,m=vec(1,0,0,0),vec(0,1,0,0),vec(0,0,1,0),vec(0,0,0,1)
V0=vec(1,1,1,3); B1=add(b,m); B2=vec(1,-1,0,2)
U=vec(2,0,0,Q(2,3)); V=vec(1,Q(1,3),Q(1,3),Q(2,3))
F=add(c,m); E=vec(Q(1,2),Q(-3,2),0,Q(5,2))
R=vec(Q(1,6),Q(-1,2),Q(2,3),Q(3,2))
z=Q(158,465); assert z==Q(1,3)+Q(1,155)
base=[(mul(a,-1),Q(0)),(sub(a,b),Q(0)),(sub(b,c),Q(0)),
      (mul(m,-1),Q(0)),(V0,Q(1)),(mul(B1,-1),-z),(mul(B2,-1),-z)]

def prism(v,u,th,lam):
    a,b,c,m=v; k=m-a
    w=k+max(Q(0),u+2*a-2*c)
    bc=b+c; D0=2*a+b-c; g=min(b+2*a-2*c,c-u)
    H=bc+w
    r=lam*max(Q(0),th*(th+1)*u/2+(1+3*th)*(k+w)/6-th*H/2)
    hs=[Q(0),k-b,(2*u-bc)/4,(2*u-2*a-2*b)/4,(3*u+k-bc)/9,(2*u+k-2*a-b+c)/9,
        (4*u+k-bc)/16,(3*u+k-2*a-b+c)/16,(4*k-b)/16,
        (6*w+13*u-6*a-6*b)/64,(3*u+2*k-4*a-3*b+c)/16,(8*u+3*w-3*bc)/32,
        (3*u+2*k-bc)/16,(2*u+2*k-4*a-2*b+2*c)/16,(44*u+27*w-12*bc-12*g)/289,
        (5*k-b)/25,(2*u+4*k-bc)/25,(2*u+3*k-4*a-b+3*c)/25,
        (45*w+16*u-12*D0)/361,(54*w+16*u-24*D0)/484,
        (33*w+92*u-36*bc)/529,(33*w+80*u-24*a-36*b-12*c)/529,(16*w+24*u-6*bc)/196,
        (3*u+2*k-b)/25,(3*u+2*k-4*a-2*b+2*c)/25,(3*w+6*u-2*bc)/48,
        (5*u+k-bc)/25,(4*u+k-2*a-b+c)/25,(u+5*k)/36,(9*u+16*k)/147,max(u,k)/10]
    for d in range(6,10):
        i=d-1;j=d-2
        hs += [(d*k-b)/d**2,(d*u+k-bc)/d**2,((d-1)*u+k-2*a-b+c)/d**2,
               ((d-1)*u+2*k-bc)/d**2,((d-2)*u+2*k-4*a-2*b+2*c)/d**2,
               (9*i*w+16*j*u-12*((j-1)*(bc-u)+g))/(3*i+4*j)**2]
    P=max(hs)
    return a+b+c-u+r+max(r,P)

def pick_u(v,th,lam):
    # Exact search for an admissible point; verification below is sufficient.
    a,b,c,m=v
    q=10**6*(c-Q(1,100000))
    lo,hi=1,q.numerator//q.denominator
    assert lo<=hi
    while lo<hi:
        i=(lo+hi)//2
        if prism(v,Q(i,10**6),th,lam)<=prism(v,Q(i+1,10**6),th,lam): hi=i
        else: lo=i+1
    return Q(lo,10**6)

peaks=[]; counts=[]
for O in (U,V):
    rows=base+[(mul(O,-1),-z)]
    vb=verts(rows)
    assert min(x[0] for x in vb)>0 and max(dot(sub(b,m),x) for x in vb)<0 and max(dot(sub(sub(F,E),mul(a,3)),x) for x in vb)<0
    for bound,cond in ((F,sub(F,E)),(R,sub(E,F))):
        P=verts(rows+[(mul(bound,-1),-z),(cond,Q(0))])
        counts.append(len(P))
        th,lam=Q(411,500),Q(697797,1000000)
        assert lam**2*Q(8,9)*(th+Q(1,2))**3>1
        vals=[]
        for v in P:
            aa,bb,cc,mm=v; u=pick_u(v,th,lam)
            val=prism(v,u,th,lam)
            assert 0<u<=cc and cc-aa>0 and mm-aa>0 and aa+bb+cc-mm>0 and 2*aa-cc>0
            assert val+Q(1,100000)<z
            vals.append((val,v,u))
            print('vertex',*v,'u',u,'bound',val)
        peaks.append(max(vals))
assert counts==[5,9,5,9]
p=max(peaks)
assert p[0]==Q(2303458988387671981,6781250000000000000)
assert z-p[0]==Q(2123034836984057,20343750000000000000)>Q(1,10000)
print('GLOBAL',z,'PEAK',p,'MARGIN',z-p[0],float(z-p[0]))
print('Exact n155 certificate passed.')
