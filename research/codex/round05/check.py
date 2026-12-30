"""Independent finite and midpoint tests. The floating output proves no bound."""
from pathlib import Path
from itertools import product
from math import log, prod
from collections import Counter
import json


def powers():
    N=750000
    assert 7**6<N<7**7
    rough=[i for i in range(2,N+1) if i%2 and i%3 and i%5]
    prime=bytearray([1])*(N+1)
    prime[:2]=b'\x00\x00'
    expected=[0]*(N+1)
    count=0
    for i in range(2,N+1):
        if not prime[i]:
            continue
        for k in range(i*i,N+1,i):
            prime[k]=0
        if i>5:
            j,k=1,i
            while k<=N:
                expected[k]=60//j
                count+=int(j>1)
                k*=i
                j+=1
    approx=[0]*(N+1)
    prev=[0]*(N+1)
    prev[1]=1
    for j in range(1,7):
        nxt=[0]*(N+1)
        for d in rough:
            for v in range(1,N//d+1):
                nxt[d*v]+=prev[v]
        for k,c in enumerate(nxt):
            approx[k]+=(-1)**(j+1)*(60//j)*c
        prev=nxt
    assert approx==expected and approx[7**6]==10 and sum(prev)>100
    return dict(through=N,composite_powers=count,six_fold_tuples=sum(prev))


def merged():
    # First sums at Z=2,y=11,D=7. Fix a box for d, e and three independent
    # intervals by enumerating the coordinates u first. Merge all (d,e)
    # with their signs before summing over the intervals.
    ranges=(range(12,34),range(21,47),range(15,41))
    direct,joined=Counter(),Counter()
    def before(v):
        return (1-int(v%3==0)-int(v%5==0)) if v%2 else 0
    for tup in product(*ranges):
        direct[prod(tup)]+=prod(map(before,tup))
    by_box={}
    for ds in product([1,3,5],repeat=3):
        for es in product([1,2],repeat=3):
            small=[d*e for d,e in zip(ds,es)]
            key=tuple(((r.start+w-1)//w,(r.stop+w-1)//w)
                      for r,w in zip(ranges,small))
            sign=(-1)**sum(v!=1 for v in ds+es)
            by_box.setdefault(key,Counter())[prod(small)]+=sign
    for key,coef in by_box.items():
        for u in product(*(range(*k) for k in key)):
            for m,alpha in coef.items():
                joined[prod(u)*m]+=alpha
    assert direct==joined
    assert any(v<0 for v in direct.values()) and sum(direct.values())>0
    return dict(boxes=len(by_box),triples=prod(map(len,ranges)),
                signed_mass=sum(direct.values()),negative_terms=sum(v<0 for v in direct.values()))


def trapezoids():
    # Start at the certified entry value, then independently integrate
    # F(s)=2+ integral_3^s 2*log(t-2)/(t-1) dt. We only need 3 <= s < 5.
    d=Path(__file__).resolve().parent
    cert=json.loads((d/'certificate.json').read_text())
    width=100000
    prim=[2.]
    for i in range(2*width):
        x,y=3+i/width,3+(i+1)/width
        prim.append(prim[-1]+(log(x-2)/(x-1)+log(y-2)/(y-1))/width)
    def F(s):
        u=max(0,(s-3)*width)
        i=int(u)
        return prim[i]+(u-i)*(prim[i+1]-prim[i])
    raw=float(cert['enter'])
    for i in range(246000,277700,2):
        a,b=i/1e6,(i+2)/1e6
        H=min(570980,(2000000+i)//4-70,(2000000-i-2)//3-70)
        T=H-15-i-2
        z=min(T//3,((1781250-2*H)//3-8)//2-2)
        w=b+.000006
        addon=max(4*w-1,0)**3/(24*w**3*(1-3*w))
        assert 3*z<=T<5*z
        raw-=F(T/z)*(1+addon)*log(b/a)/(T/1e6)
    x0=.2777
    triple=0.
    step=(1/3-x0)/width
    for i in range(width):
        x=x0+(i+.5)*step
        triple+=step*log((1-2*x)/x)/(x*(1-x))
    assert 0<raw-float(cert['raw'])<.00002
    assert 0<float(cert['triple'])-triple<.00001
    out={}
    for k,v in cert['bounds'].items():
        u=int(k)/1e6
        val=raw-float(cert['cap'])*(triple+log(u*(1-x0)/(x0*(1-u))))
        assert 0<val-float(v['lower'])<.00004
        out[k]=val
    return dict(starting_from=cert['enter'],raw=raw,triple=triple,bounds=out)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    print(json.dumps(dict(six=powers(),three=merged(),quadrature=trapezoids()),indent=2))
