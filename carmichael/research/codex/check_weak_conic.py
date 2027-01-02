"""Finite checks for Codex 39. No asymptotic bound is inferred."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("assertions required")


def norm(f, p, b, t):
    a0, a1, a2, a3, a4, a5 = f
    return a0*p*p + a1*p*b + a2*b*b + a3*p*t + a4*b*t + a5*t*t


def local():
    trials = 0
    for p in [2,3,5,7,11]:
        for e in range(1,8):
            n = p**e
            if n > 250:
                break
            step = p**((e+1)//2)
            assert step*step >= n
            for u,v,w in product(range(-3,4), repeat=3):
                if gcd(u,v,w,p) > 1:
                    continue
                classes = {x % step for x in range(n) if (u*x*x+v*x+w) % n == 0}
                assert len(classes) <= 2
                trials += 1
    return trials


def conics(q,A,B,T,z):
    # Quadrics through P, one-point substitution and linear special form.
    w = 1+z*B
    assert A*w == q*T+B
    for a,b,c,d,e in [(1,-2,3,5,1), (2,-3,1,0,q), (-1,1,0,0,2)]:
        f = e*q-c*q*q
        quad = (a,b,c,d,e,f)
        assert norm(quad,0,q,-1) == 0
        u = a*q*q + d*q*w + f*w*w
        v = b*q*q - d*q + (e*q-2*f)*w
        assert q*q*norm(quad,A,B,T) == A*(A*u+B*v)
    U = q*T-A+B
    for D,E,J in ((1,-3,2),(1,-1,0),(2,3,0)):
        C = -z*(D*A+E*B+J*z*A*B)
        assert C*A*B + (D*A+E*B)*U + J*U*U == 0
        assert (J*z*A+E)*(J*z*B+D) == D*E-J*C
    for a,b in [(0,1),(1,-1),(1,2),(2,3),(-3,2)]:
        coeffs = [A-B+z*A*B, a+b+z*(B*b-A*a), -z*a*b]
        h = gcd(q,*coeffs)
        assert gcd(h,a*b) == 1 and z%h == (a+b)%h == 0
        if a+b:
            assert h <= 2*max(abs(a),abs(b))
        for n in (-2,1,5):
            aa, bb = A+b*n, B-a*n
            assert aa-bb+z*aa*bb == sum(x*n**j for j,x in enumerate(coeffs))


def rows():
    count = 0
    flags = set()
    signed = F(0)
    for c in range(11,33):
        size = 5
        kern = [F(max(0,size-min(v,c-v)),size**2)-F(1,c) for v in range(c)]
        assert sum(kern)==0 and sum(map(abs,kern)) <= 2
        histogram = [0]*c
        for b in range(3,min(c,14)):
            if gcd(b,c) != 1:
                continue
            q = b*c
            buckets = {}
            for a,y in product(range(2,16),repeat=2):
                if a==y or gcd(a*y,q)>1:
                    continue
                d,L,H = y-a,a*y,a+y
                delta = (d*pow(L,-1,q)+q//2)%q-q//2
                t,err = divmod(L*delta-d,q)
                assert err==0 and delta*t
                g = gcd(a,y)
                A,B,T,z = a//g,y//g,t//g,g*delta
                assert t==T*g and q*T-A+B==z*A*B
                x = ((t*b+H*delta)*pow(L,-1,c)+delta*pow(b,-1,c))%c
                assert (delta*L-d)%b==0
                assert ((delta-c*x)*(a+c)*(y+c)-d*(1-c*pow(b,-1,c)))%(c*c)==0
                # Content dividing d for the combined quadratic in a.
                cb = gcd(b,delta,d*delta,d)
                w = delta-c*x
                cc = gcd(c*c,w,w*(2*c+d),w*c*(c+d)-d*(1-c*pow(b,-1,c)))
                assert d%(cb*cc)==0 and q*c%(cb*cc)==0
                h = gcd(q,d)
                n = q//h
                assert h == gcd(q,delta) and gcd(q,d*H)%(h*gcd(n,H))==0
                for ap in buckets.setdefault((d,delta),[]):
                    n1 = gcd(ap-a,n)
                    n2 = n//n1
                    assert (ap+a+d)%n2==0 and H%gcd(n1,n2)==0
                    assert lcm(n1,n2)>=q//gcd(q,d*H)
                    flags.add("collision")
                buckets[d,delta].append(a)
                if g>1: flags.add("scaled")
                if t<0: flags.add("signed")
                if cc>1: flags.add("content")
                if count%17==0:
                    conics(q,A,B,T,z)
                histogram[x] += 1
                count += 1
        # Retain the exact subtraction, including the non-square modulus cases.
        mean = F(sum(histogram),c)
        var = sum((F(sum(histogram[(y+j)%c] for j in range(size)),size)-mean)**2
                  for y in range(c))
        raw = sum(histogram[i]*histogram[j]*kern[(i-j)%c]
                  for i,j in product(range(c),repeat=2))
        assert var==raw
        signed += raw
    assert flags == {"collision","scaled","signed","content"} and signed>0
    return count, sorted(flags)


if __name__ == "__main__":
    print("local root-class tests", local())
    print("weak rows, flags", rows())
    assert 49-13>2*13 and 32-10>13
    assert 26+18-10==32+2==34
    assert 44+2==44+7-5==44+19-17==46
    print("PASS. Finite identities only.")
