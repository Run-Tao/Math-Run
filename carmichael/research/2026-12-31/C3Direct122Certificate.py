from fractions import Fraction as Q
from itertools import combinations

def v(*a): return tuple(map(Q,a))
def add(*vs): return tuple(map(sum,zip(*vs)))
def mul(a,k): return tuple(x*k for x in a)
def sub(a,b): return add(a,mul(b,-1))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
A,B,C,M=v(1,0,0,0),v(0,1,0,0),v(0,0,1,0),v(0,0,0,1)
Vol,B1,B2=v(1,1,1,3),v(0,1,0,1),v(1,-1,0,2)
U,V=v(2,0,0,Q(2,3)),v(1,Q(1,3),Q(1,3),Q(2,3))
R=v(Q(1,6),-Q(1,2),Q(2,3),Q(3,2))
L1,L2,F=v(3,0,0,0),v(1,0,Q(2,3),Q(2,3)),v(0,0,1,1)
u1,u2,u3=sub(B,A),sub(C,A),sub(M,B)
r=sub(A,mul(F,Q(1,3))); vert=sub(add(A,B),M); wy=sub(M,A)

def solve(rows):
    mat=[list(f)+[b] for f,b in rows]
    for i in range(4):
        j=next((j for j in range(i,4) if mat[j][i]),None)
        if j is None: return None
        mat[i],mat[j]=mat[j],mat[i]
        d=mat[i][i];mat[i]=[x/d for x in mat[i]]
        for j in range(4):
            if i!=j:
                d=mat[j][i];mat[j]=[x-d*y for x,y in zip(mat[j],mat[i])]
    return tuple(row[-1] for row in mat)

def verts(Cn):
    out=set()
    for rows in combinations(Cn,4):
        x=solve(rows)
        if x is not None and all(dot(f,x)>=b for f,b in Cn):out.add(x)
    return out

l1,l2=Q(1789,2500),Q(8417,10000)
assert l1*l1>Q(1125,2197) and l2*l2>Q(243,343)
p1,p2=l1*Q(133,150),l2*Q(13,18)
f1=mul(v(-Q(2,5),-Q(2,5),-Q(11,15),Q(11,15)),l1)
f2=mul(v(-Q(1,3),-Q(1,3),-Q(2,3),Q(2,3)),l2)
ellstar=mul(sub(mul(wy,Q(1,8)),f1),1/(p1-Q(1,8)))
cap=mul(add(A,B),Q(1,2)); pad=Q(1,100000); loss=Q(1,1000000); eta=Q(1,1000)

def certificate(n):
    t=Q(1,3)+Q(1,n)
    base=[(A,0),(u1,0),(sub(C,B),0),(M,0),(mul(Vol,-1),-1),(B1,t),(B2,t),(R,t)]
    old=[(u1,0),(u2,0),(u3,0),
      *((sub(A,add(mul(r,2),a,b)),0) for a,b in combinations([u1,u2,u3],2)),
      *((sub(sub(sub(C,B2),mul(F,3)),u),4*t-Q(5,2)*eta) for u in [u1,u2]),
      (vert,0),(mul(M,-1),t),(mul(add(M,mul(r,2),mul(u2,2)),-1),t)]
    omin=[];nmin=[];bounds=[];counts=[]
    for bn,branch in [('U',U),('V',V)]:
        cb=base+[(branch,t)]
        ov=verts(cb);assert ov
        omin += [dot(f,x)+d for x in ov for f,d in old]
        assert all(dot(F,x)>=t for x in ov)
        for ln,lb in [('L1',L1),('L2',L2)]:
            for mode in ['star','cap1','cap2']:
                rd=sub(add(mul(cap,p1),f1),add(mul(cap,p2),f2)); cd=pad*(p1-p2)
                cn=cb+[(lb,t), (sub(cap,ellstar),pad) if mode=='star' else (sub(ellstar,cap),-pad)]
                if mode=='cap1':cn+=[(mul(rd,-1),-cd)]
                if mode=='cap2':cn+=[(rd,cd)]
                vs=verts(cn);counts.append((bn,ln,mode,len(vs)))
                for x in vs:
                    a,b,c,m=x;w=m-a
                    ell=dot(ellstar,x) if mode=='star' else dot(cap,x)-pad
                    q=(ell+w)/8
                    ru=p2*ell+dot(f2,x) if mode=='cap2' else p1*ell+dot(f1,x)
                    d3=(3*ell+w-b-c)/9;d4=(4*ell+w-b-c)/16;d2=(2*ell-b-c)/4
                    nmin += [ell-w,c-ell,ell+2*a-2*c,(a+b)/2-ell,w,a+b-m,ru,q-ell/5,q-d3,q-d4,q-d2]
                    bounds.append(a+b+c-ell+max(2*ru,ru+max(ell/5,w/5,q,d3,d4,d2,0))+3*loss)
    assert min(omin)>0 and min(nmin)>0 and max(bounds)<t
    return t,min(omin),min(nmin),max(bounds),t-max(bounds),counts


