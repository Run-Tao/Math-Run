"""Exact certificates for diagonal Farey Gram; separate numerical tests for general intervals."""
from fractions import Fraction as F
from decimal import Decimal,getcontext
from math import isqrt,gcd,lcm
getcontext().prec=55
S=10**24
def mu(n):
    s=1; k=2
    while k*k<=n:
        if n%k==0:
            s=-s; n//=k
            if n%k==0:return 0
        k+=1
    return -s if n>1 else s
def phi(q):return sum(gcd(a,q)==1 for a in range(q))
def root(n,k):
    q=1
    while (q+1)**k<=n:q+=1
    return q
def data(N,Q):
    f=bytearray([1])*(N+1);f[:2]=bytes(2)
    for p in range(2,isqrt(N)+1):
        if f[p]:f[p*p::p]=bytes((N-p*p)//p+1)
    ps=[p for p in range(N//2+1,N+1) if f[p]]
    assert min(ps)>Q
    # Decimal.ln correctly rounded at 55 significant digits; p<10^7 here.
    # One extra fixed-point unit at each end is conservative.
    lv=[int(Decimal(p).ln()*S) for p in ps]
    t0=F(sum(lv)-len(ps),S);t1=F(sum(lv)+2*len(ps),S)
    d0=F(sum((v-1)**2 for v in lv),S*S)
    d1=F(sum((v+2)**2 for v in lv),S*S)
    J={}
    for r in range(1,Q+1):
        a=[0]*r;c=[0]*r
        for p,w in zip(ps,lv):a[p%r]+=w;c[p%r]+=1
        J[r]=(F(sum((w-n)**2 for w,n in zip(a,c)),S*S),F(sum((w+2*n)**2 for w,n in zip(a,c)),S*S))
    b0=b1=F(0)
    for q in range(1,Q+1):
        for d in range(1,q+1):
            if q%d:continue
            c=d*mu(q//d);lo,hi=J[d]
            b0+=c*(lo if c>=0 else hi);b1+=c*(hi if c>=0 else lo)
    H=sum((F(mu(q)**2,phi(q)) for q in range(1,Q+1)),F(0))
    # Orthogonality says this centered sample energy is nonnegative.
    E0=b0-t1*t1*H;E1=b1-t0*t0*H
    assert E0>0 and E1>=E0 and b1>=b0
    return d0,d1,b0,b1,E0,E1,ps
def disp(a,b):
    lo=(a*10**7).__floor__();hi=(b*10**7).__ceil__()
    return f'[{lo/10**7:.7f},{hi/10**7:.7f}]'
def exact(Q,k):
    cm=lcm(*range(1,Q+1)); N=2*cm*((Q**k+2*cm-1)//(2*cm)); X=N-N//2
    assert root(N,k)==Q and X%cm==0
    d0,d1,b0,b1,E0,E1,ps=data(N,Q)
    # Exact G=XI, since each nonzero rational difference's denominator divides X.
    lo=(d0-b1/X)/d1;hi=(d1-b0/X)/d0
    assert 0<lo<=hi<1 and hi-lo<F(1,10**12)
    print('EXACT N,Q,exponent,dim,primes:',N,Q,k,sum(phi(q) for q in range(1,Q+1)),len(ps),
          'residual ratio',disp(lo,hi),'extra nonprincipal ratio',disp(E0/X/d1,E1/X/d0))
for q,k in [(3,3),(4,3),(6,3),(5,6),(6,6),(8,6),(9,6)]:exact(q,k)
def numerical(N,Q,direct=False):
    import numpy as np
    X=N-N//2; L=N//2+1
    d0,d1,b0,b1,E0,E1,ps=data(N,Q)
    p=np.array(ps,dtype=np.int64);lv=np.log(p.astype(float))
    fs=[];b=[];main=[];T=lv.sum()
    for q in range(1,Q+1):
        R=np.bincount(p%q,weights=lv,minlength=q)
        for a in range(q):
            if gcd(a,q)==1:
                fs.append(a/q);b.append(np.exp(-2j*np.pi*a*np.arange(q)/q)@R);main.append(T*mu(q)/phi(q))
    fs=np.array(fs);b=np.array(b);main=np.array(main)
    delta=fs[None,:]-fs[:,None];mask=delta!=0;G=np.eye(len(fs),dtype=complex)*X
    z=delta[mask];G[mask]=np.exp(1j*np.pi*z*(2*L+X-1))*np.sin(np.pi*X*z)/np.sin(np.pi*z)
    D=float(lv@lv); B=float(np.vdot(b,b).real)
    assert abs(B-float(b0))<1e-9*B
    assert abs(np.linalg.norm(b-main)**2-float(E0))<1e-7*max(float(E0),1)
    assert abs(np.vdot(main,b-main))<1e-10*B
    eig=np.linalg.eigvalsh(G);assert eig[0]>0
    c=np.linalg.solve(G,b);val=D-np.vdot(b,c).real
    assert 0<val<D and np.linalg.norm(G@c-b)/np.linalg.norm(b)<1e-9
    if direct:
        A=np.exp(2j*np.pi*np.arange(L,N+1)[:,None]*fs[None,:]);v=np.zeros(X);v[p-L]=lv
        c2=np.linalg.lstsq(A,v,rcond=None)[0]
        assert abs(np.linalg.norm(v-A@c2)**2-val)<1e-8*D
        assert np.linalg.norm(A.conj().T@A-G)<1e-8*np.linalg.norm(G)
    print('FLOAT N,Q,dim:',N,Q,len(fs),'residual ratio',f'{val/D:.9f}',
          'extra nonprincipal sample ratio',f'{float(E0)/X/D:.9f}',
          'Gram eigen/X range',f'{eig[0]/X:.6f}',f'{eig[-1]/X:.6f}')
numerical(1001,10,True)
numerical(16384,25)
numerical(125000,35)
print('EXACT intervals use integer residue weights and correctly rounded log p; FLOAT outputs are not certified intervals.')
