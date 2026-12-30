"""Direct counts, independent quadrature, and reconstruction of the failed bound."""
from array import array
from itertools import combinations
from pathlib import Path
from math import log,prod
import json
import runpy


def discrete():
    # 7^6 exceeds N, so roughness through 5 allows at most five factors.
    N=60000
    fact=[[] for _ in range(N+1)]
    for p in range(2,N+1):
        if fact[p]: continue
        for k in range(p,N+1,p):
            fact[k].append(p)
    r=[i for i in range(2,N+1) if fact[i][0]>5]
    def convolve(a,an):
        b=[0]*(N+1)
        for i in an:
            for j in range(1,N//i+1):
                b[i*j]+=a[j]
        return b
    ans=[0]*(N+1)
    power=[0,1]+[0]*(N-1)
    deleted=power
    for j in range(1,6):
        power=convolve(power,r)
        for i,c in enumerate(power):
            ans[i]+=(-1)**(j+1)*(60//j)*c
        if j<=4:
            deleted=convolve(deleted,[v for v in r if v<=23])
    pp=0
    for i in range(2,N+1):
        expected=0
        if len(fact[i])==1 and fact[i][0]>5:
            j,v=0,i
            while v>1:
                j+=1
                v//=fact[i][0]
            expected=60//j
            pp+=(j>1)
        assert ans[i]==expected
        assert ans[i]+15*deleted[i]>=60*int(fact[i]==[i] and i>5)
    assert deleted[7**4]==1 and deleted[7*11*13*17]==24
    crossings=square_hits=0
    for i in range(2,N+1):
        if i%2==0: continue
        ps=[p for p in fact[i] if 2<p<=13]
        for D in (4,8,24,50,90):
            small=stopped=0
            for j in range(len(ps)+1):
                for prefix in combinations(ps,j):
                    d=prod(prefix)
                    if d<D:
                        small+=(-1)**j
                    elif d//prefix[-1]<D and prefix[-1]==ps[-1]:
                        # No prime larger than the hitting prime remains in (p,13].
                        stopped+=(-1)**j
                        crossings+=1
                        square_hits+=int(i%(prefix[-1]**2)==0)
            assert small+stopped==int(not ps)
    assert square_hits>0
    return dict(through=N,prime_powers=pp,deleted_tuples=sum(deleted),
                crossing_terms=crossings,repeated_crossing_prime=square_hits)


def failed_replay():
    d=Path(__file__).resolve().parents[1]
    old=json.loads((d/'round02'/'certificate.json').read_text())
    proof=runpy.run_path(str(d/'round04'/'certify.py'))
    M,G,Q,ceil=map(proof.get,['M','G','Q','ceil'])
    a=proof['old']
    F,f=a['tables'](G)
    lo=f[G*a['H0']//a['Z']]*M//a['H0']
    for i in range(a['Z'],213200,2):
        b=i+2
        t=min((M+i)//2-30,890625-ceil(3*b,2)-50)-b
        lo-=ceil(F[max(3*G,ceil(G*t,i))]*M*2,t*i)
    def as_integer(s):
        i,t=s.split('.')
        return int(i)*Q+int(t)
    # Late and four-block costs are identical in both attempts.
    good=proof['proof']()
    lo-=as_integer(good['new_cells'])+as_integer(good['four_block_penalty'])
    mu=as_integer(good['triple_mass'])+as_integer(good['bounds']['275000']['two'])
    lo-=ceil(as_integer(old['angular_cap_upper'])*mu,Q)
    assert lo==-1395471676855
    return proof['pretty'](lo),good


def independent(good):
    # Trapezoids in the delay variable, midpoint and exact log-width in cells.
    n=45000
    F=array('d',[2.0])*(6*n+1)
    f=array('d',[0.0])*(6*n+1)
    for i in range(2*n,6*n):
        j=i-n
        f[i+1]=f[i]+.5*(F[j]/j+F[j+1]/(j+1))
        if i>=3*n:
            F[i+1]=F[i]+.5*(f[j]/j+f[j+1]/(j+1))
    def at(arr,t,s):
        u=n*t/s
        j=int(u)
        return (arr[j]+(u-j)*(arr[j+1]-arr[j]))/t
    z=.1065
    raw=at(f,.57095,z)
    cap=at(F,.57095,z)
    for i in range(106500,264000,2):
        a,b=i/1e6,(i+2)/1e6
        w=log(b/a)
        m=(a+b)/2
        if i<213200:
            h=.5555 if i<111200 else min(.49997+.5*a,.890575-1.5*b)
            t=h-b
            raw-=at(F,t,min(m,t/3))*w
            if i<197900:
                cap-=at(f,t,m)*w
            if i<141800:
                raw+=max(0,at(F,t,z)-at(F,.57095-b,z))*w
                cap-=max(0,at(f,.57095-b,z)-at(f,t,z))*w
        else:
            H=min(570980,(8000000-12*(i+2))//9-75)
            t=H-15-(i+2)
            k=min(t//3,((1781250-2*H)//3-8)//2-2)
            x=b+.000006
            delta=max(0,4*x-1)**3/(24*x**3*(1-3*x))
            raw-=at(F,t/1e6,k/1e6)*(1+delta)*w
    third=0.
    step=(1/3-.264)/n
    for j in range(n):
        s=.264+(j+.5)*step
        third+=step*log((1-2*s)/s)/(s*(1-s))
    assert 0<raw-float(good['raw'])<.001
    assert 0<float(good['cap'])-cap<.001
    assert 0<float(good['triple_mass'])-third<.0001
    answer={}
    for key,row in good['bounds'].items():
        u=int(key)/1e6
        val=raw-cap*(third+log(u*(1-.264)/(.264*(1-u))))
        assert 0<val-float(row['lower'])<.001
        answer[key]=val
    return dict(raw=raw,cap=cap,third=third,bounds=answer)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    failed,good=failed_replay()
    print(json.dumps(dict(exact=discrete(),previous_failure=failed,
                          diagnostic=independent(good)),indent=2))
