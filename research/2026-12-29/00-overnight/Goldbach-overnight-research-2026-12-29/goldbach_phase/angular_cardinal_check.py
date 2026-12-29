"""Independent full two-zero transfer test, RH numerical illustration, NOT a proof.
Usage python angular_cardinal_check.py /path/to/Goldbach-zero-phase-kit.zip
"""
import csv, io, sys, zipfile
import numpy as np
from scipy.special import loggamma
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss
from pathlib import Path
D=float(sys.argv[2]) if __name__=="__main__" and len(sys.argv)>2 else .5
assert 0<D<np.pi
g=np.linspace(-D,D,20001)
def raw(v):
    q=1-(v/D)**2
    a=np.zeros_like(v,float)
    k=q>0
    a[k]=np.exp(-1/q[k])
    return a
cum=cumulative_simpson(raw(g),x=g,initial=0.)
norm=cum[-1]
F=CubicSpline(g,cum/norm)
def cdf(v):
    return F(np.clip(v,-D,D))
def der(v):
    q=1-(v/D)**2
    a=np.zeros_like(v,float)
    k=q>0
    a[k]=(-2*v[k]/D**2/q[k]**2)*np.exp(-1/q[k])/norm
    return a
def window(v,n,improve):
    w=cdf(v+np.pi)-cdf(v-np.pi)
    if not improve: return w
    return w+1j*v*(der(v+np.pi)-der(v-np.pi))/(2*n)
def P(t): return 4*t*(1-t)
def chi(u):
    x=np.clip((.5-np.abs(u-1))/.25,0,1)
    a=np.exp(-1/np.maximum(x,1e-250))
    b=np.exp(-1/np.maximum(1-x,1e-250))
    return a/(a+b)
def physical(t,n,improve,phi):
    v=n*np.log1p(t/n)
    q,w=phi
    tv=v[:,None]*q
    h=np.cos(tv)@w
    hp=-np.sin(tv)@(q*w)
    z=np.pi*v
    sh=np.sinc(v)
    ds=np.divide(np.cos(z)-sh,v,out=np.zeros_like(v),where=v!=0)
    w0=sh*h
    if improve:
        w0+=(v*w0+.5*v*v*(ds*h+sh*hp))/n
    return chi(1+t/n)/(1+t/n)*w0
def lambdas(u):
    a=np.zeros(u+1)
    marked=np.zeros(u+1,bool)
    for p in range(2,u+1):
        if marked[p]:continue
        marked[p*p::p]=1
        m=p
        while m<=u:
            a[m]=np.log(p)
            m*=p
    return a
def spectral(n,zeros,improve):
    # same sign complete (cutoff <= (pi+D)*n). Opposite sign with both heights
    # >55 is exponentially tiny, and all non-tiny partners lie in supplied list.
    assert zeros[-1]>(np.pi+D)*n+55
    ans=0.
    z1=.5+1j*zeros
    for positive in [True,False]:
        for i in range(0,len(zeros),80):
            zz=z1[i:i+80,None]; zz2=(z1 if positive else z1.conj())[None,:]; tt=zz+zz2; s=tt.imag
            incl=np.abs(s)<(np.pi+D)*n
            if not positive: incl&=(np.minimum(abs(zz.imag),abs(zz2.imag))<55)
            ii,jj=np.where(incl)
            if not len(ii): continue
            a,b,st,ss=zz[ii,0],zz2[0,jj],tt[ii,jj],s[ii,jj]
            ker=np.exp(loggamma(a)+loggamma(b)-loggamma(st)+1j*ss*np.log(n))
            mom=4*a*b/(st*(st+1))
            ans+=2*np.real(np.sum(ker*mom*window(ss/n,n,improve)))
    return ans
def run(n,zeros,improve,order=16):
    a=lambdas(2*n)
    idx=np.arange(1,n)
    actual=np.sum(a[idx]*a[n-idx]*P(idx/n))
    z,w=leggauss(180)
    phi=(D*z,w*D*raw(D*z)/norm)
    z,w=leggauss(order)
    starts=np.arange(-n/2,n/2)
    t=(starts[:,None]+(z+1)/2).ravel()
    qw=np.tile(w/2,len(starts))
    h=physical(t,n,improve,phi)*qw
    rad=n+t
    m=np.floor(rad).astype(int)
    A=np.arange(len(a))
    s1=np.cumsum(a*A)
    s2=np.cumsum(a*A*A)
    # P symmetric, so both cross terms coincide; angular integral =2/3.
    cross=8*(s1[m]/rad-s2[m]/rad**2)
    compensation=h@(cross-rad*(2/3))
    spec=spectral(n,zeros,improve)
    return actual,spec,compensation,spec+compensation-actual
if __name__=='__main__':
    with zipfile.ZipFile(sys.argv[1]) as f:
        zfile=next(name for name in f.namelist() if name.endswith('/zeros.txt'))
        zeros=np.loadtxt(io.BytesIO(f.read(zfile)))
    writer=csv.writer(sys.stdout)
    writer.writerow(['N','corrected','physical_R_P','full_zeros','single_minus_continuum','signed_error'])
    for n in (40,80,160,240,400):
        for k in (False,True):
            writer.writerow([n,int(k),*run(n,zeros,k)])
