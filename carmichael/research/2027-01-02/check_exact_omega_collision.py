"""Exact finite checks for follow-up C3-568 identities (no theorem certification)."""
from fractions import Fraction as F
from math import gcd, isqrt
from itertools import combinations

inv=lambda a,m: pow(a,-1,m)
rows_n=mod_n=coll_n=nonunit_n=zero_n=0

def choose_l(U,q,p,g):
    T=max(1,(isqrt(p)+g-1)//g)
    while (T*g)**2<p:T+=1
    l,beta=min(((l,((l*U+q//2)%q)-q//2) for l in range(1,T+1)),key=lambda x:abs(x[1]))
    assert abs(beta)*T<=q
    return l,beta

for p in range(3,80):
    pp=p*p; ppp=pp*p
    groups={}
    for a in range(1,p):
        if gcd(a,p)!=1: continue
        for b in range(a+1,p):
            if gcd(b,p)*gcd(a,b)!=1: continue
            P=a*b; sigma=a+b; S=sigma+p; Q=P+p*sigma
            D=S*inv(Q,pp)%pp
            R=D%p; q=D//p
            j=(R*P-sigma)//p
            assert p*j==R*P-sigma and gcd(j,P)==1
            assert (q+R*R-(1-j)*inv(P,p))%p==0
            rb=S*inv(Q,b*p)%(b*p); ra=S*inv(Q,a*p)%(a*p)
            kb,ka=(rb-R)//p,(ra-R)//p
            assert (j*(p*R+pp*kb-1)+1)%b==0
            assert (j*(p*R+pp*ka-1)+1)%a==0
            H=S-Q*R-p*P*q
            assert H%pp==0 and (a*kb+b*ka-H//pp)%P==0
            DD=(D+p*D*D)%pp
            assert (DD-S*inv(P,pp))%pp==0
            assert (1+p*DD-(1+p*inv(a,ppp))*(1+p*inv(b,ppp)))%ppp==0
            assert F(rb,b*p)+F(ra,a*p)+F(D,pp)-F(S,P*pp) in range(3)
            # Reduced denominator of coarsened first angle.
            assert F(rb,b).denominator==b//gcd(a+p,b)
            # Artificial model: only its stated grid/low-digit error conditions.
            omega=F(D,pp)
            k=(b*omega-F(R,p)+F(1,2)).__floor__()
            ell=(a*(F(S,P*pp)-2*omega)-F(R,p)+F(1,2)).__floor__()
            faux_b=F(R+p*k,b*p); faux_a=F(R+p*ell,a*p)
            assert abs(faux_b-omega)<=F(1,2*b)
            assert abs(faux_b+faux_a+omega-F(S,P*pp))<=F(1,2*a)+F(1,2*b)
            groups.setdefault(D,[]).append((a,b))
            rows_n+=1
    assert len({(D+p*D*D)%pp for D in range(pp)})==pp
    mod_n+=1
    for group in groups.values():
        for a,b in group:
            for a2,b2 in group:
                if a==a2:
                    assert b==b2
                    continue
                c=(a2-a)*inv(a*(a2+p),pp)%pp
                g=gcd(c,pp); q=pp//g; U=inv(c//g,q)
                assert g==gcd(a2-a,pp)
                assert (b-b2-c*b2*(b+p))%pp==0
                assert (b-b2)%g==0 and (b2*(b+p)-U*((b-b2)//g))%q==0
                l,beta=choose_l(U,q,p,g);L=l*g
                V=L*b*b2+L*p*b2-beta*(b-b2)
                assert V%pp==0
                rhs=L*V-L*p*beta-beta*beta
                assert (L*b+L*p+beta)*(L*b2-beta)==rhs
                if rhs==0:
                    assert L*b+L*p+beta==0 or L*b2-beta==0
                    zero_n+=1
                coll_n+=1;nonunit_n+=(g>1)
print("Actual rows tested:",rows_n,"all-p shear permutations:",mod_n)
print("Ordered distinct-a exact collisions checked:",coll_n,"including g>1:",nonunit_n,"zero-products encountered:",zero_n)
print("No weighted near-window theorem, asymptotic bound or Lean certificate is tested.")

