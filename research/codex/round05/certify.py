"""Integer enclosures for the three smooth factors application. No floats."""
import json
from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[1]
old=runpy.run_path(str(root/'round04'/'certify.py'))
Q,M,G,ceil,pretty,rk=(old[k] for k in ('Q','M','G','ceil','pretty','rk'))
START,END,STEP=246000,277700,2
Y,LOW,HIGH=144000,145000,428900
SHORT=20


def integer(s):
    i,t=s.split('.')
    assert int('1'+'0'*len(t))==Q and int(i)>=0
    return int(i)*Q+int(t)


def parameters(a,b):
    # All exponents are integers in units of 10^-6. q is the prime mark.
    H=min(570980,(2*M+a)//4-70,(2*M-b)//3-70)
    h=H-15
    t=h-b
    ell=2*H-M
    U=(1781250-2*H)//3-8
    k=min(t//3,U//2-2)
    assert 2*b<h and 0<ell<U and 3*ell<=2*U
    assert 2*(k+1)<=U and k<a and 3*k<=t<=5*k
    assert 7*M+32*(2*H+3*U)<=32*(2*M-24)
    assert 78*H+68*U<32*1900000
    assert H+b+LOW+5<M and H+HIGH+50<M
    assert H+(b+4)+6<M and 3*H+24<2*M
    # H bounds log_x(qr); log_x(q) is between a-1 and b+1.
    # Maynard 5.4 in the form 3H+q+m, 4H-q+2m < 2.
    g1=2*M-(3*H+b+1+SHORT)
    g2=2*M-(4*H-a+1+2*SHORT)
    assert min(g1,g2)>150
    return H,t,k,g1,g2


def proof():
    old_certificate=old['proof']()
    assert old_certificate==json.loads((root/'round04'/'certificate.json').read_text())
    _,F,_,_=old['envelopes']()
    raw=integer(old_certificate['partial']['240000'])
    cap=integer(old_certificate['cap'])
    assert START>=240000 and 4*END>M and 7*Y>M
    assert END+6<2*Y and Y+6<LOW and 3*5<SHORT
    assert 2*LOW>END+4 and 400000<HIGH
    assert 2*HIGH+LOW>M and 3*HIGH>M
    assert 2*(M-HIGH)<3*HIGH and 3*(END+4)<M
    for a in range(240000,START,STEP):
        b=a+STEP
        _,h,_,_,k=old['parameters'](b)
        assert old['extra'](b+6)==0
        raw-=ceil(F[ceil(G*(h-b),k)]*M*STEP,(h-b)*a)
    base=raw
    worst=[M,M]
    normal=discard=0
    milestones={}
    for a in range(START,END,STEP):
        b=a+STEP
        H,t,k,u,v=parameters(a,b)
        worst=[min(worst[0],u),min(worst[1],v)]
        cost=ceil(F[ceil(G*t,k)]*M*STEP,t*a)
        add=ceil(cost*old['extra'](b+6),Q)
        raw-=cost+add
        normal+=cost
        discard+=add
        if b in (250000,260000,264000,270000,275000,END):
            milestones[str(b)]=pretty(raw)
    assert raw==base-normal-discard
    triple=rk['masses_upper']({0:(M,END)},K=500000)[0][3]
    results={}
    for u in (END,277800,277850,277900,277920,277930,277950,278000):
        assert u>=END
        two=old['old']['ln_hi'](u*(M-END),END*(M-u)) if u>END else 0
        ans=raw-ceil(cap*(two+triple),Q)
        results[str(u)]=dict(two=pretty(two),lower=pretty(ans))
    assert integer(results['277900']['lower'])*10000>7*Q
    assert integer(results['277930']['lower'])*100000>24*Q
    assert results['277950']['lower'].startswith('-')
    return dict(begin=START,end=END,step=STEP,enter=pretty(base),
                minimum_slack=worst,normal=pretty(normal),deleted=pretty(discard),
                partial=milestones,raw=pretty(raw),cap=pretty(cap),
                triple=pretty(triple),bounds=results)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    print(json.dumps(proof(),indent=2))
