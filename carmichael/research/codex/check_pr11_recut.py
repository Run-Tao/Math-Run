"""PR #11 reconstructed from the height formulas, with and without C3-411.
No import of the 175/176 programs, witness search or numerical optimizer.
Standard library. Run python -I -B check_pr11_recut.py.
"""
from fractions import Fraction as Q
from itertools import product,combinations
from functools import lru_cache

if not __debug__:
    raise RuntimeError("run without -O")
Z=Q(179,528)
PAD=Q(1,100000)
LOSS=Q(3,10**6)
TH=Q(21,25)
RHO=Q(163813,250000)
WT=Q(18,25)
GRID=10**6
assert RHO*((1+TH)**2/2-Q(1,6))==1+Q(1799,937500000)
assert all((3-i)*WT+2-j>=Q(7,25) for i in range(6) for j in range(3)
           if i+j<=5 and (i,j)!=(3,2))


# Eliminate m via the active volume or any other pivot. All forms are >= 0.
def solve(rows):
    x=[list(map(Q,t)) for t in rows]
    for j in range(4):
        h=next((k for k in range(j,4) if x[k][j]),None)
        if h is None:
            return
        x[j],x[h]=x[h],x[j]
        x[j]=[v/x[j][j] for v in x[j]]
        for k in range(j+1,4):
            if x[k][j]:
                x[k]=[v-x[k][j]*w for v,w in zip(x[k],x[j])]
    sol=[]
    for row in reversed(x):
        sol.insert(0,-row[4]-sum(a*b for a,b in zip(row[4-len(sol):4],sol)))
    return tuple(sol)


@lru_cache(None)
def intersect(rows):
    return solve(rows)


def verts(rows):
    found=set()
    for q in combinations(rows,4):
        v=intersect(q)
        if v and all(t[-1]+sum(x*y for x,y in zip(t,v))>=0 for t in rows):
            found.add(v)
    return sorted(found)


def polys(z,cut):
    core=[(1,0,0,0,0),(-1,1,0,0,0),(0,-1,1,0,0),(0,0,0,1,0),
          (-1,-1,-1,-3,1),(0,1,0,1,-z),(1,-1,0,2,-z)]
    for o in [(6,0,0,2,-3*z),(3,1,1,2,-3*z)]:
        for a,b,c,m in verts(core+[o]):
            assert min(a,m-b,2*a-b,b-a,a+b+c-m)>0
            assert 3*a>=2*c-a+3*b-3*m
        for old in [[(1,-3,-2,3,0),(0,0,1,1,-z)],
                    [(-1,3,2,-3,0),(1,-3,4,9,-6*z)]]:
            for near in (True,False):
                split=(0,1,-1,0,Q(1,125)) if near else (0,-1,1,0,-Q(1,125))
                additions=([[(1,-1,-1,1,0),(5,-5,0,8,-4*z)],
                            [(-1,1,1,-1,0),(1,-1,4,4,-4*z)]] if cut else [[]])
                for extra in additions:
                    yield near,verts(core+[o,split]+old+extra)


# Return the ordinary, new quadratic and exceptional costs. Use the signed
# width and signed r branches separately to reconstruct all supporting lines.
def terms(v,x,near,high,positive):
    a,b,c,m=v
    k=m-a
    w=k+(x+2*(a-c) if high else 0)
    B=b+c
    D=2*(a+b)
    J=D+k-B
    e=(TH**2+TH+Q(1,3))*x/2+(TH/2+Q(1,3))*J-(TH/2+Q(1,6))*D
    r=RHO*e if positive else Q(0)

    def ordinary(d,height):
        return (d*(x+k)-height)/(d*d)

    def projection(i,j,h,actual,t=Q(3,4)):
        weight=i*t+j
        assert i*t+j>=actual
        return ((t*w+x)*weight-t*(h+actual*w))/(weight*weight)

    caps=[Q(0),r,k-b,x/9,k/9,k/6]
    for d in (7,8):
        caps.extend([k/d,x/(4*(d-3))+k/12])
    for d in range(2,9):
        for j in range(max(2,d-1),d+1):
            caps += [ordinary(d,j*k+h) for h in (B,D-(d-j)*(B-x))]
    for d in (7,8):
        for h in (2*x+b+2*a-2*c,x+c,B,x+D-B):
            caps.append(ordinary(d,(d-2)*k+h))
    # d=4,5,6. Constant, linear and repeated-specialization bounds.
    for d,j in [(4,2),(5,3)]:
        caps.append(ordinary(d,j*k+D))
        for h in (j*B,x+D+(j-2)*B):
            for t in range(j):
                caps.append(projection(d+j-1-t,t,h,j))
    for d,n in [(4,1),(4,2),(5,3),(6,3)]:
        caps.append(ordinary(d,2*k+2*D-n*(B-x)))
    caps += [ordinary(6,2*k+h) for h in (4*x+b+4*a-4*c,3*x+c)]
    caps += [ordinary(6,4*k+h) for h in (B,x+D-B)]
    caps.append(projection(5,4,2*x+3*B,4))
    caps += [projection(4,3,h,3) for h in (2*x+2*a+3*b,x+2*b+3*c)]
    for d,j in ((5,2),(6,2),(6,3)):
        for i in range(d-j,d+1):
            height=(j if i+j==d else 0)*k+(i-1)*(D+k)-i*(B-x)
            for dd in range(i,i+j):
                caps.append((dd*(k+w)-height)/(dd*dd))
    quartic=[projection(3,2,h,2,WT) for h in (2*x+D-c,x+B+c)]
    price=a+B-x+r
    if not near:
        return [price+h for h in caps+quartic],[],[]
    return ([price+h for h in caps],[price+quartic[1]],
            [a+c+r+h for h in [Q(0)]+quartic])


