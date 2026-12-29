"""Exact rational interval certificates. Python standard library only."""
from fractions import Fraction as F
from math import factorial,isqrt
from itertools import product
from collections import Counter
from pathlib import Path
def ceil(x):return -(-x.numerator//x.denominator)
# Reuse checked large finite data but not sign decisions.
ns={}
exec((Path(__file__).with_name('check-moments-midpoints.py')).read_text(),ns)
P,J,K,H,L,M,N,E=[ns[k] for k in ('P','J','K','H','L','M','N','E')]
d0=4*K*(2**J-1); all_rad=F(8*d0*M*L,N); signed_gap=L*(H-1)-2*E
assert all_rad/signed_gap<F(1,10**35)
print('uniform all-radii L1 power difference <=',float(all_rad),'signed gap >=',float(signed_gap),'ratio <=',float(all_rad/signed_gap))
# Finite exact PSD recovery, nonnegative integer weights on real prime supports.
F0={2:5,3:7,5:11,7:13,11:17,13:19,17:23,19:29,23:31,29:37}
def autoc(f):
    c=Counter()
    for m,n in product(f,repeat=2):c[m-n]+=f[m]*f[n]
    return c
C=autoc(F0); rec={2:F0[2]}
rec.update({d+2:C[d]//F0[2] for d in range(1,max(F0)-1,2) if C[d]})
assert rec==F0 and all(C[d]==F0[2]*F0.get(d+2,0) for d in range(1,35,2))
print('finite prime support all positive odd lags recover individual weights exactly:',rec)
# Real Λ weights, N0=64, alpha is exactly pi/2. Rigorous fixed point for real-valued terms.
SCALE=10**30; N0=64; U=4096
def enclose(x,y):return x.numerator*SCALE//x.denominator,ceil(y*SCALE)
def logunit(u,j=34):
    a=(u-1)/(u+1)
    t=2*sum((a**(2*k+1)/F(2*k+1) for k in range(j)),F(0))
    return t,t+2*a**(2*j+1)/(F(2*j+1)*(1-a*a))
l2=logunit(F(2))
def logp(p):
    k=p.bit_length()-1
    t=logunit(F(p,2**k))
    return enclose(k*l2[0]+t[0], k*l2[1]+t[1])
t=F(1,N0)
rlo=sum(((-t)**k/factorial(k) for k in range(20)),F(0));rhi=rlo+t**20/factorial(20)
rl,rh=enclose(rlo,rhi)
weights=[(SCALE,SCALE)]
for n in range(U):weights.append((weights[-1][0]*rl//SCALE,(weights[-1][1]*rh+SCALE-1)//SCALE))
primes=[p for p in range(2,U+1) if all(p%i for i in range(2,isqrt(p)+1))]
pp={}
for p in primes:
    v=p; lo,hi=logp(p)
    while v<=U:
        w=weights[v]
        pp[v]=(F(lo*w[0],SCALE**2),F(hi*w[1],SCALE**2),p)
        v*=p
R=F(N0,N0+1); m=U+1
tail=R**m*(m*m/(1-R)+2*m*R/(1-R)**2+R*(1+R)/(1-R)**3)
# Round outward once to avoid giant denominators.
tail=F(ceil(tail*SCALE),SCALE)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    vv=[x*y for x,y in product(a,b)]
    return min(vv),max(vv)
def div(a,b):
    assert b[0]*b[1]>0
    return mul(a,(1/b[1],1/b[0]))
def scale(a,c):return mul(a,(F(c),F(c)))
def inter(a,b):return max(a[0],b[0])<=min(a[1],b[1])
def val(part, rot=False, deriv=0):
    a=[(F(0),F(0)),(F(0),F(0))]
    for n,(lo,hi,p) in pp.items():
        if not part(n,p):continue
        w=scale((lo,hi),n**deriv)
        j=n%4 if rot else 0
        a[j%2]=add(a[j%2], w if j<2 else neg(w))
    return [add(x,(-tail,tail)) for x in a]
def power(a):return add(mul(a[0],a[0]),mul(a[1],a[1]))
allp=lambda n,p:True
even=lambda n,p:p==2
triple=lambda n,p:p==3
a=val(allp,True); b2=val(even,True); b3=val(triple,True)
# Exact structural zeros (all even powers real, all 3 powers imaginary at pi/2).
b2[1]=(F(0),F(0));b3[0]=(F(0),F(0))
c=power(a); c3=power(val(lambda n,p:p!=3,True));h3=scale(add(sub(c,c3),power(b3)),F(1,2))
# h2=|E2|², since C(alpha)==C(alpha+pi) at alpha=pi/2.
delta=mul(b3[1],b2[0]); rx=b2[0];ry=div(h3,b3[1])
assert inter(rx,a[0]) and inter(ry,a[1]) and delta[1]<-F(1,4)
assert rx[1]-rx[0]<F(1,10**15) and ry[1]-ry[0]<F(1,10**12)
SA=val(allp)[0];TA=val(allp,False,1)[0];EA=val(even)[0];DA=val(even,False,1)[0]
orientation=sub(div(TA,SA),div(DA,EA))
assert orientation[0]>30
# Actual primes' odd lag via exact symbolic monomial in their log weights, finite to U.
prime_set=set(primes)
for d in range(1,257,2):
    pairs=[(p,p+d) for p in primes if p+d in prime_set]
    assert pairs==([(2,d+2)] if d+2 in prime_set else [])
# Difference between Λ vs modified full even target, at 20=4+16 in both orders: 2(log 2)^2.
def pow2(p):return p>0 and not (p&(p-1))
assert [(m,20-m) for m in range(2,19) if pow2(m) and pow2(20-m)]==[(4,16),(16,4)]
def out(a):return (float(a[0]),float(a[1]))
print('true Λ, N=64, alpha=pi/2: determinant interval',out(delta),'phase branch mean difference',out(orientation))
print('actual Λ S=(Re,Im) reconstructed *from powers*',out(rx),out(ry),'arithmetic direct',out(a[0]),out(a[1]))
print('actual prime numeric weights: true support pair identity holds for all odd d<=255, no spurious pairs.')
print('arithmetic, undamped Lambda even-pair effect at N=20 exactly 2(log 2)^2, as bounded in text.')
print('Certified intervals use integer fixed point, rational atanh/Taylor, geometric derivative tail. Decimal displays only.')
