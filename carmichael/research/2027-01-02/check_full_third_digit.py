"""Finite exact regression for full third-digit additive congruence, including even composites."""
from math import gcd
count=true=0
even=0
for p in range(2,73):
    for a in range(1,min(p,13)):
        if gcd(a,p)!=1: continue
        for b in range(a+1,min(p,17)):
            if gcd(a,b)!=1 or gcd(b,p)!=1: continue
            ab=a*b
            x=pow(a,-1,p**3); y=pow(b,-1,p**3)
            phi=lambda t:2*t-p*t*t
            E=ab+a*p+b*p
            for k in (1,2,3,7,11):
                if gcd(E,p)!=1: raise RuntimeError("unit failure")
                m0=(ab*p*k-a-b-p)*pow(E,-1,p**3)%p**3
                for m in (m0,m0+1,m0+2,m0+p,m0+p*p,m0+p**3):
                    T=m+x+y
                    G=T-p*k+p*(x*y+m*(x+y))
                    F=phi(x)+phi(y)+phi(m)-2*p*k
                    assert F==2*G-p*T*T
                    orig=(m*E+a+b+p-ab*p*k)%p**3==0
                    assert orig==(G%p**3==0)
                    if p%2:
                        alt=F%p**3==0
                    else:
                        alt=m%2==0 and (F+p**3*(k-1))%(2*p**3)==0
                        even+=1
                        assert (phi(x+p**3)-phi(x))%(2*p**3)==0
                        assert (phi(y-p**3)-phi(y))%(2*p**3)==0
                    assert alt==orig,(p,a,b,m,k)
                    count+=1; true+=orig
print("PASS",count,"modular tests,",true,"true congruence cases,",even,"even/composite parity tests")

