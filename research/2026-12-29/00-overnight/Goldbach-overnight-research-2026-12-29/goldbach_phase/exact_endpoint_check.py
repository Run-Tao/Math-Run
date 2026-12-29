"""Direct test of theorem A via real-space integration of truncated ordinate sums.
Usage: OPENBLAS_NUM_THREADS=1 python exact_endpoint_check.py /path/to/kit.zip [mesh spacing].
Uses supplied finite set and double arithmetic; no interval certificate.
"""
import csv, sys, io, zipfile
import numpy as np
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss
import angular_cardinal_check as ac
def switch(x):
    x=np.clip(x,0,1)
    a=np.exp(-1/np.maximum(x,1e-250));b=np.exp(-1/np.maximum(1-x,1e-250))
    return a/(a+b)
def one(n,zeros,dx):
    # Test on P=1, so actual Laurent-Goldbach count includes prime powers.
    span=1.2*n
    x=np.arange(1.1,span,dx)
    a=1-1/(x*(x*x-1))
    v=ac.lambdas(int(np.ceil(span)))
    primes=np.where(v>0)[0]
    target=sum(v[m]*v[n-m] for m in range(1,n))
    z,w=leggauss(120);kn=ac.D*z;kw=ac.D*w*ac.raw(kn)/ac.norm
    u=np.linspace(-.2*n-.02,.2*n+.02,4001)
    W=CubicSpline(u,np.sinc(u)*(np.cos(u[:,None]*kn)@kw))
    def F(x,y):
        z=x+y; u=z/n; r=x/z
        return (switch((.2-abs(u-1))/.1)*W(np.clip(z-n,-.2*n-.01,.2*n+.01))
                *switch(2*(n*r-1.5))*switch(2*(n*(1-r)-1.5)))
    hs=(50,100,200,400,800,1600)
    spec=np.zeros(len(hs));cont=0.;single=0.
    for p in primes: single+=2*v[p]*np.sum(F(p,x)*a)*dx
    dens=[]
    for h in hs:
        # real zeros sheet, both signs at once
        zz=zeros[zeros<=h]
        d=np.zeros_like(x)
        for i in range(0,len(zz),128):
            d+=2/np.sqrt(x)*np.sum(np.cos(np.log(x[:,None])*zz[i:i+128]),axis=1)
        dens.append(d)
    den=np.stack(dens,axis=1)
    for i in range(0,len(x),64):
        xx=x[i:i+64]
        left=np.searchsorted(x,.8*n-xx[-1])
        right=np.searchsorted(x,1.2*n-xx[0],side='right')
        if right<=left:continue
        yy=x[left:right]; f=F(xx[:,None],yy[None,:])
        cont+=a[i:i+64]@(f@a[left:right])*dx**2
        spec+=np.sum(den[i:i+64]*(f@den[left:right]),axis=0)*dx**2
    for h,val in zip(hs,spec):
        yield n,dx,h,target,val,single-cont,val+single-cont-target
if __name__=='__main__':
    dx=float(sys.argv[2]) if len(sys.argv)>2 else .0016
    with zipfile.ZipFile(sys.argv[1]) as k:
        z=np.loadtxt(io.BytesIO(k.read(next(p for p in k.namelist() if p.endswith('/zeros.txt')))))
    w=csv.writer(sys.stdout);w.writerow(['N','mesh','T','real_R','truncated_double_spectrum','single_minus_density','signed_error'])
    for n in (8,12):
        w.writerows(one(n,z,dx))
