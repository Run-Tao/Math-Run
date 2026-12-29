#!/usr/bin/env python3
"""Finite odd-power anchor / pair-free cone demonstration on TRUE prime signals.
Synthetic perturbations use the true data. No independent zeta approximation.
"""
import argparse,csv,json,math,platform
from pathlib import Path
from fractions import Fraction as F
import numpy as np
NS=(60,100,202,256,1000,1002,4094,10000,65536)
ARB_NS=(100,202,1000,4094,10000)
NOISE_T=(.25,1/3,.5,.75,1.)
def sieve(n):
    p=np.ones(n+1,bool);p[:2]=False
    for k in range(2,math.isqrt(n)+1):
        if p[k]:p[k*k::k]=False
    return p
def setup(n,prime):
    B=int(math.exp(math.log(n)/math.log(math.log(n))**2));assert 2<=B<n
    ps=np.flatnonzero(prime[:B+1]);u=float(np.prod(1-1/ps));A=np.ones(n+1,bool);A[:2]=False;A[n-1:]=False
    for p in ps:A[p::p]=False
    rr=np.flatnonzero(A & A[::-1]);assert len(rr) and np.all(rr%2==1) and np.all(rr+rr[::-1]==n)
    v=np.where(prime[:n+1],np.log(np.maximum(1,np.arange(n+1))),0.);v[n-1:]=0
    W=float(v[rr].sum());c=W/len(rr);q=np.where(A,1/u,0.);qs=np.zeros(n+1);qs[rr]=c
    y=np.exp(-np.arange(n+1)/n);vy=v*y;x=vy[rr]
    return B,ps,u,A,rr,v,W,c,q,qs,y,vy,x
def dot(a,b):return float(np.dot(a,b))
def d2(a):
    n=len(a);k=n//2;x=a[:k];y=a[-k:][::-1] if k else np.empty(0)
    return dot(np.minimum(x,0),np.minimum(x,0))+dot(np.minimum(y,0),np.minimum(y,0))+float(np.minimum(np.maximum(x,0)**2,np.maximum(y,0)**2).sum())+(float(a[k]**2) if n%2 else 0.)
def projection(a):
    p=np.zeros_like(a);k=len(a)//2
    if k:
        i=np.arange(k);j=len(a)-1-i;x=np.maximum(a[i],0.);y=np.maximum(a[j],0.)
        keep=x>=y;p[i[keep]]=x[keep];p[j[~keep]]=y[~keep]
    return p
def reflected(a):return dot(a,a[::-1])
def verify_corr(r,rr,n,anchor):
    ds=rr-2
    sample=ds if n<=1000 else ds[np.linspace(0,len(ds)-1,31,dtype=int)]
    errs=[]
    for d in sample:
        errs.append(abs(dot(r[d:],r[:-d])-anchor*r[d+2]))
    return max(errs,default=0.),len(sample)
