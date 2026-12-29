"""Independent finite checks. Fourier comparisons have a rounding tolerance.
The real-valued reference calculation is separate from the integer certificate.
"""
from collections import Counter
from array import array
from itertools import combinations, product
from pathlib import Path
from math import gcd, pi, log, prod, isclose
from cmath import exp
import json
import runpy


def rosser(primes, level, upper):
    terms = []
    for k in range(len(primes)+1):
        for ps in combinations(sorted(primes, reverse=True), k):
            if all(prod(ps[:i])*p**3 < level for i,p in enumerate(ps)
                   if i%2 == (0 if upper else 1)):
                assert prod(ps) <= level
                assert all(prod(ps[:i])*p**2 < level for i,p in enumerate(ps))
                terms.append((prod(ps),(-1)**k))
    return terms


def pointwise():
    small, large = (3,5,7), (11,13,17,19,23)
    ns = 0
    for es,dl in product((53,137,504,1001,100000),(530,1701,8500,16000,130000,9000000)):
        weights=[rosser(group,level,sign) for group,level in [(small,es),(large,dl)]
                 for sign in [False,True]]
        for mask in product((0,1),repeat=8):
            n=prod(p for p,i in zip(small+large,mask) if i)
            sm,sp,bm,bp=[sum(c for d,c in w if n%d==0) for w in weights]
            assert sm<=int(not any(mask[:3]))<=sp
            assert bm<=int(not any(mask[3:]))<=bp
            assert sm*bp+sp*bm-sp*bp<=int(n==1)<=sp*bp
            ns+=1
    counterexample = {}
    for cutoff in ['exact','cell_left']:
        count=sum(35%p==0 and all(35%r for r in (2,3,5,7)
                                  if r < (p if cutoff=='exact' else 5))
                  for p in (5,7))
        counterexample[cutoff]=count
    assert counterexample=={'exact':1,'cell_left':2}
    return dict(gluing_cases=ns,least_prime_35=counterexample)


def energy_and_fourier():
    n2=n3=0
    for q in range(2,49):
        units=[a for a in range(q) if gcd(a,q)==1]
        residues=[pow(a,-1,q) for a in units]
        roots=[exp(2j*pi*t/q) for t in range(q)]
        I=[a for a in range(3,14) if gcd(a,q)==1]
        J=[a for a in range(7,19) if gcd(a,q)==1]
        R=[pow(a,-1,q) for a in I]
        T=[pow(b,-1,q) for b in J]
        energies=[]
        for A,U in [(I,R),(J,T)]:
            E=sum(v*v for v in Counter((a+b)%q for a,b in product(U,repeat=2)).values())
            via_d=sum(((a+b)*c*d-(c+d)*a*b)%q==0 for a,b,c,d in product(A,repeat=4))
            fourth=sum(abs(sum(roots[(h*t)%q] for t in U))**4 for h in range(q))
            assert E==via_d and isclose(fourth,q*E,rel_tol=1e-10)
            energies.append(E)
        weights=[(r,t,(1j**i)*((-1)**j)) for i,r in enumerate(R) for j,t in enumerate(T)]
        K=range(8,8+q+q//2+1)
        coeff=[sum(roots[(-h*c)%q] for c in K)/q for h in range(q)]
        totalw=sum(w for _,_,w in weights)
        for u in units:
            naive=sum(w*(sum((c-u*r*t)%q==0 for c in K)
                         -sum(gcd(c,q)==1 for c in K)/len(units)) for r,t,w in weights)
            fourier=0
            for h in range(1,q):
                s=sum(w*roots[(h*u*r*t)%q] for r,t,w in weights)
                main=totalw*sum(roots[(h*t)%q] for t in residues)/len(units)
                fourier+=coeff[h]*(s-main)
                assert abs(s)**8 <= (len(I)*len(J))**4*q*gcd(h,q)*prod(energies)*(1+1e-10)
                n2+=1
            assert abs(naive-fourier)<1e-8
            n3+=1
    return dict(bilinear_cases=n2,interval_cases=n3,max_modulus=48)


def reference():
    # Trapezoids with interpolation, continuous mid-cell values and exact log widths.
    n=50000
    f=array('d',[0])*(5*n+1)
    F=array('d',[2])*(5*n+1)
    for j in range(2*n,5*n):
        i=j-n
        f[j+1]=f[j]+.5*(F[i]/i+F[i+1]/(i+1))
        if j>=3*n:
            F[j+1]=F[j]+.5*(f[i]/i+f[i+1]/(i+1))
    def at(arr,s):
        x=n*s
        j=int(x)
        return arr[j]+(x-j)*(arr[j+1]-arr[j])
    cap=at(F,.5555/.1112)/.5555
    lower=at(f,.5555/.1112)/.5555
    for i in range(111200,250000,2):
        a,b=i/1e6,(i+2)/1e6
        m=.5*(a+b)
        h=min(.5+.5*a-.00003,.890575-1.5*b) if i<224000 else (.555 if i<249980 else .4999)
        t=h-b
        lower-=at(F,max(3,t/m))*log(b/a)/t
        if i<197900:
            cap-=at(f,t/m)*log(b/a)/t
    third=0.
    for i in range(n):
        z=.25+(i+.5)/(12*n)
        third+=log((1-2*z)/z)/(z*(1-z))/(12*n)
    u=.2715
    return dict(angular_cap_upper=cap,raw_rough_lower=lower,mu3_upper=third,
                U2715=lower-cap*(third+log(3*u/(1-u))))


def check():
    data=runpy.run_path(str(Path(__file__).with_name('certify.py')))['proof']()
    bounds={k:float(data[k]) for k in ('angular_cap_upper','raw_rough_lower','mu3_upper')}
    bounds['U2715']=float(data['supply']['271500']['lower'])
    approx=reference()
    for k in bounds:
        gap=(approx[k]-bounds[k])*(1 if k in ('raw_rough_lower','U2715') else -1)
        assert 0 < gap < .001, (k,approx[k],bounds[k])
    return dict(pointwise=pointwise(),harmonic=energy_and_fourier(),
                diagnostic_only=approx,integer_certificate_verified=True)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions must be enabled')
    print(json.dumps(check(),indent=2))
