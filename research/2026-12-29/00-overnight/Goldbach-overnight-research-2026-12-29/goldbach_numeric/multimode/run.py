"""Exploratory multi-mode Goldbach finite-band reconstruction.
python run.py /path/to/Goldbach-zero-phase-kit.zip --out .
Includes exact pair coefficients (rational), NOT analytic finite-band certificates.
"""
import csv,sys,math,json,argparse,zipfile,io
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.special import loggamma
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss,Legendre
import mpmath as mp
MODES=(0,1,2,3)
NS=list(range(20,401,2))
NARROW=[40,80,120,160,200,240,280,320,360,400]
PHI_ORDER=180
POLYS=[]
def pmul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def p_add(a,b):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a):c[i]+=x
    for i,x in enumerate(b):c[i]+=x
    return c
L=[[1],[-1,2]]
for k in range(1,2*max(MODES)):
    a=[(2*k+1)*x for x in pmul([-1,2],L[-1])]
    p=p_add(a,[-k*x for x in L[-2]])
    assert all(x%(k+1)==0 for x in p)
    L.append([x//(k+1) for x in p])
POLYS=[pmul([0,4,-4],L[2*j]) for j in MODES]
INT=np.array([float(sum(F(c,k+1) for k,c in enumerate(p))) for p in POLYS])
def poly(t,j):return np.polynomial.polynomial.polyval(t,POLYS[j])
def exactP(t,j):
    out=F(0)
    for c in POLYS[j][::-1]:out=out*t+c
    return out

def roots(path):
    with zipfile.ZipFile(path) as f:
        words=f.read(next(x for x in f.namelist() if x.endswith('/zeros.txt'))).decode().split()
    z=np.array(words,float);assert np.all(np.diff(z)>0)
    return z
def scalar_b(t):
    x=np.clip(t,0,1);a=np.exp(-1/np.maximum(x,1e-250));d=np.exp(-1/np.maximum(1-x,1e-250))
    return a/(a+d)
def chi(r):return scalar_b((.5-np.abs(r-1))/.25)
def bparts(v,D,j=0):
    u=v/D;q=1-u*u;out=np.zeros_like(v);m=q>1e-4
    u=u[m];q=q[m];e=np.exp(-1/q)
    if j==0:out[m]=e
    elif j==1:out[m]=e*(-2*u/q**2)/D
    elif j in (2,3):
        a=-2*u/q**2;b=-2/q**2-8*u*u/q**3
        if j==2:out[m]=e*(a*a+b)/D**2
        else:c=-24*u/q**3-48*u**3/q**4;out[m]=e*(a*a*a+3*a*b+c)/D**3
    else:raise ValueError(j)
    return out

class Window:
    def __init__(self,D):
        self.D=D
        v=np.linspace(-D,D,20001);g=cumulative_simpson(bparts(v,D),x=v,initial=0.)
        self.norm=g[-1];self.cdf=CubicSpline(v,g/g[-1])
        a,b=leggauss(PHI_ORDER);self.ks=D*a;self.ws=D*b*bparts(self.ks,D)/self.norm
    def spectrum(self,v,n):
        D=self.D
        w=self.cdf(np.clip(v+np.pi,-D,D))-self.cdf(np.clip(v-np.pi,-D,D))
        ds=[(bparts(v+np.pi,D,j)-bparts(v-np.pi,D,j))/self.norm for j in (1,2,3)]
        return w,w+1j*v*ds[0]/(2*n),w+1j*v*ds[0]/(2*n)-(v*ds[1]/3+v*v*ds[2]/8)/n**2
    def physical(self,k,n):
        r=1+k/n;v=n*np.log1p(k/n)
        # K0/K1 are pulled back in the logarithmic coordinate. K2 uses the
        # original physical cardinal g = chi(r) * w(k), not a pullback.
        vv=v[:,None]*self.ks
        kh=np.cos(vv)@self.ws
        hp=-np.sin(vv)@(self.ks*self.ws)
        sinc=np.sinc(v);ds=np.divide(np.cos(np.pi*v)-sinc,v,out=np.zeros_like(v),where=v!=0)
        w0=sinc*kh;w1=w0+(v*w0+.5*v*v*(ds*kh+sinc*hp))/n
        W2=np.sinc(k)*(np.cos(k[:,None]*self.ks)@self.ws)
        return chi(r)*np.stack([w0/r,w1/r,W2])

def moments(a,b):
    # use shifted parameters a+1,b+1 exactly; no unstable high power expansion
    den=a+b;pref=4*a*b/(den*(den+1));d=den+2;u=a-b
    prev=np.ones_like(pref);curr=u/d
    out=[pref];r=1
    for k in range(1,2*max(MODES)):
        nxt=((2*k+1)*u*curr+k*(k+1-d)*prev)/((k+1)*(d+k))
        prev,curr=curr,nxt
        if (k+1)%2==0:out.append(pref*curr)
    return np.stack(out,axis=1)
def pair_data(z,cap):
    assert z[-1]>cap+55
    lg=loggamma(.5+1j*z);i,j=np.triu_indices(len(z))
    s=z[i]+z[j];choose=s<=cap;i0,j0=i[choose],j[choose];s0=s[choose]
    s=z[j]-z[i];choose=(s<=cap)&(z[i]<55);i1,j1=i[choose],j[choose];s1=s[choose]
    m0=2*(1+(i0!=j0).astype(int));m1=2*(1+(i1!=j1).astype(int))
    a0=.5+1j*z[i0];b0=.5+1j*z[j0];a1=.5-1j*z[i1];b1=.5+1j*z[j1]
    c0=np.exp(lg[i0]+lg[j0]-loggamma(1+1j*s0))*m0
    c1=np.exp(lg[i1].conj()+lg[j1]-loggamma(1+1j*s1))*m1
    s=np.r_[s0,s1];k=np.vstack([c0[:,None]*moments(a0,b0),c1[:,None]*moments(a1,b1)])
    ind=np.argsort(s)
    return (s[ind],k[ind],int(m0.sum()/2),int(m1.sum()))
def spectrum(n,win,data):
    s,k,*_=data;end=np.searchsorted(s,(np.pi+win.D)*n)
    s=s[:end];k=k[:end]
    w=win.spectrum(s/n,n)
    # 3*4 sums, avoid BLAS depending on core count.
    phase=np.exp(1j*s*np.log(n))
    return (np.stack(w)*phase)@k

def arithmetic(top):
    lam=np.zeros(top+1);pbase=np.zeros(top+1,int);power=np.zeros(top+1,int)
    for d in range(2,top+1):
        if not any(d%k==0 for k in range(2,math.isqrt(d)+1)):
            m=d;e=1
            while m<=top:
                lam[m]=np.log(d);pbase[m]=d;power[m]=e;m*=d;e+=1
    return lam,pbase,power
def actual(N,data):
    lam,pbase,power=data
    R=np.zeros(len(MODES));Q=R.copy();G=R.copy();gun=0.;pairs=[]
    for m in range(2,N//2+1):
        n=N-m
        if power[m]==0 or power[n]==0:continue
        t=F(m,N);coef=[exactP(t,j) for j in MODES]
        mul=1+int(m!=n);v=mul*lam[m]*lam[n];weight=v*np.array([float(c) for c in coef])
        genuine=(power[m]==power[n]==1)
        R+=weight
        if genuine:G+=weight;gun+=v
        else:Q+=weight
        pairs.append(dict(N=N,m=m,n=n,multiplicity=mul,base_m=pbase[m],base_n=pbase[n],exponent_m=power[m],exponent_n=power[n],
            genuine_prime_pair=int(genuine),**{f'P{j}':str(c) for j,c in enumerate(coef)}))
    assert np.max(abs(R-Q-G))<1e-9
    return R,Q,G,gun,pairs

def compens(N,win,lam,order):
    x,w=leggauss(order);starts=np.arange(-N//2,N//2)
    t=(starts[:,None]+(x+1)/2).ravel();weights=np.tile(w/2,len(starts));r=N+t
    g=win.physical(t,N)*weights
    # continuous plus 2 * discrete single-Lambda terms; P(0,1)=0
    ix=np.floor(r).astype(int);a=np.arange(len(lam),dtype=np.longdouble)/N
    highest=max(len(p) for p in POLYS)-1
    z=[np.cumsum(lam*a**k)[ix]/(r/N)**k for k in range(highest+1)]
    m=[sum(c*z[k] for k,c in enumerate(P)) for P in POLYS]
    density=np.stack([2*y-r*v for y,v in zip(m,INT)],axis=0)
    return np.asarray(g@density.T,float)
def write(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def project(x,c):
    if np.linalg.norm(c)==0:return x
    return x-c*np.dot(x,c)/np.dot(c,c)
def metrics(n,D,code,z,H,q,G,gun,quaderr):
    c=H-q;estimate=z+c;error=estimate-G
    d=dict(N=n,D=D,K=code,G_unweighted=gun,quaderr_max=quaderr)
    for j in MODES:
        d.update({key+str(j):float(v[j]) for key,v in [('G',G),('strict_Q',q),('R',G+q),('Z',z),('H',H),('c',c),('est',estimate),('err',error)]})
    for k in (2,3,4):
        g=G[:k];p=c[:k];v=z[:k];e=error[:k]
        gt=project(g,p);st=project(v,p);gn=np.linalg.norm(g);cn=np.linalg.norm(p)
        pr=np.linalg.norm(gt);pred=np.linalg.norm(st);en=np.linalg.norm(e)
        lower=(pred-en)/np.sqrt(k)
        d.update({key+str(k):float(v) for key,v in [('sin_angle',pr/gn if gn else np.nan),('true_proj',pr),('estimate_proj',pred),('err_norm',en),
            ('normalized_proj',pr/gun if gun else np.nan),('oracle_margin',pred-en),('oracle_count_lower',max(0,lower))]})
    for j in (1,2,3):
        det=c[j]*G[0]-c[0]*G[j];det_est=c[j]*z[0]-c[0]*z[j];deterr=abs(c[j]*error[0])+abs(c[0]*error[j])
        scale=abs(c[j]*G[0])+abs(c[0]*G[j])
        d.update({key+str(j):float(v) for key,v in [('det_true_0',det),('det_est_0',det_est),('det_oracle_radius_0',deterr),('det_cancellation_0',abs(det)/scale if scale else np.nan)]})
    return d
def verify_moments():
    mp.mp.dps=60;errors=[]
    for g,h in ((14.13472514173469,21.02203963877155),(1008.1,1055.3),(-14.13472514173469,14.13472514173469),(-14.13472514173469,500.3)):
        a=mp.mpc('.5',str(g));b=mp.mpc('.5',str(h));B=mp.beta(a,b)
        r=moments(np.array([complex(a)]),np.array([complex(b)]))[0]
        for j,p in enumerate(POLYS):
            v=mp.fsum(c*mp.beta(a+k,b) for k,c in enumerate(p))/B
            errors.append(float(abs(v-r[j])/max(1,abs(v))))
    assert max(errors)<1e-11
    return max(errors)
def describe(rows):
    out={}
    for D in sorted(set(r['D'] for r in rows)):
        for K in (0,1,2):
            group=[r for r in rows if r['D']==D and r['K']==K]
            t={str(k):{} for k in (2,3,4)}
            for k in (2,3,4):
                g=sorted(group,key=lambda r:r[f'sin_angle{k}'])
                t[str(k)]=dict(n=len(group),minimum_sin_angle=g[0][f'sin_angle{k}'],minimum_N=g[0]['N'],
                    separated_below_1pct=sum(r[f'sin_angle{k}']<.01 for r in group),oracle_projection_inconclusive=sum(r[f'oracle_margin{k}']<=0 for r in group),
                    worst_relative_orientation=[dict(N=r['N'],angle=r[f'sin_angle{k}'],true_proj=r[f'true_proj{k}'],est_proj=r[f'estimate_proj{k}'],err_norm=r[f'err_norm{k}'],
                        det_true=r['det_true_01'],det_est=r['det_est_01']) for r in g[:5]],max_absolute_recon_err=max(r[f'err_norm{k}'] for r in group),rms_err=float(np.sqrt(np.mean([r[f'err_norm{k}']**2 for r in group]))))
            t['det_sign_disagree_01']=[r['N'] for r in group if r['det_true_01']*r['det_est_01']<0]
            t['det_oracle_inconclusive_01']=[r['N'] for r in group if abs(r['det_est_01'])<=r['det_oracle_radius_01']]
            out[f'D={D},K={K}']=t
    return out
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('zip',type=Path);ap.add_argument('--out',type=Path,default=Path('.'))
    args=ap.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    data=pair_data(roots(args.zip),(np.pi+1.3)*max(NS));ar=arithmetic(2*max(NS))
    actuals={n:actual(n,ar) for n in NS}
    all_rows=[];p_rows=[]
    def run(win,n):
        v=spectrum(n,win,data).real;H=compens(n,win,ar[0],24);l=compens(n,win,ar[0],12)
        R,q,G,gun,pairs=actuals[n]
        return [metrics(n,win.D,k,v[k],H[k],q,G,gun,np.linalg.norm(H[k]-l[k])) for k in (0,1,2)]
    win=Window(1.3)
    for n in NS:
        rows=run(win,n);all_rows+=rows;p_rows+=actuals[n][-1]
    initial=[r for r in all_rows if r['K']==2]
    weakest=[r['N'] for r in sorted(initial,key=lambda r:r['sin_angle2'])[:3]]
    win=Window(.5)
    for n in sorted(set(NARROW+weakest)):all_rows+=run(win,n)
    write(args.out/'spectrum.csv',all_rows);write(args.out/'prime_power_pairs.csv',p_rows)
    meta=dict(POLYS=POLYS,integrals=INT.tolist(),relative_moment_check_error=verify_moments(),primary_grid=len(NS),narrow_grid=sorted(set(NARROW+weakest)),
        positive_ordered_pairs_at_max_cut=data[2],mixed_signed_ordered_pairs_at_max_cut=data[3],
        summary=describe(all_rows))
    (args.out/'summary.json').write_text(json.dumps(meta,indent=2));print(json.dumps(meta,indent=2))
if __name__=='__main__':main()
