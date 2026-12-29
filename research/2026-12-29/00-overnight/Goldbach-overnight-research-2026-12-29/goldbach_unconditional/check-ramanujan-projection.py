"""Exact Gram and rational least-squares constant. 55-digit certified Decimal logs."""
from fractions import Fraction as F
from decimal import Decimal,getcontext
from math import isqrt,gcd,lcm,ceil
getcontext().prec=55
SC=10**24
def mu(n):
    k=2; s=1
    while k*k<=n:
        if n%k==0:
            s=-s;n//=k
            if n%k==0:return 0
        k+=1
    return -s if n>1 else s
def root(n,k):
    q=1
    while (q+1)**k<=n:q+=1
    return q
def solve(a,b):
    n=len(b);m=[list(map(F,row))+[F(v)] for row,v in zip(a,b)]
    for i in range(n):
        assert m[i][i]>0
        for j in range(i+1,n):
            h=m[j][i]/m[i][i]
            if h:
                for k in range(i,n+1):m[j][k]-=h*m[i][k]
    x=[F(0)]*n
    for i in reversed(range(n)):x[i]=(m[i][-1]-sum(m[i][j]*x[j] for j in range(i+1,n)))/m[i][i]
    assert all(sum(a[i][j]*x[j] for j in range(n))==b[i] for i in range(n))
    return x
def calc(N,exps,checkdirect=False):
    flag=bytearray([1])*(N+1);flag[:2]=bytes([0,0])
    for p in range(2,isqrt(N)+1):
        if flag[p]:flag[p*p::p]=bytes((N-p*p)//p+1)
    ps=[p for p in range(N//2+1,N+1) if flag[p]]
    X=N-N//2; ol=(N+1)//2-(N//2+1)//2
    # Decimal.ln correctly rounded HALF_EVEN; logs < 20 here. Tightening to SC=1e24
    # with a full extra fixed-point unit at each end covers the 55-digit rounding.
    v=[int(Decimal(p).ln()*SC) for p in ps]
    tlo=F(sum(x-1 for x in v),SC);thi=F(sum(x+2 for x in v),SC)
    dlo=F(sum((x-1)**2 for x in v),SC**2);dhi=F(sum((x+2)**2 for x in v),SC**2)
    def cnt(d):return (N//d+1)//2-((N//2)//d+1)//2
    assert cnt(1)==ol
    for exp in exps:
        Q=root(N,exp)
        qs=list(range(1,Q+1,2))
        dd={q:[(d,d*mu(q//d)) for d in range(1,q+1) if q%d==0 and mu(q//d)] for q in qs}
        def g(q,r):return sum(k*l*cnt(lcm(d,e)) for d,k in dd[q] for e,l in dd[r])
        A=[[g(q,r) for r in qs] for q in qs]
        u=[mu(q) for q in qs];x=solve(A,u); C=sum(i*j for i,j in zip(u,x))
        if checkdirect:
            c=lambda q,n:sum(k for d,k in dd[q] if n%d==0)
            assert all(A[i][j]==sum(c(q,n)*c(r,n) for n in range(N//2+1,N+1) if n%2) for i,q in enumerate(qs) for j,r in enumerate(qs))
            assert all(c(q,p)==mu(q) for p in ps for q in qs)
        low=dlo-thi**2*C;high=dhi-tlo**2*C
        assert 0<low<=high<dhi
        lo=low/dhi; hi=high/dlo
        assert hi-lo<F(1,10**16)
        # Outward six decimal endpoints of exact interval, not heuristic float ratios.
        print('N,Q,theta,prime_count,odd_basis_dim,actual_residual_energy_fraction,limiting_fraction',
              N,Q,'1/'+str(exp),len(ps),len(qs),f'[{(lo*1000000).__floor__()/1000000:.6f},{ceil(hi*1000000)/1000000:.6f}]',f'{1-1/exp:.6f}')
calc(1000,[3],True)
calc(2**14,[6,3])
calc(2**18,[6,3])
calc(2**20,[6,3])
print('Exact finite optimal solution (all odd denominators), rigorous interval bounds on actual log-prime data.')
