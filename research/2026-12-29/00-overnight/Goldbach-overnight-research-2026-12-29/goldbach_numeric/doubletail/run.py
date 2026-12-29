#!/usr/bin/env python3
"""Finite Goldbach double-tail diagnostics: actual sieve, FFT, direct checks.
Usage: python run.py --out .   Requires python-flint for selected direct enclosures.
"""
import argparse,csv,json,math,platform,random,time
from pathlib import Path
from fractions import Fraction
import numpy as np
import scipy
from scipy.fft import rfft,irfft,next_fast_len
LABELS=('prime','proper_pp','giant_small','giant_mid','easy_small','easy_mid','large_hard','smooth')
SCALE=2**20
def write(p,rows):
    with p.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def cutoffs(X):return [('quarter_sqrt',math.isqrt(X)//4),('sqrt',math.isqrt(X)),('two_sqrt',2*math.isqrt(X)),('power_505',int(X**.505))]
def sieve(M,maxB,arb=True):
    pflag=np.ones(M+1,bool);pflag[:2]=False
    for p in range(2,math.isqrt(M)+1):
        if pflag[p]:pflag[p*p::p]=0
    primes=np.flatnonzero(pflag)
    lp=np.ones(M+1,np.int32);mu=np.ones(M+1,np.int8);mu[0]=0
    pa=np.zeros(M+1,np.int32);lam=np.zeros(M+1,float)
    for p in map(int,primes):
        lp[p::p]=p;mu[p::p]*=-1
        if p*p<=M:mu[p*p::p*p]=0
        q=p
        while q<=M:pa[q]=p;lam[q]=math.log(p);q*=p
    assert (mu[1:11]==[1,-1,-1,0,-1,1,-1,0,0,1]).all()
    tw=np.exp(np.log1p(-1/(primes[1:].astype(float)-1)**2).sum()); S=np.full(M+1,2*tw)
    for p in map(int,primes[1:]):S[p::p]*=(p-1)/(p-2)
    fixed=None
    if arb:
        import flint
        from flint import arb,ctx
        ctx.prec=90
        def logq(n):
            z=arb(n).log()*SCALE
            k=int(z.lower().floor().unique_fmpz())
            assert z>=k and z<k+1
            return k
        logs={n:logq(n) for n in range(2,maxB+1)}
        for p in map(int,primes):
            if p not in logs:logs[p]=logq(p)
        lamq=np.zeros(len(pa),np.int64);ix=np.flatnonzero(pa);lamq[ix]=[logs[int(p)] for p in pa[ix]]
        fixed=(logs,lamq,(pa!=0).astype(np.int64),flint.__version__,flint.__FLINT_VERSION__)
    return pflag,lp,mu,pa,lam,S,fixed
def safe_dot(a,b):
    ma,mb=int(np.abs(a).max(initial=0)),int(np.abs(b).max(initial=0))
    if min(ma,mb)==0:return 0
    assert ma*mb<2**62
    block=min(len(a),2**62//(ma*mb))
    return sum(int(np.sum(a[i:i+block]*b[i:i+block],dtype=np.int64)) for i in range(0,len(a),block))
def direct(n,a,b):return float(np.dot(a[:n+1].astype(np.longdouble),b[n::-1].astype(np.longdouble)))
def direct_enclosure(n,q,e):
    a,b=q[:n+1],q[n::-1];u,v=e[:n+1],e[n::-1]
    mid=safe_dot(a,b);rad=safe_dot(abs(a),v)+safe_dot(u,abs(b))+safe_dot(u,v)
    return mid,rad
def quant(x):return dict(min=float(x.min()),q01=float(np.quantile(x,.01)),q05=float(np.quantile(x,.05)),median=float(np.median(x)),mean=float(x.mean()),q95=float(np.quantile(x,.95)),max=float(x.max()))
def compute(X,name,B,t):
    M=2*X;pflag,lp,mu,pa,lam,S,fixed=t;N=np.arange(X,M+1,2);den=N*S[N]
    P=np.zeros(M+1)
    if fixed:
        logs,lamq,el,*_=fixed
        Pq=np.zeros(M+1,np.int64);eP=Pq.copy()
    for d in range(2,B+1):
        if mu[d]:
            P[d::d]-=int(mu[d])*math.log(d)
            if fixed:Pq[d::d]-=int(mu[d])*logs[d];eP[d::d]+=1
    L=lam-P
    if fixed:Lq=lamq-Pq;e=el+eP
    n=np.arange(M+1);a=n//lp;Y=math.isqrt(math.isqrt(X));giant=lp>max(B,M/B);easy=(lp>B)&(a<=B);small=a<=Y
    comp=(~pflag)&(pa==0)&(n>=2)
    c=np.full(M+1,7,np.int8);c[comp&(lp>B)&(a>B)]=6
    c[comp&easy]=5;c[comp&easy&small]=4;c[comp&easy&giant]=3;c[comp&easy&giant&small]=2;c[(pa>0)&~pflag]=1;c[pflag]=0
    check=comp&easy;assert not np.any(comp&giant&~easy)
    easyerr=float(np.max(abs(L[check]+lam[a[check]]),initial=0));assert easyerr<1e-8
    # Independent squarefree-divisor enumeration on random n.
    rng=random.Random(X+B);errs=[]
    for n0 in rng.sample(range(2,M+1),60):
        k=n0;div=[(1,1)]
        while k>1:
            p=int(lp[k]);div += [(d*p,-s) for d,s in div]
            while k%p==0:k//=p
        val=(math.log(int(pa[n0])) if pa[n0] else 0)+math.fsum(s*math.log(d) for d,s in div if d<=B)
        errs.append(abs(val-L[n0]))
    deverr=max(errs);assert deverr<1e-9
    nf=next_fast_len(2*M+1)
    ft=lambda x:rfft(x,n=nf,workers=1)
    prod=lambda f,g:irfft(f*g,n=nf,workers=1)[N]
    F,Pf=ft(lam),ft(P);Lf=F-Pf
    R,PP,PL,LL=prod(F,F),prod(Pf,Pf),prod(Pf,F),prod(Lf,Lf)
    mix=2*PL-PP-den;closure=max(abs(LL-(R-2*PL+PP)))
    U=np.maximum(L,0);V=np.maximum(-L,0);Uf,Vf=ft(U),ft(V)
    neg=2*prod(Uf,Vf);uu=prod(Uf,Uf);vv=prod(Vf,Vf)
    signclosure=max(abs(LL-uu-vv+neg))
    assert max(closure,signclosure)<1e-7*M
    nd=LL/den;sort=np.argsort(nd);nb=max(1,math.ceil(len(N)*.01));tail=sort[:nb]
    reps=sorted(set([int(sort[k]) for k in range(3)]+[int(sort[nb//2]),len(N)//4,len(N)//2,len(N)*3//4]))
    pc=np.zeros((8,len(N)));nc=pc.copy();joint=pc.copy();fprime=ft(np.where(c==0,U,0))
    indiv={}
    for j,k in enumerate(LABELS):
        up=np.where(c==j,U,0);vn=np.where(c==j,V,0)
        if np.any(up):pc[j]=2*prod(ft(up),Vf)
        if np.any(vn):
            f=ft(vn);nc[j]=2*prod(Uf,f);joint[j]=2*prod(fprime,f)
        indiv[k]=dict(total=int((c==j).sum()),positive_count=int((up>1e-10).sum()),negative_count=int((vn>1e-10).sum()),positive_sum=float(up.sum()),negative_sum=float(vn.sum()))
    assert max(abs(nc.sum(axis=0)-neg))<1e-7*M and max(abs(pc.sum(axis=0)-neg))<1e-7*M
    assert max(abs(joint.sum(axis=0)-pc[0]))<1e-7*M
    def side(ii):
        d=neg[ii].sum()
        def f(z):return {k:float(v.sum()/d) for k,v in zip(LABELS,z[:,ii])}
        return dict(count=len(ii),LL=float(np.mean(LL[ii]/den[ii])),R=float(np.mean(R[ii]/den[ii])),
            mixed=float(np.mean(mix[ii]/den[ii])),negative=float(np.mean(neg[ii]/den[ii])),
            positive_positive=float(np.mean(uu[ii]/den[ii])),negative_negative=float(np.mean(vv[ii]/den[ii])),
            positive_share=f(pc),negative_share=f(nc),prime_positive_x_negative_share=f(joint),
            after_small_easy_prime_deletion_mean=float(np.mean((LL[ii]+joint[2,ii]+joint[4,ii])/den[ii])),
            after_all_easy_prime_deletion_mean=float(np.mean((LL[ii]+joint[2:6,ii].sum(axis=0))/den[ii])))
    summary=dict(X=X,B=B,cutoff=name,Y=Y,giant_threshold=max(B,M/B),num_even=len(N),nfft=nf,
        singular_series_constant_at_2X=float(S[2]),truncation_relative_product_bound=1/(M-1),
        LL_over_NS=quant(nd),R_over_NS=quant(R/den),PP_over_NS=quant(PP/den),PLambda_over_NS=quant(PL/den),mixed_error_over_NS=quant(mix/den),
        below_minus1=int((nd<-1).sum()),negative_count=int((nd<0).sum()),N_lowest=int(N[sort[0]]),
        LL_R_corr=float(np.corrcoef(nd,R/den)[0,1]),LL_mixed_corr=float(np.corrcoef(nd,mix/den)[0,1]),
        all=side(np.arange(len(N))),lower1pct=side(tail),weights=indiv,max_fft_identity_error=float(closure),max_fft_sign_identity_error=float(signclosure),
        max_easy_identity_error=easyerr,max_divisor_test_error=deverr)
    rows=[];mat=[]
    for k in reps:
        nn=int(N[k]);role='bottom3' if k in sort[:3] else 'bottom1pct_midrank' if k==sort[nb//2] else 'grid_control'
        vals=(direct(nn,L,L),direct(nn,P,P),direct(nn,P,lam),direct(nn,lam,lam))
        err=max(abs(x-y) for x,y in zip(vals,(LL[k],PP[k],PL[k],R[k])))
        assert err<max(1e-7,nn*1e-9)
        A=L[:nn+1];D=L[nn::-1];a0=c[:nn+1].astype(int);b0=c[nn::-1].astype(int);ix=8*a0+b0;v=A*D
        sm=np.bincount(ix,weights=v,minlength=64).reshape(8,8)
        sel=(A>0)&(D<0);ne=np.bincount(ix[sel],weights=-2*v[sel],minlength=64).reshape(8,8)
        assert abs(sm.sum()-vals[0])<1e-7*max(1,nn) and abs(ne.sum()-neg[k])<1e-7*max(1,nn)
        midpoint,radius=direct_enclosure(nn,Lq,e) if fixed else (0,0)
        lo,hi=(midpoint-radius)/SCALE**2,(midpoint+radius)/SCALE**2
        if fixed:assert lo<=vals[0]<=hi
        ni=np.arange(nn+1);nj=ni[::-1];co=ni//lp[:nn+1]
        m=(lp[:nn+1]>max(nn/B,B))&(co>=2)&(co<=Y)&(A<0)&pflag[nj]&(nj>B)
        theorem=float(-2*np.sum(A[m]*D[m]))
        rows.append(dict(X=X,B=B,cutoff=name,N=nn,role=role,NS=float(den[k]),LL=vals[0],PP=vals[1],PLambda=vals[2],R=vals[3],LL_norm=vals[0]/den[k],
            R_norm=vals[3]/den[k],mixed_error_norm=mix[k]/den[k],positive_positive=uu[k],negative_negative=vv[k],neg_magnitude=neg[k],
            theorem_branch_mass=theorem,theorem_branch_fraction=theorem/neg[k],all_easy_prime_neg_mass=ne[0,2:6].sum(),
            without_theorem_LL_norm=(vals[0]+theorem)/den[k],without_all_easy_prime_LL_norm=(vals[0]+ne[0,2:6].sum())/den[k],
            max_direct_vs_fft_abs_err=err,exact_int_center=str(Fraction(midpoint,SCALE**2)) if fixed else '',exact_int_radius=str(Fraction(radius,SCALE**2)) if fixed else '',
            LL_lower=lo if fixed else '',LL_upper=hi if fixed else ''))
        if role!='grid_control':
            for aa in range(8):
                for bb in range(8):mat.append(dict(X=X,B=B,cutoff=name,N=nn,role=role,positive_or_first=LABELS[aa],negative_or_second=LABELS[bb],oriented_signed=sm[aa,bb],two_oriented_negative_magnitude=ne[aa,bb]))
    summary['max_direct_fft_error']=max(r['max_direct_vs_fft_abs_err'] for r in rows)
    return summary,rows,mat
def save(out,meta,rows,mat):
    (out/'summary.json').write_text(json.dumps(meta,indent=2),encoding='utf-8')
    write(out/'samples.csv',rows);write(out/'negative_class_matrix.csv',mat)
    tab=[];group=[]
    for x in meta['blocks']:
        t=x['lower1pct']
        tab.append(dict(X=x['X'],B=x['B'],cutoff=x['cutoff'],num_even=x['num_even'],N_lowest=x['N_lowest'],
            minimum_LL_norm=x['LL_over_NS']['min'],q01_LL_norm=x['LL_over_NS']['q01'],median_LL_norm=x['LL_over_NS']['median'],below_minus1=x['below_minus1'],
            tail_mean_LL=t['LL'],tail_mean_R=t['R'],tail_mean_mixed=t['mixed'],tail_mean_negative=t['negative'],tail_mean_pospos=t['positive_positive'],tail_mean_negneg=t['negative_negative'],
            tail_without_small_easy_prime=t['after_small_easy_prime_deletion_mean'],tail_without_all_easy_prime=t['after_all_easy_prime_deletion_mean'],
            LL_R_corr=x['LL_R_corr'],LL_mixed_corr=x['LL_mixed_corr']))
        for scope in ('all','lower1pct'):
            for kind in ('positive_share','negative_share','prime_positive_x_negative_share'):
                group.append(dict(X=x['X'],B=x['B'],cutoff=x['cutoff'],scope=scope,interaction=kind,**x[scope][kind]))
    write(out/'summary.csv',tab);write(out/'negative_side_shares.csv',group)
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',type=Path,default=Path('.'));ap.add_argument('--no-arb',action='store_true');ap.add_argument('--blocks',nargs='+',type=int,default=[2**14,2**17,2**19]);arg=ap.parse_args();arg.out.mkdir(parents=True,exist_ok=True)
    meta=dict(versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__),blocks=[]);samples=[];matrix=[]
    for X in arg.blocks:
        tic=time.time()
        t=sieve(2*X,max(b for _,b in cutoffs(X)),not arg.no_arb)
        if t[-1]:meta['versions'].update(python_flint=t[-1][3],FLINT=t[-1][4],log_precision_bits=90,quantization=SCALE)
        for name,B in cutoffs(X):
            s,r,m=compute(X,name,B,t);meta['blocks'].append(s);samples+=r;matrix+=m;save(arg.out,meta,samples,matrix)
            print(X,name,B,s['N_lowest'],s['LL_over_NS']['min'],s['lower1pct']['negative'],flush=True)
        print('elapsed block',time.time()-tic,flush=True)
if __name__=='__main__':main()
