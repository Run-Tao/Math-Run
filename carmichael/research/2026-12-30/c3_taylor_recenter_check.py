#!/usr/bin/env python3
from fractions import Fraction as F
u,v0=F(271,250),F(229,250)
v=F(917,1000)
cases=[
 ('d200',38715994,258845870,10933840,31064121,u,u,F(3051561400,6224954069)),
 ('d1000',24122586829,159017809350,6700013200,19438825050,u,u,F(190975769290,381521580477)),
 ('plane10',92,486,33,54,u,u,F(13450,24307)),
 ('quad1_first',89225,746410,27270,109428,v0,u,F(1375450,2668413)),
 ('quad2_first',193109,811070,53720,109428,v0,u,F(3820475,4231316)),
 ('quad1_second',89225,746410,27270,109428,v0,v0,F(6877250,12998463)),
 ('quad2_second',193109,811070,53720,109428,v0,v0,F(3820475,4062098))
]
for label,V,S,J,E,w,sh,threshold in cases:
    calc=F(4*V-3*J)/(V-2*E+w*S-(4-3*sh)*J)
    assert calc==threshold
    print(label,calc)
bind=cases[1][-1]
assert F(5001,10000)<bind<min(x[-1] for x in cases[2:])
assert bind<F(3375,5962)
# Worst beta=2Delta/9: 2wDelta + 3zeta=(14/3-w)Delta.
assert (F(14,3)-u)*F(51,100)<3
assert (F(14,3)-v0)*F(51,100)<3
D=F(1,2)
for label,V,S,J,E,w,sh,threshold in cases[1:]:
    if label.startswith('quad'):
        w=v
        if label.endswith('second'):sh=v
    margin=(4-D)*V+2*D*E-w*D*S-(3-(4-3*sh)*D)*J
    assert margin>0
    print(label,'concrete margin at 1/2',margin)
assert 54*5-440*u*D==F(788,25)
print('constant plane',F(788,25))
print('PASS exact threshold fractions and Taylor rounding inequalities')

