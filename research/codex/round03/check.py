"""Independent checks of the angular enclosures and the counting logic.
Uses trapezoids and interpolation only for diagnostics, never as the proof.
"""
from array import array
from itertools import product
from math import log, gcd
from pathlib import Path
import json
import runpy


def at(v, x):
    j=int(x)
    return v[j]+(x-j)*(v[j+1]-v[j])


def check_rows():
    reference=runpy.run_path(str(Path(__file__).with_name('certify.py')))['proof']()
    n=30000
    # Independent float tables via trapezoids on a grid of a different size.
    ranks=[array('d',[1.0])*(15*n+1)]
    for k in range(2,15):
        p=ranks[-1]
        r=array('d',[0.0])*(15*n+1)
        for i in range(k*n,15*n):
            t=i-n
            r[i+1]=r[i]+0.5*(p[t]/t+p[t+1]/(t+1))
        ranks.append(r)
    F=array('d',[2.0])*(9*n+1)
    f=array('d',[0.0])*(9*n+1)
    for j in range(2*n,9*n):
        i=j-n
        f[j+1]=f[j]+0.5*(F[i]/i+F[i+1]/(i+1))
        if j>=3*n:
            F[j+1]=F[j]+0.5*(f[i]/i+f[i+1]/(i+1))
    fixed=reference['fixed_mark']
    points={k:(1/.179-1 if k=='cofactor' else 1e6/int(k))
            for k in reference['rank_upper']}
    mass={}
    max_overestimate=0.
    for k,v in points.items():
        mass[k]=[at(r,n*v) for r in ranks]
        for m,up in zip(mass[k],reference['rank_upper'][k]):
            gap=float(up)-m
            assert -1e-9<=gap<.002
            max_overestimate=max(max_overestimate,gap)
        assert abs(mass[k][1]-log(v-1))<2e-9
    def rough(u,marked):
        h=.5552 if marked else .5555
        ans=at(f,n*h/min(.1112,u/1e6))/h
        for i in range(111200,u,2):
            a,b=i/1e6,(i+2)/1e6
            t=min(.49997+.5*a,.890575-1.5*b)-b
            ans-=at(F,n*max(3,t/a))*log(b/a)/t
        return ans
    trial=[]
    for row in reference['rows']:
        marked,u,b=row['marked'],row['alpha'],row['beta']/1e6
        cap=2/.59737/.9998 if marked else 3.439358
        target=mass[str(u)]
        charge=cap*sum(v for i,v in enumerate(target,1) if i not in row['keep'])
        lower=rough(u,marked)
        approx=lower*(1+log((1-b)/b))-charge
        assert 0 < approx-float(row['lower']) < .003, (row,approx)
        trial.append(approx)
    l=.41042
    raw=2*log(l/.179-1)/l
    net=raw-3.439358*sum(mass['cofactor'][2:])/(1-.17905)
    assert 0<net-float(fixed['lower'])<.0005
    # The exchange estimate by itself loses positivity when B is primes alone.
    primes_only=rough(125000,False)-3.439358*sum(v for i,v in
                    enumerate(mass['125000'],1) if i not in (1,3))
    assert primes_only<0
    return dict(trapezoid_rows=trial,fixed_mark=net,angular_max_gap=max_overestimate,
                first_row_primes_only=primes_only)


def finite_cases():
    # A small direct count of the rank partition on every tested even total.
    top=1024
    factors=[[] for _ in range(top+1)]
    for p in range(2,top+1):
        if factors[p]: continue
        for d in range(p,top+1,p):
            factors[d].append(p)
    import math
    sets=0
    for N in range(80,top+1,2):
        for cutoff,requested in [(3,{1,3}),(5,{2,4}),(7,{2})]:
            def good(n):
                return math.prod(factors[n])==n and min(factors[n])>=cutoff
            left={m for m in range(2,N-1) if good(m) and len(factors[m])<=2}
            raw={m for m in left if good(N-m)}
            keep={m for m in raw if len(factors[N-m]) in requested}
            bad={N-v for v in range(2,N-1) if good(v) and len(factors[v]) not in requested
                 and min(factors[N-v])>=cutoff}
            assert len(keep)>=len(raw)-len(bad)
            # For each chosen marker the (n/r) count must agree, even if
            # multiple admissible markers can occur in the same n.
            for r in [3,5,7,11]:
                if N%r==0: continue
                xx={m for m in keep if (N-m)%r==0}
                yy={m for m in left if r>=cutoff and (N-m)%r==0
                    and (N-m)//r>=2 and gcd(r,(N-m)//r)==1 and good((N-m)//r)
                    and 1+len(factors[(N-m)//r]) in requested}
                if 1 in requested and N-r in left and r>=cutoff:
                    yy.add(N-r)
                assert xx==yy
            sets+=1
    # If only the full set were tested, an exceptional r could escape.
    weights=(1,1,1,1)
    counts=(0,10,10,10)
    deficits=[sum((3*w-c)*i for i,w,c in zip(mask,weights,counts))
              for mask in product((0,1),repeat=len(weights))]
    assert deficits[-1]<0<max(deficits)
    return dict(total_partitions=sets,missed_deficit=max(deficits))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions must be enabled')
    print(json.dumps(dict(analytic_diagnostic=check_rows(),finite=finite_cases()),indent=2))
