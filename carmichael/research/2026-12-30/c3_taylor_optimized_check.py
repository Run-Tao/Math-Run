#!/usr/bin/env python3
from math import comb
from fractions import Fraction as F
D,num,den=10000,121,50
# Independent dynamic weighted count, then selected Hilbert counts.
H=[0]*(den*D+1)
for i in range(len(H)):
    H[i]=comb(i//den+3,3)+(H[i-num] if i>=num else 0)
I=H[den*D-num-den]
Filt=sum(H[den*(D-3*j)]-(H[den*(D-3*j)-(num-2*den)] if den*(D-3*j)>=num-2*den else 0)
         for j in range(1,D//3+1))
N=comb(D+3,3); S=3*comb(D+3,4); J=0
for j in range(1,den*D//num+1):
    r=(den*D-num*j)//den; n=comb(r+2,2)
    N+=n; S+=2*comb(r+2,3); J+=j*n
lo,hi=0,2*D
while lo<hi:
    m=(lo+hi)//2
    if comb(m+3,3)>=N:hi=m
    else:lo=m+1
m=lo; B=3*comb(m+2,4)+(N-comb(m+2,3))*m
V=B-S-2*J; E=I+Filt
assert (N,S,J,B,V,I,Filt,E)==(235633073274,1595006314329272,71175977886796,1983121317270978,245763047168114,172128088410886,24141649909225,196269738320111)
print('N,S,J,B,V,index,filtration,E',N,S,J,B,V,I,Filt,E)
u,v=F(271,250),F(917,1000); Delta=F(503,1000)
data=[('d10000',V,S,J,E,u,F(9619053187650850,19112134797518743),F(5649384498922271,12500)),
      ('plane',92,486,33,54,v,F(53800,77689),F(14722433,200000)),
      ('quad1',89225,746410,27270,109428,v,F(13754500,26038337),F(657216489,50000)),
      ('quad2',193109,811070,53720,109428,v,F(61127600,65090791),F(28386932127,100000))]
for label,V,S,J,E,w,target,expected in data:
    threshold=F(4*V-3*J)/(V-2*E+w*S-(4-3*w)*J)
    margin=(4-Delta)*V+2*Delta*E-w*Delta*S-(3-(4-3*w)*Delta)*J
    assert threshold==target and margin==expected and margin>0
    print(label,threshold,'margin',margin)
assert 54*5-440*v*Delta==F(1676239,25000)
assert F(503,1000)<data[0][-2]<min(F(6750,10087),*(x[-2] for x in data[1:]))
print('constant plane',F(6750,10087),'margin',F(1676239,25000))
print('PASS exact D10000 certificate')

