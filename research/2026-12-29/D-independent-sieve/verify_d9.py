"""Integer certificate for a lower squared-energy Darboux sum on the ordered four-prime simplex.
Numerical quadrature diagnostics are optional; no rounding is used by the certificate."""
import json
from fractions import Fraction
def certify(n=600,scale=10**14):
    assert n%2==0
    units=cnt=0
    for a in range(1,n//4):
        for b in range(a+1,(n-a)//3+1):
            for c in range(max(b+1,n//2-a-b+1),(n-a-b-4)//2+1):
                dhi=n-a-b-c;dlo=dhi-3
                assert a+1<=b and b+1<=c and c+1<=dlo and dhi<n//2
                units += ((2*min(a,n//2-dhi))**2*scale)//(n*(a+1)*(b+1)*(c+1)*dhi)
                cnt+=1

    return {"meshDenominator":n,"boxCount":cnt,"integerLowerNumerator":units,
            "denominator":scale,"decimalDisplay":str(units/scale)}

import sys
ret=certify(int(sys.argv[1]),10**20)
print(ret)
if ret["meshDenominator"]==1000: assert ret["integerLowerNumerator"]==3230561070383122648
# ln 2 = 2 atanh(1/3) rigorously from below:
l2=sum(2*Fraction(1,3)**(2*i+1)/(2*i+1) for i in range(23))
if ret["meshDenominator"]==1000:
 assert 4*(Fraction(3,4)-l2-Fraction(ret["integerLowerNumerator"],10**20))<Fraction(9819,100000)
 print("centered even k>=6 energy cap: certified < 0.09819")
