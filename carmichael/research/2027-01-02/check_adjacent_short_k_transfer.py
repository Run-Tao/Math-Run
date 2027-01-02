"""Exact finite arithmetic for uniform adjacent short-k pruning. No analytic theorem tested."""
from fractions import Fraction as F
from itertools import product
if not __debug__: raise RuntimeError("assertions required")
S=60
KAP=30
DEL=12
ETA=12
slots=[dict(u=180,B=360,D=720,K=60,J=420,g=180),
       dict(u=174,B=360,D=720,K=68,J=428,g=180)]
# All values in slots are scaled by 60. Curve shape p*=7/4.
def heights(z,i,j,r,f):
    u,B,D,g=[z[k] for k in ('u','B','D','g')]
    assert j*(g-KAP)%2==0
    h=[i*u,j*KAP+(B if f<j else 0),
       f*KAP+r*D-i*(B-u),i*u+r*g-j*(g-KAP)//2-j*DEL]
    if f<j and r>=2:
       # This lower bound is min of three affine functions; the corresponding
       # upper curve cost is convex, so the two endpoints suffice.
       h.append(j*KAP+min(2*B,B+2*(r-1)*u,B+(r-1)*D-(2*r-3)*(B-u)))
    if i==j==2:h.append(2*u+2*KAP+ETA)
    return h

count=0; best=F(-1000); typ=None
for i,j in product(range(1,27),range(2,27)):
    for r in range(1,min(i,j)+1):
        ell=i-r
        for f in sorted({r,j}):
            count+=1
            # Same selected bound across endpoints, not pointwise switching.
            hs=[heights(z,i,j,r,f) for z in slots]
            cand=[]
            for h_idx in range(len(hs[0])):
                vv=[]
                for z,hr in zip(slots,hs):
                    u,B,D,K,J=[z[k] for k in ('u','B','D','K','J')]
                    H=hr[h_idx]
                    nr=(40*ell+49*j)*u+16*(ell+j)*J-16*ell*D-16*ell*(K-KAP)-40*(H+(j-r)*B-j*KAP)
                    den=S*(4*ell+7*j)**2
                    vv.append(F(nr,den))
                cand.append(max(vv))
            val=min(cand)
            assert val < F(1,4)
            if val>best: best=val;typ=(i,j,r,f,cand.index(val))
assert count==12025 and best==F(31,162)
print("Uniform types",count,"max curve",best,"type",typ)
for delta in (F(0),F(1,10)):
    u=3-delta;K=1+4*delta/3;J=6+K;kappa=F(1,2)
    theta=F(4,5);D0=F(12);cd=theta/2+F(1,6);cx=(theta*theta+theta+F(1,3))/2
    R=(cx*u+(theta/2+F(1,3))*J-cd*(D0+K-kappa))/(cx+cd)
    assert R==F(213,436)-F(299,654)*delta
    assert F(1,4)<R<F(1,2) and u/27<R
    one=7+delta/3
    assert one+2*R<8 and one+4*R<9
    rho=(3+kappa)/2;Delta=F(1,5);eta=F(1,5)
    assert 0<rho-Delta-kappa<6 and rho-Delta>0 and 2*kappa+eta<6
    exception=max(3+2*rho-2*Delta-kappa,3+3*kappa+3*eta)+K
    assert exception<7 and exception+kappa<8 and exception+2*kappa<9
    print("delta",delta,"root",R,"block",2*R,"pair/triple",one+2*R,one+4*R, "exception vertex",exception)
print("PASS finite exponent inequalities only; separated true moment remains open.")

