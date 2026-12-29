"""Illustration of both-sign even Fourier coefficients at c>1 for standard analytic-near-π W0.
Not used in proof; no interval assertions or classification of exceptional c.
Requires numpy/scipy.
"""
import numpy as np
from scipy.special import expit,fresnel
from numpy.polynomial.legendre import leggauss
from math import pi
def step(x):
    x=np.asarray(x,float);z=np.where(x>=1,1.,0.)
    m=(x>0)&(x<1);t=x[m];z[m]=expit(1/(1-t)-1/t)
    return z
def W0(t):
    D=pi/4
    return step((pi+D-abs(t))/(2*D))
def K(theta,c,n):
    # Stable form: integration by parts with Fresnel primitive against
    # nonnegative density -b'(v), v∈(.5,1). This b has integral 3/2.
    z,w=leggauss(n);v=.75+.25*z;u=2*(1-v)
    st=step(u);dw=.5*w*st*(1-st)*(1/u**2+1/(1-u)**2)
    theta=np.asarray(theta);out=np.ones(theta.shape,complex);ids=np.flatnonzero(theta!=0)
    for j in range(0,len(ids),512):
        ix=ids[j:j+512];t=np.abs(theta[ix])/c**2
        a=v[None,:]/np.sqrt(pi*t[:,None])
        sf,cf=fresnel(a)
        vals=np.sqrt(2)*np.exp(1j*pi/4)*((cf-1j*sf)@dw)
        out[ix]=np.where(theta[ix]>0,vals,np.conj(vals))
    return out
def coeff(c,N,n):
    x=np.arange(N//2+1)*2*pi/N;L=np.zeros(x.shape,complex)
    for z in (x,x-2*pi):
        W=W0(z);m=W>0;L[m]+=W[m]*(1-K(z[m],c,n))
    L[-1]=L[-1].real
    ell=(np.fft.fft(np.concatenate([L,np.conj(L[-2:0:-1])]))/N).real
    ii=np.arange(N);k=np.where(ii<N//2,ii,ii-N)
    ids=np.flatnonzero((k!=0)&(k%2==0)&(abs(k)<=128))
    i=ids[np.argmin(ell[ids])];j=ids[np.argmax(ell[ids])]
    return L,ell,k[i],k[j]
for c in (1,2,3,4,6):
    L,a,i,j=coeff(c,4096,256)
    L2,a2,i2,j2=coeff(c,8192,512)
    print('c=',c,'ImKπ=',K(np.array([pi]),c,512)[0].imag,
          'gap=',L2[2048].real-L2[4096].real/2)
    print('  refined even Fourier min',i2,a2[i2%8192],'max',j2,a2[j2%8192],
          '; coarse/refined diffs at those indices',abs(a[i2%4096]-a2[i2%8192]),abs(a[j2%4096]-a2[j2%8192]))
print('Floating illustration, not interval verification; all-c theorem proved independently.')
