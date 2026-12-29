"""Finite sign / kernel diagnostics. Not a proof of an asymptotic or of RH.
python 03_window_checks.py       # numpy, scipy
"""
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import simpson, quad

def smoothstep(x):
    a=np.asarray(x, dtype=float)
    aa=np.clip(a,1e-12,1-1e-12)
    with np.errstate(over='ignore'):
        out=1/(1+np.exp(1/aa-1/(1-aa)))
    return np.where(a<=0,0,np.where(a>=1,1,out))
def chi(r):
    return smoothstep(4*(r-.5))*smoothstep(4*(1.5-r))
def bump(x):
    x=np.asarray(x)
    out=np.zeros_like(x, dtype=float); ok=np.abs(x)<1
    out[ok]=np.exp(-4*x[ok]**2/(1-x[ok]**2))
    return out
def invb(x):
    # symmetric compact smooth frequency integral; block to cap memory
    v,w=roots_legendre(240); w=w*bump(v)/(2*np.pi)
    return np.concatenate([np.cos(np.outer(z,v))@w for z in np.array_split(x,16)])
def kernel_A():
    print('A: weighted sup on test grid; k=2. Each row uses a different N.')
    z=np.linspace(-200,200,8001); y=np.array([-5,-2,-1,-.4,0,.4,1,2,5.]);theta=2.
    for N in (2**9,2**12,2**15,2**18):
        eta=N**(-1/3); e=1/(N*eta); lam=e/eta
        r=1+e*z;cut=chi(r);active=cut>0
        h=np.zeros(len(z), complex)
        v=np.log1p(e*z[active])/e
        h[active]=cut[active]/r[active]*invb(v)*np.exp(1j*theta*(z[active]-v)/eta)
        vals=np.array([simpson(h*np.exp(1j*t*z),x=z) for t in y])
        err=np.max(np.abs(vals-bump(y))*(1+np.abs(y))**2)
        print(f'N={N:7d}, lambda={lam:.7f}, err={err:.7f}, err/lambda={err/lam:.6f}')
def qcomplex(f,a,b):
    return quad(lambda x:float(np.real(f(x))),a,b,epsabs=3e-12,limit=300)[0] + 1j*quad(lambda x:float(np.imag(f(x))),a,b,epsabs=3e-12,limit=300)[0]
def kernel_B():
    print('B: nonlinear pullback, direct dt vs independent du quadrature; wrong = dropped Jacobian')
    N=120.;theta=.8;nu=.8
    for width in (7.,12.,20.):
        def g(t):return np.exp(-.5*(t/width)**2-1j*theta*t)/(np.sqrt(2*np.pi)*width)
        def original(t):return chi(1+t/N)*g(t)*np.exp(1j*N*nu*np.log1p(t/N))
        def pull(u):
            q=np.exp(u/N)
            return chi(q)*g(N*np.expm1(u/N))*np.exp(1j*nu*u)
        v=qcomplex(original,-N/2,N/2)
        a,b=N*np.log(.5),N*np.log(1.5)
        good=qcomplex(lambda u:np.exp(u/N)*pull(u),a,b)
        wrong=qcomplex(pull,a,b)
        assert abs(v-good)<1e-9
        print(f'w={width:g}, L={v.real:.9f}{v.imag:+.9f}i, good-diff={abs(v-good):.3g}, wrong-diff={abs(v-wrong):.6f}')
def signs():
    # Exact test of orthogonality on 7 equally spaced torus points.
    alpha=2*np.pi*np.arange(7)/7
    # Discrete g(-1)=1, g(1)=0; S=e^(i alpha) means R(2)=1.
    G=np.exp(-1j*alpha);N=3
    good=np.mean(G*np.exp(-2j*alpha)*np.exp(1j*N*alpha))
    wrong=np.mean(G*np.exp(2j*alpha)*np.exp(-1j*N*alpha))
    assert abs(good-1)<1e-12 and abs(wrong)<1e-12
    print('Exact finite Fourier sign fixture (float eval): correct=',round(good.real,12),' wrong=',round(wrong.real,12))
if __name__=='__main__':
    signs();kernel_A();kernel_B()

