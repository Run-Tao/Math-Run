from math import comb
from fractions import Fraction as F
E3=sum(comb(200-3*r+3,3) for r in range(1,200//3+1))
E2=sum(comb(10-3*r+2,2) for r in range(1,10//3+1))
Eq=sum((100-3*r+1)**2 for r in range(1,100//3+1))
assert (E3,E2,Eq)==(22441650,54,109428)
print('E3,E2,Eq',E3,E2,Eq)
u,v0=F(271,250),F(229,250)
v=F(917,1000)
cases=[
('d200',38715994,258845870,10933840,E3,u,u,F(3051561400,6860540427),F(7296964,75)),
('plane10',92,486,33,E2,u,u,F(33625,63853),F(47213,1125)),
('q100_degree1',89225,746410,27270,Eq,v0,v,F(3438625,6926007),F(6412553,225)),
('q100_degree2',193109,811070,53720,Eq,v0,v,F(3820475,4482457),F(21912227,75))]
D=F(4,9)
for label,V,S,J,E,w0,w,thr,claimed_margin in cases:
    found=F(4*V-3*J)/(V-2*E+w0*S)
    assert found==thr
    margin=(4-D)*V+2*D*E-w*D*S-3*J
    assert margin==claimed_margin and margin>0
    print(label,found,'margin at 4/9',margin)
const_margin=54*5-440*u*D
assert const_margin==F(13054,225)
assert F(271,250)+F(917,1000)>2
assert 3*313**2-542**2==143
print('constant plane',const_margin)
print('PASS all finite gains, thresholds, strict margins')

