"""C3-460 finite diagnostic of the actual C3-439 excess mask.
Requires numpy. Not a proof of flatness or any asymptotic estimate.
Test alpha=2, beta=1, nu=0 in p=3,5,7; exact integral q/d masks.
"""
import numpy as np

for p in [3,5,7]:
    d0=p**3; D=p**4; E=p; q0=(1-p)%d0
    rec=pow(q0,-1,p*p)
    b=np.arange(1,D,dtype=np.int64)
    b=b[b%p!=0]
    bi=np.array([pow(int(x),-1,D) for x in b],dtype=np.int64)
    f=np.zeros((D,D),dtype=np.complex128)
    for z in range(E):
        q=q0+d0*z
        c=(q*bi)%D
        d=(q-1+p)//(p*p)
        phase=(-(b+c)*rec-d)%(p*p)
        f[b,c]=np.exp(2j*np.pi*phase/(p*p))
    h=np.fft.fft2(f)/D**2
    expected=E/D**1.5
    nonzero=np.abs(h)>expected*1e-6
    k,l=np.nonzero(nonzero)
    allowed=np.all((k*l)%E==q0%E)
    ratios=np.abs(h[nonzero])/expected
    assert allowed and len(k)==(p-1)*d0*d0
    assert np.max(np.abs(ratios-1))<1e-10
    print(p,D,len(k),allowed,float(ratios.min()),float(ratios.max()))
