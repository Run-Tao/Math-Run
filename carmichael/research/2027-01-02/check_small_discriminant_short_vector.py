"""Exact regression for short small-discriminant form relations; no asymptotic proof."""
import math
count=0
tests=0
sectors=set()
for a in range(1,16):
    for b in range(a+1,45):
        if math.gcd(a,b)!=1: continue
        for c in range(b+1,55):
            if math.gcd(a,c)!=1 or math.gcd(b,c)!=1: continue
            E=a*b+a*c+b*c
            if math.gcd(a*b*c,E)!=1: continue
            k0=(a+b+c)*pow(a*b*c,-1,E)%E
            for k in (k0,k0+E):
                if k<=0: continue
                m,rem=divmod(k*a*b*c-a-b-c,E)
                if rem or m<=0: continue
                D=1+a*a*k;h=a*k-m;u=a*m+1;t=b+c
                assert h>0 and h*E==D*t+a
                x,xrem=divmod(D*b*b+a*b+a*a,E)
                y,yrem=divmod(D*c*c+a*c+a*a,E)
                assert not xrem and not yrem and x>0 and y>0
                assert 4*x*y-(2*u-1)**2==4*D-1
                assert (h*b-u)*(h*c-u)==u*u+a*h
                count+=1
                for r,s in ((0,1),(1,0),(1,1),(1,-1),(2,-3),(3,2),(-2,-1),(c,-b),(b,-c)):
                    l=b*r+c*s;d=r-s
                    F=x*r*r+(2*u-1)*r*s+y*s*s
                    assert F>0
                    double_re=(2*a+b)*r-(2*a+c)*s
                    assert 4*E*F==double_re**2+(4*D-1)*l*l
                    assert (F+r*s)*t==h*l*l+a*d*d
                    assert d*d*E==-r*s*t*t+(l*(r+s)+a*d*d)*t-l*l
                    W=D*D*l*l+a*D*l*(r+s)+a*a*(D*d*d+r*s)
                    assert 4*W==(2*D*l+a*(r+s))**2+a*a*(4*D-1)*d*d
                    assert W>0 and W%E==0
                    if d==0: assert t*r==l; sectors.add('d=0')
                    else: assert (l-t*s)==b*d and (t*r-l)==c*d
                    if l==0: assert F% E==0 and F>=E; sectors.add('l=0')
                    if r*s==0: sectors.add('rs=0')
                    tests+=1
print("PASS actual normalized tuples",count,"signed relation tests",tests,"degenerate sectors",sorted(sectors))

