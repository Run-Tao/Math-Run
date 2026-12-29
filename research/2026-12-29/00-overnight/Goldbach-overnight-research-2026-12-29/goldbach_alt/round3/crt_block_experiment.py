#!/usr/bin/env python3
"""Small-scale exact CRT counting and floating-point block diagnostics."""
from math import gcd,log
import json
import numpy as np

def mobius(M):
    mu=np.ones(M+1,dtype=np.int8)
    mu[0]=0
    p=np.ones(M+1,dtype=bool);p[:2]=False
    for j in range(2,M+1):
        if p[j]:
            p[2*j::j]=False
            mu[j::j]*=-1
            if j*j<=M:mu[j*j::j*j]=0
    return mu,p

def data(X,d,e):
    g=gcd(d,e)
    if X%g:return (0,0.0,0)
    a=d//g; b=e//g; K=X//g
    u0=(K*pow(a,-1,b))%b or b if b!=1 else 1
    v0=(K*pow(b,-1,a))%a or a if a!=1 else 1
    rem=K-a*u0-b*v0
    assert rem%(a*b)==0
    t=rem//(a*b)
    assert t>=-1
    C=t+1
    # Independent counting by the least positive allowed u and v>=1.
    top=(K-b)//a
    direct=0 if top<u0 else 1+(top-u0)//b
    assert C==direct
    # ψ(r/m) multiplied by 2*m exactly: 2*(r mod m)-m unless integer.
    U=u0%b; V=v0%a
    psiU=2*U-b if U else 0
    psiV=2*V-a if V else 0
    assert 2*a*b*C-2*K == -a*psiU-b*psiV-a*b*((U==0)+(V==0))
    return C,K/(a*b),g

def exact_counts():
    examples=0
    for X in range(2,121):
        for d in range(1,35):
            for e in range(1,35):
                C,_,_=data(X,d,e)
                brute=sum(1 for n in range(1,X) if n%d==0 and (X-n)%e==0)
                assert C==brute
                examples+=1
    return examples

def singular(X,prime):
    p=np.flatnonzero(prime)
    p=p[p>2]
    base=2*np.prod(1-1/(p-1.)**2)
    return float(base*np.prod((p[X%p==0]-1.)/(p[X%p==0]-2.)))

def diagnostics(X,cs,mu,prime):
    B=int(X**(101/200))
    C=np.zeros((B+1,B+1)); M=np.zeros_like(C)
    for d in range(1,B+1):
        for e in range(1,B+1):
            C[d,e],M[d,e],_=data(X,d,e)
    SX=singular(X,prime)
    ds=np.arange(1,X+1,dtype=float)
    out=[]
    for c in cs:
        s=c/log(X); w=np.zeros(X+1)
        w[1:]=mu[1:X+1]*np.exp(-s*np.log(ds))
        small=np.zeros(X+1); large=np.zeros(X+1)
        for d in np.flatnonzero(mu[1:X+1])+1:
            (small if d<=B else large)[d::d] += w[d]
        bb=w[:B+1]
        # Direct sums include n=m? Ordered representation, endpoints 1 retained.
        tp=float(np.dot(small[1:X],small[1:X][::-1]))
        cp=float(bb@C@bb)
        main=float(bb@M@bb)
        assert abs(tp-cp)<1e-6*max(1,abs(tp))
        def conv(x,y):return float(np.dot(x[2:X-1],y[2:X-1][::-1]))
        tpp=conv(small,small);cross=2*conv(small,large);ll=conv(large,large)
        A=conv(small+large,small+large)
        assert abs(A-(tpp+cross+ll))<1e-6*max(1,abs(A))
        assert abs(tp-tpp-small[1]*small[X-1]*2)<1e-6*max(1,abs(tp))
        scale=SX*X/log(X)**2
        out.append({"c":c,"small_small_direct":tpp,"crt_small_small_with_endpoints":cp,
           "crt_continuous_main_with_endpoints":main,"crt_discrepancy":cp-main,
           "two_cross_terms":cross,"large_large":ll,"full_A":A,
           "HL_soft_expected":c*c*scale,
           "normalization_SX_over_log2":scale,
           "minimum_small_weight":float(np.min(small[2:X])),
           "maximum_large_tail":float(np.max(large[2:X])),
           "minimum_large_tail":float(np.min(large[2:X]))})
    selectors=[]
    for row in out:
        c=row['c']
        match=[t for t in out if t['c']==c/2]
        if match and c:
            half=match[0]
            selectors.append({"c":c,
             "selector_full":half["full_A"]-3/16*row["full_A"],
             "selector_small":half["small_small_direct"]-3/16*row["small_small_direct"],
             "selector_cross_plus_large":half["two_cross_terms"]+half["large_large"]-
                3/16*(row["two_cross_terms"]+row["large_large"])})
    return {"N":X,"B":B,"cases":out,"selector":selectors}

if __name__=="__main__":
    Xs=[1024,10000,65536,262144,1000000]
    mu,p=mobius(max(Xs));n=exact_counts()
    print(json.dumps({"exact_formula_bruteforce_cases":n,
       "blocks":[diagnostics(X,[0.,.0625,.125,.25,.5],mu,p) for X in Xs]},indent=2))

