"""Uniform affine adjacent short-k exponent refinement; finite checks only."""
from fractions import Fraction as F
from itertools import product
if not __debug__: raise RuntimeError("assertions required")
S=600;DEL=120;ETA=120
slots=[dict(u=1800,B=3600,D=7200,K=600,J=4200,g=1800,k=330),
       dict(u=1740,B=3600,D=7200,K=680,J=4280,g=1800,k=366)]
def heights(z,i,j,r,f):
    u,B,D,g,k=[z[t] for t in ('u','B','D','g','k')]
    assert j*(g-k)%2==0
    h=[i*u,j*k+(B if f<j else 0),
       f*k+r*D-i*(B-u),i*u+r*g-j*(g-k)//2-j*DEL]
    if f<j and r>=2:
        h.append(j*k+min(2*B,B+2*(r-1)*u,B+(r-1)*D-(2*r-3)*(B-u)))
    if i==j==2:h.append(2*u+2*k+ETA)
    return h
ct=0;best=F(-1000);typ=None
for i,j in product(range(1,27),range(2,27)):
    for r in range(1,min(i,j)+1):
        ell=i-r
        for f in sorted({r,j}):
            ct+=1
            hs=[heights(z,i,j,r,f) for z in slots]
            cand=[]
            for h_idx in range(len(hs[0])):
                vv=[]
                for z,hr in zip(slots,hs):
                    u,B,D,K,J,k=[z[t] for t in ('u','B','D','K','J','k')]
                    H=hr[h_idx]
                    nr=(40*ell+49*j)*u+16*(ell+j)*J-16*ell*D-16*ell*(K-k)-40*(H+(j-r)*B-j*k)
                    vv.append(F(nr,S*(4*ell+7*j)**2))
                cand.append(max(vv))
            val=min(cand)
            assert val<F(1,4)
            if val>best:best=val;typ=(i,j,r,f,cand.index(val))
assert ct==12025 and best==F(157,810)
print("Uniform types",ct,"max curve",best,"type",typ)
for delta in (F(0),F(1,10)):
    u=3-delta;K=1+4*delta/3;J=6+K
    k=F(11,20)+3*delta/5;theta=F(7,10);z=3*theta+1
    threshold=F(34-5*z-47/z,6)+delta*F(5*z+2-19/z,18)
    assert k<threshold
    cx=(theta**2+theta+F(1,3))/2;cd=theta/2+F(1,6)
    R=(cx*u+(cd+F(1,6))*J-cd*(12+K-k))/(cx+cd)
    assert R==F(763,1534)-F(413,2301)*delta
    assert F(1,4)<R<F(1,2)-delta/6
    assert 7+delta/3+2*R<8 and 7+delta/3+4*R<9
    ex=max(F(28,5),3+3*k+F(3,5))+K
    assert ex<7 and ex+k<8 and ex+2*k<9
    print("delta",delta,"kappa",k,"R",R,"pair/triple",7+delta/3+2*R,7+delta/3+4*R,"exceptions",ex)
print("PASS finite affine inequalities; far triples remain open.")

