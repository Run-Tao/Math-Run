"""Independent quadrature of exact physical kernels (never a finite-zero substitute).
Requires numpy. Uses three checks: Fresnel centre, moving-q lattice, finite true Lambda proxy.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from math import pi,gcd,isqrt
import argparse

def bump(x):
    a=np.asarray(abs(x), dtype=float); out=np.where(a<=.5,1.,0.)
    mask=(a>.5)&(a<1)
    t=2*a[mask]-1
    v=1/t-1/(1-t)
    out[mask]=1/(1+np.exp(-np.clip(v,-700,700)))
    return out
def gl(n):
    z,w=leggauss(n)
    return z,w*bump(z)
def fhat(s,z,w):
    s=np.atleast_1d(s)
    out=[]
    for k in range(0,len(s),2048):
        out.append(np.cos(s[k:k+2048,None]*z[None,:])@w/(2*pi))
    return np.concatenate(out)
def fresnel(theta,z,w):
    return np.exp(1j*pi/4)/np.sqrt(2*pi*theta)*np.sum(w*np.exp(-1j*z*z/(2*theta)))
def centre(N,theta,z,w,U=120):
    # Constant window profile B0(theta) b; divide by this fixed centre factor.
    # At sufficiently large N this also equals the actual B0(theta+eta*z) b(z) plateau profile.
    t=np.linspace(-U,U,int(100*U)+1)
    eta=1/np.sqrt(N);a=eta*t
    ph=theta*N*(np.expm1(a)-a)
    vals=bump(2*np.expm1(a))*fhat(t,z,w)*np.exp(1j*ph)
    return np.trapezoid(vals,t)
def centers(Nmax,theta0,width):
    Q=int(Nmax**.25)
    while (Q+1)**4<=Nmax:Q+=1
    for q in range(2,Q+1):
        for a in range(1,q):
            if gcd(a,q)==1:
                theta=2*pi*a/q
                if abs(theta-theta0)<width+1.2/min(np.sqrt(Nmax/2),np.sqrt(Nmax)):
                    yield q,theta
def kernel(N,t,theta0,z,w,width=.30,cut=140.):
    """Return real physical g_N(t), including every q allowed by N.
    For inverse transform b, numerical base truncation |width*u| <= cut.
    B0 is (b((nu-theta0)/width)+b((nu+theta0)/width))/2.
    """
    N,t=np.broadcast_arrays(np.asarray(N,float),np.asarray(t,float))
    common=np.zeros_like(t)
    good=(N>0)&(1+t/np.maximum(N,1)>.5)&(1+t/np.maximum(N,1)<1.5)
    if not good.any():return common
    N=N[good];t=t[good]
    y=1+t/N;u=N*np.log1p(t/N);eta=1/np.sqrt(N);pref=bump(2*(y-1))/y
    result=np.zeros_like(t)
    base=abs(width*u)<=cut
    result[base]=width*np.cos(theta0*u[base])*fhat(width*u[base],z,w)
    for q,theta in centers(float(N.max()),theta0,width):
        mask=(N>=q**4)&(abs(theta-theta0)<=width+eta)
        ids=np.nonzero(mask)[0]
        for k in range(0,len(ids),1024):
            i=ids[k:k+1024]; freq=theta+eta[i,None]*z[None,:]
            # +theta and -theta combined, exactly real; each B0 has one-half height.
            A=bump((freq-theta0)/width)
            inv=eta[i]*((A*np.cos(freq*u[i,None]))@w)/(2*pi)
            result[i]-=inv
    common[good]=pref*result
    return common
def ap_kernel(X,m,d,r,theta0,z,w,T=45.):
    L=max(X,int(m-T*np.sqrt(X)));U=min(2*X,int(m+T*np.sqrt(X)))
    N=np.arange(L+(r-L)%d,U+1,d)
    val=np.sum(bump(2*(N/X-1.5))*kernel(N,m-N,theta0,z,w))
    K=fresnel(theta0,z,w)
    pred=float(bump(2*(m/X-1.5)))*((1-K)*np.exp(-1j*theta0*(m-r))).real/d
    return val,pred
def Rweight(M):
    f=np.ones(M+1,dtype=bool);f[:2]=False
    for p in range(2,isqrt(M)+1):
        if f[p]:f[p*p::p]=False
    a=np.zeros(M+1)
    for p in np.flatnonzero(f):
        q=int(p)
        while q<=M:
            a[q]=np.log(p);q*=p
    Len=1<<(2*M+1).bit_length()
    return np.fft.irfft(np.fft.rfft(a,Len)**2,Len)[:M+1]
def true_proxy(X,d,r,theta0,z,w):
    R=Rweight(3*X)
    S=0.
    for N in range(X+(r-X)%d,2*X+1,d):
        h=float(bump(2*(N/X-1.5)))
        if h==0:continue
        m=np.arange(N//2+1,(3*N+1)//2)
        S+=h*np.sum(R[m]*kernel(N,m-N,theta0,z,w))
    q=2 if theta0==pi else 3
    H=np.trapezoid(np.linspace(1,2,10001)*bump(2*(np.linspace(1,2,10001)-1.5)),np.linspace(1,2,10001))
    pred=H*((1-fresnel(theta0,z,w))*np.exp(1j*theta0*r)).real/d/((q-1)**2)
    return S/X**2,pred
def main():
    args=argparse.ArgumentParser();args.add_argument('--fast',action='store_true');opt=args.parse_args()
    z,w=gl(384)
    print('b mass numerical:',w.sum(),'(exact by symmetric transition: 3/2)')
    for theta in (pi,2*pi/3):
        K=fresnel(theta,z,w)
        print('theta/pi, K Fresnel, proven magnitude bound:',theta/pi,K,1.5/np.sqrt(2*pi*theta))
        for N in (256,4096,65536,1048576):
            K_N=centre(N,theta,z,w)
            print('  finite central transform N, value, abs-error',N,K_N,abs(K_N-K))
        assert abs(centre(1048576,theta,z,w)-K)<.002
    # q=17^4 jump, then q=23^4 jump. The slice m at the jump is not quietly frozen.
    for X,m in [(4096,6144),(16384,24577),(55680,17**4),(186560,23**4)]:
        for d,r,theta in [(2,0,pi),(6,2,2*pi/3)]:
            val,pred=ap_kernel(X,m,d,r,theta,z,w,T=45)
            val2,_=ap_kernel(X,m,d,r,theta,z,w,T=70)
            print('AP full moving Q: X,m,d,r,theta/pi, value, expected limit, tail variation:',
                  X,m,d,r,theta/pi,val2,pred,abs(val-val2))
    for X in ([256,512] if opt.fast else [256,512,1024]):
        for d,r,theta in [(2,0,pi),(6,2,2*pi/3)]:
            v,P=true_proxy(X,d,r,theta,z,w)
            print('actual Lambda physical proxy: X,d,r,theta/pi, mean/X^2, limiting mean:',X,d,r,theta/pi,v,P)
    print('Quadrature/floating checks only. Actual Lambda uses true prime powers; no zeros sampled.')
if __name__=='__main__':main()
