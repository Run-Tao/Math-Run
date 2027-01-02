"""Finite exact mixed rectangle regression."""
from math import gcd
from fractions import Fraction as F
def theta(a,b,p):
 P=a*b*p; E=a*b+a*p+b*p;S=a+b+p
 return F((S*pow(E,-1,P))%P,P)
n=0
for a in range(2,20):
 for b in range(a+1,35):
  for p in range(b+1,41):
   for h,l in ((1,1),(1,2),(2,1),(-1,1),(1,-1),(-1,-1)):
    B=b+a*h; C=p+a*l
    if min(B,C)<=1 or B==b or C==p: continue
    if any(gcd(a,v)>1 for v in (b,B,p,C)): continue
    if any(gcd(v,w)>1 for v in (b,B) for w in (p,C)): continue
    U=b*B;V=p*C
    lhs=theta(a,B,C)-theta(a,B,p)-theta(a,b,C)+theta(a,b,p)
    rhs=F(h*l,U*V)+a*h*l*(F((b+B)*pow(U*U,-1,V),V)+F((p+C)*pow(V*V,-1,U),U))
    assert (lhs-rhs).denominator==1,(a,b,p,h,l,lhs,rhs)
    n+=1
print("PASS",n,"rectangles incl composites, shifts both signs")

