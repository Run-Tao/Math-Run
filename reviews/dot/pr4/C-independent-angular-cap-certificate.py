#!/usr/bin/env python3
"""Independent exact checks for PR4 (pinned ecf4f34e) and the narrower repair. No external files/dependencies."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
Q=10**12
def floorQ(t):return t.numerator*Q//t.denominator
def ceilQ(t):return -floorQ(-t)
def log_bounds(z,K=24):
    assert z>=1
    u=(z-1)/(z+1); v=u*u; p=u; s=F(0)
    for j in range(K):s+=p/(2*j+1);p*=v
    return 2*s,2*(s+p/((2*K+1)*(1-v)))
def fibers(C,lower):
    N=2400 if lower else 1000
    dt=F(1,25*N);total=0
    for i in range(N):
        l=F(1,5)+i*dt;r=l+dt
        if lower:
            z=min((F(46,100)-r)/F(1,25),l/(C-2*l))
            tot=dt*log_bounds(z)[0]*C/(r*(C-r));total+=floorQ(tot)
        else:
            z=r/(C-2*r)
            tot=dt*log_bounds(z)[1]*C/(l*(C-l));total+=ceilQ(tot)
    return total
def compact_mass():
    # B': largest <= .48 => smallest in [.04,1/3]; integrate middle y_2.
    a=F(1,25);b=F(1,3);n=800;dt=(b-a)/n; rb=0
    for i in range(n):
        l=a+i*dt;r=l+dt;lowhi=max(r,F(13,25)-l)
        ratio=(1-r-lowhi)/lowhi
        if ratio>1:rb+=floorQ(dt*log_bounds(ratio)[0]/(r*(1-r)))
    return rb
def outside_upper():
    a=F(6,25);b=F(1,4);n=100;dt=(b-a)/n;rb=0
    for i in range(n):
        x=a+i*dt;ratio=(F(1,2)-x)*(1-2*x)/(x/2)
        rb+=ceilQ(dt*log_bounds(ratio)[1]/(x*(1-x)))
    return rb
def ramp(t,x):
    return sum((-1)**k*sum(max(0,t-sum(z)) for z in combinations(x,k)) for k in range(len(x)+1))
x=(F(1,5),)*5; s=F(1,4)
cube=ramp(s,x)**3-10*ramp(s,(x[0],x[1],1-2*x[0]))**3+15*ramp(s,(x[0],1-x[0]))**3-6*s**3
assert cube==-F(3,400)
rough=[int(c==5)-comb(c,2)+3*c-6 for c in range(6)]
assert rough==[-6,-3,-1,0,0,0]
upper=fibers(F(13,25),False); lower4=fibers(F(1039,2000),True); lowD=fibers(1-2*F(1229,5000),True)
BC=compact_mass();M=outside_upper()
assert 3*upper<Q and 3*lower4>Q and 723*lowD>277*Q and 2*BC>Q and M<3278*Q//10**6
assert 2*(1-3*F(6,25))**2/(12*F(6,25)**3)+6*F(M,Q)<1
# Restricted model's two parasite upper bounds; log12<5/2 used below.
assert log_bounds(F(12))[1]<F(5,2)
h=F(723,277); case1=F(23,576)*h; case2=h*F(72,100)*F(9,1000)/F(24,100)*F(5,2)/F(26,100)
assert case1<1 and case2<1
# Semiprime RN caps on x<.24, [.24,.26), x>=.26.
cap2a=1+log_bounds(F(50,26))[1]+3*h*F(1,10000)*F(1,5)/(F(6,25)**2*F(1,25)**2)
cap2b=1+log_bounds(F(50,24))[1]+3*F(76,100)*F(2,100)/(F(24,100)*F(1,2))
cap2c=1+log_bounds(F(25,2))[1]
assert max(cap2a,cap2b,cap2c)<1+h
print('P2 cube',cube,'rough losses',rough)
print('J(.52) upper',upper,'J uniform lower gamma=.24025',lower4,'gamma=.2458',lowD,'all /',Q)
print('B3(max<=.48) lower',BC,'original Tout upper',M,'all /',Q)
print('restricted case1,2 upper * 1e12:',ceilQ(case1),ceilQ(case2))
print('restricted RN2 upper * 1e12:',*[ceilQ(v) for v in (cap2a,cap2b,cap2c)])
