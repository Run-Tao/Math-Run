"""Exploratory cross-check using only the Mangoldt convolution to predict the
complete q=3 minus q=2 increment (not the whole minor arc).
Usage: python arithmetic_q3.py /path/to/experiment_dir
"""
import csv, json, sys
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from run import b,write
p=Path(sys.argv[1]); rows=[r for r in csv.DictReader((p/'local_q3.csv').open()) if r['Q']=='3']
top=3*max(int(r['N']) for r in rows)//2
lam=np.zeros(top+1)
for k in range(2,top+1):
    # Trial division avoids sharing the original sieve implementation.
    if not any(k%d==0 for d in range(2,int(np.sqrt(k))+1)):
        j=k
        while j<=top:
            lam[j]=np.log(k);j*=k
rconv=np.convolve(lam,lam)
def nodes(order):
    z,w=leggauss(order)
    return (z+3)/4,w*b((z+3)/4)/(4*np.pi)
def ar(N,eta,ns):
    x,w=ns; theta=2*np.pi/3
    m=np.arange(N//2,3*N//2+1);v=N*np.log1p((m-N)/N);u=eta*v
    bcheck=.5/np.pi*np.sinc(u/(2*np.pi))+(np.cos(u[:,None]*x)@w)
    # e^{i theta N} demodulation undone, with both reflected windows.
    return -2*np.sum(eta/m*rconv[m]*b(2*(m/N-1))*bcheck*np.cos(theta*v))
def fresnel(N,eta,ns):
    # equivalent to quad of even b(y) exp(i*pi/4 -i*c^2*y^2/(2pi))
    x,w=ns;c=eta*np.sqrt(1.5*N);theta=2*np.pi/3
    y,wt=leggauss(48);y=(y+1)/4;wt=wt/4
    phase=lambda t:np.exp(1j*(np.pi/4-c*c*t*t/(2*np.pi)))
    P=np.sqrt(2)*c/np.pi*(np.sum(phase(x)*w*np.pi)+np.sum(wt*phase(y)))
    return -2*np.real(np.exp(1j*theta*N)*.25*P)
lo=nodes(72);hi=nodes(112);out=[]
for r in rows:
    N=int(r['N']);eta=float(r['eta']);pred=ar(N,eta,hi);fr=fresnel(N,eta,hi)
    obs=(float(r['minor_q3'])-float(r['minor_q2']))/N
    out.append(dict(N=N,residue=N%3,observed=obs,arithmetic_pred=pred,fresnel_pred=fr,diff_obs_arith=obs-pred,
                    diff_obs_fresnel=obs-fr,arith_quad_stability=abs(pred-ar(N,eta,lo))))
write(p/'q3_arithmetic.csv',out)
def summarize(rows):
    def v(key):return np.array([r[key] for r in rows])
    return dict(count=len(rows),rms_to_arithmetic=np.mean(v('diff_obs_arith')**2)**.5,
              max_to_arithmetic=np.max(abs(v('diff_obs_arith'))),rms_to_fresnel=np.mean(v('diff_obs_fresnel')**2)**.5,
              max_quad_difference=np.max(v('arith_quad_stability')),
              equal_sign_arithmetic=int(np.sum(np.sign(v('arithmetic_pred'))==np.sign(v('observed')))),
              equal_sign_fresnel=int(np.sum(np.sign(v('fresnel_pred'))==np.sign(v('observed')))))
print(json.dumps({'all':summarize(out),'by_residue':{k:summarize([r for r in out if r['residue']==k]) for k in range(3)}},indent=2))
