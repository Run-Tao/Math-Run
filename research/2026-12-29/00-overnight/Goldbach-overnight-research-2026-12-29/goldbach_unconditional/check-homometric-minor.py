"""Exact finite model, no prime/zero claim. Pure integer certificates."""
from fractions import Fraction as F
from math import isqrt
from collections import Counter
def root(a,k):
    lo,hi=0,1<<(1+(a.bit_length()-1)//k)
    while lo+1<hi:
        mid=(lo+hi)//2
        if mid**k<=a:lo=mid
        else:hi=mid
    return hi if hi**k<=a else lo
P=1000000007
assert all(P%j for j in range(2,isqrt(P)+1))
K=P//20; H=K//4; M=3*H; L=P**4; t=2*K+H
N=2+4*((3*L-1)*P+t)
Q=root(N,6); D=root(N**11,24)
assert Q**6<=N<(Q+1)**6 and D**24<=N**11<(D+1)**24
assert P>Q and H>=3 and 2*(4*K+H)<P and 2*H<K
assert 4*P*Q<=3*D and 4*P<D and D+1<P*L and 2*Q*Q<D
assert 100*(1+4*L*P)>30*N and 100*(1+4*((2*L-1)*P+4*K+H))<70*N
E=4*F(M*M*Q**4,D) + 24*F(M*M,P)*(1+(P*L).bit_length()) + 4*F(M*M*(D+1),P**2)
center=F(L*M*M,P); plus=L*(H-1)
assert E<center/4 and E<F(plus,4)-center/4
print("P,K,H,L,N,Q,D:",P,K,H,L,N,Q,D)
print("ordered model target counts:",plus,0)
print("full major baseline/N:",float(center/N),"rigorous common error/N <=",float(E/N))
print("global plus minor/N >=",float((plus-center-E)/N),"global minus minor/N <=",float((-center+E)/N))
print("single positive high-band real plus/N >=",float((F(plus,4)-center/4-E)/N),
      "single positive high-band real minus/N <=",float((-center/4+E)/N))
C={0,2,3}; A=[sorted({a+8*b for a in C for b in B}) for B in ((0,1,4),(0,3,4))]
AC=[Counter(x-y for x in aa for y in aa) for aa in A]; R=[sum(x+y==19 for x in aa for y in aa) for aa in A]
assert AC[0]==AC[1] and R==[2,0]
print("small motifs identical signed autocorrelations, target=19:",A,R)
print("All decisions rational/integer; decimals for display only.")
