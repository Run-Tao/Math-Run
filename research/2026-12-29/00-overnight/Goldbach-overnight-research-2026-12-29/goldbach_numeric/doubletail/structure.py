"""Exploratory refinement (designed after seeing initial output):
in smooth squarefree triples, count how many pair divisors lie below B.
"""
import csv,sys,math
from pathlib import Path
import numpy as np
from scipy.fft import rfft,irfft,next_fast_len
from run import sieve,cutoffs,write
out=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
rows=[]
for X in (2**14,2**17,2**19):
    M=2*X;t=sieve(M,1,False);isp,lp,mu,pa,lam,S,_=t;n=np.arange(M+1);w=np.zeros(M+1,np.int8)
    for p in map(int,np.flatnonzero(isp)):w[p::p]+=1
    N=np.arange(X,M+1,2);den=N*S[N];nf=next_fast_len(2*M+1)
    ft=lambda x:rfft(x,n=nf,workers=1)
    prod=lambda f,g:irfft(f*g,n=nf,workers=1)[N]
    for label,B in cutoffs(X):
        P=np.zeros(M+1)
        for d in range(2,B+1):
            if mu[d]:P[d::d]-=int(mu[d])*math.log(d)
        L=lam-P;Lf=ft(L);nd=prod(Lf,Lf)/den;ii=np.argsort(nd)[:math.ceil(.01*len(N))]
        pos=np.maximum(L,0);neg=np.maximum(-L,0);U=ft(pos);V=ft(neg);Upr=ft(np.where(isp,pos,0));W=2*prod(U,V)
        smooth=(lp<=B)&(~isp)&(pa==0)&(n>=2)
        hard=(lp>B)&(n//lp>B)&(~isp)&(pa==0)&(n>=2)
        sf=mu!=0
        # Smooth squarefree triples p<q<r. All three primes <=B; n>B for
        # a nonzero weight. Once n>B, L/log formula from included pair divisors.
        ids=np.flatnonzero(smooth&sf&(w==3)&(n>B))
        r=lp[ids];q=lp[ids//r];p=ids//(r*q)
        pq=p*q;pr=p*r;qr=q*r
        k=(pq<=B).astype(int)+(pr<=B).astype(int)+(qr<=B).astype(int)
        pred=np.select([k==0,k==1,k==2,k==3],[-np.log(ids),-np.log(r),np.log(p),np.log(ids)])
        assert max(abs(pred-L[ids]),default=0)<1e-8
        sem=smooth&sf&(w==2)&(n>B)
        assert max(abs(L[sem]+np.log(n[sem])),default=0)<1e-8
        classes={'smooth_2_squarefree':sem,'smooth_ge4_squarefree':smooth&sf&(w>=4),'smooth_nonsquarefree':smooth&~sf,
                 'hard_2_squarefree':hard&sf&(w==2),'hard_ge3_squarefree':hard&sf&(w>=3),'hard_nonsquarefree':hard&~sf}
        for h in range(4):
            m=np.zeros(M+1,bool);m[ids[k==h]]=True;classes[f'smooth_3_pairs_le_B_{h}']=m
        for key,m in classes.items():
            a=np.where(m,neg,0);b=np.where(m,pos,0);fa=ft(a);fb=ft(b);cross=2*prod(U,fa);crossprime=2*prod(Upr,fa);poscross=2*prod(fb,V)
            rows.append(dict(X=X,B=B,cutoff=label,subclass=key,number=int(m.sum()),negative_count=int((a>1e-10).sum()),positive_count=int((b>1e-10).sum()),
                negative_end_share_tail=float(cross[ii].sum()/W[ii].sum()),prime_x_negative_end_share_tail=float(crossprime[ii].sum()/W[ii].sum()),positive_end_share_tail=float(poscross[ii].sum()/W[ii].sum())))
        write(out/'smooth_structure.csv',rows)
        print(X,B,label,flush=True)
