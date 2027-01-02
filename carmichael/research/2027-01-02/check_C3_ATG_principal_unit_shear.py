#!/usr/bin/env python3
"""Exact finite checks of the C3-568 local principal-unit/shear note.

No third-party packages, data files, or filesystem writes.
All assertions use integers and modular arithmetic. This is not an
asymptotic spacing verification.
"""
from math import gcd


def coupled_residue(x, y, p):
    return (x+y-p*(x*x+x*y+y*y)) % (p*p)


def shears(p):
    m = p*p
    c = p*pow(2, -1, m) % m if p % 2 else p//2
    return c, lambda x: (x-c*x*x) % m, lambda d: (d+c*d*d) % m


def test_full_residue_models():
    n = 0
    for p in range(2, 31):
        m = p*p
        c, F, G = shears(p)
        xs = [x for x in range(m) if gcd(x, p)==1]
        assert (2*c-p) % m == 0
        assert len(set(map(F, xs))) == len(xs)
        if p % 2:
            assert all(F(G(x))==x==G(F(x)) for x in range(m))
        else:
            assert all(F(x)%2==(1-c)%2 for x in xs)
            assert set(map(G, range(0, m, 2))) == set(range(0, m, 2))
        for x in xs:
            for y in xs:
                d = coupled_residue(x, y, p)
                assert (G(d)-F(x)-F(y)) % m == 0
                if p%2==0:
                    assert d%2==0
                u, v = (x-p*x*x)%m, (y-p*y*y)%m
                assert (d-u-v+p*u*v)%m==0
                assert ((1-p*d)-(1-p*u)*(1-p*v))%(p**3)==0
                n+=1
    return n


def test_digit_windows():
    n = 0
    for p in range(2,31):
        m=p*p
        _, _, G=shears(p)
        for d in range(m):
            if p%2==0 and d%2:
                continue
            r=d%p
            shift=(r*r*pow(2,-1,p))%p if p%2 else (r*r//2)%p
            assert (G(d)-d-p*shift)%m==0
            for k in range(p):
                e=(d+p*k)%m
                assert (G(d)-G(e)-d+e)%m==0
                n+=1
    return n


def row(a,b,p):
    m=p*p
    s=a+b+p
    Q=a*b+a*p+b*p
    x=pow(a,-1,m)
    y=pow(b,-1,m)
    d=coupled_residue(x,y,p)
    rb=(pow(a,-1,b*p)+pow(b+p,-1,b*p))%(b*p)
    ra=(pow(b,-1,a*p)+pow(a+p,-1,a*p))%(a*p)
    # Positive common rational numerator and its principal-unit factorization.
    assert (Q*d-s)%m==0
    assert (Q*rb-s)%(b*p)==0
    assert (Q*ra-s)%(a*p)==0
    w=(a*b-p*p)*pow(Q,-1,p**3)%(p**3)
    assert w==(1-p*d)%(p**3)
    assert w==a*b*pow((a+p)*(b+p),-1,p**3)%(p**3)
    assert (1-p*rb-(a*b-p*p)*pow(Q,-1,b*p*p))%(b*p*p)==0
    assert (1-p*ra-(a*b-p*p)*pow(Q,-1,a*p*p))%(a*p*p)==0
    assert (a*b-p*p)*(a+p)*(b+p)-a*b*Q==-p**3*s
    r=d%p
    hb=(rb-r)//p%b
    ha=(ra-r)//p%a
    assert (hb-pow(p,-1,b)*(pow(a,-1,b)+pow(p,-1,b)-r))%b==0
    assert (ha-pow(p,-1,a)*(pow(b,-1,a)+pow(p,-1,a)-r))%a==0
    assert (a*p*rb+b*p*ra+a*b*d-s)%(a*b*p*p)==0
    if p%2:
        _,F,_=shears(p)
        assert F(x)==2*pow(2*a+p,-1,m)%m
        assert F(y)==2*pow(2*b+p,-1,m)%m
    return d,rb,ra


def test_physical_rows_and_differences():
    rows_count=0
    pairs_count=0
    same_low_count=0
    for p in range(2,24):
        m=p*p
        all_rows=[]
        for a in range(2,20):
            for b in range(2,28):
                if gcd(a,p)>1 or gcd(b,p)>1 or gcd(a,b)>1:
                    continue
                d,rb,ra=row(a,b,p)
                all_rows.append((a,b,d,rb,ra))
                rows_count+=1
        for i,(a,b,d,rb,ra) in enumerate(all_rows):
            A=a*b
            B=(a+p)*(b+p)
            # Include composites, nonprime cross-row overlap and both labels moving.
            for a2,b2,d2,rb2,ra2 in all_rows[i+1:]:
                A2=a2*b2
                B2=(a2+p)*(b2+p)
                delta=(d-d2)%m
                qinv=pow(1-p*d2,-1,p**3)
                lhs=A*B2-A2*B
                assert (lhs+p*delta*qinv*A2*B)%(p**3)==0
                ell=a*a2*(b-b2)+b*b2*(a-a2)+p*(a*b-a2*b2)
                assert lhs==p*ell
                dz=delta%p
                eta=(delta-dz)//p
                assert (ell+(dz+p*(eta+dz*d2))*A2*B)%m==0
                if dz==0:
                    assert (ell+p*eta*A2*B)%m==0
                    assert (b2*rb-b*rb2-(d%p)*(b2-b))%p==0
                    same_low_count+=1
                pairs_count+=1
    return rows_count,pairs_count,same_low_count


def main():
    n=test_full_residue_models()
    assert n==2130928
    print("Full-ring unit-pair shear and group checks:", n)
    print("Digit-shift and within-low-fiber checks:",test_digit_windows())
    print("Actual row, cross-row pair, same-low pair checks:",test_physical_rows_and_differences())
    print("PASS: modular and integer identities only.")


if __name__=="__main__":
    main()

