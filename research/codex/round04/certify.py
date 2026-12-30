"""Directed enclosures for the four-block deletion.  Integer arithmetic only."""
from pathlib import Path
import json
import runpy
from array import array

root=Path(__file__).resolve().parents[1]
old=runpy.run_path(str(root/'round02'/'certify.py'))
rk=runpy.run_path(str(root/'round03'/'certify.py'))
Q,M,G,ceil,pretty=(old[s] for s in ['Q','M','G','ceil','pretty'])
START=213200
END=264000
STEP=2
Z=106500
H0=570950


def envelopes():
    # The new comparison needs BOTH endpoints of BOTH functions.
    loF=array('Q',[2*Q])*(6*G+1)
    lof=array('Q',[0])*(6*G+1)
    hiF,hif=loF[:],lof[:]
    for i in range(2*G,6*G):
        j=i-G
        lof[i+1]=lof[i]+loF[j]//(j+1)
        hif[i+1]=hif[i]+ceil(hiF[j+1],j)
        if i>=3*G:
            loF[i+1]=loF[i]+lof[j]//(j+1)
            hiF[i+1]=hiF[i]+ceil(hif[j+1],j)
    return loF,hiF,lof,hif


def parameters(b):
    # H includes base-change buffers. All sizes in units of 10^-6.
    H=min(570980,(8*M-12*b)//9-75)
    h=H-15
    L=2*H-M
    U=(1781250-2*H)//3-8
    k=min((h-b)//3,U//2-2)
    assert 2*b<h and 2*M > 3*H
    assert 0<L<U and 3*L<=2*U and 2*(k+1)<=U
    assert k<START and 3*k<=h-b<=5*k
    assert 7*M+32*(2*H+3*U) <= 32*(2*M-24)
    assert 78*H+68*U < 32*1900000
    assert H+b+190000+5<M and H+428900+5<M
    assert 2*(b+4)<H
    # room for one short divisor and the E3 estimate with two gaps
    assert 9*H+12*(b+4)+8*6 < 8*(M-50)
    assert H+(b+4)+6<M and 3*H+24<2*M
    return H,h,L,U,k


def extra(w):
    # 1/4 of the labelled 4-simplex mass in the retained majorant.
    if 4*w<=M:
        return 0
    assert 3*w<M and w<360000
    return ceil(Q*M*(4*w-M)**3,24*w**3*(M-3*w))


def proof():
    old['check_packing']()
    Flo,F,f,fhi=envelopes()
    H,h,L,U,k=parameters(START+2)
    assert H==570980 and 2*(Z+1)<=U and 3*L<=2*U and H0<H-5
    assert 2*Z<H0
    lo=f[G*H0//Z]*M//H0
    hi=ceil(F[ceil(G*H0,Z)]*M,H0)
    cap=hi
    assert 180000+6<190000 and 2*190000>END+4 and 400000<428900
    assert 2*428900+190000>M and 3*428900>M
    assert 2*(M-428900)<3*428900
    assert 3*(END+4)<M and 2*(END+4)<M
    raw=lo
    costs=[0,0,0]
    fgain=ugain=0
    at={}
    for a in range(Z,END,STEP):
        b=a+STEP
        if a<START:
            if b<=old['Z']:
                h=555500
                assert 2*b<h
            else:
                h=min((M+a)//2-30,890625-ceil(3*b,2)-50)
                assert 2*(h+10)-M<a and h>2*b
                assert 7*M+32*(2*(h+10)+3*(b+2)) <= 32*1999940
                assert 78*(h+10)+68*(b+2) < 32*1920000
            t=h-b
            pen=ceil(F[max(3*G,ceil(G*t,a))]*M*STEP,t*a)
            if b<=197900:
                assert t>2*b
                cap-=f[G*t//b]*M*STEP//(t*b)
            if b<=141800:
                # Exact Buchstab integration between Z and r at the old level.
                # At Z, use the larger level H0 for both directions.
                tnew=H0-b
                assert 3*b<t<tnew and 2*b+H<M-10
                assert H0==570950 and 2*(Z+1)<=U
                dF=Flo[G*t//Z]*M//t-ceil(F[ceil(G*tnew,Z)]*M,tnew)
                df=f[G*tnew//Z]*M//tnew-ceil(fhi[ceil(G*t,Z)]*M,t)
                gF=max(0,dF)*STEP//b
                gf=max(0,df)*STEP//b
                fgain+=gF
                ugain+=gf
                cap-=gf
                pen-=gF
            costs[0]+=pen
        else:
            H,h,L,U,k=parameters(b)
            t=h-b
            gamma=extra(b+6)
            base=ceil(F[ceil(G*t,k)]*M*STEP,t*a)
            addition=ceil(base*gamma,Q)
            costs[1]+=base
            costs[2]+=addition
            pen=base+addition
        raw-=pen
        if b in (START,224000,240000,250000,258000,260000,262000,END):
            at[str(b)]=pretty(raw)
    assert raw==lo-sum(costs)
    third=rk['masses_upper']({1:(M,END)},K=300000)[1][3]
    assert 4*END>M
    results={}
    for u in (271500,273000,274000,275000,275100,275200,275300,275350,275400):
        mu2=old['ln_hi'](u*(M-END),END*(M-u))
        lower=raw-ceil(cap*(mu2+third),Q)
        prior=raw-fgain-ceil((cap+ugain)*(mu2+third),Q)
        results[str(u)]={'two':pretty(mu2),'unrefined':pretty(prior),'lower':pretty(lower)}
        if u==275000:
            assert prior>Q//1000 and lower>6*Q//1000, (lower,raw,third)
        if u==275350:
            assert 10000*lower>7*Q
        if u==275400:
            assert lower<0
    assert 1000000*cap<3433411*Q
    return dict(units=str(Q),step=STEP,z=Z,begin=START,end=END,initial=pretty(lo),
                initial_upper=pretty(hi),early_gain=pretty(fgain),cap_gain=pretty(ugain),
                old_cells=pretty(costs[0]),new_cells=pretty(costs[1]),
                four_block_penalty=pretty(costs[2]),partial=at,raw=pretty(raw),
                triple_mass=pretty(third),cap=pretty(cap),bounds=results)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    print(json.dumps(proof(),indent=2))
