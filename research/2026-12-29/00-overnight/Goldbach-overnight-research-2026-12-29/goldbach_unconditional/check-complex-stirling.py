"""Off-line synthetic Gamma data only, not asserted zeta zeros; mpmath 1.3."""
import mpmath as mp
from itertools import product
from pathlib import Path
import csv
mp.mp.dps=70
ni=(100,1000,10000,1000000)
rows=[]
for N in ni:
    error=[mp.mpf("0"),mp.mpf("0")]
    for r0,s,u,b1,b2 in product((mp.mpf(".2"),mp.mpf(".5"),mp.mpf(".8")),
                                 (mp.mpf("1.4"),mp.mpf("3.1")),
                                 (mp.mpf("-.8"),mp.mpf("0"),mp.mpf(".9")),
                                 (mp.mpf(".05"),mp.mpf(".5"),mp.mpf(".97")),
                                 (mp.mpf(".11"),mp.mpf(".5"),mp.mpf(".95"))):
        g1=N*s*r0 + mp.sqrt(N)*u
        g2=N*s*(1-r0) - mp.sqrt(N)*u
        z1=g1-1j*(b1-mp.mpf(".5"))
        z2=g2-1j*(b2-mp.mpf(".5"))
        S=z1+z2; r=z1/S
        L1=mp.log(N*r0); L2=mp.log(N*(1-r0))
        # Independent gamma route vs complex angular phase.
        lg=mp.loggamma(b1+1j*g1)+mp.loggamma(b2+1j*g2)-mp.loggamma(b1+b2+1j*(g1+g2))
        X=mp.exp(lg+1j*S*mp.log(N))
        J=S*(r*mp.log(r/r0)+(1-r)*mp.log((1-r)/(1-r0)))
        P=mp.sqrt(2*mp.pi/S)*mp.exp(-1j*mp.pi/4+1j*(L1*z1+L2*z2+J))
        error[0]=max(error[0],abs(X/P-1))
        # Dropping beta-dependent factors keeps arguments but not magnitudes: deliberately wrong.
        Xreal=mp.exp(mp.loggamma(mp.mpf(".5")+1j*g1)+mp.loggamma(mp.mpf(".5")+1j*g2)
                     -mp.loggamma(1+1j*(g1+g2))+1j*(g1+g2)*mp.log(N))
        error[1]=max(error[1],abs(X/Xreal-1))
    rows.append([N,162,mp.nstr(error[0],15),mp.nstr(N*error[0],15),mp.nstr(error[1],15)])
with open(Path(__file__).with_name('complex-stirling.csv'),'w',newline='') as f:
    wr=csv.writer(f);wr.writerow(['N','synthetic_pairs','max_relative_kernel_error','N_times_max_error','max_wrong_RH_replacement_error']);wr.writerows(rows)
for row in rows:print(*row)
