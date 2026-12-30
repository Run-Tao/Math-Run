#!/usr/bin/env python3
"""Independent finite counts for two-stage divisor-cell subdivision.
No analytic/geometric input is tested here."""
from fractions import Fraction as F
from math import comb

def C(n,k):
    return comb(n,k) if n>=k>=0 else 0

def degree_hist(dim,cutoff,relation_degree=None):
    return [C(i+dim-1,dim-1) - (
        C(i-relation_degree+dim-1,dim-1)
        if relation_degree is not None else 0)
        for i in range(cutoff+1)]

def selected(m,D,relation=None,section=None):
    counts=[]
    for j in range(2*D//5+1):
        r=D-(5*j+1)//2
        # Pure columns in m variables; positive Y powers use the
        # (m-1)-variable section. No reduction modulo the modulus.
        h=degree_hist(m if j==0 else m-1,r,
                      relation if j==0 else section)
        counts.append((sum(h),sum(i*c for i,c in enumerate(h))))
    N=sum(n for n,_ in counts)
    S=sum(s for _,s in counts)
    J=sum(j*n for j,(n,_) in enumerate(counts))
    left=N
    B=0
    i=0
    while left:
        count=C(i+m-1,m-1)-(C(i-relation+m-1,m-1) if relation is not None else 0)
        take=min(left,count)
        B+=i*take
        left-=take
        i+=1
    return N,S,J,B,B-S-2*J

cases=[
 ('d200',3,200,None,None,(1906981,258845870,10933840,319429544,38715994),F(6,5)),
 ('plane10',2,10,None,None,(84,486,33,644,92),F(6,5)),
 ('q100_degree1',3,100,2,1,(12181,746410,27270,890175,89225),F(4,5)),
 ('q100_degree2',3,100,2,2,(14121,811070,53720,1111619,193109),F(4,5)),
 ('d1000',3,1000,None,None,None,F(6,5))
]
threshold={}
for label,m,D,q,section,expected,w in cases:
    vals=selected(m,D,q,section)
    if expected is not None:
        assert vals==expected,(label,vals,expected)
    N,S,J,B,V=vals
    if label=='d1000':
        assert (V,S,J)==(24122586829,159017809350,6700013200)
    threshold[label]=F(4*V-3*J)/(V+w*S)
    print(label,vals,'threshold',threshold[label])
# Constant-s plane cubic replacement determinant: monomial forms of
# total degree <=10 in two variables; exponent is floor(i/3) or
# equivalent degree-block count for one monic leading cubic monomial.
# Sum lengths of degrees <=10-3r for r>=1.
Vplane=sum(C(10-3*r+2,2) for r in range(1,10//3+1))
Splane=sum(i*(i+1) for i in range(11))
assert (Vplane,Splane)==(54,440)
threshold['constant_plane']=F(5*Vplane)/(F(6,5)*Splane)
assert threshold=={
 'd200':F(61031228,174665519),
 'plane10':F(1345,3376),
 'q100_degree1':F(275090,686353),
 'q100_degree2':F(611276,841965),
 'd1000':F(76390307716,214943958049),
 'constant_plane':F(45,88)}
assert threshold['d200']<threshold['d1000']<min(
 threshold[x] for x in ['plane10','q100_degree1','q100_degree2','constant_plane'])
print('constant_plane',Vplane,Splane,'threshold',threshold['constant_plane'])
print('PASS all exact counts and threshold orderings')

