"""Integer certificates for arbitrary-jet and midpoint model (no actual primes as supports)."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import isqrt,lcm
def root(a,k):
    lo,hi=0,1<<((a.bit_length()+k-1)//k)
    while lo+1<hi:
        m=(lo+hi)//2
        if m**k<=a:lo=m
        else:hi=m
    return hi if hi**k<=a else lo
def B(j):
    return tuple([i for i in range(1<<j) if i.bit_count()%2==k] for k in (0,1))
P=1000000007; J=3; W=12; K=W*(P//((4**J)*W)); H=K//4; t=H
assert all(P%j for j in range(2,isqrt(P)+1))
L=P**4; M=2**(J-1)*H; N=2+4*((3*L-1)*P+t)
Q=root(N,6); D=root(N**11,24); Hmax=(2**J-1)*K+H
assert Q**6<=N<(Q+1)**6 and D**24<=N**11<(D+1)**24
assert K%W==0 and P>Q and H>=3 and 2*Hmax<P and 2*H<K
assert 4*P*Q<=3*D and 4*P<D and D+1<P*L and 2*Q*Q<D
assert 100*(1+4*L*P)>30*N and 100*(1+4*((2*L-1)*P+Hmax))<70*N
E=4*F(M*M*Q**4,D)+24*F(M*M,P)*(1+(P*L).bit_length())+4*F(M*M*(D+1),P**2)
center=F(L*M*M,P); plus=L*(H-1)
assert E<center/4 and E<F(plus,4)-center/4
print('finite large certificate P,J,W,K,H,N:',P,J,W,K,H,N)
print('full model target pair counts:',plus,0)
print('full signed minor/N >= (plus), <= (minus), E/N <=:',float((plus-center-E)/N),float((-center+E)/N),float(E/N))
print('positive band Re signed minor/N >= (plus), <= (minus):',float((F(plus-center,4)-E)/N),float((-center/4+E)/N))
bplus,bminus=B(3)
assert bplus==[0,3,5,6] and bminus==[1,2,4,7]
assert [sum(n**k for n in bplus) for k in range(4)]==[4,14,70,368]
assert [sum(n**k for n in bminus) for k in range(4)]==[4,14,70,416]
print('small J=3 factor raw moments:',[4,14,70,368],[4,14,70,416])
# Small exact periodic embedding, J=3, K=W=12, p=191, L=3. C={0,2,3}.
p,k,h,l=191,12,3,3
n0=2+4*((3*l-1)*p+h)
S=[[1+4*((l+j)*p+c+k*b) for j,c,b in product(range(l),[0,2,3],B0)] for B0 in (bplus,bminus)]
for a in S:assert len(a)==len(set(a))==36
for q in [1,2,3,4,6,12]:
    for moment in range(J):
        assert [sum(n**moment for n in S[0] if n%q==r) for r in range(q)]==[sum(n**moment for n in S[1] if n%q==r) for r in range(q)]
cs=[];ms=[]
for a in S:
    c=Counter();m=Counter()
    for u,v in product(a,a):
        c[u-v]+=1
        m[u-v]+=u+v-n0
    cs.append(c);ms.append(m)
assert cs[0]==cs[1] and ms[0]!=ms[1]
d=next(t for t in sorted(cs[0]) if t>=0 and ms[0][t]!=ms[1][t])
print('small full-embedding head mass and target counts:',len(S[0]),n0,[sum(u+v==n0 for u,v in product(a,a)) for a in S])
print('explicit differing conditional midpoint moment, d,c_d,m_+(d),m_-(d):',d,cs[0][d],ms[0][d],ms[1][d])
# Integer Laurent polynomial coefficients for an example with a real-axis Fourier zero.
# F=(1+z)(1+2z), at z=-1; N=1.
# Verify M=(8+4cos a)|1+z|², C=(5+4cos a)|1+z|²; M/C=4 at a=pi.
a=[1,3,2]; c=Counter(); m=Counter()
for u,v in product(range(3),repeat=2):
    c[u-v]+=a[u]*a[v];m[u-v]+=(u+v-1)*a[u]*a[v]
def conv(a,b):
    ans=Counter()
    for u,v in product(a,b):ans[u+v]+=a[u]*b[v]
    return ans
factor={0:2,1:1,-1:1}
assert c==conv(factor,{0:5,1:2,-1:2}) and m==conv(factor,{0:8,1:2,-1:2})
print('real-zero example exact: C,M both vanish alpha=pi; removable centered-phase derivative 4.')
print('all tests passed. Decimal bounds shown for orientation; internal bounds are exact rational numbers.')
