"""Finite exact checks only; not a test of the unresolved signed mean."""
from fractions import Fraction as F
from math import gcd, isqrt
from itertools import permutations
inv=lambda a,m:pow(a,-1,m)
rows=orient=outer=shift=0

def phase(a,b,p):
    P=a*b;S=a+b+p;Q=P+p*(a+b)
    return F(S*inv(Q,P*p)%(P*p),P*p)

for p in range(2,72):
    for a in range(2,20):
        for b in range(a+1,28):
            if gcd(a,b)*gcd(a,p)*gcd(b,p)!=1:continue
            P=a*b; sig=a+b
            x=phase(a,b,p)
            for u,v,w in [(a,b,p),(a,p,b),(b,p,a)]:
                D=(u*v)**2; n=u*v; t=inv(u+v,n); C=u+v-n*t
                real=F(u+v,u*u*v*v*w)
                modular=-F(inv(u*(w+v),v*v),v*v)-F(inv(v*(w+u),u*u),u*u)
                assert (x-(modular+real)).denominator==1
                shifted=-F(C*inv(w+n*t,D),D)
                expanded=-F((u+v)*inv(w,D),D)+F(t*inv(w,n),n)+F(inv(w,n)**2,n)
                assert (shifted-modular).denominator==1
                assert (expanded-modular).denominator==1
                orient+=1
            up=inv(p,P*P)
            shear=F(P*up*up+(P*inv(sig,P)-sig)*up,P*P)+F(sig,P*P*p)
            assert (shear-x).denominator==1
            outer+=1
            for d in (1,2):
                b2=b+a*d
                if gcd(b2,p)*gcd(b2,a)!=1:continue
                xx=phase(a,b2,p)
                tiny=F(a+p,a*a*p*p*b2)-F(a+p,a*a*p*p*b)
                dphase=F(d*inv((b+p)*(b2+p),p*p),p*p)+F(d*inv(p,a)*inv(b,a)**2,a)
                assert (xx-x-tiny-dphase).denominator==1
                shift+=1
            rows+=1
print("Rows:",rows,"orientation+nilpotent checks:",orient,"outer shear:",outer,"high-digit differences:",shift)
print("Finite congruence checks only; no signed mean or new exponent is certified.")

