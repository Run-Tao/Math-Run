#!/usr/bin/env python3
from math import comb
from fractions import Fraction as F
D,num,den=10000,243,100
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
assert (N,S,J,B,V,I,Filt,E)==(235349457180,1593588154984270,70591231597393,1979939202603655,245168584424599,171419008738385,24614464210692,196033472949077)
print('N,S,J,B,V,index,filtration,E',N,S,J,B,V,I,Filt,E)
u,v=F(271,250),F(917,1000); Delta=F(518,1000)
for label,Vj,Sj,Jj,Ej,expected in [
  ('d200',38715994,258845870,10933840,31064121,F(3814451750,7564723303)),
  ('d1000',24122586829,159017809350,6700013200,19438825050,F(19097576929000,37066150958159)),
  ('d10000',V,S,J,E,F(38445032145310850,74211050199481351))]:
    threshold=F(4*Vj-3*Jj)/(Vj-2*Ej+u*Sj-(F(4,3)-u)*(Vj+2*Jj))
    assert threshold==expected
    print(label,threshold)
bind=F(38445032145310850,74211050199481351)
assert F(518,1000)<bind<F(52,100)
margin=(4-Delta)*V+2*Delta*E-u*Delta*S-3*J+(F(4,3)-u)*Delta*(B-S)
assert margin==F(1854070989755091,25000)>0
print('d10000 analytic margin',margin)
for label,V,S,J,E,threshold_expected,margin_expected in [
 ('plane',92,486,33,54,F(53800,77689),F(6778549,100000)),
 ('quad1',89225,746410,27270,109428,F(13754500,26038337),F(133320717,25000)),
 ('quad2',193109,811070,53720,109428,F(61127600,65090791),F(13705285131,50000))]:
    threshold=F(4*V-3*J)/(V-2*E+v*S-(4-3*v)*J)
    margin=(4-Delta)*V+2*Delta*E-v*Delta*S-(3-(4-3*v)*Delta)*J
    assert threshold==threshold_expected>bind
    assert margin==margin_expected>0
    print(label,threshold,'Taylor margin',margin)
assert 54*5-440*v*Delta==F(762467,12500)
assert bind<F(6750,10087)
print('constant plane margin',F(762467,12500))
print('PASS exact analytic archimedean exponent arithmetic')

