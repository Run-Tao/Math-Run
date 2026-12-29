"""Finite diagnostics for a smooth angular strip using the supplied zero data.
No fit or asymptotic claim. Usage: python angular_sector_check.py Goldbach-zero-phase-kit.zip
"""
import sys, zipfile, csv
import numpy as np
from scipy.special import loggamma, expit

def bump(x):
    u=2*np.abs(np.asarray(x))-1
    z=np.clip(u,1e-10,1-1e-10)
    return np.where(u<=0,1.,np.where(u>=1,0.,expit(1/z-1/(1-z))))

def cardinal(s):
    u=(np.abs(s)-3*np.pi/4)/(np.pi/2)
    z=np.clip(u,1e-10,1-1e-10)
    return np.where(u<=0,1.,np.where(u>=1,0.,expit(1/z-1/(1-z))))

with zipfile.ZipFile(sys.argv[1]) as z:
    name=next(n for n in z.namelist() if n.endswith('/zeros.txt'))
    roots=np.array([float(t) for t in z.read(name).decode().split()])
assert np.all(np.diff(roots)>0)
Ns=[300,330,360,390,420,450]
assert roots[-1]+roots[0]>3.8*max(Ns)
i,j=np.triu_indices(len(roots))
s=roots[i]+roots[j]; keep=s<3.8*max(Ns)
i,j,s=i[keep],j[keep],s[keep]
g1,g2=roots[i],roots[j]
logg=loggamma(.5+1j*roots)
coeff=np.exp(logg[i]+logg[j]-loggamma(1+1j*s))*(1+(i!=j))
rows=[]
from math import gcd
for N in Ns:
    r0=.5
    u=(g1-r0*s)/np.sqrt(N)
    w=bump((s/N-2.5)/1.3)*bump(u)*cardinal(s/N)
    mask=w>0
    x=s[mask]/N
    P=np.zeros_like(x); Q=int(N**(1/6)); eta=N**(-.5+.04)
    for q in range(1,Q+1):
        for a in range(q+1):
            if gcd(a,q)==1: P+=bump((x-2*np.pi*a/q)/eta)
    assert max(P)<=1+1e-12
    exact=coeff[mask]*np.exp(1j*s[mask]*np.log(N))
    # independent linearization, with exact F residual (not quadratic approximation)
    t=g1[mask]/s[mask]
    F=lambda r:r*np.log(r)+(1-r)*np.log(1-r)
    J=s[mask]*(F(t)-F(.5))
    phase=s[mask]*np.log(N/2)+J-np.pi/4
    approx=np.sqrt(2*np.pi/s[mask])*np.exp(1j*phase)*(1+(i[mask]!=j[mask]))
    ww=w[mask]
    val=2*np.real(np.sum(ww*exact)); absval=2*np.sum(ww*np.abs(exact))
    minor=2*np.real(np.sum(ww*(1-P)*exact))
    err=2*np.sum(ww*np.abs(exact-approx))
    rows.append([N,Q,int(np.sum(1+(i[mask]!=j[mask]))),val,absval,minor,err])
with open('angular_sector_diagnostics.csv','w',newline='') as f:
    writer=csv.writer(f);writer.writerow(['N','Q','ordered_pairs_positive','signed_full','absolute_full','signed_minor','phase_l1_error']);writer.writerows(rows)
for row in rows: print(*[f'{x:.8g}' for x in row])
