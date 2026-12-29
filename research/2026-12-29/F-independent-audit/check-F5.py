"""Exact integer/rational certificate. All comparisons below apply to the integrals,
not a random sample. Standard library only. Runtime ~seconds on an ordinary CPU."""
from fractions import Fraction as F
from math import factorial
D=10**10
def dn(x): return (x.numerator*D)//x.denominator
def up(x): return -dn(-x)
def flo(x): return F(dn(x),D)
def cei(x): return F(up(x),D)

def atan(x,n=10):
    if x<0:
        l,h=atan(-x,n)
        return -h,-l
    assert 0<=x<=F(1,2)
    y=x; s=0
    for j in range(2*n):
        s+=(y if j%2==0 else -y)/(2*j+1)
        y*=x*x
    return flo(s),cei(s+y/(4*n+1))

# Machin's identity: pi=16 atan(1/5)-4 atan(1/239).
A,B=atan(F(1,5)); C,E=atan(F(1,239))
pi0=16*A-4*E; pi1=16*B-4*C
assert 3<pi0<pi1<4
Ah,Bh=atan(F(1,2))
def atan_unit(x):
    l,h=atan((2*x-1)/(2+x))
    return max(F(0),Ah+l),Bh+h

def signed_mag(k,G=768):
    # t=1/u on [1,infty), leaving two integrals over [0,1].
    aa=[atan_unit(F(j,G)) for j in range(G+1)]
    l=h=F(0)
    for j in range(G):
        x=F(j,G); y=F(j+1,G)
        l+=flo(aa[j][0]**k/y**2)+flo((pi0/2-aa[j+1][1])**k)
        h+=cei(aa[j+1][1]**k/x**2 if j else y**(k-2))+cei((pi1/2-aa[j][0])**k)
    c=F(2**(k-1),G*factorial(k))
    return flo(c*l/pi1),cei(c*h/pi0)

# log lower bound at rational x>=1. Extract binary exponent; positive
# atanh series for the mantissa and for ln2. No library logarithm used.
def log_mant(m):
    z=(m-1)/(m+1); y=z;s=0
    for n in range(8):
        s+=dn(2*y/(2*n+1))
        y*=z*z
    return s
ln2i=log_mant(F(2))
def log_rat_i(p,q):
    assert p>=q>0
    e=p.bit_length()-q.bit_length()
    if p<q<<e: e-=1
    return e*ln2i+log_mant(F(p,q<<e))

def witness(k,T,G=8,J=15):
    # [T/2,3T/2] in mesh 1/G; interpolate nothing, minorize on the whole cell.
    val=F(0); h=F(1,G)
    for j in range(T*G//2,3*T*G//2):
        z=F(0); y=F(j+1,G)
        for m in range(1,J+1,2):
            b=m*T*G
            p=G*G+(b+j)**2
            q=G*G+max(abs(b-j),abs(b-j-1))**2
            # ratio for log cannot be <1 over this positive frequency interval
            if p>q:z+=F(log_rat_i(p,q),D*m)
        z=flo(z/pi1)
        val+=flo(z**k/y**2)
    return flo(F(2**(k-1),factorial(k))*val*h/pi1)
if __name__=='__main__':
    mags={k:signed_mag(k) for k in (6,8,10,12)}
    ws={k:witness(k,T) for k,T in [(8,32),(10,64),(12,256)]}
    result=F(ln2i,D)+mags[6][0]+(ws[8]-mags[8][1]+ws[10]+mags[10][0]+ws[12]-mags[12][1])/2
    for k,(a,b) in mags.items():print('signed magnitude interval',k,a,b)
    for k,w in ws.items():print('witness lower',k,w)
    print('rigorous coefficient lower',result,float(result))
    assert result>F(751,1000)
