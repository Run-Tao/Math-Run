"""Finite exact diagnostics only. Zero external dependencies; Python 3.9+."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm

def inv(a,m):
    return pow(a,-1,m)

n=c=0
for p in range(2,81):
    for a in range(2,22):
        for b in range(a+1,33):
            if gcd(a,b)*gcd(a,p)*gcd(b,p)!=1: continue
            S=a+b+p
            Q=a*b+a*p+b*p
            r=S*inv(Q,a*b*p*p)
            omega=(inv(a,p*p)+inv(b,p*p)-
                   p*(inv(a,p)**2+inv(b,p)**2+inv(a*b,p)))%(p*p)
            assert (r-omega)%(p*p)==0
            low=(inv(a,p)+inv(b,p))%p
            t=inv(p,(a*b)**2)
            angles=[]
            for u,v in [(a,b),(b,a)]:
                num=(inv(u,v*p)+inv(v+p,v*p))%(v*p)
                assert (r-num)%(v*p)==0
                angle=F(num,v*p)
                angles.append(angle)
                poly=(F(t*t,v)-(F(inv(v,u),u)+F(1,v*v))*t+
                      F(u+v,u*v*v*p))
                assert (angle-poly).denominator==1
                dig=(num-low)//p
                assert dig*p+low==num
                assert (u*(p*low+p*p*dig-1)-p)%v==0
                for anchor in [F(0),F(1,3),F(17,19),F(1)-F(1,123456)]:
                    center=(anchor*v).__floor__()
                    want=angle-anchor
                    wrap=(want+F(1,2)).__floor__()
                    shift=dig-v*wrap-center
                    lhs=F(low,p)+shift-(anchor*v-center)
                    assert abs(lhs)==abs(want-wrap)*v
            assert (sum(angles)+F(omega,p*p)-F(S,a*b*p*p)).denominator==1
            n+=1;c+=any(p%i==0 for i in range(2,isqrt(p)+1))
assert (n,c)==(9211,4255)
print('Exact phase, digit, complement and fixed-modulus checks:',n,'rows;',c,'composite-p rows.')

# CRT reconstruction of the double-residue class, including nonunits R.
tests=0
for p in [6,10,12,16,18,24,30,36,45]:
    ds=[q for q in range(1,p+1) if p%q==0]
    rows=[(a,b,(inv(a,p)+inv(b,p))%p)
          for a in range(1, min(p,10)) for b in range(1, min(p,13))
          if gcd(a,b)*gcd(a,p)*gcd(b,p)==1]
    for a,b,R in rows:
        for A,B,Y in rows:
            x=B*R-b*Y; d=R-Y
            for u in ds:
                for v in ds:
                    g=gcd(u,v);L=lcm(u,v);g0=gcd(g,R)
                    assert (B*R-(x+b*(R-d)))%g==0
                    assert (Y-(R-d))%v==0 and (b*Y-(B*R-x))%u==0
                    assert gcd((Y-inv(B,L))%L,L)==1
                    assert (A*(Y-inv(B,L))-1)%L==0
                    if g//g0>1:
                        assert (B-inv(R//g0,g//g0)*((x+b*(R-d))//g0))%(g//g0)==0
                    tests+=1
print('Mixed CRT modulus cases:',tests)

def linadd(*pairs): return tuple(sum(c*v[i] for c,v in pairs) for i in range(4))
V=(1,1,1,3); B1=(0,1,0,1); B2=(1,-1,0,2); R=(F(1,6),F(-1,2),F(2,3),F(3,2))
assert linadd((34,V),(-46,B1),(-19,B2),(-12,R))==(13,13,26,0)
assert linadd((1,(1,-1,0,0)),(15,V),(-20,B1),(-12,R))==(14,0,7,7)
assert linadd((1,V),(-1,B2))==(0,2,1,1)
assert F(34)-F(77,3)==F(25,3) and 15-F(32,3)==F(13,3)
print('Three exact global dyadic certificate identities verified.')
print('No generic occupancy, full-domain C3 theorem or Lean proof is tested here.')

