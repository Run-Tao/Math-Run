"""Numerical demonstration of (3)/(6)/§8 for one isolated critical hole.
This tests only an analytic kernel, not zeta zero counts or Goldbach.
SciPy/NumPy double-precision quadrature; refinement differences are not certified bounds.
"""
from pathlib import Path
import csv, math
import numpy as np
from scipy.special import roots_legendre

OUT = Path(__file__).with_name("inverse-chirp-check.csv")
THETA = np.pi
ZETA = np.array([-2., -1.5, -1., -.5, 0., .5, 1., 1.5, 2.])
N_LIST = [2**j for j in range(16, 27, 2)]

def smooth_fall(s):
    s = np.asarray(s, dtype=float)
    out = np.ones_like(s)
    out[s >= 1] = 0
    keep = (s > 0) & (s < 1)
    u = s[keep]
    a = np.exp(-1/(1-u))
    b = np.exp(-1/u)
    out[keep] = a/(a+b)
    return out

def bump(v):
    return smooth_fall(2*np.abs(v)-1)

def cutoff(x):
    return smooth_fall(4*np.abs(x)-1)  # χ(1+x), support |x|<1/2

def gauss_nodes():
    x,w = roots_legendre(300)
    v = np.concatenate([(x+1)/4, .5+(x+1)/4])
    w = np.tile(w/4,2)
    return v,w*bump(v)

def precompute(z, v, w):
    a = np.empty_like(z)
    for k in range(0,z.size,2048):
        a[k:k+2048] = np.cos(z[k:k+2048,None]*v[None,:]) @ w/np.pi
    return a

def fr_profile(v,w):
    # The Fresnel integral with the *negative* quadratic chirp.
    out = np.exp(1j*(ZETA[:,None]-v[None,:])**2/(2*THETA))
    out += np.exp(1j*(ZETA[:,None]+v[None,:])**2/(2*THETA))
    return np.exp(-1j*np.pi/4)/np.sqrt(2*np.pi*THETA)*(out@w)

def exact_profile(N,z,bb):
    e=1/np.sqrt(float(N))  # c=1 => eta=e
    x=e*z
    mask=np.abs(x)<.5
    z,x,bb=z[mask],x[mask],bb[mask]
    log=np.log1p(x)
    base=cutoff(x)*bb*np.exp(1j*THETA*(log-x)/(e*e))
    a=base[None,:]*np.exp(1j*ZETA[:,None]*log[None,:]/e)
    return np.trapezoid(a,z,axis=1)

def run():
    v,w=gauss_nodes()
    J=fr_profile(v,w)
    estimates=[]
    for extent,step in [(120,.01),(160,.005)]:
        z=np.linspace(-extent,extent,round(2*extent/step)+1)
        bb=precompute(z,v,w)
        estimates.append({N:exact_profile(N,z,bb) for N in N_LIST})
    coarse,fine=estimates
    rows=[]
    for N in N_LIST:
        err=float(np.max(np.abs(fine[N]-J)))
        delta=float(np.max(np.abs(fine[N]-coarse[N])))
        center=fine[N][4]
        rows.append(dict(N=N, sqrt_N=np.sqrt(N), max_grid_error=err,
                         sqrt_N_times_error=np.sqrt(N)*err,
                         refinement_difference=delta,
                         exact_center_real=center.real, exact_center_imag=center.imag,
                         quadratic_center_real=J[4].real,quadratic_center_imag=J[4].imag,
                         raw_center=1.0))
    with OUT.open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys())
        writer.writeheader(); writer.writerows(rows)
    print(OUT.read_text())
if __name__=="__main__":
    run()
