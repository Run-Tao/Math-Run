#!/usr/bin/env python3
"""Finite floating checks only. Outputs variant sign/energy and independent dense-quadrature guard."""
import sys,json,math
import numpy as np
from scipy.special import roots_legendre
from scipy.interpolate import CubicSpline

def step(t):
    t=np.asarray(t,dtype=float)
    ret=np.zeros_like(t); ret[t>=1]=1
    a=(t>0)&(t<1); u=t[a]
    ret[a]=1/(1+np.exp(np.clip(1/u-1/(1-u),-700,700)))
    return ret
def bump(u): return step(2*(1-np.abs(u)))
def profile(t): return step((t-.60)/.04)*step((.90-t)/.04)
def prime_weights(n):
    L=np.zeros(n+1);s=np.ones(n+1,bool);s[:2]=0
    for p in range(2,n+1):
        if s[p]:
            s[p*p::p]=False
            k=p
            while k<=n: L[k]=math.log(p);k*=p
    return L
def mu(n):
    k=n;u=1;p=2
    while p*p<=k:
        if k%p==0:
            k//=p;u=-u
            if k%p==0:return 0
        p+=1
    return -u if k>1 else u
def cq(q,d):
    ret=np.zeros_like(d)
    for h in range(1,q+1):
        if q%h==0: ret+=(d%h==0)*(h*mu(q//h))
    return ret
def calc(X):
    n=np.arange(X+1); w=prime_weights(X)*profile(n/X)
    R=np.convolve(w,w); ids=np.where(R>1e-8)[0]; r=R[ids]
    dmax=2*X; d0=np.arange(dmax+1)
    C=np.cumsum(np.stack([cq(q,d0) if q else d0*0 for q in range(math.isqrt(math.isqrt(2*X))+1)]),axis=0)
    nodes,wg=roots_legendre(144)
    wc=wg*bump(nodes)/(2*np.pi)
    grid=np.arange(0,2*math.sqrt(X)+.02,.008)
    spl=CubicSpline(grid,np.cos(grid[:,None]*nodes)@wc)
    N=np.arange(X,2*X+1,2); j=[];check_quads=[]
    for k in N:
        eta=1/math.sqrt(k); q=math.isqrt(math.isqrt(k)); d=ids-k
        h=eta*spl(np.abs(d)*eta)
        j.append(R[k]-(h*C[q,np.abs(d)])@r)
    j=np.asarray(j); psi=step((N/X-1)/.18)*step((2-N/X)/.18)
    th=[]
    for q in range(1+math.floor(1.5*X**.25),1+math.floor(2*X**.25)):
        if not q%2 or not mu(q):continue
        for a in range(q):
            if math.gcd(a,q)==1: th.append(2*np.pi*a/q)
    S1=np.array([np.exp(1j*z*n)@w for z in th]); F=np.array([np.exp(1j*z*N)@(j*psi) for z in th])
    T=0
    for q in range(1+math.floor(1.5*X**.25),1+math.floor(2*X**.25)):
        if q%2 and mu(q):
            z=sum(np.exp(2j*np.pi*a*n/q)@w for a in range(q) if math.gcd(a,q)==1)
            T=max(T,abs(z-cq(q,n)@w))
    if X<=2048:
        # Independent direct circle-grid integration, not using Ramanujan or hole transform.
        for mult in (32,64):
            M=mult*X; alpha=np.arange(M)*2*np.pi/M; G=np.fft.ifft(w,n=M)*M
            err=[]
            for k in N[::max(1,len(N)//11)]:
                mask=np.ones(M);eta=1/math.sqrt(k)
                for d in range(1,math.isqrt(math.isqrt(k))+1):
                    for a in range(d):
                        if math.gcd(a,d)==1:
                            delta=(alpha-2*np.pi*a/d+np.pi)%(2*np.pi)-np.pi
                            mask-=bump(delta/eta)
                jd=(np.fft.fft(mask*G**2)/M)[k].real
                err.append(abs(jd-j[(k-X)//2]))
            check_quads.append([int(M),float(max(err))])
    return dict(X=int(X),probes=len(th),energy_norm=float(j@j/X**2.5),positive_mass_norm=float((psi*np.maximum(j,0)).sum()/X**1.5),negative_mass_norm=float((psi*np.maximum(-j,0)).sum()/X**1.5),min_J=float(j.min()),max_J=float(j.max()),ramanujan_identity_max_abs=float(T),sum_probe_S2_norm=float((abs(S1)**2).sum()/X**2),sum_even_F_abs_norm=float(abs(F).sum()/X**2),circle_grid_crosscheck=check_quads)
if __name__=='__main__':
    print(json.dumps([calc(x) for x in (256,512,1024,2048,4096)],indent=2))
