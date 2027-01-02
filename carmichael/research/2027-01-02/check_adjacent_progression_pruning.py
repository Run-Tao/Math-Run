"""Finite uniform endpoint/type arithmetic for adjacent Codex37 transfer."""
from fractions import Fraction as F
from itertools import product
if not __debug__: raise RuntimeError("assertions required")
T=80; SCALE=150
vs=[]
for delta in (F(0),F(1,10)):
    a=3-delta;b=c=F(3);m=4+delta/3;k=m-a;u=a-F(1,3);q=b+c;D=2*q;J=q+k
    assert 0<u<a<=b<=c and 0<k<c and m<q and c+k<4*b
    R=max(F(0),(133*u+110*J-85*D)/218)
    W=1-R
    assert W>max(R,k-c,max(u,k)/T)
    vv=[u,k,q,c,J,D]
    assert all((x*SCALE).denominator==1 for x in vv)
    vs.append((tuple(int(x*SCALE) for x in vv),R))
    print("delta",delta,"u",u,"surface",R,"tail slack",W-max(u,k)/T)
count=0; best=F(1000); typ=None
# Common integral scale for the full type check.
for i,j in product(range(1,T),range(2,T)):
    for r in range(1,min(i,j)+1):
        ell=i-r;den=(ell+2*j)**2
        for f in sorted({r,j}):
            count+=1
            slack=[None]*4
            for (u,k,q,c,J,D),R in vs:
                W=1-R
                wN=W*(218*SCALE)
                assert wN.denominator==1
                wN=int(wN)
                base=(3*ell+4*j)*u+(ell+j)*J-ell*D-3*((j-r)*q-j*k)
                # SCALE=150, c-k even at these endpoints.
                assert (c-k)%2==0
                hs=(i*u,j*k+(q if f<j else 0),f*k+r*D-i*(q-u),i*u+r*c-j*((c-k)//2))
                for idx,H in enumerate(hs):
                    val=den*wN-218*(base-3*H)
                    slack[idx]=val if slack[idx] is None else min(val,slack[idx])
            gap=max(slack)
            assert gap>0
            val=F(gap,218*SCALE*den)
            if val<best:best=val;typ=(i,j,r,f,slack.index(gap))
assert count==331721 and best==F(18763,54500)
print("Types",count,"uniform curve slack",best,"type",typ)
print("PASS finite progression endpoint inequalities; true separated moment unproved.")

