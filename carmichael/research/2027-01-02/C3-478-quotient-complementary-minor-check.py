"""Independent M7 finite quotient-minor extraction.
No imports from existing certificate. Pure exact Python.  Two cases are
designed to be tight at both primes of D, with nonzero relation dimension
and nonzero arithmetic shift b(d-l,n-j).  These are integral-graph
examples only, not Carmichael/prime samples or a proof of the lemma."""
from fractions import Fraction
from itertools import combinations
from math import gcd

if not __debug__:
    raise RuntimeError("assertions required")

def crt(x,m,y,n):
    assert gcd(m,n)==1
    return (x+m*((y-x)*pow(m,-1,n)%n))%(m*n)

def valuation(a,p):
    assert a
    c=0
    while a%p==0:
        a//=p
        c+=1
    return c

def det_bareiss(A):
    """Pivoted fraction-free elimination; det of 0x0 is 1."""
    M=[list(map(int,row)) for row in A]
    n=len(M)
    assert all(len(row)==n for row in M)
    if n==0:return 1
    sign=1
    old=1
    for k in range(n-1):
        pivotrow=next((i for i in range(k,n) if M[i][k]),None)
        if pivotrow is None:return 0
        if pivotrow!=k:
            M[k],M[pivotrow]=M[pivotrow],M[k]
            sign=-sign
        p=M[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                num=p*M[i][j]-M[i][k]*M[k][j]
                z,rem=divmod(num,old)
                assert rem==0
                M[i][j]=z
            M[i][k]=0
        old=p
    return sign*M[-1][-1]

def space(d,n):
    assert d>=0 and n>=0
    return [(h,m) for m in range(n+1) for h in range(d+m+1)]

def local_roots(p,j,L,A,E):
    # f(R)= L R^(j+1) + A R - E = Q(R)R-E.
    def f(R):return L*R**(j+1)+A*R-E
    def df(R):return (j+1)*L*R**j+A
    roots=[u for u in range(p) if f(u)%p==0]
    assert len(roots)==j+1
    out=[]
    for u in roots:
        assert df(u)%p
        v=(u+p*(-(f(u)//p)*pow(df(u),-1,p)%p))%(p*p)
        assert f(v)%(p*p)==0
        out.append(v)
    return out

def oriented_sign(I,J):
    return (-1)**sum(i>j for i in I for j in J)

def sample(j,d,n,C):
    a,b,c0=13,17,1
    L=a+b;v=a*b;D=v*v;E=L*L-v;Q0=L*c0+v
    # G=(Dk+E)^j-Q(x)^j(x+C), degrees i=j+1,j, multiplicity r=j.
    # F=D^j G(x,(QR-E)/D)/Q^j = D^j(R^j-x-C).
    # G primitive: top k coeff D^j; highest x coeff -L^j, coprime.
    assert gcd(L,D)==1 and gcd(E,D)==1
    ell=1
    whole=space(d,n); sub=space(d-ell,n-j)
    M=len(whole); bdim=len(sub); N=M-bdim
    pos={mon:i for i,mon in enumerate(whole)}
    F={(0,j):D**j,(1,0):-(D**j),(0,0):-C*(D**j)}
    # Build actual relation matrix U of multiplication by F into V(d,n).
    U=[[0]*bdim for _ in whole]
    for col,(h,m) in enumerate(sub):
        for (u,vv),coef in F.items():
            U[pos[h+u,m+vv]][col]+=coef
    # Actual graph rows on F=0.  Split Q(R)R-E at both p^2,
    # then vary R by D to prescribe k mod both p, and impose R=2 mod 7.
    roots1=local_roots(a,j,L,Q0-L*C,E)
    roots2=local_roots(b,j,L,Q0-L*C,E)
    def f(R):return L*R**(j+1)+(Q0-L*C)*R-E
    def df(R):return (j+1)*L*R**j+Q0-L*C
    rows=[]
    for v1,v2 in zip(roots1,roots2):
        R0=crt(v1,a*a,v2,b*b)
        assert f(R0)%D==0
        k0=f(R0)//D
        for z in range(n+1):
            t1=((z-k0)*pow(df(R0),-1,a))%a
            t2=((z-k0)*pow(df(R0),-1,b))%b
            t=crt(t1,a,t2,b)
            R=R0+D*t
            step=D*a*b
            R+=step*((2-R)*pow(step,-1,7)%7)
            # positivity with no change at selected local residues
            R+=7*step
            x=R**j-C
            Q=Q0+L*x
            assert Q>0 and x+c0>0 and (Q*R-E)%D==0
            k=(Q*R-E)//D
            assert k>0 and k%a==z%a and k%b==z%b and R%7==2
            assert R**j-x-C==0
            rows.append((x,R,Q,k))
    # Deterministic row selector: use an N-subset with tight D valuations.
    # J is a complementary relation row set found by exact nonzero minor.
    J=None
    for J0 in combinations(range(M),bdim):
        du=det_bareiss([U[i] for i in J0])
        if du:
            J=J0; break
    assert J is not None and du
    I=tuple(i for i in range(M) if i not in J)
    sign=oriented_sign(I,J)
    b0=sum(min(h,m) for h,m in whole)
    b1=sum(min(h,m) for h,m in sub)
    power=b0-b1-j*bdim
    assert b1>0 and j*bdim>0 and power>=0
    selected=None
    for subset in combinations(rows,N):
        Z=[[x**h*R**m for h,m in whole] for x,R,Q,k in subset]
        # Check actual quotient annihilator, not merely expected triangular shape.
        assert all(sum(Z[i][j0]*U[j0][l] for j0 in range(M))==0
                   for i in range(N) for l in range(bdim))
        dz=det_bareiss([[row[i] for i in I] for row in Z])
        if not dz:continue
        lam=Fraction(sign*dz,du)
        assert lam.denominator==1
        assert lam.numerator%(D**power)==0
        assert lam.numerator%(7**(N*(N-1)//2))==0
        if valuation(lam.numerator,a)==2*power and valuation(lam.numerator,b)==2*power:
            selected=(subset,Z,dz,lam)
            break
    assert selected is not None, "no tight D example found"
    subset,Z,dz,lam=selected
    # Check the common oriented scalar against every complementary minor.
    checked=0; nonzero=0
    for J0 in combinations(range(M),bdim):
        I0=tuple(i for i in range(M) if i not in J0)
        udet=det_bareiss([U[i] for i in J0])
        zdet=det_bareiss([[row[i] for i in I0] for row in Z])
        assert zdet==oriented_sign(I0,J0)*lam*udet
        checked+=1;nonzero+=bool(udet)
    print("case",{"j":j,"d":d,"n":n,"D":D,"M":M,"N":N,"b_dim":bdim,
                  "b0":b0,"b1":b1,"j*b_dim":j*bdim,"power":power})
    print("  chosen I,J",I,J)
    print("  detU",du)
    print("  detZ",dz)
    print("  lambda",lam)
    print("  exact v_13,v_17",valuation(lam.numerator,a),valuation(lam.numerator,b),
          "expected",2*power,"v_7",valuation(lam.numerator,7),
          "smooth class required",N*(N-1)//2)
    print("  all oriented complementary minors",checked,"nonzero",nonzero)
    print("  stronger hypothetical D^(b0-b1) divisibility?",lam.numerator%(D**(b0-b1))==0)

if __name__=="__main__":
    sample(j=1,d=1,n=2,C=0)
    sample(j=2,d=1,n=3,C=3)
    print("PASS. Exact finite quotient-minor examples; not the general analytic theorem.")
