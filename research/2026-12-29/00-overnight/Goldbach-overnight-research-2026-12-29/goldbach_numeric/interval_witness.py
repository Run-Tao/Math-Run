"""Independent interval-arithmetic check of N=152 with no loggamma call.
Each tabulated ordinate may move independently by <=1e-15. Completeness of the
supplied list as a list of actual zeros is not certified by this computation.
Usage: python interval_witness.py Goldbach-zero-phase-kit.zip
"""
import sys, zipfile, math, json
from mpmath import iv
iv.dps=32
I=iv.mpf; pi=iv.pi; err=I('1e-15'); unit=I([0,1]); zero=I(0); one=I(1)
def hw(u):
    if u.b<=0: return one
    if u.a>=1: return zero
    if u.a<=0 or u.b>=1: return unit
    return 1/(1+iv.exp(-1/u+1/(1-u)))
def bump(t): return hw(2*abs(t)-1)
def phaseG(a,y):
    """Im logGamma(a+iy) to an interval using Stirling and its sector bound."""
    a=I(a); t=a*a+y*y
    mid=y*iv.log(t)/2+(a-I('.5'))*iv.atan2(y,a)-y-y/(12*t)
    e=1/(90*y**3)
    return mid+I([-1,1])*e
def main(path):
    with zipfile.ZipFile(path) as f:
        words=f.read(next(s for s in f.namelist() if s.endswith('/zeros.txt'))).decode().split()
    z=[I(w)+I([-1,1])*err for w in words]
    N=152; limit=N*5*pi/4
    assert z[0].a>14 and all(x.b<y.a for x,y in zip(z,z[1:]))
    assert (z[0]+z[-1]).a>limit.b
    z=[g for g in z if (g+z[0]).a<=limit.b]
    amp_ratio=I([1-I('1e-30'),1]); ln=iv.log(N); rt=iv.sqrt(N)
    g=[phaseG('.5',a) for a in z]; eta=iv.exp(-I('0.46')*ln)
    Z=zero;Zm=zero; Zd=zero; entries=0
    for i,x in enumerate(z):
        for j in range(i,len(z)):
            y=z[j];s=x+y
            if s.a>limit.b: break
            xx=s/N;w=hw((xx-3*pi/4)/(pi/2))
            # q<=2 on [0,5*pi/4] gives the only potentially nonzero centers 0,pi.
            p=bump(xx/eta)+bump((xx-pi)/eta)
            phi=g[i]+g[j]-phaseG(1,s)+s*ln
            v=2*(1+int(i!=j))*iv.sqrt(2*pi/s)*amp_ratio*iv.cos(phi)*w
            minor=v*(1-p); Z+=v; Zm+=minor; Zd+=minor*bump((x-y)/(2*rt));entries+=1+int(i!=j)
    assert Z.a>27 and Z.b<28 and Zm.a>-17 and Zm.b<-16 and Zd.a>11 and Zd.b<12
    report={'N':N,'digits':iv.dps,'perturbation_each_zero':'1e-15','positive_ordered_pairs_considered':entries,
            'Z':str(Z),'Zminor':str(Zm),'Zminor_narrow_diagonal':str(Zd)}
    print(json.dumps(report,indent=2))
if __name__=='__main__': main(sys.argv[1])
