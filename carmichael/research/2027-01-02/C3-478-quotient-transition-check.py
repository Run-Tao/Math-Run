"""Independent exact quotient-minor arithmetic verification (M7).
No imports from existing certificate. Pure Python integer/Fraction arithmetic.
This checks finite examples, not the general theorem.
"""
from itertools import product
from fractions import Fraction
from math import comb, gcd

if not __debug__:
    raise RuntimeError("assertions required")

def basis(d,n):
    return [(h,m) for m in range(n+1) for h in range(d+m+1)]
def bsum(B):
    return sum(min(h,m) for h,m in B)

def det_int(A):
    """Pivoted fraction-free Bareiss, including singular and empty minors."""
    n=len(A)
    if not n: return 1
    B=[list(row) for row in A]
    assert all(len(row)==n for row in B)
    sign=1; prev=1
    for k in range(n-1):
        p=next((i for i in range(k,n) if B[i][k]),None)
        if p is None: return 0
        if p!=k:
            B[k],B[p]=B[p],B[k]; sign=-sign
        piv=B[k][k]
        for i in range(k+1,n):
            zik=B[i][k]
            for j in range(k+1,n):
                z,err=divmod(piv*B[i][j]-zik*B[k][j],prev)
                assert not err
                B[i][j]=z
            B[i][k]=0
        prev=piv
    return sign*B[-1][-1]

def det_rat(A):
    n=len(A)
    if not n: return Fraction(1)
    B=[list(map(Fraction,row)) for row in A]
    ans=Fraction(1)
    for k in range(n):
        p=next((i for i in range(k,n) if B[i][k]),None)
        if p is None:return Fraction(0)
        if p!=k:B[k],B[p]=B[p],B[k];ans=-ans
        piv=B[k][k]; ans*=piv
        for i in range(k+1,n):
            c=B[i][k]/piv
            for j in range(k+1,n): B[i][j]-=c*B[k][j]
            B[i][k]=0
    return ans

def matmul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]

def solve(A,B):
    """Exact rational A X = B."""
    n=len(A); m=len(B[0])
    T=[list(map(Fraction,aa))+list(map(Fraction,bb)) for aa,bb in zip(A,B)]
    for k in range(n):
        p=next(i for i in range(k,n) if T[i][k])
        T[k],T[p]=T[p],T[k]
        v=T[k][k]
        T[k]=[x/v for x in T[k]]
        for i in range(n):
            if i==k:continue
            v=T[i][k]
            if v:T[i]=[x-v*y for x,y in zip(T[i],T[k])]
    return [r[n:n+m] for r in T]

def minor_ratio(Z,U,J,integer=True):
    """Orientation fixed by ordered columns I then J; det Z_I=sign*lambda det U_J."""
    N=len(Z); M=len(U); I=[i for i in range(M) if i not in J]
    J=sorted(J)
    assert len(I)==N
    sign=(-1)**sum(i>j for i in I for j in J)
    de=det_int if integer else det_rat
    dz=de([[row[i] for i in I] for row in Z])
    du=de([U[j] for j in J])
    if du==0:
        assert dz==0
        return None
    assert dz!=0
    return sign*Fraction(dz,du),dz,du

def valuation(x,p):
    x=Fraction(x)
    assert x
    def v(n):
        n=abs(n); ans=0
        while n%p==0:n//=p; ans+=1
        return ans
    return v(x.numerator)-v(x.denominator)

def build_U(B,Bp,F):
    lookup={a:i for i,a in enumerate(B)}
    U=[[0]*len(Bp) for _ in B]
    for c,(h,m) in enumerate(Bp):
        for (i,j),coeff in F.items():
            U[lookup[h+i,m+j]][c]+=coeff
    return U

def transition(B,D,E,L,Q0):
    """Column basis Q^e (QR)^m0 ((QR-E)/D)^(m-m0), expanded in x,R."""
    lookup={a:i for i,a in enumerate(B)}
    T=[[Fraction(0) for _ in B] for _ in B]
    for c,(h,m) in enumerate(B):
        e=h-m; m0=max(0,-e); a=m-m0
        for k in range(a+1):
            H=e+m0+k
            coeff=Fraction(comb(a,k)*(-E)**(a-k),D**a)
            for u in range(H+1):
                T[lookup[u,m0+k]][c]+=coeff*comb(H,u)*Q0**(H-u)*L**u
    return T

def unit_rows_mod_p(U,p):
    """Find independent rows over F_p; denominators must be p-units."""
    piv={}; selected=[]
    for i,rr in enumerate(U):
        z=[]
        for v in rr:
            v=Fraction(v); assert v.denominator%p
            z.append(v.numerator*pow(v.denominator,-1,p)%p)
        for c,b in piv.items():
            w=z[c]
            if w:z=[(x-w*y)%p for x,y in zip(z,b)]
        j=next((j for j,x in enumerate(z) if x),None)
        if j is not None:
            z=[x*pow(z[j],-1,p)%p for x in z]
            piv[j]=z; selected.append(i)
    assert len(selected)==len(U[0])
    return selected

