#!/usr/bin/env python3
"""Exact rational check for the conditional C3 arc transfer.
Linear algebra adapted from Dot, research/2026-12-30/c3_square_sieve_certificate.py.
Checks only exponent identities and finite vertex conditions.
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
if not __debug__:
    raise SystemExit("Run without -O so all assertions are enabled.")
b=(0,1,0,0); Y=(1,1,1,3); B1=add(b,m)
U=(2,0,0,F(2,3));V=(1,F(1,3),F(1,3),F(2,3))
R=(F(1,6),-F(1,2),F(2,3),F(3,2));L2=add(a,scale(F(2,3),mc)); L1=scale(3,a)
E=(F(1,2),-F(3,2),0,F(5,2))
def domain(z,extra):
 return vertices([row((-1,0,0,0),0),row((1,-1,0,0),0),row((0,1,-1,0),0),row((0,0,0,-1),0),row(Y,1)]+[row(scale(-1,f),-z) for f in [B1,hb2]+extra])
def check(z,vs):
 norm=[min(ex(vs,w)[0] for w in widths),min(ex(vs,sub(sub(sub(a,scale(2,r0)),x),y))[0] for x,y in combinations(widths,2)),min(ex(vs,sub(sub(c,x),add(hb2,scale(3,mc))))[0]+4*z for x in widths[:2]),-ex(vs,(-1,-1,0,1))[1],z-max(ex(vs,m)[1],ex(vs,add(m,scale(2,add(r0,widths[1]))))[1])]
 print('margins',len(vs),*norm)
 return norm

z=F(12,35)
assert check(z,domain(z,[U,R]))==[F(1,35),F(1,70),F(3,70),F(1,70),F(14,225)]
vs=domain(z,[U,R,L2])
G=sub(L1,add(b,c))
print('core',len(vs),'Gamma exponent range',ex(vs,G))
assert len(vs)==5 and ex(vs,G)==(F(1,105),F(2,35))
assert ex(vs,sub(add(b,c),m))[0]>0
for v in vs: print(*(str(i) for i in v))
delta=sub(c,b)
assert scale(18,R)==sub(sub(sub(scale(24,Y),scale(45,B1)),scale(7,L1)),scale(12,delta))
assert scale(18,R)==sub(sub(sub(scale(24,Y),scale(31,B1)),scale(21,V)),scale(5,delta))
# Cleared identities below have degree at most two in s.
for s in [F(0),F(1,2),F(1)]:
 W=add(scale(1-s,U),scale(s,V))
 assert W==sub(U,scale(s/3,G))
 assert add(add(scale(158-127*s,B1),scale(6,W)),add(scale(90-75*s,L2),scale(84-66*s,R)))==scale(116-92*s,Y)
 d=169-134*s
 t=(58-46*s)/d
 p=scale(1/d,(18-14*s,25-20*s,27-22*s,33-26*s))
 assert dot(Y,p)==1
 assert all(dot(f,p)==t for f in [B1,W,L2,R])
 assert dot(hb2,p)==t+1/d
 assert dot(mc,p)==t+2*(1-s)/d
 assert dot(G,p)==2/d
 assert F(58,169)-t==2*s/(169*d)
 print('tested parameter',s,'target',t)
