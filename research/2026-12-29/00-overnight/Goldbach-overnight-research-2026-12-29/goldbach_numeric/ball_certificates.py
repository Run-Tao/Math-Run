"""Unconditional finite sign certificates using indexed zeta zeros and Arb balls.
Requires python-flint 0.9.0; no SciPy or mpmath imported. The whole calculation
can be replayed from the original ZIP, with independent rigorously isolated roots.
  python ball_certificates.py Goldbach-zero-phase-kit.zip --out path
"""
import argparse,csv,json,math,zipfile,bisect
from pathlib import Path
import flint
from flint import arb as A,acb as C,ctx
ctx.prec=100
pi=A.pi();zero=A(0);one=A(1);half=A('0.5')
def trans(u):
    if u<=0: return one
    if u>=1: return zero
    if not (u>0 and u<1): return A('0.5','0.5')
    # expit, avoiding computationally unneeded astronomically large exp.
    e=1/u-1/(1-u)
    if e>100: return A(1,'1e-42') # exp(-100)<4e-44
    if e<-100: return A(0,'1e-42')
    return 1/(1+(-e).exp())
def bump(x):return trans(2*abs(x)-1)
def write(p,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('zip',type=Path);ap.add_argument('--out',type=Path,default=Path('.'));args=ap.parse_args()
    with zipfile.ZipFile(args.zip) as f:words=f.read(next(s for s in f.namelist() if s.endswith('/zeros.txt'))).decode().split()
    zeros=C.zeta_zeros(1,len(words));z=[v.imag for v in zeros]
    assert len(words)==1400 and all(v.real==half for v in zeros)
    assert all(A(w,'1e-15').contains_interior(y) for w,y in zip(words,z))
    assert all(x<y for x,y in zip(z,z[1:]))
    # No upper-bound exclusions are made from machine-double approximations.
    theta=2*pi/3;top=5*pi*478/4
    assert z[-1]+z[0]>top and z[-1]+z[0]>(theta+A('.1'))*850
    write(args.out/'indexed_zeros.csv',[dict(index=k,source_decimal=w,real_part='1/2',certified_imaginary_ball=str(y),certified_within_source_box=True) for k,(w,y) in enumerate(zip(words,z),start=1)])
    g=[C(half,y).lgamma() for y in z]
    def beta(i,j,s):
        return (g[i]+g[j]-C(1,s).lgamma()).exp()*(2*(1+int(i!=j)))
    N=152; rt=A(N).sqrt(); ln=A(N).log(); eta=(-A('.46')*ln).exp()
    Z=zero; M=zero; D=zero; pairs=0
    for i,x in enumerate(z):
        if 2*x>5*pi*N/4:break
        for j in range(i,len(z)):
            y=z[j];s=x+y
            if s>5*pi*N/4:break
            u=s/N; w=trans((u-3*pi/4)/(pi/2))
            v=(beta(i,j,s)*C(0,s*ln).exp()).real*w
            m=v*(1-bump(u/eta)-bump((u-pi)/eta))
            Z+=v;M+=m;D+=m*bump((x-y)/(2*rt));pairs+=1+int(i!=j)
    assert 27<Z<28 and -17<M<-16 and 11<D<12
    # The positive-frequency increment for q=3 is a single center since 4*pi/3 is outside W0.
    Ns=list(range(730,851,2)); eta={n:(-A('.46')*A(n).log()).exp() for n in Ns}
    lo={n:n*(theta-eta[n]) for n in Ns};hi={n:n*(theta+eta[n]) for n in Ns}
    # Provably ordered list of enclosures makes subsequent bounded scans valid.
    assert all(lo[m]<lo[n] and hi[m]<hi[n] for m,n in zip(Ns,Ns[1:]))
    assert all(eta[n]<A('.05') and theta-eta[n]>0 and theta+eta[n]<3*pi/4 and 4*pi/3-eta[n]>5*pi/4 for n in Ns)
    logs={n:A(n).log() for n in Ns};inc={n:A(0) for n in Ns};counts={n:0 for n in Ns}
    min_s=lo[Ns[0]];max_s=hi[Ns[-1]];entries=0
    lorder=[lo[n] for n in Ns];uorder=[hi[n] for n in Ns]
    for i,x in enumerate(z):
        if 2*x>max_s:break
        j0=max(i,bisect.bisect_left(z,min_s-x))
        # bisect_left only skips strictly-less certified balls; check the boundary.
        assert j0==i or z[j0-1]+x<min_s
        for j in range(j0,len(z)):
            y=z[j];s=x+y
            if s>max_s:break
            k0=bisect.bisect_left(uorder,s)
            k1=bisect.bisect_right(lorder,s)
            assert k0==0 or uorder[k0-1]<s
            assert k1==len(Ns) or lorder[k1]>s
            if k0>=k1: continue
            coeff=beta(i,j,s);entries+=1
            for n in Ns[k0:k1]:
                w=bump((s/n-theta)/eta[n])
                inc[n]-=(coeff*C(0,s*logs[n]).exp()).real*w/n
                counts[n]+=1+int(i!=j)
    rows=[]
    for n in Ns:
        assert (inc[n]<0) if n%3 in (0,2) else (inc[n]>0)
        rows.append(dict(N=n,residue=n%3,normalized_increment_enclosure=str(inc[n]),ordered_positive_pairs=counts[n]))
    write(args.out/'q3_certified.csv',rows)
    meta=dict(python_flint_version=flint.__version__,flint_version=flint.__FLINT_VERSION__,precision_bits=ctx.prec,verified_indexed_zeros=len(z),index_start=1,positive_critical_line_checked=True,
        agreement_with_every_supplied_decimal_within='1e-15',minimum_adjacent_gap_lower=str(min((y-x).lower() for x,y in zip(z,z[1:]))),
        attained_maximum_radius=str(max(y.rad() for y in z)),first=str(z[0]),last=str(z[-1]),
        main_witness=dict(N=152,ordered_positive_pairs=pairs,Z=str(Z),minor=str(M),minor_inner_strip=str(D)),
        q3_witnesses=len(Ns),unique_unordered_pairs_used=entries,min_abs_normalized_increment_lower=str(min(abs(v).lower() for v in inc.values())),
        max_enclosure_radius=str(max(v.rad() for v in inc.values())))
    (args.out/'certified.json').write_text(json.dumps(meta,indent=2)+'\n');print(json.dumps(meta,indent=2))
if __name__=='__main__':main()
