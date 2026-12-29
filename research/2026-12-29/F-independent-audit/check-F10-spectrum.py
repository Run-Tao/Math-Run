"""Directed rational checks of the positive D-F double-series reduction, with analytic tail."""
from fractions import Fraction as F
from math import comb
D=10**22
# Independently bracket pi by two alternating-series bounds and Machin's identity.
def atan(q):
    x=F(1,q)
    a=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(18))
    return a,a+x**37/37
a,b=atan(5);c,d=atan(239)
PI0=16*a-4*d;PI1=16*b-4*c
ks=(2,4,6,8,10,12,16,20)
def interval(q=16):
    L=2**q
    Hlo=Hhi=0
    lo={k:0 for k in ks};hi={k:0 for k in ks}
    for l in range(1,L):
        h=2*l-1
        Hlo+=D//h;Hhi+=(D+h-1)//h
        for k in ks:
            d=(2*l+1)**(k+1)
            a=((2*l+1)*Hlo-l*D)*2**k
            b=((2*l+1)*Hhi-l*D)*2**k
            lo[k]+=a//d;hi[k]+=(b+d-1)//d
    out={}
    for k in ks:
        z=F(1,2**(k-1))
        # dyadic block [L*2^i,2L*2^i) contributes <=(q+i+2)*(L*2^i)^(1-k)
        tail=F(1,L**(k-1))*(F(q+2)/(1-z)+z/(1-z)**2)
        out[k]=(2*F(lo[k],D)/PI1**2,2*(F(hi[k],D)+tail)/PI0**2)
        a,b=out[k]
        print(k,'floor_lower_1e9',int(10**9*a),'ceil_upper_1e9',-((-10**9*b.numerator)//b.denominator))
    assert out[2][0]<F(19314718,10**8)<out[2][1]
    assert F(32,1000)<out[4][0]<out[4][1]<F(35,1000)
    # Non-leading Dirichlet frequencies make every e_k strictly > leading term.
    for k,(a,b) in out.items():
        assert b>=F(4,3)*F(2,3)**k/PI1**2
    return out
if __name__=='__main__':interval()
