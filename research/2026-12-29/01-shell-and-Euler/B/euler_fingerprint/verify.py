"""Certify first half-departure by a 160-bit outward-rounded recurrence.
Python >=3.8; no non-standard dependencies. Equality is handled exactly."""
from math import factorial, log, e
from fractions import Fraction
import json
from collections import deque

def check(d):
    D=factorial(d); S=1<<160
    weights=[(j-1)*(D//factorial(j)) for j in range(2,d+1)]
    q=deque([(0,0)]+[(S,S)]*(d-1),maxlen=d)
    for k in range(d+1,3*D+2):
        t=list(q)
        lo=sum(w*t[d-j][0] for j,w in enumerate(weights,2))//D
        hi=(sum(w*t[d-j][1] for j,w in enumerate(weights,2))+D-1)//D
        if k==d+1:
            exact=Fraction(1)-Fraction(1,factorial(d-1))
            assert lo*exact.denominator<=exact.numerator*S<=hi*exact.denominator
        if hi*2<=S: return {'d':d,'T':k,'factorial':D,'T_over_factorial':k/D,'max_width_at_crossing':(hi-lo)/S}
        assert lo*2>S, (d,k,'increase interval precision')
        q.append((lo,hi))
    raise AssertionError('crossing bound')
if __name__=='__main__':
    print(json.dumps({'first_k_at_least_2_with_mk_le_half':[check(d) for d in range(2,10)], 'predicted_limit':e*log(2)}, indent=2))
