#!/usr/bin/env python3
"""Finite sign/energy checks for sharp, signed and smoothed cutoffs."""
from math import log,exp,sqrt
import json
import numpy as np

def prime_mu(M):
    mu=np.ones(M+1,dtype=np.int8);mu[0]=0
    prime=np.ones(M+1,dtype=bool);prime[:2]=False;lam=np.zeros(M+1)
    for j in range(2,M+1):
        if prime[j]:
            prime[2*j::j]=False;mu[j::j]*=-1
            if j*j<=M:mu[j*j::j*j]=0
            v=j
            while v<=M:lam[v]=log(j);v*=j
    return prime,mu,lam

def divisor_weight(X,mu,B,F):
    w=np.zeros(X+1)
    for d in range(2,B+1):
        if mu[d]:w[d::d]-=int(mu[d])*log(d)*F(d)
    return w

def selberg(X,mu,R):
    w=np.zeros(X+1)
    for d in range(1,R+1):
        if mu[d]:w[d::d]+=int(mu[d])*log(R/d)
    return w

def sing(X,p):
    pp=np.flatnonzero(p); pp=pp[pp>2]
    return float(2*np.prod(1-1/(pp-1.)**2)*np.prod((pp[X%pp==0]-1)/(pp[X%pp==0]-2)))

def form(X,P,lam,prime,scale,B,t=1,immutable=None):
    a=P[2:X-1]; q=lam[2:X-1]; rev=lambda x:x[::-1]
    norm=lambda x:float(np.dot(x,x))
    inner=lambda x,y:float(np.dot(x,y))
    cr=lambda x,y:inner(x,rev(y))
    L=q-a
    Lpos=np.maximum(L,0);Lneg=np.maximum(-L,0)
    e=(L+rev(L))/2; o=(L-rev(L))/2
    qe=(q+rev(q))/2;qo=(q-rev(q))/2
    pe=(a+rev(a))/2;po=(a-rev(a))/2
    big=prime[2:X-1]&(np.arange(2,X-1)>B)
    V=np.where(big,q,0); U=L-V; E=q-V
    assert np.all(a[big]==0)
    assert np.all(U[big]==0)
    signmask=(q==0)&rev(big)
    pmixed=float((a*rev(q))[signmask].sum())
    restricted_negative_positive=float((Lneg*rev(Lpos))[signmask].sum())
    assert restricted_negative_positive>=pmixed-1e-7*max(1,abs(pmixed))
    pp=cr(a,a);pq=cr(a,q);ll=cr(L,L);rr=cr(q,q);pq0=inner(a,q)
    assert abs(ll-(rr-2*pq+pp))<1e-6*max(1,abs(ll))
    assert abs(norm(o)-(norm(qo)+norm(po)+pq-pq0))<1e-6*max(1,norm(o))
    assert abs(norm(e)-(norm(qe)+norm(pe)-pq-pq0))<1e-6*max(1,norm(e))
    assert abs(ll-(cr(Lpos,Lpos)+cr(Lneg,Lneg)-2*cr(Lneg,Lpos)))<1e-6*max(1,abs(ll))
    if immutable is not None:
        idx,target=immutable
        assert np.max(np.abs(P[idx]-t*target),initial=0)<1e-9
        immnorm=float(np.dot(P[idx],P[idx]))
    else:immnorm=None
    den=X*log(X)
    return dict(Bmax=B,t=t,small_small_normalized=pp/scale,small_full_normalized=pq/scale,
                ordinary_P_Lambda=pq0/scale,tail_normalized=ll/scale,actual_Lambda_corr_normalized=rr/scale,
                large_prime_large_prime=cr(V,V)/scale,large_prime_U=cr(V,U)/scale,U_U=cr(U,U)/scale,
                negative_positive=cr(Lneg,Lpos)/scale,restricted_nonpower_largeprime_negative_positive=restricted_negative_positive/scale,
                restricted_P_Lambda=pmixed/scale,
                positive_positive=cr(Lpos,Lpos)/scale,negative_negative=cr(Lneg,Lneg)/scale,
                P_energy_per_XlogX=norm(a)/den,P_odd_energy_per_XlogX=norm(po)/den,
                Lambda_odd_energy_per_XlogX=norm(qo)/den,L_odd_energy_per_XlogX=norm(o)/den,
                L_even_energy_per_XlogX=norm(e)/den,immutable_semiprime_count=len(immutable[0]) if immutable is not None else None,
                immutable_semiprime_energy_per_XlogX=immnorm/den if immnorm is not None else None)

def run(X,prime,mu,lam):
    A=max(2,__import__('math').ceil(X**.2));B=int(X**.45);M=int(sqrt(A*B))
    slow=max(2,int(exp(.25*log(log(X))**3)))
    lo=log(A);hi=log(B)
    taper=lambda d: 1.0 if d<=A else (lo/(hi-lo))*log(B/d)/log(d) if d<=B else 0.0
    hard=divisor_weight(X,mu,B,lambda d:1)
    P_A=divisor_weight(X,mu,A,lambda d:1);P_M=divisor_weight(X,mu,M,lambda d:1)
    mixed=1.4*P_A-.8*P_M+.4*hard
    zero=P_A-hard
    sm=divisor_weight(X,mu,B,taper)
    sm_alt=(hi/(hi-lo))*selberg(X,mu,A)-(lo/(hi-lo))*selberg(X,mu,B)
    assert np.max(np.abs(sm-sm_alt))<1e-8
    ws=np.array([taper(j)-taper(j+1) for j in range(A,B+1)])
    assert np.all(ws>=-1e-15) and abs(ws.sum()-1)<1e-10
    s=divisor_weight(X,mu,slow,lambda d:1)
    pp=np.flatnonzero(prime[:X+1]);idx=[];target=[]
    for q in pp[pp<=A]:
        ps=pp[(pp>B)&(pp<=(X-2)//q)]
        idx.extend((ps*q).tolist());target.extend([log(int(q))]*len(ps))
    assert len(idx)==len(set(idx))
    im=(np.asarray(idx,dtype=np.int64),np.asarray(target,dtype=float))
    G=X*sing(X,prime)
    return {"N":X,"A":A,"B":B,"slow":slow,"weights_sum":float(ws.sum()),
            "signed_weight_sum":1.4-.8+.4,"signed_weight_total_variation":1.4+.8+.4,
        "hard":form(X,hard,lam,prime,G,B,immutable=im),
        "signed":form(X,mixed,lam,prime,G,B,immutable=im),
        "zero_sum":form(X,zero,lam,prime,G,B,t=0,immutable=im),
        "smoothed":form(X,sm,lam,prime,G,B,immutable=im),
        "slow_proxy":form(X,s,lam,prime,G,slow)}

if __name__=="__main__":
    Xs=[10000,65536,262144,1000000]
    p,mu,lam=prime_mu(max(Xs))
    print(json.dumps([run(X,p,mu,lam) for X in Xs],indent=2))

