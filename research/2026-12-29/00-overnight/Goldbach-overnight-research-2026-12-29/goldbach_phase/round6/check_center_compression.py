"""Floating midpoint discretization of LOCAL compression only.
Not an enclosure of Li-Liu's full Hardy operator or an asymptotic test of S.
Uses true von Mangoldt on finite N and finite-product singular-series approximate.
"""
from pathlib import Path
import numpy as np, csv
from scipy.linalg import eigh

HERE=Path(__file__).resolve().parent

def primes_upto(N):
    a=np.ones(N+1,dtype=bool);a[:2]=False
    for p in range(2,int(np.sqrt(N))+1):
        if a[p]:a[p*p::p]=False
    return np.where(a)[0]

def mangoldt(N,primes):
    v=np.zeros(N+1)
    for p in primes[primes<=N]:
        m=int(p)
        while m<=N:
            v[m]=np.log(p);m*=p
    return v

def series_approx(N,primes):
    p=primes[primes>2]
    c2=np.exp(np.log1p(-1./(p-1)**2).sum())
    bad=p[N%p==0]
    return 2*c2*np.prod((bad-1)/(bad-2))

def prim(x):
    t=np.clip(2*np.asarray(x)-1,-1,1)
    return (t*np.sqrt(1-t*t)+np.arcsin(t))/8

def one(N,primes,M,model=False):
    a,b=1/3,2/3;h=(b-a)/M
    edges=a+h*np.arange(M+1)
    t=a+h*(np.arange(M)+.5)
    w=(N*t)**(-2/np.log(N))+(N*t)**(-.25)
    fac=np.sqrt(2*np.pi*w)*t**(-1.5)
    lo=1-t[None,:];hi=t[:,None]
    integ=np.where(hi>=lo,prim(hi)-prim(lo),0.)
    if not model:
        v=mangoldt(N,primes);n=np.arange(int(np.ceil(a*N)),int(np.floor(b*N))+1)
        n=n[(np.gcd(n,N)==1)&(v[n]>0)&(v[N-n]>0)]
        u=n/N;S=series_approx(N,primes)
        mass=v[n]*v[N-n]*np.sqrt(u*(1-u))/(N*S)
        pref=np.r_[0.,np.cumsum(mass)]
        rhs=pref[np.searchsorted(u,hi,side='right')]
        lhs=pref[np.searchsorted(u,lo,side='left')]
        integ-=np.where(hi>=lo,rhs-lhs,0.)
    else:
        mass=np.array([]);u=np.array([]); S=1.
    mat=h*fac[:,None]*integ*fac[None,:]
    # Endpoint rounding can make boundary atoms represented differently;
    # symmetry is exact off measure-zero grid boundaries; symmetrize.
    mat=(mat+mat.T)/2
    mine=eigh(mat,subset_by_index=[0,0],eigvals_only=True)[0]
    maxe=eigh(mat,subset_by_index=[M-1,M-1],eigvals_only=True)[0]
    mass_per_cell=np.histogram(u,bins=edges,weights=mass)[0]
    # Include a grid endpoint's atom in both neighboring cells for a
    # conservative floating illustration of the analytic HS error bound.
    exactedge=np.searchsorted(edges,u)
    for q,m,k in zip(u,mass,exactedge):
        if 0<k<M and abs(edges[k]-q)<1e-12: mass_per_cell[k-1]+=m
    tv=mass_per_cell+np.diff(prim(edges))
    Amax=2*np.pi*((N*a)**(-2/np.log(N))+(N*a)**(-.25))*a**-3
    # |prefactor derivatives| <= (1.5+1/8)/a * Amax.
    L=b-a
    bound=2*Amax*np.sqrt(h*L*np.sum(tv**2))+(1.5+.125)/a*Amax*h*np.sum(tv)*L
    return dict(N=N,grid=M,is_no_pair_model=model,S_approx=S,pair_nodes=len(u),actual_weighted_pair_mass=float(np.sum(mass)),
                min_eigen_normalized=mine,max_eigen_normalized=maxe,
                hs_error_bound_illustrative=bound,positive_eigen_upper_illustrative=maxe+bound)

if __name__=='__main__':
    primes=primes_upto(1000000)
    rows=[]
    for N in (30000,120000,500000):
        for M in (100,400):
            rows.extend([one(N,primes,M,True),one(N,primes,M,False)])
    with (HERE/'center-compression-checks.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

    with (HERE/'signed-density-sharpness.csv').open('w') as fp:
        out=csv.writer(fp)
        out.writerow(['h','grid','eigen_min','eigen_max','norm_over_h','positive_over_h2'])
        m=800
        t=1/3+(np.arange(m)+.5)/(3*m)
        fac=np.sqrt(2*np.pi)*np.exp(-1)*t**(-1.5)
        for hh in (.075,.04,.02,.01,.005):
            lo=np.maximum(1-t[None,:],.5-hh);hi=np.minimum(t[:,None],.5+hh)
            mass=-np.maximum(0,hi-lo)
            mat=fac[:,None]*mass*fac[None,:]/(3*m)
            mat=(mat+mat.T)/2
            mn=eigh(mat,subset_by_index=[0,0],eigvals_only=True)[0]
            mx=eigh(mat,subset_by_index=[m-1,m-1],eigvals_only=True)[0]
            out.writerow([hh,m,mn,mx,max(-mn,mx)/hh,mx/hh**2])
