#!/usr/bin/env python3
"""
Finite test of multiplicative soft-sieve. NumPy optional grid diagnostics;
standard-library Decimal interval verification via --certified.
The grid is floating-point evidence, not a proof of any asymptotic.
"""
from math import isqrt,log,expm1
from argparse import ArgumentParser
from decimal import Decimal, Context, ROUND_FLOOR, ROUND_CEILING, localcontext
import json

def primes(n):
    a=bytearray(b'\1')*(n+1); a[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if a[p]:a[p*p::p]=b'\0'*((n-p*p)//p+1)
    return [i for i in range(2,n+1) if a[i]]

def prime_powers(N,pp):
    kind=bytearray(N+1)
    for p in pp:
        kind[p]=1
        w=p*p
        while w<=N:kind[w]=2;w*=p
    return kind

def diagnostics(nlist,cs):
    import numpy as np
    out=[]
    for N in nlist:
        assert N%2==0 and N>=4
        pp=primes(N); kind=prime_powers(N,pp); K=np.asarray(kind)
        # np.asarray(bytearray) returns a numeric uint8 array.
        kind_slice=K[2:N-1]; rev=kind_slice[::-1]
        both=(kind_slice>0)&(rev>0)
        strict=both&((kind_slice==2)|(rev==2))
        pure=(kind_slice==1)&(rev==1)
        a=np.zeros(N+1); lnN=log(N); s=1.0
        for p in pp:
            if N%p==0:s*=p/(p-1)
            v=p
            while v<=N: a[v]=log(p);v*=p
        R=float(np.dot(a[2:N-1],a[2:N-1][::-1]))
        Rtrue=float(np.dot(a[2:N-1]*pure,a[2:N-1][::-1]))
        data={"N":N,"ratio_S":s,"G_true_normalized":Rtrue/(s*N),"R_lambda_normalized":R/(s*N),
              "true_ordered":int(pure.sum()),"strict_prime_power_ordered":int(strict.sum()),"by_c":[]}
        cached={}
        for c in sorted(set(cs+[c/2 for c in cs])):
            w=np.ones(N+1)
            for p in pp:w[p::p]*=-expm1(-c*log(p)/lnN)
            f=w[2:N-1]*w[2:N-1][::-1]
            cached[c]=(float(f.sum()),float(f[~both].sum()),float(f[strict].sum()))
        for c in cs:
            A,tail,_=cached[c]
            Ah,_,exch=cached[c/2]
            D=Ah-3/16*A; scale=s*N/(lnN**2)
            coeff=A/(c*c*scale); cc=R/(s*N)
            data["by_c"].append(dict(c=c,A=A,D=D,relative_A_over_c2=coeff,
                Taylor_reference=cc,Taylor_residual_over_c=(coeff-cc)/c,
                tail_over_c3_scale=tail/(c**3*scale),
                D_over_c2_scale=D/(c*c*scale),D_expected_limit=cc/16,
                crude_threshold=(c*c/2)*N**.5*(N.bit_length()-1),
                prime_power_exceptions_upper_float=exch,
                selector_minus_exceptions_float=D-exch))
        out.append(data)
    return out

# Every endpoint operation rounded outward. ln and exp are documented to use
# correct nearest rounding; adjacent context values bracket that result.
def decimal_certificate(N,cstr,p=40):
    D=Decimal; lo=Context(prec=p,rounding=ROUND_FLOOR); hi=Context(prec=p,rounding=ROUND_CEILING)
    near=Context(prec=p); one=D(1); zero=D(0)
    c=D(cstr); assert zero<c<=D('0.5')
    h=lo.divide(c,D(2)); assert h==hi.divide(c,D(2))
    q=D('0.1875')
    pp=primes(N); kind=prime_powers(N,pp)
    tau={}
    with localcontext(near):
        lnn=D(N).ln(); bl=(lnn.next_minus(),lnn.next_plus())
        for p0 in pp:
            lp=D(p0).ln(); tau[p0]=(lo.divide(lp.next_minus(),bl[1]),hi.divide(lp.next_plus(),bl[0]))
    def acc(c0):
        L=[one]*(N+1); U=[one]*(N+1)
        for p0 in pp:
            al,au=tau[p0]; xl=lo.multiply(c0,al); xu=hi.multiply(c0,au)
            with localcontext(near):
                el=near.exp(near.minus(xu)).next_minus(); eu=near.exp(near.minus(xl)).next_plus()
            wl=lo.subtract(one,eu); wu=hi.subtract(one,el)
            assert zero<wl<=wu<=one
            for n in range(p0,N+1,p0):
                L[n]=lo.multiply(L[n],wl); U[n]=hi.multiply(U[n],wu)
        al=au=exc=zero
        for n in range(2,N-1):
            m=N-n; fl=lo.multiply(L[n],L[m]); fu=hi.multiply(U[n],U[m])
            al=lo.add(al,fl); au=hi.add(au,fu)
            if kind[n] and kind[m] and (kind[n]==2 or kind[m]==2): exc=hi.add(exc,fu)
        return al,au,exc
    A=acc(c); AH=acc(h)
    dlow=lo.subtract(AH[0],hi.multiply(q,A[1])); dhigh=hi.subtract(AH[1],lo.multiply(q,A[0]))
    margin=lo.subtract(dlow,AH[2])
    return dict(N=N,c=cstr,decimal_precision=p,A=[str(A[0]),str(A[1])],D=[str(dlow),str(dhigh)],
                strict_nonprime_power_upper=str(AH[2]),margin_lower=str(margin),proves_goldbach_by_selector=margin>0)

if __name__=="__main__":
    ap=ArgumentParser()
    ap.add_argument("--certified",action="store_true")
    args=ap.parse_args()
    if args.certified:
        result=[decimal_certificate(N,c) for N in [1024,4096,16384] for c in ["0.5","0.125","0.03125"]]
    else:
        result=diagnostics([1024,10000,30030,65536,100004,262144,1000000],[.5,.25,.125,.0625,.03125,.01])
    print(json.dumps(result,indent=2))

