"""Directed integer enclosures for the exchange and the two marked estimates.
Needs the adjacent round02/certify.py file. No third-party dependencies.
"""
from array import array
import json
from pathlib import Path
import runpy

prev = runpy.run_path(str(Path(__file__).resolve().parents[1]/'round02'/'certify.py'))
Q,M,G,ceil,pretty = (prev[k] for k in ['Q','M','G','ceil','pretty'])
H0=555500
CAP=3439358*Q//M
A=111200
TINY=200
HM=597370
SIEVE_MARK=179000
SIEVE_RIGHT=179050
K=50000    # reciprocal-angle variable, not exponent
ROWS=[
    (125000,320000,[1,3],5000),
    (125000,320000,[2,4],94000),
    (111200,326000,[1,3,5],16000),
    (111200,326000,[2,4],7000),
    (150000,285000,[2],12000),
    (207500,207500,[2],22000),
    (90000,203000,[3],32000),
    (67000,210000,[3],7000),
]
MARK_ROWS=[(111200,336000,[1,3,5],16000),(111200,336000,[2,4],8000)]


def log_lo(num,den):
    assert 1<=den<=num<=4*den
    a,b=num-den,num+den
    p,q=a,b
    ans=0
    for j in range(1,80,2):
        ans+=2*Q*p//(j*q)
        p*=a*a
        q*=b*b
    return ans


def masses_upper(points,K=K):
    # M_j(u) = integral_{j-1}^{u-1} M_{j-1}(s) ds/s, u>=j.
    # Right numerator and left denominator. Index ceil(K*u) is used.
    indices={k:ceil(K*num,den) for k,(num,den) in points.items()}
    last=max(indices.values())
    out={k:[0,Q] for k in points}
    vec=array('Q',[Q])*(last+1)  # M1 = 1 for u>=1
    for j in range(2,last//K+1):
        nxt=array('Q',[0])*(last+1)
        total=0
        for i in range(j*K,last):
            total+=ceil(vec[i-K+1],i-K)
            nxt[i+1]=total
        for k,pos in indices.items():
            out[k].append(nxt[pos])
        vec=nxt
    return out


def delay():
    # Same recursion as round 2, extended through s=9.
    a=array('Q',[2*Q])*(9*G+1)
    b=array('Q',[0])*(9*G+1)
    au,bl=a[:],b[:]
    for j in range(2*G,9*G):
        v=j-G
        b[j+1]=b[j]+ceil(au[v+1],v)
        bl[j+1]=bl[j]+a[v]//(v+1)
        if j>=3*G:
            a[j+1]=a[j]+bl[v]//(v+1)
            au[j+1]=au[j]+ceil(b[v+1],v)
    return au,bl


def rough_bounds(F,f):
    def init(z,h=H0):
        assert h<=9*z
        return f[G*h//z]*M//h
    bounds={u:init(u) for u,_,_,_ in ROWS if u<=A}
    bounds['marked']=init(A,555200)
    wanted={u for u,_,_,_ in ROWS if u>A}
    tmp=init(A)
    for a in range(A,max(wanted),2):
        b=a+2
        h=min((M+a)//2-30,890625-ceil(3*b,2)-50)
        t=h-b
        assert t>0 and b<=224000
        tmp-=ceil(F[max(3*G,ceil(G*t,a))]*2*M,t*a)
        if b in wanted:
            bounds[b]=tmp
    return bounds


def small_source():
    # One small designated prime, A_group empty. v<=.000151 in x units.
    H,D,B,v=597400,597395,195110,151
    assert HM+1<D<H
    C=D-B+1
    assert 2*v+B+2*C < M-10
    assert 7*M+32*(v+5*B+2*C) < 32*(2*M-500)
    assert 46*v+146*B+78*C < 32*(2*M-100000)
    # Lower direction. Sum of two forced prime exponents <= .0002.
    assert 555200+TINY+4 < 555560
    assert 4*555560-2*M+10 <= 222260
    assert 2*A<555200
    return ceil(2*M*Q,HM)


def cofactor(mass,f):
    a,b=SIEVE_MARK,SIEVE_RIGHT
    h=(M+a)//2-30
    H=h+10
    B=b+2
    t=h-b
    assert 2*H-M<a and t>2*a and 2*b<h
    assert 7*M+32*(2*H+3*B) < 32*(2*M-50)
    assert 78*H+68*B < 32*1920000
    assert 3*333335>M-a
    raw=f[G*t//a]*M//t
    loss=ceil(CAP*M*sum(mass[3:]),(M-b)*Q)
    assert (raw-loss)*M>2000*Q
    return dict(left=a,right=b,cutoff=a,h=h,level=t,
                raw=pretty(raw),removed=pretty(loss),lower=pretty(raw-loss))


def proof():
    prev['check_packing']()
    assert prev['cells']()[2]<CAP
    smallcap=small_source()
    points={u:(M,u) for u,_,_,_ in ROWS}
    points['cofactor']=(M-SIEVE_MARK,SIEVE_MARK)
    masses=masses_upper(points)
    F,f=delay()
    R=rough_bounds(F,f)
    result=[]
    for marked,rows in [(False,ROWS),(True,MARK_ROWS)]:
        for u,v,keep,threshold in rows:
            assert v>=197900
            excluded=sum(val for j,val in enumerate(masses[u]) if j not in keep)
            area=Q+log_lo(M-v,v)
            r=R['marked' if marked else u]
            gain=r*area//Q
            loss=(ceil(smallcap*excluded*M,(M-TINY)*Q) if marked
                  else ceil(CAP*excluded,Q))
            lower=gain-loss
            printval=dict(marked=marked,alpha=u,beta=v,keep=keep,source=pretty(area),
                          rough=pretty(r),excluded=pretty(excluded),gain=pretty(gain),
                          cost=pretty(loss),lower=pretty(lower))
            assert lower*M>threshold*Q, printval
            result.append(printval)
    return dict(scale=M,denominator=str(Q),mesh=K,cap=pretty(CAP),
                cap_small_source=pretty(smallcap),rows=result,
                fixed_mark=cofactor(masses['cofactor'],f),
                rank_upper={str(k):list(map(pretty,m[1:])) for k,m in masses.items()})


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions must be enabled')
    print(json.dumps(proof(),indent=2))