def case(a,b,c0,R0,j,d,n,Rvalues,good7=False,local_primes=None):
    # This test family uses ell=1, r=j and
    # G=(D*y+E)^j-Q^j*(R0^j+x), F=D^j*(R^j-R0^j-x).
    L=a+b; D=(a*b)**2; E=a*a+a*b+b*b;Q0=L*c0+a*b
    B=basis(d,n); Bp=basis(d-1,n-j)
    bp=len(Bp); N=len(B)-bp
    assert bp>0 and len(Rvalues)==N
    F={(0,j):D**j,(0,0):-D**j*R0**j,(1,0):-D**j}
    U=build_U(B,Bp,F)
    points=[]
    for R in Rvalues:
        x=R**j-R0**j
        Q0x=Q0+L*x
        y,remainder=divmod(Q0x*R-E,D)
        assert not remainder and gcd(Q0x,D)==1
        assert R**j==R0**j+x
        points.append((x,R))
    Z=[[x**h*R**m for h,m in B] for x,R in points]
    assert all(z==0 for row in matmul(Z,U) for z in row)
    J=[i for i,(h,m) in enumerate(B) if (h-1,m) in Bp]
    assert len(J)==bp
    result=minor_ratio(Z,U,J)
    assert result is not None
    lam,dz,du=result
    assert abs(du)==D**(j*bp)
    power=bsum(B)-bsum(Bp)-j*bp
    assert power>=0 and lam.denominator==1 and lam.numerator%(D**power)==0
    assert power==n*(n+1)//2+sum((j-t)*(d+n-j+t) for t in range(1,j))
    if good7:assert dz%7**(N*(N-1)//2)==0
    # Check independent complementary columns when the new relation minor
    # is nonzero. This verifies the sign convention, not merely one ratio.
    swaps=0
    for i in J:
        for k in range(len(B)):
            if k in J:continue
            J2=sorted(set(J)-{i}|{k})
            v=minor_ratio(Z,U,J2)
            if v is not None:
                assert v[0]==lam;swaps+=1
                break
        if swaps>=2:break
    assert swaps>0
    if local_primes:
        T=transition(B,D,E,L,Q0); Tp=transition(Bp,D,E,L,Q0)
        ZT=matmul(Z,T)
        assert all(Fraction(z).denominator==1 for row in ZT for z in row)
        Uhat=[[x/D**j for x in row] for row in solve(T,matmul(U,Tp))]
        dt,dtp=det_rat(T),det_rat(Tp)
        for p in local_primes:
            assert D%p==0
            assert valuation(dt,p)==-bsum(B)*valuation(D,p)
            assert valuation(dtp,p)==-bsum(Bp)*valuation(D,p)
            Jhat=unit_rows_mod_p(Uhat,p)
            lr,_,ur=minor_ratio(ZT,Uhat,Jhat,integer=False)
            assert valuation(ur,p)==0
            assert lr==lam*dt*D**(j*bp)/dtp
            assert valuation(lr,p)>=0
            if D==100 and d==n==j==1 and p==5: assert valuation(lr,p)==0
    return lam,power,du,points,B,U,Z

def main():
    count=0
    for j in (1,2,3):
        for d,n in product(range(1,4),range(j,j+3)):
            N=len(basis(d,n))-len(basis(d-1,n-j))
            case(2,3,1,5,j,d,n,[5+36*7*t for t in range(1,N+1)],good7=True,
                 local_primes=(2,3) if (j,d,n)==(2,1,2) else None)
            count+=1
    print("finite quotient examples with extracted complementary lambda:",count)
    lam,power,du,points,B,U,Z=case(2,5,1,67,1,1,1,[167,267,119,219],local_primes=(2,5))
    assert lam==-1773158400 and power==1 and du==-100
    assert valuation(lam,5)==valuation(100,5)*power==2
    assert lam%100==0 and lam%10000!=0
    for i in range(len(B)):
        other=minor_ratio(Z,U,[i])
        if other is not None: assert other[0]==lam
    for x,R in points:
        a,b,c=2,5,1+x; Q=a*b+(a+b)*c; k=(Q*R-(a*a+a*b+b*b))//100
        h,err=divmod(R+a*a*k+1,a+b); assert not err
        m=a*k-h
        assert m>0 and k>0 and gcd(a,b)==gcd(a,c)==gcd(b,c)==1
        assert k*a*b*c==m*(a*b+a*c+b*c)+a+b+c
    print("tight quotient:",lam,"power",power,"v_5",valuation(lam,5),
          "D | lambda, D^2 does not divide lambda")
    print("PASS (finite exact tests, not formal general proof)")

if __name__=="__main__":main()