def convex_certificate(n=122):
    t=Q(1,3)+Q(1,n)
    base=[(A,0),(u1,0),(sub(C,B),0),(M,0),(mul(Vol,-1),-1),(B1,t),(B2,t),(R,t)]
    old=[(u1,0),(u2,0),(u3,0),
      *((sub(A,add(mul(r,2),a,b)),0) for a,b in combinations([u1,u2,u3],2)),
      *((sub(sub(sub(C,B2),mul(F,3)),u),4*t-Q(5,2)*eta) for u in [u1,u2]),
      (vert,0),(mul(M,-1),t),(mul(add(M,mul(r,2),mul(u2,2)),-1),t)]
    rho,tang=Q(71559,100000),Q(1,5)
    assert rho*rho>Q(1125,2197)
    p=rho*Q(133,150);rest=mul(v(-Q(2,5),-Q(2,5),-Q(11,15),Q(11,15)),rho)
    pad=Q(1,100000);loss=Q(1,1000000)
    omin=[];nmin=[];bounds=[];receipt=[]
    for bn,branch in [('U',U),('V',V)]:
        cb=base+[(branch,t)]
        allv=verts(cb)
        assert allv and all(dot(F,x)>=t for x in allv)
        omin += [dot(f,x)+d for x in allv for f,d in old]
        for ln,lb in [('L1',L1),('L2',L2)]:
            vs=verts(cb+[(lb,t)])
            for x in vs:
                a,b,c,m=x;w=m-a;f=dot(rest,x);base0=a+b+c
                lo=max(w,2*c-2*a)+pad;hi=c-pad
                lo=max(lo,(2*pad-f)/p)
                plines=[(0,0),(Q(1,5),0),(tang*tang,(1-tang)*(1-tang)*w/3),
                    (Q(1,8),(2*w-b-2*a+2*c)/16),(Q(3,16),(2*w-c)/16),
                    (Q(1,3),(w-b-c)/9),(Q(1,4),(w-b-c)/16),(Q(1,2),(-b-c)/4),
                    (1,-(a+b)/2)]
                lines=[(2*p-1,2*f+base0)]+[(p+q-1,f+s+base0) for q,s in plines]
                cand={lo,hi}
                for (p1,f1),(p2,f2) in combinations(lines,2):
                    if p1!=p2:cand.add((f2-f1)/(p1-p2))
                feasible=[(max(p*S+f for p,f in lines)+3*loss,S)
                          for S in cand if lo<=S<=hi]
                assert feasible
                bound,ell=min(feasible);ru=p*ell+f
                bounds.append(bound)
                nmin += [ell-w,c-ell,ell+2*a-2*c,w,a+b-m,ru]
                receipt.append((bn,ln,x,ell,bound))
    assert min(omin)>0 and min(nmin)>0 and max(bounds)<t
    return (t,min(omin),min(nmin),max(bounds),t-max(bounds),receipt)
res=convex_certificate(122)
print("t, old_min, new_min, max_bound, gap",*res[:5])
print("vertices",len(res[5]),"max",max(res[5],key=lambda x:x[4]))
print("PASS")
