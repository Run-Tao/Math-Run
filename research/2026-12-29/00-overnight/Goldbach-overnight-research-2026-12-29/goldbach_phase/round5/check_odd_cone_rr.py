"""Non-certified independent finite-data checks; artificial sequences not primes.
Uses a sieve for finite true v and NumPy FFT; analytic proof is in the report.
"""
import csv
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent

def prime_mask(N):
    a=np.ones(N+1,dtype=bool);a[:2]=False
    for p in range(2,int(np.sqrt(N))+1):
        if a[p]:a[p*p::p]=False
    return a

def cone_distance(x,N,rr=None):
    lo=np.arange(2,N//2)
    if rr is not None:lo=lo[rr[lo]]
    center = x[N//2]**2 if rr is None or rr[N//2] else 0.
    return float(np.sqrt(np.minimum(x[lo]**2,x[N-lo]**2).sum()+center))

def corr(a):
    L=1
    while L<2*len(a):L*=2
    return np.fft.ifft(np.abs(np.fft.fft(a,L))**2).real

def build_fake(v,rr,N,G):
    a=np.arange(N+1)
    base=v.copy()
    base[(a<=np.sqrt(N))&(a!=2)]=0
    base[N-2]=0 # N even >4: this is already nonprime
    pool=rr&(a>np.sqrt(N))&(N-a>np.sqrt(N))
    lows=np.where(pool&(a<N/2))[0]
    both=lows[(base[lows]>0)&(base[N-lows]>0)]
    remove=np.minimum(both,N-both)
    if base[N//2]>0:remove=np.r_[remove,N//2]
    vmin=base.copy()
    free=lows[(base[lows]==0)&(base[N-lows]==0)]
    new=free[:len(remove)]
    assert len(new)==len(remove)
    assert np.all(rr[remove]) and np.all(rr[new])
    vmin[new]=vmin[remove];vmin[remove]=0.
    assert vmin@vmin[::-1]==0.
    avail=np.where(pool&(vmin>0))[0]
    free=lows[(vmin[lows]==0)&(vmin[N-lows]==0)]
    K=max(1,int(.05*G/np.log(N)**2))
    assert len(avail)>=2*K and len(free)>=K
    rm=avail[:2*K];target=np.r_[free[:K],N-free[:K]]
    vmax=vmin.copy()
    vmax[target]=vmax[rm];vmax[rm]=0.
    assert np.array_equal(np.sort(vmin),np.sort(vmax))
    assert np.all(rr[vmin!=vmax]) and vmin[2]==vmax[2]==np.log(2)
    return vmin,vmax, len(remove),K

def one(N):
    a=np.arange(N+1);p=prime_mask(N);p[0:2]=False;p[N-1:]=False
    v=np.zeros(N+1);v[p]=np.log(a[p])
    B=int(np.exp(np.log(N)/np.log(np.log(N))**2))
    B=max(2,B)
    rough=np.ones(N+1,bool);rough[:2]=False;rough[N-1:]=False
    u=1.
    for q in np.arange(2,B+1)[p[2:B+1]]:
        rough[q::q]=False;u*=1-1/q
    rr=rough&rough[::-1]
    C=rr.sum();W=v[rr].sum();gref=W**2/C
    Q=rr*(W/C);r=v-Q
    y=np.exp(-a/N);anchor=np.log(2)*y[2]
    v_y=y*v;Q_y=y*Q
    D=cone_distance(v_y,N,rr)
    odd=np.where(rr)[0];assert np.all(odd%2==1)
    actual_c=corr(y*r)
    assert np.allclose(actual_c[odd-2],anchor*(y*r)[odd],atol=1e-7)
    # Add a deterministic RR odd-lag perturbation of known Euclidean norm,
    # represented together with its conjugate negative-frequency vector.
    noise=np.sin(odd*.731)+np.cos(odd*.317)
    noise*=.2*D*anchor/np.linalg.norm(noise)
    delta=np.sqrt(2.)*np.linalg.norm(noise)
    b=np.zeros(N+1);b[odd]=np.maximum(0,Q_y[odd]+(actual_c[odd-2]+noise)/anchor)
    eps=delta/(np.sqrt(2)*anchor)
    assert np.linalg.norm((v_y-b)[rr])<=eps+1e-7
    Db=cone_distance(b,N,rr)
    certificate=np.e*max(0.,Db-eps)**2
    R=v@v[::-1]
    assert certificate<=R+1e-7
    vm,vp,k0,k=build_fake(v,rr,N,gref)
    rm=(vm-Q)*y;rp=(vp-Q)*y
    cm,cp=corr(rm),corr(rp)
    oddgap=np.linalg.norm((cp-cm)[1::2])
    exactgap=np.sqrt(2)*anchor*np.linalg.norm(rp-rm)
    assert np.isclose(oddgap,exactgap,rtol=1e-9,atol=1e-6)
    return dict(N=N,B=B,RR_size=C,W=W,G_ref=gref,actual_R=R,cone_D_squared=cone_distance(v,N)**2,
                exact_ref_residual= r@r[::-1],ref_ordinary_inner=r@Q,ref_reflect_inner=r@Q[::-1],
                RR_residual_norm=np.linalg.norm(r[rr]),weighted_D=D,weighted_approx_D=Db,
                odd_data_error_delta=delta,recovery_error_bound=eps,true_positive_lower_certificate=certificate,
                removed_pairs=k0,new_pairs=k,synthetic_R_minus=vm@vm[::-1],synthetic_R_plus=vp@vp[::-1],
                oddgap_fft=oddgap,oddgap_anchor=exactgap,identical_class_weight_multiset=True)

if __name__=='__main__':
    rows=[one(x) for x in (10000,50000,200000)]
    with (HERE/'odd-cone-rr-finite-checks.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
