#!/usr/bin/env python3
"""Finite floating tests of a synthetic symmetric two-pole packet.
No assertion that the specified poles are actual L-function zeros."""
import json, math
import numpy as np
from scipy.special import roots_legendre
import mpmath as mp
mp.mp.dps=80

def step(x):
    x=np.asarray(x)
    out=np.zeros_like(x,dtype=float)
    out[x>=1]=1
    a=(x>0)&(x<1)
    u=x[a]
    out[a]=1/(1+np.exp(np.clip(1/u-1/(1-u),-700,700)))
    return out
def V(x):return step(4-x)
def exact(b,g):
    b,g=mp.mpf(str(b)),mp.mpf(str(g))
    C=mp.beta(b+1j*g,b+1j*g); D=mp.re(mp.beta(b+1j*g,b-1j*g))
    records=[]
    for k in (max(2, int(mp.ceil(10*g))), max(4, int(mp.ceil(20*g))), max(8, int(mp.ceil(30*g)))):
        for sign in (-1,1):
            phase=(2*mp.pi*k +(mp.pi if sign==-1 else 0)-mp.arg(C))/(2*g)
            n=int(2*mp.nint(mp.exp(phase)/2))
            I=2*D+2*mp.re(mp.exp(2j*g*mp.log(n))*C)
            records.append(dict(k=k,sign=sign,N=str(n),value=float(I)))
    return dict(b=float(b),gamma=float(g),Cabs=float(abs(C)),D=float(D),ratio=float(abs(C)/D),eigenvalues=[float(D-abs(C)),float(D+abs(C))],extrema=[float(2*(D-abs(C))),float(2*(D+abs(C)))],physical_phase_examples=records)

def quadrature(Y,b,g,Mt,spacing,orders=14):
    nt,wt=roots_legendre(Mt); t=Y*nt; wt=Y*wt/(2*np.pi)
    # log-u Gauss integration: bounded interval and exp-decaying low endpoint.
    xa,xb=-math.log(4),45
    fine_step=min(spacing, (3.6 if spacing>.15 else 1.8)/Y)
    edges=np.concatenate([np.linspace(xa,3,1+int(math.ceil((3-xa)/fine_step)))[:-1],np.linspace(3,xb,1+int(math.ceil((xb-3)/spacing)))])
    mid=(edges[:-1]+edges[1:])/2; hw=(edges[1:]-edges[:-1])/2
    nx,wx=roots_legendre(orders)
    v=(mid[:,None]+hw[:,None]*nx).ravel(); w=(hw[:,None]*wx).ravel(); u=np.exp(-v)
    a=w*V(u)*np.exp(-b*v)
    C=complex(mp.beta(b+1j*g,b+1j*g))
    ph=(math.pi-np.angle(C))/2  # exact minimum phase γ log N modulo π
    f=2*a*np.cos(ph-g*v)
    gt=np.empty_like(t,dtype=complex)
    for k in range(0,len(t),32):
        gt[k:k+32]=np.exp(1j*t[k:k+32,None]*u)@f
    I=(wt*np.exp(-1j*t))@(gt*gt)
    return [float(I.real),float(I.imag)]
if __name__=='__main__':
    records=[exact(.95,i) for i in (.25,1.,5.)]
    # Genuinely finite sharp-band integration for the γ=1 packet.
    band=[]
    for Y in (4,8,16,32,64,128):
        a=quadrature(Y,.95,1.,max(128,math.ceil(5*Y)),.20)
        z=quadrature(Y,.95,1.,max(256,math.ceil(9*Y)),.12)
        band.append(dict(Y=Y,coarse=a,fine=z,delta=abs(a[0]-z[0])))
    print(json.dumps(dict(exact_beta=records,sharp_band_beta095_gamma1=band),indent=2))