def stats(n,prime):
    B,ps,u,A,rr,v,W,c,q,qs,y,vy,x=setup(n,prime)
    # Physical anchor invariant; finite support includes n>=2 and preserves 2.
    anchor=math.log(2)*math.exp(-2/n)
    base=(v-qs)*y;raw=(v-q)*y;assert base[2]==raw[2]==anchor or abs(base[2]-anchor)<1e-15
    assert not np.any(base[4::2]) and not np.any(raw[4::2])
    oerr,ocount=verify_corr(base,rr,n,anchor);qerr,_=verify_corr(raw,rr,n,anchor)
    c0=dot(v,v[::-1]);rvrr=reflected(v[rr]);rx=reflected(x);D=math.sqrt(d2(x));Dv=math.sqrt(d2(v[rr]))
    full=v[2:n-1];full_y=vy[2:n-1];p=projection(x);pf=projection(full_y)
    assert pf[0]==full_y[0] and pf[-1]==0 and reflected(pf)==0 and reflected(p)==0
    assert abs(dot(x-p,x-p)-D**2)<1e-10*max(1,D**2)
    assert abs(dot(full_y-pf,full_y-pf)-d2(full_y))<1e-10*max(1,d2(full_y))
    E=v-qs
    assert abs(dot(E,qs))<1e-9*max(1,c0) and abs(dot(E,qs[::-1]))<1e-9*max(1,c0)
    assert abs(reflected(E)-(c0-W*c))<1e-9*max(1,c0)
    assert abs(rx*math.e-rvrr)<1e-9*max(1,c0)
    k=2 if v[n//2]==0 else 1
    assert rx+1e-9>=k*D**2
    margin_cauchy_at_oracle=rx/(math.sqrt(dot(x,x)+rx)+math.sqrt(dot(x,x))) if rx else 0.
    info=dict(N=n,B=B,u_B=u,C=len(rr),W=W,G_ref=W*c,Q_global_constant=1/u,Q_ref_constant=c,RR_count_prime=int(prime[rr].sum()),weighted_density=W/(len(rr)*math.log(n)),
        density_threshold_pass=W>0.5*len(rr)*math.log(n),center_is_prime=bool(prime[n//2]),center_in_RR=bool(n//2 in rr),R_full=c0,R_RR=rvrr,R_RR_weighted=rx,
        D_full=math.sqrt(d2(full)),D_full_y=math.sqrt(d2(full_y)),D_RR=Dv,D_RR_y=D,cone_factor=k,oracle_cone_threshold=D,oracle_cauchy_threshold=margin_cauchy_at_oracle,
        cone_to_cauchy_at_oracle=D/margin_cauchy_at_oracle if margin_cauchy_at_oracle else None,odd_anchor=anchor,checked_odd_corrs=ocount,
        max_direct_odd_error=max(oerr,qerr),ref_inner=dot(E,qs),ref_reflection_inner=dot(E,qs[::-1]),ref_quad=reflected(E),ref_quad_target=c0-W*c,
        nearest_RR_cone_error=float(np.linalg.norm(x-p)),nearest_full_cone_error=float(np.linalg.norm(full_y-pf)),
        nearest_RR_cone_reflected=reflected(p),nearest_full_cone_reflected=reflected(pf))
    cases=[('oracle',x,x),('Q',q[rr]*y[rr],q[rr]*y[rr]),('Qstar',qs[rr]*y[rr],qs[rr]*y[rr])]
    for t in NOISE_T:
        b=(1-t)*x+t*p;cases.append(('projection_t='+str(t),b,b))
    if D:
        direction=np.where(np.arange(len(rr))%2,-1.0,1.0)
        b=x+.30*D*direction/np.linalg.norm(direction)
        cases.append(('alternating_clipped',b,np.maximum(b,0)))
    rows=[]
    for label,b0,b in cases:
        err=float(np.linalg.norm(b0-x));delta=math.sqrt(2)*anchor*err
        db=math.sqrt(d2(b));rb=reflected(b);nb=float(np.linalg.norm(b))
        if label.startswith('projection'):
            t=float(label.split('=')[1]);assert abs(db-(1-t)*D)<1e-10*max(1,D)
        cm=db-err;cauchy=rb-2*nb*err-err**2
        bound=k*math.e*max(0,cm)**2;cb=math.e*max(0,cauchy)
        assert bound<=c0+1e-8*max(1,c0) and cb<=c0+1e-8*max(1,c0)
        new=base.copy();new[rr]+=b0-x
        ferror,fcount=verify_corr(new,rr,n,anchor)
        if n<=1000:
            differences=np.array([dot(new[d:],new[:-d])-dot(base[d:],base[:-d]) for d in rr-2])
            deltad=math.sqrt(2)*np.linalg.norm(differences)
            assert abs(deltad-delta)<1e-9*max(1,delta)
        else:deltad=None
        rows.append(dict(N=n,B=B,case=label,raw_error=err,clipped_error=float(np.linalg.norm(b-x)),D_b=db,D_raw=math.sqrt(d2(b0)),
            odd_delta=delta,odd_delta_direct=deltad,odd_check_count=fcount,max_direct_odd_error=ferror,cone_margin=cm,cone_pass=cm>1e-10,
            cone_R_lower=bound,cauchy_margin=cauchy,cauchy_pass=cauchy>1e-10,cauchy_R_lower=cb,
            lower_cone_fraction_of_R=bound/c0 if c0 else None,lower_cauchy_fraction_of_R=cb/c0 if c0 else None))
    return info,rows
def toy():
    # Exact rational arbitrary real vector; exhaustive 2^4 orientation choices.
    a=list(map(F,('3/2','-2','-1','5/3','-4/3','3/4','0','2','1/2')))
    k=len(a)//2;z=F(0)
    def clipping(x):return max(F(0),x)
    for i in range(k):
        j=len(a)-1-i;z+=min(a[i],0)**2+min(a[j],0)**2+min(clipping(a[i])**2,clipping(a[j])**2)
    z+=a[k]**2
    vals=[]
    for bit in range(1<<k):
        b=[F(0)]*len(a)
        for i in range(k):
            j=len(a)-1-i;l=i if bit>>i&1 else j;b[l]=clipping(a[l])
        vals.append(sum((x-y)**2 for x,y in zip(a,b)))
    assert z==min(vals)
    return dict(vector=[str(x) for x in a],formula_distance_squared=str(z),exhaustive_distance_squared=str(min(vals)),orientations=len(vals))
def arb_verify(n,prime):
    import flint
    from flint import arb as A,ctx
    ctx.prec=96
    B,ps,u,flag,rr,v,W,c,q,qs,y,vy,x=setup(n,prime)
    nA=A(n);Bball=(nA.log()/nA.log().log()**2).exp()
    assert Bball>=B and Bball<B+1
    logs={int(p):A(int(p)).log() for p in np.flatnonzero(prime[:n-1])}
    z=A(0);one=A(1)
    def mn(a,b):
        if a<b:return a
        if b<a:return b
        if a==b:return a
        return a.union(b)
    def mx0(a):
        if a<=0:return z
        if a>=0:return a
        return z.union(a.upper())
    def suma(a):return sum(a,A(0))
    def norm2(a):return suma(v*v for v in a)
    def R(a):return suma(v*w for v,w in zip(a,a[::-1]))
    def D2(a):
        k=len(a)//2
        return suma(mn(a[i]*a[i],a[-1-i]*a[-1-i]) for i in range(k))+(a[k]*a[k] if len(a)%2 else 0)
    full=[logs.get(i,z) for i in range(2,n-1)]
    vrr=[logs.get(int(i),z) for i in rr]
    yy=[(-A(int(i))/n).exp() for i in rr]
    x=[a*b for a,b in zip(vrr,yy)]
    D=D2(x).sqrt();rx=R(x);fullR=R(full);rrR=R(vrr)
    W=suma(vrr);u=one
    for p in ps:u*=1-one/int(p)
    c=W/len(rr);k=1 if prime[n//2] else 2
    pc=rx/(norm2(x).sqrt()+(norm2(x)+rx).sqrt())
    assert fullR>0
    def bcalc(b,e):
        db=D2(b).sqrt();rb=R(b);nb=norm2(b).sqrt()
        cm=db-e;cb=rb-2*nb*e-e*e;low=k*A(1).exp()*mx0(cm)**2;clow=A(1).exp()*mx0(cb)
        assert low<fullR and clow<fullR
        return dict(error=str(e),D_b=str(db),cone_margin=str(cm),cone_margin_sign=1 if cm>0 else -1 if cm<0 else 0,
            cone_R_lower=str(low),cauchy_margin=str(cb),cauchy_margin_sign=1 if cb>0 else -1 if cb<0 else 0,cauchy_R_lower=str(clow))
    cases={}
    for key,bb in [('Q',[t/u for t in yy]),('Qstar',[c*t for t in yy])]:
        e=norm2([u-v for u,v in zip(bb,x)]).sqrt();cases[key]=bcalc(bb,e)
    # Projection path exact t*D: keep larger true coordinate so each pair of
    # nonnegative b_t remains ordered, central scaled. Compare with independent sums.
    p=[A(0) for _ in x];m=len(x)//2
    for i in range(m):
        j=len(x)-1-i
        if x[i]>=x[j]:p[i]=x[i]
        elif x[j]>=x[i]:p[j]=x[j]
        else:raise ArithmeticError('uncertain ordered ball')
    for key,t in [('projection_1/4',one/4),('projection_1/3',one/3)]:
        bb=[(1-t)*a+t*b for a,b in zip(x,p)]
        e=t*D
        cases[key]=bcalc(bb,e)
    return dict(N=n,B=B,B_enclosure=str(Bball),C=len(rr),W=str(W),G_ref=str(W*c),R_full=str(fullR),R_RR=str(rrR),R_RR_y=str(rx),
        D_RR_y=str(D),D_RR=str(D2(vrr).sqrt()),D_full=str(D2(full).sqrt()),oracle_cauchy_threshold=str(pc),oracle_cone_to_cauchy=str(D/pc),
        center_prime=bool(prime[n//2]),cases=cases,python_flint=flint.__version__,FLINT=flint.__FLINT_VERSION__,precision_bits=ctx.prec)
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',type=Path,default=Path('.'));ap.add_argument('--no-arb',action='store_true');a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    p=sieve(max(NS));infos=[];rows=[]
    for n in NS:
        i,r=stats(n,p);infos.append(i);rows+=r
    boxes=[] if a.no_arb else [arb_verify(n,p) for n in ARB_NS]
    meta=dict(python=platform.python_version(),numpy=np.__version__,info=infos,toy=toy(),arb=boxes)
    (a.out/'results.json').write_text(json.dumps(meta,indent=2)+'\n',encoding='utf-8')
    for name,data in [('summary.csv',infos),('cases.csv',rows)]:
        with (a.out/name).open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
    for x in infos:print(x['N'],x['B'],x['C'],x['R_RR'],x['D_RR_y'],x['cone_to_cauchy_at_oracle'])
if __name__=='__main__':main()