def lines(v,near):
    blocks=[{}, {}, {}]
    for high,pos in product((False,True),repeat=2):
        values=[terms(v,Q(u),near,high,pos) for u in (0,1)]
        for d0,v0,v1 in zip(blocks,*values):
            for y0,y1 in zip(v0,v1,strict=True):
                slope=y1-y0
                d0[slope]=max(d0.get(slope,y0),y0)
    return [list(x.items()) for x in blocks]


def minimize(L,lo,hi,discrete):
    # Upper hull in order of increasing slope. Grid optimum is one of the
    # two grid points bracketing a continuous minimizer, or the boundary.
    top={}
    for m,b in L:
        top[m]=max(top.get(m,b),b)
    hull=[]
    for m,b in sorted(top.items()):
        while hull:
            prev,c,start=hull[-1]
            s=(c-b)/(m-prev)
            if start is None or s>start:
                break
            hull.pop()
        hull.append((m,b,s if hull else None))
    u=next((lo if start is None else start for m,b,start in hull if m>=0),hi)
    u=min(hi,max(lo,u))
    choices={u}
    if discrete:
        ll=(GRID*lo).__ceil__(); hh=(GRID*hi).__floor__()
        if ll>hh:
            return
        choices={Q(min(hh,max(ll,v)),GRID) for v in
                 ((GRID*u).__floor__(),(GRID*u).__ceil__())}
    return min((max(m*t+b for m,b,_ in hull),t) for t in choices)


@lru_cache(None)
def best(v,near,mode):
    a,b,c,m=v
    assert min(m-a,a+b+c-m,b-4*c/5,c-a)>0
    reg,good,exc=lines(v,near)
    k=WT/(3*WT+2)**2
    w=b+2*a-3*c
    if not near:
        val,u=minimize(reg,PAD,c-PAD,mode=="grid")
        return val+LOSS,u,Q(0)
    if mode=="grid":
        results=[]
        for d in [Q(i,1000) for i in range(1,26,2)]+[Q(109,5000)]:
            L=reg+[(x,y-k*d) for x,y in good]+[(x,y+2*d) for x,y in exc]
            rec=minimize(L,max(PAD,d-w+PAD),c-d-PAD,True)
            if rec:
                val,u=rec
                results.append((val+LOSS,u,d))
        return min(results)
    # Eliminate delta: max(g-k*delta, e+2*delta), with
    # PAD <= delta <= min(c-u-PAD,w+u-PAD).
    L=reg+[(m,b0+2*PAD) for m,b0 in exc]
    for g,h in good:
        L.extend([(g+k,h-k*(c-PAD)),(g-k,h-k*(w-PAD))])
        L.extend([((2*g+k*l)/(2+k),(2*h+k*j)/(2+k)) for l,j in exc])
    val,u=minimize(L,max(PAD,2*PAD-w),c-2*PAD,False)
    delta=max([PAD]+[(m*u+b0-val)/k for m,b0 in good])
    assert delta<=min(c-u-PAD,w+u-PAD)
    assert max(m*u+b0+2*delta for m,b0 in exc)<=val
    return val+LOSS,u,delta


def run(z,cut,mode):
    counts=[]
    worst=[]
    margin=[]
    for near,vs in polys(z,cut):
        counts.append(len(vs))
        for v in vs:
            cost,u,d=best(v,near,mode)
            a,b,c,m=v
            worst.append((cost,v,u,d))
            margin.append(min(m-a,a+b+c-m,b-4*c/5,c-a,u,c-u))
            if near:
                margin.append(min(d,c-u-d,b+2*a-3*c+u-d))
    w=max(worst)
    assert min(margin)>0 and w[0]<=z
    print("411" if cut else "original",mode,counts,"min margin",min(margin))
    print("  cost",w[0],"point",*w[1],"u",w[2],"delta",w[3],"gap",z-w[0])
    if not cut and mode=="grid":
        assert counts==[8,5,10,11]*2 and min(margin)==Q(111,11000000)
        assert w[0]==Q(6203609845607873519,18299531250000000000)
    return w


def limit():
    # The old corner has B1=F=R=z. Use the positive r and W branches.
    k=WT/(3*WT+2)**2
    def constraints(z,x):
        b=Q(1,7)
        a=b+1-3*z
        K=z-b-a
        r=RHO*((TH*(TH+1)/2+Q(1,6))*x+
               (TH/2+Q(1,3))*K-TH*b+(a-b)/3)
        W=K+x+2*(a-b)
        P=(3*WT**2*W+2*x+(2*x-3*b)*WT)/(3*WT+2)**2
        first=a+2*b-x+2*r
        # delta disappears from this convex combination.
        joint=(2*(a+2*b-x+r+P)+k*(a+b+r+P))/(2+k)
        return first+LOSS-z,joint+LOSS-z
    A,B=constraints(Q(0),Q(0))
    U,V=(n-v for n,v in zip(constraints(Q(0),Q(1)),(A,B)))
    C,D=(n-v for n,v in zip(constraints(Q(1),Q(0)),(A,B)))
    assert U>0>V and U*D-V*C<0
    z=(V*A-U*B)/(U*D-V*C)
    x=-(A+C*z)/U
    assert constraints(z,x)==(0,0)
    print("old fixed-budget threshold",z,"u",x,"slopes",U,V)
    return z,x


if __name__=="__main__":
    for mode in ("grid","continuous"):
        assert run(Z,False,mode)==run(Z,True,mode)
    threshold,x=limit()
    for cut in (False,True):
        cost,v,u,d=run(threshold,cut,"continuous")
        assert cost==threshold and x==u
    print("PASS. PR #11 finite budget and recut.")
