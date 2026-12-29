#!/usr/bin/env python3
"""Complete finite positive-ordinate Goldbach kernel experiments, not an RH/Goldbach proof.
    python run.py /path/to/Goldbach-zero-phase-kit.zip --out out
"""
import argparse, csv, hashlib, io, json, math, platform, zipfile
from pathlib import Path
from datetime import datetime, timezone
import mpmath as mp
import numpy as np
import scipy
from scipy.special import loggamma, expit

def dec(u):
    out=np.where(u<=0.,1.,0.)
    m=(u>0.) & (u<1.)
    if np.any(m):
        v=u[m]; out[m]=expit(1/v-1/(1-v))
    return out

def b(x): return dec(2*np.abs(x)-1)
def W(x): return dec((np.abs(x)-3*np.pi/4)/(np.pi/2))
def P(x,eta,Q):
    w=np.zeros_like(x)
    for q in range(1,Q+1):
        for a in range(math.ceil(q*(x[0]-eta)/(2*np.pi)),math.floor(q*(x[-1]+eta)/(2*np.pi))+1):
            if math.gcd(a,q)==1:
                center=2*np.pi*a/q
                i,j=np.searchsorted(x,[center-eta,center+eta],side='left')
                w[i:j]+=b((x[i:j]-center)/eta)
    if np.any(w < 0) or np.any(w>1): raise ArithmeticError('overlapping windows')
    return w

def qlim(n):
    q=1
    while (q+1)**6<=n: q+=1
    return q

def read(z):
    with zipfile.ZipFile(z) as f:
        paths=f.namelist()
        raw=f.read(next(p for p in paths if p.endswith('/zeros.txt')))
        ref=list(csv.DictReader(io.StringIO(f.read(next(p for p in paths if p.endswith('/phase.csv'))).decode())))
    words=raw.decode().split()
    zeros=np.array([float(v) for v in words])
    assert len(zeros)==1400 and (np.diff(zeros)>0).all()
    return words,zeros,ref,hashlib.sha256(raw).hexdigest()

def pairs(z,cap):
    if not (cap < z[-1]+z[0]): raise ValueError('table cutoff incomplete')
    i,j=np.triu_indices(len(z))
    s=z[i]+z[j]
    sel=(s<=cap)
    s=s[sel]; i=i[sel]; j=j[sel]
    o=np.argsort(s);s=s[o];i=i[o];j=j[o]
    lg=loggamma(.5+1j*z)
    mult=1+(i!=j).astype('int8')
    c=2*mult*np.exp(lg[i]+lg[j]-loggamma(1+1j*s))
    return s,(z[j]-z[i])/2,c,np.abs(c),mult

def measure(n,ap,data):
    s,d,c,mass,mult=data
    theta=2*np.pi/3; radius=.1; sigma=.04; Q=qlim(n)
    lo,hi=(0,5*np.pi/4) if ap=='full' else (theta-radius,theta+radius)
    i,j=np.searchsorted(s,np.array([lo,hi])*n)
    s=s[i:j];d=d[i:j];c=c[i:j];mass=mass[i:j];mult=mult[i:j]
    x=s/n; rad=W(x)
    if ap!='full': rad*=b((x-theta)/radius)
    eta=n**(-.5+sigma)
    p=P(x,eta,Q)
    phase=c*np.exp(1j*s*np.log(n))
    a=rad*phase.real; t=rad*mass; g=1-p
    # signed quantities already include the factor 2 from the conjugate sector
    out=dict(N=n,Q=Q,aperture=ap,ordered_positive_pairs=int(mult.sum()),
        Z=a.sum(),Zminor=(a*g).sum(),Zrational=(a*p).sum(),A=t.sum(),Aminor=(t*g).sum(),
        eta=eta)
    u=d/np.sqrt(n); h0=b(u);h1=b(u/2);h2=b(u/4)
    for k,h in enumerate((h0,h1-h0,h2-h1,1-h2)):
        assert h.min()>=0
        out.update({f'{key}{k}':(vec*h).sum() for key,vec in (
            ('Zs',a),('Zms',a*g),('As',t),('Ams',t*g))})
    for q in (2,3) if ap!='full' else (2,):
        pp=P(x,eta,q)
        out[f'minor_q{q}']=(a*(1-pp)).sum()
        out[f'absminor_q{q}']=(t*(1-pp)).sum()
    return out
def write(path,rows):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader();w.writerows(rows)

