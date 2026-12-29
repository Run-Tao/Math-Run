"""Finite exact-period identities tested numerically for two legal smooth b profiles.
Does not estimate an actual Z zero sum, nor prove the asymptotic L² remainder.
Requires numpy/scipy. Fourier signs and even-frequency pairing are explicitly tested.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import expit,fresnel
from math import pi,gcd,lcm
def step(x):
    x=np.asarray(x,float);z=np.where(x>=1,1.,0.)
    m=(x>0)&(x<1);t=x[m];z[m]=expit(1/(1-t)-1/t)
    return z
def W0(t):
    delta=pi/4
    return step((pi+delta-abs(t))/(2*delta))
def K(theta,end,order=256):
    t=np.asarray(theta,float);vals=np.ones(t.shape,dtype=complex)
    idx=np.flatnonzero(t!=0)
    z,w=leggauss(order);d=(end-.5)/2;v=(end+.5)/2+d*z;w=w*d*step((end-v)/(end-.5))
    for j in range(0,len(idx),4096):
        i=idx[j:j+4096];p=abs(t[i]);rt=np.sqrt(pi*p);s,c=fresnel(.5/rt)
        own=2*rt*(c-1j*s)+2*(np.exp(-1j*v[None,:]**2/(2*p[:,None]))@w)
        r=np.exp(1j*pi/4)*own/np.sqrt(2*pi*p)
        vals[i]=np.where(t[i]>0,r,np.conj(r))
    return vals
def Lgrid(d,end):
    t=np.arange(d//2+1,dtype=float)*2*pi/d
    out=np.zeros(len(t),complex);w=np.zeros(len(t))
    for sgn in (0,-2*pi):
        u=t+sgn;v=W0(u);idx=v>0
        out[idx]+=v[idx]*(1-K(u[idx],end));w+=v
    assert max(abs(w-1))<1e-12 and abs(out[0])<1e-13
    out[-1]=out[-1].real;out[0]=out[0].real
    return np.concatenate([out,np.conj(out[-2:0:-1])])
def mu(n):
    res=1;k=2
    while k*k<=n:
        if n%k==0:
            res=-res;n//=k
            if n%k==0:return 0
        k+=1
    return -res if n>1 else res
def ph(q):return sum(gcd(a,q)==1 for a in range(q))
def check(end,R):
    d=lcm(*range(1,R+1));j=np.arange(d)
    L=Lgrid(d,end)
    h=np.array([mu(d//gcd(k,d))**2/ph(d//gcd(k,d))**2 if d//gcd(k,d)<=R else 0 for k in range(d)])
    a=h*L
    P=(d*np.fft.ifft(a)).real
    S=(d*np.fft.ifft(h)).real
    ell=np.fft.fft(L).real/d
    # Exact cyclic alias version of the shifted-series formula, checked by direct dot.
    for n in [0,1,2,3,4,d//3,d-1]:
        assert abs(P[n]-np.dot(ell,S[(n+j)%d]))<1e-10
    wrong=np.dot(ell,S[(2-j)%d])
    assert abs(wrong-P[2])>1e-5, 'Fourier sign test not discriminating'
    cL=np.sum(abs(a)**2)
    cE=np.sum(abs(a[:d//2]+a[d//2:])**2)
    msfull=np.mean(P**2)
    mse=np.mean(P[::2]**2)
    assert abs(msfull-cL)<1e-12 and abs(mse-cE)<1e-12
    X=262144;N=np.arange(X,2*X+1);z=(N-1)*P[N%d]
    ratio=(z@z)/X**3;ev=N%2==0;raE=(z[ev]@z[ev])/X**3
    print('b exact mass, R, d:',1+(end-.5),R,d)
    print('  correct shift P_R(2), WRONG-sign shift:',P[2],wrong)
    print('  full: period mean vs coefficient square sum',msfull,cL)
    print('  even: period mean vs paired coefficient square sum',mse,cE)
    print('  weighted dyadic normalized full, prediction 7/3*C_L:',ratio,7*cL/3)
    print('  weighted dyadic normalized even, prediction 7/6*C_e:',raE,7*cE/6)
    # Use fine sampling separately for nonzero even negative Fourier mass.
    M=8192; LL=Lgrid(M,end);le=np.fft.fft(LL).real/M
    ii=np.arange(M);negmass=np.sum(le[ii%4==2])
    gap=LL[M//4].real-LL[M//2].real/2
    assert gap>0 and abs(gap+2*negmass)<1e-12
    k=int(np.argmin(np.where(ii%4==2,le,np.inf)));k=k if k<=M//2 else k-M
    print('  even Fourier gap, index negative, ell:',gap,k,le[k%M])
for end in (.55,1.0):
    check(end,8)
print('Numerical identity checks only for finite Fourier polynomials. Uniform error proof is independent.')
