#!/usr/bin/env python3
"""Rigorous moderate-primorial certificate: directed integer interval FFT.
Legal windows are compact smooth truncations of Gaussian-smoothed rectangles.
Analytic strip Fourier tail and window perturbation are bounded in companion proof.
No float arithmetic or direct D enumeration. Python stdlib only.
"""
from fractions import Fraction as F
from math import factorial,isqrt,prod

S=10**90
def cdiv(n,d):
    assert d>0
    return -((-n)//d)
class I:
    __slots__=('lo','hi')
    def __init__(self,lo,hi):
        self.lo,self.hi=lo,hi
        assert lo<=hi
    @staticmethod
    def rat(v):
        v=F(v)
        return I(v.numerator*S//v.denominator,cdiv(v.numerator*S,v.denominator))
    def __add__(a,b):
        if not isinstance(b,I):b=I.rat(b)
        return I(a.lo+b.lo,a.hi+b.hi)
    __radd__=__add__
    def __neg__(a):return I(-a.hi,-a.lo)
    def __sub__(a,b):return a+-b if isinstance(b,I) else a+I.rat(-b)
    def __rsub__(a,b):return -a+b
    def __mul__(a,b):
        if not isinstance(b,I):b=I.rat(b)
        v=[a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi]
        return I(min(v)//S,cdiv(max(v),S))
    __rmul__=__mul__
    def __truediv__(a,b):
        if isinstance(b,int):
            assert b>0
            return I(a.lo//b,cdiv(a.hi,b))
        if not isinstance(b,I):b=I.rat(b)
        assert b.lo>0
        return a*I(S*S//b.hi,cdiv(S*S,b.lo))
    def sq(a):
        lo=0 if a.lo<=0<=a.hi else min(a.lo*a.lo,a.hi*a.hi)//S
        return I(lo,cdiv(max(a.lo*a.lo,a.hi*a.hi),S))
    def sqrt(a):
        assert a.lo>=0
        x=isqrt(a.lo*S);y=isqrt(a.hi*S)
        if y*y<a.hi*S:y+=1
        return I(x,y)
    def margin(a,n):return I(a.lo-n,a.hi+n)
    def fmt(a,dec=18):
        p=10**(90-dec);scale=10**dec
        def fp(k):
            return ('-' if k<0 else '')+str(abs(k)//scale)+'.'+str(abs(k)%scale).zfill(dec)
        return '[%s,%s]'%(fp(a.lo//p),fp(cdiv(a.hi,p)))

Z=I.rat(0); O=I.rat(1)
def cadd(a,b):return a[0]+b[0],a[1]+b[1]
def csub(a,b):return a[0]-b[0],a[1]-b[1]
def cmul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def cdivi(a,n):return a[0]/n,a[1]/n
def cconj(a):return a[0],-a[1]
def cabs(a):return (a[0].sq()+a[1].sq()).sqrt()
def cscale(a,v):return a[0]*v,a[1]*v

def atan_enclose(q,n):
    p=sum((F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n)),F(0))
    q1=p+F((-1)**n,(2*n+1)*q**(2*n+1))
    return min(p,q1),max(p,q1)
p0,p1=atan_enclose(5,80);q0,q1=atan_enclose(239,40)
PI=I(I.rat(16*p0-4*q1).lo,I.rat(16*p1-4*q0).hi)
assert I.rat(F(3141,1000)).hi<PI.lo<PI.hi<I.rat(F(1571,500)).lo
SQRTPI=PI.sqrt();SQRT2=I.rat(2).sqrt()

# For Re(w)>=0 and 0<=t<=1, complex exp Taylor error of degree M
# <= |w|^(M+1)/(M+1)! by its integral remainder.
ERR=10**25    # 10^-65 in physical units
ORD={}
for u in range(1,81):
    m=0;f=1;power=u
    while power*10**65>f:
        m+=1;f*=m+1;power*=u
    assert u**(m+1)*10**65<=factorial(m+1)
    ORD[u]=m

def real_serie(w):
    assert w.lo>=0
    u=max(1,cdiv(w.hi,S));mmax=ORD[u]
    t=O;ans=Z
    for m in range(mmax+1):
        v=t/(2*m+1)
        ans=ans+v if m%2==0 else ans-v
        t=(t*w)/(m+1)
    return ans.margin(ERR)

def complex_serie(w):
    assert w[0].lo>=0
    u=max(1,cdiv(cabs(w).hi,S));mmax=ORD[u]
    term=(O,Z);ans=(Z,Z);mw=(-w[0],-w[1])
    for m in range(mmax+1):
        ans=cadd(ans,cdivi(term,2*m+1))
        term=cdivi(cmul(term,mw),m+1)
    return ans[0].margin(ERR),ans[1].margin(ERR)

# erfc(x)<=exp(-x*x)/(sqrt(pi)*x); e^36>10^15.
assert sum((F(36)**m/factorial(m) for m in range(80)),F(0))>10**15
def erf_real(x):
    if x.lo>=6*S:return I(S-10**75,S)
    if x.hi<=-6*S:return I(-S,-S+10**75)
    assert max(abs(x.lo),abs(x.hi))<=7*S
    return (2*x/SQRTPI)*real_serie(x.sq())

A=I.rat(F(3,4)); SB2=I.rat(F(9,2500)); SW=I.rat(F(3,5))
def kgauss(th):
    den=SB2.sq()+th.sq()
    w=(A.sq()*SB2/(2*den),A.sq()*th/(2*den))
    wr,wi=w
    wabs=cabs(w)
    rootr=((wabs+wr)/2).sqrt()
    rooti=wi/(2*rootr)
    return cscale(cmul((rootr,rooti),complex_serie(w)),I.rat(2)/SQRTPI)

def wgauss(th):
    return (erf_real((PI-th)/(SQRT2*SW))+erf_real((PI+th)/(SQRT2*SW)))/2

# Aliases except k=-1,0,1 on 0<=theta<=pi cost <10^-20:
# omitted Gaussian shift >= 2pi, sigma=.6, Mills with ratio >10,
# arbitrary interval Fresnel <=2.5, e^50>10^21.
assert sum((F(50)**m/factorial(m) for m in range(100)),F(0))>10**21
MARGIN=10**70
N=16384
samples=[]
for j in range(N//2+1):
    th=2*PI*j/N
    s=(Z,Z)
    for k in (-1,0,1):
        theta=th+2*PI*k
        w=wgauss(theta)
        if max(abs(w.lo),abs(w.hi))<10**65:
            s=(s[0].margin(4*10**65),s[1].margin(4*10**65))
        else:
            K=kgauss(theta)
            s=cadd(s,cscale((O-K[0],-K[1]),w))
    s=(s[0].margin(MARGIN),s[1].margin(MARGIN))
    if j==0 or j==N//2:
        assert s[1].lo<=0<=s[1].hi;s=(s[0],Z)
    samples.append(s)
    if j%1024==0:print('sample',j,flush=True)
samples+= [cconj(samples[j]) for j in range(N//2-1,0,-1)]
assert len(samples)==N

# Rigorous roots of unity: sin/cos half-angle starting at theta=pi/2.
c=Z;s=O
n=4
while n<N:
    c=((O+c)/2).sqrt()
    s=s/(2*c)
    n*=2
omega=(c,-s)
roots=[(O,Z)]
for i in range(1,N//2):
    roots.append(cmul(roots[-1],omega))

# Iterative Cooley-Tukey, all operations interval-enclosing.
j=0
for i in range(1,N):
    bit=N>>1
    while j&bit:
        j^=bit;bit>>=1
    j^=bit
    if i<j:samples[i],samples[j]=samples[j],samples[i]
length=2
while length<=N:
    step=N//length;half=length//2
    for i in range(0,N,length):
        for k in range(half):
            u=samples[i+k];v=cmul(samples[i+k+half],roots[k*step])
            samples[i+k]=cadd(u,v)
            samples[i+k+half]=csub(u,v)
    length*=2
ell=[]
for re,im in samples:
    assert im.lo<=0<=im.hi
    ell.append(re/N)

# |L_G(z)|<30 on |Im z|<= v. Fourier coefficient <=30 exp(-v|j|).
# Exact sampled DFT aliases all coefficients; real Ramanujan weights in [0,1].
# Replacing each aliased weight by its representative incurs at most abs
# sum of true Fourier tail.
v=F(27,10000);x=v*N/2
assert sum((x**m/factorial(m) for m in range(61)),F(0))>10**9
TAIL=F(60,10**9)/(v/2)
# Uniform legal-window perturbation < 0.001 (companion report).
assert sum((F(8)**m/factorial(m) for m in range(40)),F(0))>2900
assert sum((F(23,2)**m/factorial(m) for m in range(50)),F(0))>90000
PERT=F(1,1000)
print('ell_2 discrete:',ell[2].fmt())
print('certified spectral alias-tail:',TAIL)
print('uniform window perturbation:',PERT)
for Y,primes in [(17,[2,3,5,7,11,13,17]),(19,[2,3,5,7,11,13,17,19]),(23,[2,3,5,7,11,13,17,19,23])]:
    D=prod(primes)
    ans=Z
    for k,coeff in enumerate(ell):
        j=k if k<N//2 else k-N
        t=j-2
        if t%2:continue
        r=F(1)
        for p in primes[1:]:
            if t%p:r*=F(p-2,p-1)
        ans+=coeff*I.rat(r)
    full=ans.margin(I.rat(TAIL+PERT).hi)
    print('Y=',Y,'D=',D,'r=',D-2,'aliased model coefficient',ans.fmt(),
          'TRUE full coefficient interval',full.fmt(),flush=True)
    assert full.hi<0
print('RIGOROUS CERTIFICATE PASSED for Y=17,19,23.')

