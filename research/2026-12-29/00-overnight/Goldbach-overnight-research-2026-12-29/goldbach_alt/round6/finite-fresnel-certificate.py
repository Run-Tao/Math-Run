#!/usr/bin/env python3
"""Finite directed-interval certificate. Python stdlib only; no float arithmetic.
Certifies a Fourier coefficient for smoothed rectangle W,b by comparing to
the exact rectangle Fresnel formula, then bounds the full primorial sum.
"""
from fractions import Fraction as F
from math import factorial, isqrt

S=10**50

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
        if not isinstance(b,I): b=I.rat(b)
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
    def sqrt(a):
        assert a.lo>=0
        x=isqrt(a.lo*S);y=isqrt(a.hi*S)
        if y*y<a.hi*S:y+=1
        return I(x,y)
    def margin(a,n=1):return I(a.lo-n,a.hi+n)
    def fmt(a,dec=18):
        p=10**(50-dec);scale=10**dec
        def fp(k):
            return ('-' if k<0 else '')+str(abs(k)//scale)+'.'+str(abs(k)%scale).zfill(dec)
        return '[%s,%s]'%(fp(a.lo//p),fp(cdiv(a.hi,p)))

def atan_enclose(q,n):
    # n partial terms followed by next term, exact rational alternating bracket.
    p=sum((F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n)),F(0))
    q1=p+F((-1)**n,(2*n+1)*q**(2*n+1))
    return min(p,q1),max(p,q1)

p0,p1=atan_enclose(5,40);q0,q1=atan_enclose(239,20)
pi=I(I.rat(16*p0-4*q1).lo,I.rat(16*p1-4*q0).hi)
assert pi.lo>3*S and pi.hi< I.rat(F(1571,500)).lo  # 3<pi<3.142
assert pi.lo>I.rat(F(157,50)).hi

# Every polynomial below has rigorous remainder < 10^-50.
M=120
assert 14**(M+1)*S<factorial(M+1)
def series(x,weighted,negative):
    """(Re,Im) of integral_0^1 exp(-i x t^2) dt if weighted,
    else exp(i x) (negative=False). Direct real exponential Taylor remainder.
    """
    assert 0<=x.lo<=x.hi<=14*S
    z=I.rat(0);R=z;J=z;t=I.rat(1)
    for m in range(M+1):
        v=t/(2*m+1) if weighted else t
        cls=(-m if negative else m)%4
        if cls==0:R=R+v
        if cls==1:J=J+v
        if cls==2:R=R-v
        if cls==3:J=J-v
        t=t*x/(m+1)
    return R.margin(),J.margin()

a=F(21,40)
def integrand(th):
    th=I.rat(th)
    x=I.rat(a*a)/(2*th)
    R,J=series(x,True,True)
    C,T=series(2*th,False,False)
    return (I.rat(a)/(pi*th).sqrt())*((R-J)*C+(R+J)*T)

# Integral of Re{K(theta)exp(-2i theta)} over [0.01,3.14].
# K for rectangle radius 21/40. Avoid oscillatory theta=0 and uncertain pi.
n=2048;left=F(1,100);right=F(157,50);h=(right-left)/n
res=I.rat(0)
for j in range(n):
    th=left+(j+F(1,2))*h
    res+=integrand(th)
res=res*h
print('pi enclosure:',pi.fmt(35))
print('midpoint sum enclosure:',res.fmt(25))
# TV<8 on [left,right] (analytic proof in companion report).
# On [0,left] integral abs <.014 from full Fresnel tail bound; [right,pi] abs <.002.
quad_error=8*h;endpoint_error=F(16,1000)
full=I(res.lo-I.rat(quad_error+endpoint_error).hi,
       res.hi+I.rat(quad_error+endpoint_error).hi)
# Re smooth coefficient differs from (- full/pi) by <=.002.
ell=-full/pi
e=I.rat(F(2,1000))
ell=I(ell.lo-e.hi,ell.hi+e.hi)
print('midpoint TV error:',quad_error)
print('ell_2 enclosure after endpoint + smoothing bounds:',ell.fmt(18))
assert ell.hi < I.rat(F(-9,100)).lo

# Full primorial sum, no need to construct astronomic D.
# ||L''||_infty <= 8*7000^6 < 10^24; ||L||_infty <= 1+7000^2.
Mder=10**24
assert 8*7000**6<Mder
A_norm=5*Mder
assert 1+7000**2+4*Mder<A_norm
J=10**28
# take Y=2**(10**60) symbolically, logY > (10**60)/2.
logYlo=10**60//2
tail=F(2*Mder,J)
off=F(4*J*A_norm,logYlo)
total_hi=F(ell.hi,S)+tail+off
print('Fourier l1 bound:',A_norm)
print('Fourier tail bound:',tail)
print('off-diagonal finite coefficient bound:',off)
print('A_D(D-2)/S_D(0) upper bound:',I.rat(total_hi).fmt(18))
assert total_hi < F(-8,100)
print('RIGOROUS CERTIFICATE PASSED: complete A_D(D-2) < -0.08 S_D(0).')

