#!/usr/bin/env python3
"""Finite exact certificate for direct 43/126 prism transfer.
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
z=Q(43,126); assert z==Q(1,3)+Q(1,126)
base=[(mul(a,-1),Q(0)),(sub(a,b),Q(0)),(sub(b,c),Q(0)),
      (mul(m,-1),Q(0)),(V0,Q(1)),(mul(B1,-1),-z),(mul(B2,-1),-z)]

def prism(v,u,th,lam):
    a,b,c,m=v
    k=m-a
    w=k+max(Q(0),u+2*a-2*c)
    H=b+c+w
    arch=th*(th+1)*u/2+(1+3*th)*(k+w)/6-th*H/2
    r=lam*max(Q(0),arch)
    hs=[max(u,k)/6,max(Q(0),u-(a+b)/2),k/5,u/12+k/8,
        (5*u+k-b-c)/25,(4*u+k-2*a-b+c)/25,
        (4*u+2*k-b-c)/16,(3*u+2*k-2*a-b+c)/16,
        Q(0)]
    rho=Q(7,8)
    hh=min(2*(u+k)+b+2*a-2*c,u+2*k+c)
    if hh<=0: return Q(9)
    hs.append((rho*u+k/rho)**2/(4*hh))
    for d in (2,3,4):
        for j in range(2,d+1):
            if (d,j)==(4,2): continue
            h=min(b+c+j*k,2*a+2*b-(b+c-u)*(d-j)+j*k)
            hs.append(max(Q(0),(d*(u+k)-h)/(d*d)))
    return a+b+c-u+r+max(r,max(hs))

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

peaks=[]; ix=0
expected_base=[(Q(7,72),Q(-1,42),Q(-155,576)),
               (Q(95,882),Q(-1,42),Q(-40,147))]
peakA=Q(2155047845654929229384313413,6315969648240000000000000000)
peakB=peakA
expected_peaks=[peakA,peakB,peakA,peakA]
expected_counts=[5,9,5,9]
for oi,O in enumerate((U,V)):
    rows=base+[(mul(O,-1),-z)]
    vb=verts(rows)
    assert vb
    margins=(min(x[0] for x in vb),
             max(dot(sub(b,m),x) for x in vb),
             max(dot(sub(sub(F,E),mul(a,3)),x) for x in vb))
    assert margins==expected_base[oi]
    assert margins[0]>0 and margins[1]<0 and margins[2]<0
    print('analytic base',oi,margins)
    for raw,(bound,cond) in enumerate(((F,sub(F,E)),(R,sub(E,F)))):
        # raw=0 for E>=F, raw=1 for F>=E
        P=verts(rows+[(mul(bound,-1),-z),(cond,Q(0))])
        th,lam=Q(161,200),Q(711477,10**6)
        assert lam>0 and lam**2*Q(8,9)*(th+Q(1,2))**3>1
        assert len(P)==expected_counts[ix]
        vals=[]
        for v in P:
            aa,bb,cc,mm=v; u=pick_u(v,th,lam)
            val=prism(v,u,th,lam)
            assert 0<u<=cc and cc-aa>0
            assert min(2*(u+mm-aa)+bb+2*aa-2*cc,u+2*(mm-aa)+cc)>0
            assert mm-aa>0 and mm-aa-bb-cc<0
            assert val+Q(1,100000)<z
            vals.append(val)
            print('vertex',*v,'u',u,'bound',val)
        peak=max(vals)
        assert peak==expected_peaks[ix]
        peaks.append(peak); ix+=1
        print('region peak',peak,'margin',z-peak)
assert ix==4
assert max(peaks)==peakB
assert z-max(peaks)==Q(402113665070770615686587,6315969648240000000000000000)>Q(1,100000)
print('GLOBAL',z,'peak',max(peaks),'margin',z-max(peaks))
print('All exact direct prism transfer checks passed.')
