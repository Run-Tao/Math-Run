"""Independent finite checks for induced Gauss sums and true-Lambda quadratic expansion.
Floating point complex checks only; asymptotic inequalities are proved separately."""
import math, cmath, itertools, json
from functools import lru_cache
def unit(q): return [a for a in range(q) if math.gcd(a,q)==1]
def divs(n): return [d for d in range(1,n+1) if n%d==0]
def e(a,q): return cmath.exp(2j*math.pi*(a%q)/q)
def factors(n):
    p=2
    while p<=n:
        if n%p==0:
            k=0
            while n%p==0: n//=p;k+=1
            yield p,k
        p+=1
def mu(n): 
    fs=list(factors(n))
    return 0 if any(k>1 for p,k in fs) else (-1)**len(fs)
def cyclic_log(q):
    us=unit(q)
    for a in us:
        v=1; D={}
        for k in range(len(us)):
            D[v%q]=k;v=v*a%q
        if len(D)==len(us): return len(us),D
    raise ValueError(q)
def char_exponents(q):
    data=[]
    for p,k in factors(q):
        r=p**k
        if p==2 and k>=3:
            sl={}; gl={}
            for j in range(2**(k-2)):
                for b in range(2):
                    a=(-1)**b*pow(5,j,r)%r
                    sl[a]=b;gl[a]=j
            data += [(r,2,sl),(r,2**(k-2),gl)]
        else:
            m,D=cyclic_log(r);data.append((r,m,D))
    M=math.lcm(1,*(m for r,m,D in data))
    us=unit(q)
    for v in itertools.product(*(range(m) for r,m,D in data)):
        A={a:sum(j*D[a%r]*(M//m) for j,(r,m,D) in zip(v,data))%M for a in us}
        key=tuple(A[a] for a in us)
        for t in divs(q):
            lookup={};ok=True
            for a,x in A.items():
                if a%t in lookup and lookup[a%t]!=x:ok=False;break
                lookup[a%t]=x
            if ok:
                yield (key,t, [e(A[a],M) if a in A else 0 for a in range(q)], [e(lookup[a],M) if a in lookup else 0 for a in range(t)], M)
                break
def make_lambda(N):
    A=[0.0]*(N+1)
    prime=[True]*(N+1);prime[0]=prime[1]=False
    for p in range(2,N+1):
        if prime[p]:
            for n in range(p*p,N+1,p): prime[n]=False
            v=p
            while v<=N:
                A[v]=math.log(p);v*=p
    assert A[6]==A[12]==0 and A[4]==math.log(2) and A[9]==math.log(3)
    return A
def gauss(A,h): return sum(v*e(h*a,len(A)) for a,v in enumerate(A))
def check():
    maxerr=0.; checks=0; quad_rel=0.
    for q in range(1,65):
        chars=list(char_exponents(q)); us=unit(q); assert len(chars)==len(us)
        for _,t,A,P,M in chars:
            tau0=gauss(P,1)
            for h in range(q):
                want=gauss(A,h)
                got=tau0*sum(mu(d)*P[d%t]*(q//(d*t))*P[(h//(q//(d*t)))%t].conjugate()
                            for d in divs(q) if math.gcd(d,t)==1 and h%(q//(d*t))==0)
                maxerr=max(maxerr,abs(want-got)); checks+=1
        if q<=28:
            lam=make_lambda(300);beta=0.017
            av=[sum(lam[n]*cmath.exp(1j*beta*n)*e(a*n,q) for n in range(1,len(lam)) if math.gcd(n,q)==1) for a in us]
            mean=sum(av)/len(us); D=[a-mean for a in av]
            coeff={}
            for k,t,A,P,M in chars:
                coeff[k]=0 if t==1 else gauss([a.conjugate() for a in A],1)*sum(lam[n]*cmath.exp(1j*beta*n)*A[n%q] for n in range(1,len(lam)))
            for N in range(q):
                explicit=sum(d*d*e(-N*a,q) for a,d in zip(us,D))
                other=0j
                for k,t,A,P,M in chars:
                    b=sum(v*coeff[tuple((u-w)%M for u,w in zip(k,k1))] for k1,v in coeff.items())
                    other+=gauss(A,-N)*b/len(us)**2
                quad_rel=max(quad_rel,abs(explicit-other)/max(1.,sum(abs(d)**2 for d in D)))
    assert maxerr<1e-9 and quad_rel<1e-10
    print(json.dumps({'largest_q':64,'gauss_formula_checks':checks,'max_gauss_absolute_error':maxerr,'largest_quadratic_q':28,'lambda_input_up_to':300,'max_quadratic_error_relative_to_energy':quad_rel,'validation':'double precision cross-check; not interval certification'},indent=2))
if __name__=='__main__':check()

