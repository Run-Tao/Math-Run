"""Two deterministic checks of the analytic note; run python mode_checks.py."""
from pathlib import Path
import csv
from math import sqrt
import mpmath as mp
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
from scipy.special import roots_legendre
mp.mp.dps=90
base=Path(__file__).resolve().parent

def beta_direct(j,s,k):
    a=(1+1j*(s+k))/2
    b=(1+1j*(s-k))/2
    return mp.fsum((-1)**(j-h)*mp.binomial(j,h)*mp.binomial(j+h,h)*
                  mp.beta(a+h,b)/mp.beta(a,b) for h in range(j+1))

def recurrence(j,s,k):
    if not j: return mp.mpc(1)
    old=mp.mpf(1); new=k
    for n in range(1,j):
        old,new=new,((2*n+1)*k*new-n*(n*n+s*s)*old)/(n+1)
    return 1j**j*new/mp.rf(1+1j*s,j)

def run():
    with (base/'mode_checks.csv').open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['s','degree','max_abs_moment_error','max_scaled_node_error','weyl_ceiling'])
        for s0 in [1,7,40,300,1000]:
            s=mp.mpf(s0)
            for j in [2,4,8,16,32]:
                diffs=[]
                for r in map(mp.mpf,['0.001','0.17','0.5','0.798','0.999']):
                    k=(2*r-1)*s
                    diffs.append(abs(beta_direct(j,s,k)-recurrence(j,s,k)))
                m=np.arange(1,j,dtype=float)
                off=m/np.sqrt(4*m*m-1)*np.sqrt(1+(m/s0)**2)
                nodes=eigvalsh_tridiagonal(np.zeros(j),off)
                roots=roots_legendre(j)[0]
                maximum=float(max(abs(nodes-roots)))
                budget=(j-1)**2/(sqrt(3)*s0**2)
                assert maximum <= budget+1e-12
                assert max(diffs)<mp.mpf('1e-55')
                w.writerow([s0,j,mp.nstr(max(diffs),7),f'{maximum:.12g}',f'{budget:.12g}'])
if __name__=='__main__': run()
