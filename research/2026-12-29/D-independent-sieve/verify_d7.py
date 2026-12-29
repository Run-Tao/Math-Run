"""Integer certificate for a lower Darboux sum on the ordered four-prime simplex.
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
                units += (2*min(a,n//2-dhi)*scale)//((a+1)*(b+1)*(c+1)*dhi)
                cnt+=1
    assert Fraction(units,scale)>Fraction(21016,100000)
    return {"meshDenominator":n,"boxCount":cnt,"integerLowerNumerator":units,
            "denominator":scale,"certifiedGreaterThan":"0.21016"}
def verify_ramp():
    from itertools import combinations_with_replacement
    n=0
    for t in combinations_with_replacement(range(1,14),4):
        S=sum(t)
        cent2=sum((-1)**sum((bits>>i)&1 for i in range(4))*
                 max(0,S-2*sum(t[i] for i in range(4) if bits>>i&1)) for bits in range(16))
        assert -cent2==2*min(2*t[0],max(0,S-2*t[3]))
        n+=1
    return n
print(json.dumps({"certificate":certify(),"exactFourFactorIdentityCases":verify_ramp()},indent=2))