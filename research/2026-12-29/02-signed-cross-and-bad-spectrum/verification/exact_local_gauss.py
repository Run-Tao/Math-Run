"""Exact finite cyclotomic checks of local Gauss magnitudes and CRT triple phase cancellation.
No floating-point operation in comparisons. This does not prove the infinite analytic estimates.
Requires Python 3 + sympy (only cyclotomic_poly, primitive_root, factorint).
"""
import math, json
from functools import lru_cache
from sympy import cyclotomic_poly, Symbol, primitive_root, factorint, totient, mobius
x = Symbol('x')

@lru_cache(None)
def phi_coeff(m):
    return tuple(int(v) for v in reversed(cyclotomic_poly(m,x,polys=True).all_coeffs()))

def reduced(poly,m):
    v=list(poly);f=phi_coeff(m);deg=len(f)-1
    for k in range(len(v)-1,deg-1,-1):
        c=v[k]
        if c:
            for j,t in enumerate(f):v[k-deg+j]-=c*t
    return tuple(v[:deg])

def scale(a,c):return [c*z for z in a]
def cyclic_prod(a,b,m):
    v=[0]*m
    ap=[(i,c) for i,c in enumerate(a) if c]
    bp=[(i,c) for i,c in enumerate(b) if c]
    for i,c in ap:
        for j,d in bp:v[(i+j)%m]+=c*d
    return v

def factors(a):return {int(p):int(e) for p,e in factorint(a).items()}

def unit_maps(p,e):
    q=p**e;units=[a for a in range(q) if math.gcd(a,q)==1]
    # phases for every character, in a common denominator u.
    u=int(totient(q))
    if q==2:
        return q,u,[{1:0}]
    if p!=2 or e<=2:
        g=int(primitive_root(q));logs={pow(g,j,q):j for j in range(u)}
        return q,u,[{a:j*logs[a]%u for a in units}for j in range(u)]
    # C_2 x C_{2^(e-2)}; denom phi(q) is sufficient
    L=2**(e-2);logs={((-1 if s else 1)*pow(5,j,q))%q:(s,j)for s in range(2)for j in range(L)}
    return q,u,[{a:(j*logs[a][0]*(u//2)+k*logs[a][1]*(u//L))%u for a in units}
                for j in range(2)for k in range(L)]

def conductor_exponent(p,e,c):
    for f in range(e+1):
        d=p**f; seen={}; ok=True
        for a,ph in c.items():
            r=a%d
            if r in seen and seen[r]!=ph:ok=False;break
            seen[r]=ph
        if ok:return f
    raise AssertionError

def vp(n,p):
    if n==0:return 10**6
    v=0
    while n%p==0:n//=p;v+=1
    return v

def gauss(q,c,den,k,m,conj=False):
    assert m%q==0 and m%den==0
    v=[0]*m
    for a in range(q):
        if math.gcd(a,q)==1:
            phase=c[a%q]*(m//den)*(-1 if conj else 1)
            v[(phase+k*a*(m//q))%m]+=1
    return v

def ramanujan(d,n):
    return sum(int(k*mobius(d//k))for k in range(1,d+1)if d%k==0 and n%k==0)

local_rows=[]
for p,e in [(3,1),(3,2),(3,3),(5,1),(5,2),(7,1),(2,2),(2,3),(2,4)]:
    q,den,maps=unit_maps(p,e);m=math.lcm(q,den)
    zero=0
    for c in maps:
        f=conductor_exponent(p,e,c)
        for k in range(q):
            a=gauss(q,c,den,k,m)
            a_bar=[a[(-i)%m]for i in range(m)]
            g2=cyclic_prod(a,a_bar,m)
            v=vp(k,p)
            expect=ramanujan(q,k)**2 if f==0 else (p**(2*e-f) if v==e-f else 0)
            rem=reduced(g2,m)
            assert rem[0]==expect and all(z==0 for z in rem[1:]),(q,f,k,rem,expect)
            if expect==0:zero+=1
    local_rows.append(dict(q=q,characters=len(maps),frequencies=q,checks=len(maps)*q,zero_cases=zero))
# Character at arbitrary composite conductor r specified by local index in unit_maps.
def char_spec(r,idxs):
    out=[]
    for p,e in sorted(factors(r).items()):
        q,u,maps=unit_maps(p,e);c=maps[idxs[p]]
        assert conductor_exponent(p,e,c)==e
        out.append((q,u,c))
    return out

def induce(spec,q,den):
    c={}
    for a in range(q):
        if math.gcd(a,q)==1:
            c[a]=sum(c0[a%q0]*(den//u)for q0,u,c0 in spec)%den
    return c

# r,s and local character indices; all genuine primitive at each included prime-power.
triples=[
    (3,5,{3:1},{5:1},7),
    (9,9,{3:1},{3:2},5),
    (9,9,{3:1},{3:5},5),
    (15,21,{3:1,5:1},{3:1,7:1},2),
    (8,8,{2:1},{2:1},3),
]
# Correct primitive choices for 8: maps j=0,k=1 is primitive mod8.
triple_rows=[]
for r,s,ri,si,d in triples:
    l=math.lcm(r,s);q=l*d
    assert math.gcd(l,d)==1
    rs=char_spec(r,ri);ss=char_spec(s,si)
    den=math.lcm(*(u for _,u,_ in rs+ss));M=math.lcm(q,den)
    cq=induce(rs,q,den);dq=induce(ss,q,den)
    cl=induce(rs,l,den);dl=induce(ss,l,den)
    pq={a:(cq[a]+dq[a])%den for a in cq}
    pl={a:(cl[a]+dl[a])%den for a in cl}
    wq=cyclic_prod(gauss(q,cq,den,1,M,True),gauss(q,dq,den,1,M,True),M)
    wl=cyclic_prod(gauss(l,cl,den,1,M,True),gauss(l,dl,den,1,M,True),M)
    rr=sorted(set(list(range(0,min(18,2*q)))+[r,s,l,q-1,q,q+1,2*q-1]))
    for N in rr:
        left=cyclic_prod(wq,gauss(q,pq,den,-N,M),M)
        right=scale(cyclic_prod(wl,gauss(l,pl,den,-N,M),M),int(mobius(d))**2*ramanujan(d,N))
        assert reduced(left,M)==reduced(right,M),(r,s,d,N)
    triple_rows.append(dict(r=r,s=s,l=l,q=q,targets=len(rr),cyclotomic_order=M))
print(json.dumps(dict(method="integer polynomial arithmetic modulo cyclotomic polynomial; no floating comparisons",
    local_magnitude_checks=sum(a["checks"]for a in local_rows),
    CRT_triple_checks=sum(a["targets"]for a in triple_rows),
    local_rows=local_rows,triple_rows=triple_rows,all_exact_checks=True),indent=2))
