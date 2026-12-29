"""Independent non-certified numeric checks of DG and signed quantile counterexample.
Usage: python check_discrete_hahn.py /path/to/Goldbach-zero-phase-kit.zip
"""
import numpy as np
import scipy.special as sp
from scipy.integrate import cumulative_trapezoid, trapezoid
from pathlib import Path
import zipfile, io, csv, sys
here=Path(__file__).resolve().parent
d=5

def f_modes(s,k,max_degree=4):
    """M_j exact three-term recurrence, with shape (sample, degree+1)."""
    s=np.broadcast_to(s,np.shape(k))
    c=1+1j*s
    out=np.empty((k.size,max_degree+1),complex)
    out[:,0]=1
    out[:,1]=1j*k/c
    for j in range(1,max_degree):
        out[:,j+1]=((2*j+1)*1j*k*out[:,j]+j*(j+1-c)*out[:,j-1])/((j+1)*(c+j))
    return out
def w_beta(s,k):
    x=(s+k)/2;y=(s-k)/2
    return 2*np.pi/s*(-np.expm1(-2*np.pi*s))/((1+np.exp(-2*np.pi*x))*(1+np.exp(-2*np.pi*y)))
def gram(s,k,weights,norm):
    m=f_modes(s,k,d-1)*np.sqrt(2*np.arange(d)+1)[None,:]
    return m.T@(np.conj(m)*(weights*w_beta(s,k)/norm)[:,None])
def gram_stats(g):
    ident=np.eye(d)
    e=np.linalg.eigvalsh(g)
    return float(np.max(abs(e-1))),float(e[0]),float(e[-1]),float(np.max(abs(g-np.diag(np.diag(g)))))
def actual_sample(zeros,T,H):
    left=[];right=[]
    for x in zeros[zeros<T+H]:
        y= zeros[np.searchsorted(zeros,T-x):np.searchsorted(zeros,T+H-x)]
        if len(y):
            left.append(np.full(len(y),x));right.append(y)
    x=np.concatenate(left);y=np.concatenate(right)
    w=4*np.pi**2/(np.log(x/(2*np.pi))*np.log(y/(2*np.pi)))
    return len(x),gram(x+y,x-y,w,2*np.pi*H)
def K(s,k):
    a=.5+.5j*(s+k);b=.5+.5j*(s-k)
    return np.exp(sp.loggamma(a)+sp.loggamma(b)-sp.loggamma(1+1j*s)+1j*s*np.log(s))
def c_mask(v):
    z=(np.abs(v)-.375)/.125
    h=np.zeros_like(z)
    q=np.abs(z)<1
    h[q]=np.exp(1-1/(1-z[q]**2))
    return h
def counter(s):
    e=.35
    # dx=0.02. At high s, our anti-phase bump stays away from endpoints.
    kpos=np.linspace(0,s,int(np.ceil(s/.02))+1)
    z=K(s,kpos)
    p=1-e*c_mask(kpos/s)*np.real(z/abs(z))
    cdf=cumulative_trapezoid(p,kpos,initial=0.)
    lam=np.log(3+s)
    q=(np.arange(int(lam*cdf[-1]))+.5)/lam
    sample=np.interp(q,cdf,kpos)
    sample=np.concatenate((-sample[::-1],sample))
    exact=2*trapezoid(p*z,kpos)
    disc=K(s,sample).sum()/lam
    g=gram(s,sample,np.full(len(sample),1/lam),4*np.pi)
    return len(sample),2*trapezoid(z,kpos).real,exact.real,disc.real,(disc-exact).real,np.max(np.abs(cdf-kpos)),*gram_stats(g)
if __name__=='__main__':
    with zipfile.ZipFile(sys.argv[1]) as f:
        zeros=np.loadtxt(io.BytesIO(f.read(next(n for n in f.namelist() if n.endswith('/zeros.txt')))))
    with (here/'actual_hahn_gram.csv').open('w') as f:
        w=csv.writer(f)
        w.writerow(['T','H','ordered_pairs','operator_error','min_eigen','max_eigen','max_offdiag'])
        for T in (100,200,400,800,1200,1500):
            for H in (1,5,20,80):
                if T+H>zeros[-1]:continue
                n,g=actual_sample(zeros,T,H)
                w.writerow([T,H,n,*gram_stats(g)])
    with (here/'hahn_negative_quantile.csv').open('w') as f:
        w=csv.writer(f)
        w.writerow(['s=N','sample_size','uniform_integral_real','modulated_integral_real','modulated_sample_real','sample_minus_integral_real','max_mass_deviation_half','gram_operator_error','min_eigen','max_eigen','max_offdiag'])
        for s in (100,400,1600,6400):
            w.writerow([s,*counter(s)])