def checks(words,zeros,main,target,refs):
    mp.mp.dps=55
    N=90; cutoff=16; sub=words[:cutoff]; z=[mp.mpf(v) for v in sub]
    q=2;eta=mp.mpf(N)**(-mp.mpf('.46'))
    def hh(u): return mp.mpf(1) if u<=0 else mp.mpf(0) if u>=1 else 1/(1+mp.exp(-1/u+1/(1-u)))
    def bb(t): return hh(2*abs(t)-1)
    def calc(i,j):
        x,y=z[i],z[j];s=x+y;nu=s/N
        w=hh((nu-3*mp.pi/4)/(mp.pi/2))
        p=sum(bb((nu-2*mp.pi*a/den)/eta) for den in (1,2) for a in range(-1,3) if math.gcd(a,den)==1)
        beta=mp.beta(mp.mpf('.5')+1j*x,mp.mpf('.5')+1j*y)
        return 2*mp.re(beta*mp.exp(1j*s*mp.log(N)))*w*(1-p)*bb((x-y)/(2*mp.sqrt(N)))
    reference=mp.fsum(calc(i,j) for i in range(cutoff) for j in range(cutoff))
    i,j=np.triu_indices(len(z));a=zeros[:cutoff];s=a[i]+a[j];lg=loggamma(.5+1j*a)
    k=2*(1+(i!=j).astype(int))*np.exp(lg[i]+lg[j]-loggamma(1+1j*s))
    o=np.argsort(s);s=s[o];k=k[o];d=(a[i]-a[j])[o]
    x=s/N
    fast=np.sum((k*np.exp(1j*s*np.log(N))).real*W(x)*(1-P(x,float(eta),2))*b(d/(2*np.sqrt(N))))
    ref={int(v['N']):(float(v['Z']),float(v['absolute'])) for v in refs}
    common=[r for r in main if r['N'] in ref]; union=main+target
    res=dict(independent_55digit_N=N,independent_first_positive_zeros=cutoff,mpmath_direct_ordered_sum=str(reference),
        fast_restricted_sum=fast,mp_abs_error=float(abs(reference-fast)),sup_original_Z_discrepancy=max(abs(r['Z']-ref[r['N']][0]) for r in common),
        sup_original_absolute_discrepancy=max(abs(r['A']-ref[r['N']][1]) for r in common),overlap_rows=len(common),
        sup_partition_error=max(abs(r[key]-sum(r[f'{sk}{k}'] for k in range(4))) for r in union for key,sk in (('Z','Zs'),('Zminor','Zms'),('A','As'),('Aminor','Ams'))),
        sup_rational_split_error=max(abs(r['Z']-r['Zminor']-r['Zrational']) for r in union),
        max_sum_ordinate_needed=max(478*5*np.pi/4,850*(2*np.pi/3+.1)),guarantee_from_table_first_plus_last=zeros[0]+zeros[-1])
    if max(res[k] for k in ('mp_abs_error','sup_original_Z_discrepancy','sup_original_absolute_discrepancy','sup_partition_error','sup_rational_split_error'))>1.e-8: raise ArithmeticError(res)
    return res

def extrema(rows, val, norm=1):
    v=np.array([val(r)/r['N']**norm for r in rows]); k=np.argmin(v); l=np.argmax(v)
    return dict(count=len(v),negative=int(sum(v<0)),positive=int(sum(v>0)),mean=float(v.mean()),min_N=rows[k]['N'],min=float(v[k]),max_N=rows[l]['N'],max=float(v[l]))
def characterize(main,target):
    data={}
    for label,rows in (('full',main),('local',target)):
        zz=lambda r:r['Zminor']; delta=lambda r:r['Zminor']-r['Z']
        # order statistic, never an independence or p-value claim
        tail=sorted(rows,key=lambda r:zz(r)/r['N'])[:math.ceil(.1*len(rows))]
        dat={'normalized_minor':extrema(rows,zz),'normalized_minus_removed':extrema(rows,delta),
          'after_is_negative_and_lower':sum(r['Zminor']<min(r['Z'],0) for r in rows),
          'lower_even_when_full_negative':sum(r['Zminor']<r['Z']<0 for r in rows),
          'tail_size':len(tail),'tail_rows':[(r['N'],round(zz(r)/r['N'],8),round(r['Zms0']/r['N'],8)) for r in tail],
          'opposite_sign_in_negative_tenth':sum(zz(r)*r['Zms0']<0 for r in tail),
          'strip_to_two_sign_changes':sum(r['Zms0']*(r['Zms0']+r['Zms1'])<0 for r in rows),
          'strip_to_two_deeper_negative':sum(r['Zms0']+r['Zms1']<r['Zms0']<0 for r in rows),
          'strip_to_two_worst_shift':extrema(rows,lambda r:r['Zms1'])}
        data[label]=dat
    data['q3_vs_q2_by_residue']={}
    for k in range(3):
        sub=[r for r in target if r['Q']==3 and r['N']%3==k]
        data['q3_vs_q2_by_residue'][str(k)]=extrema(sub,lambda r:r['minor_q3']-r['minor_q2'])
    return data

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('zip',type=Path);parser.add_argument('--out',type=Path,default=Path('.'))
    args=parser.parse_args();out=args.out;out.mkdir(exist_ok=True,parents=True)
    words,z,ref,zh=read(args.zip)
    mainN=range(64,479,2); targetN=range(700,851,2)
    cap=max(max(mainN)*5*np.pi/4,max(targetN)*(2*np.pi/3+.1))
    data=pairs(z,cap)
    mainrows=[measure(n,'full',data) for n in mainN]
    target=[measure(n,'q3_local',data) for n in targetN]
    ver=checks(words,z,mainrows,target,ref); stats=characterize(mainrows,target)
    write(out/'main.csv',mainrows);write(out/'local_q3.csv',target)
    meta={'input_zip_sha256':hashlib.sha256(args.zip.read_bytes()).hexdigest(),'zero_table_sha256':zh,
        'versions':dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,mpmath=mp.__version__),
        'checks':ver,'stats':stats}
    (out/'results.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False,default=lambda x:x.item())+'\n',encoding='utf-8')
    print(json.dumps(meta,indent=2,ensure_ascii=False,default=lambda x:x.item()))
if __name__=='__main__': main()
