"""Numerical check only: full cardinal profile, actual primorial AP coefficient.
Analytic existence and liminf theorem do not rely on these numbers.
Requires numpy, scipy.
"""
import numpy as np
from scipy.special import fresnel,expit
from numpy.polynomial.legendre import leggauss
from math import pi

MASS=1.05
DELTA=pi/4
def step(x):
    x=np.asarray(x,float);z=np.where(x>=1,1.,0.)
    m=(x>0)&(x<1);t=x[m]
    z[m]=expit(1/(1-t)-1/t)
    return z
def window(t):
    return step((pi+DELTA-abs(t))/(2*DELTA))
def kval(theta,nq=256):
    # Fresnel plateau integral exact in terms of special functions; edge Gauss quadrature.
    th=np.asarray(theta,float);out=np.ones(th.shape,dtype=complex)
    ids=np.flatnonzero(th!=0);z,w=leggauss(nq);v=.525+.025*z;w=w*.025*step((.55-v)/.05)
    for k in range(0,len(ids),4096):
        ix=ids[k:k+4096];t=abs(th[ix]);rt=np.sqrt(pi*t)
        sf,cf=fresnel(.5/rt)
        I=2*rt*(cf-1j*sf)+2*(np.exp(-1j*v[None,:]**2/(2*t[:,None]))@w)
        K=np.exp(1j*pi/4)*I/np.sqrt(2*pi*t)
        out[ix]=np.where(th[ix]>0,K,np.conj(K))
    return out
def leakage(d,nq=256):
    a=np.arange(d//2+1,dtype=float)*2*pi/d;out=np.zeros(len(a),dtype=complex);tw=np.zeros(len(a))
    for offset in (-2*pi,0):
        t=a+offset;W=window(t);m=W>0
        out[m]+=W[m]*(1-kval(t[m],nq));tw+=W
    assert np.max(abs(tw-1))<1e-14
    assert abs(out[0])<1e-13
    out[0]=out[0].real
    if d%2==0:out[-1]=out[-1].real
    return np.concatenate([out,np.conj(out[-2:0:-1] if d%2==0 else out[:0:-1])])
def arrays(d,primes,L):
    n=np.arange(d,dtype=np.int64);q=d//np.gcd(n,d)
    phi=np.ones(d)
    S=np.ones(d)
    for p in primes:
        phi*=np.where(q%p==0,p-1,1.)
        S*=1+np.where(n%p==0,p-1,-1)/(p-1)**2
    A=d*np.fft.ifft(L/phi**2)
    assert max(abs(A.imag))<1e-8
    return A.real,S
def main():
    L=leakage(8192)
    print('B exact=',MASS,'W0 cardinal max and Δ=',DELTA,'L_e(0), L_e(pi/2)=',L[4096].real/2,L[2048].real)
    ell=(np.fft.fft(L)/len(L)).real
    inds=np.arange(len(L));js=np.where(inds<=len(L)//2,inds,inds-len(L))
    i=np.argmin(np.where(js%4==2,ell,np.inf));k0=int(js[i])
    assert k0!=0 and k0%4==2 and ell[i]<0
    print('numerically chosen negative Fourier index, ell:',k0,ell[i])
    pset=[]
    for p in [2,3,5,7,11,13]:
        pset.append(p);d=int(np.prod(pset))
        L=leakage(d);A,S=arrays(d,pset,L);r=(-k0)%d
        ev=np.arange(0,d,2);imin=ev[np.argmin(A[ev]/S[ev])]
        le=(np.fft.fft(L)/d).real
        identity=np.dot(le,S[(r+np.arange(d))%d])
        assert abs(identity-A[r])<1e-8
        # Compare independent quadrature orders on the same exact denominator set.
        if d<=30030:
            L2=leakage(d,384);A2,_=arrays(d,pset,L2)
            discrepancy=abs(A2[r]-A[r])
        else:discrepancy=None
        print('d,r,A_d(r),S_d(r),A_d/S_d, A_d/S_d(0), min even r, min ratio, quad-order delta:',
              d,r,A[r],S[r],A[r]/S[r],A[r]/S[0],int(imin),A[imin]/S[imin],discrepancy)
    def conv_ratio(L,Y):
        n=len(L); js=np.arange(n);js=np.where(js<=n//2,js,js-n)
        ell=np.fft.fft(L).real/n; tt=js-k0
        R=np.where(tt%2==0,1.,0.)
        P=1.
        for p in range(3,Y+1,2):
            if any(p%j==0 for j in range(3,int(np.sqrt(p))+1,2)):continue
            small=(p-2)/(p-1);R*=np.where(tt%p==0,1.,small)
            if k0%p:P*=small
        return float(np.dot(ell,R)),float(np.dot(ell,R)/P)
    L1=leakage(8192,256);L2=leakage(16384,384)
    for Y in [13,19,23,31,61,127,257,1021,4093,16381,65521]:
        a,b=conv_ratio(L1,Y);a2,b2=conv_ratio(L2,Y)
        print('Large primorial via Fourier truncation: Y, A/S0, A/Sr, two-grid delta:',
              Y,a2,b2,abs(b-b2))
    print('All Fourier/AP coefficients above are floating numerical checks, not interval certificates or actual zero computations.')
if __name__=='__main__':main()
