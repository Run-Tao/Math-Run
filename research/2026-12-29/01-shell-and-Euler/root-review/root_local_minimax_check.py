"""Exact finite check of the general t minimax extremal family (not a proof of optimality)."""
from fractions import Fraction as Q
from math import factorial
import json
out=[]
for d in range(1,15):
    for t in [Q(0),Q(1,8),Q(1,4),Q(1,2),Q(3,4),Q(1)]:
        c=[Q(1)]+[-(k-t)*t**(k-1)/factorial(k) for k in range(1,d+1)]
        assert all(v<=0 for v in c[1:])
        assert sum(c)==t**d/factorial(d)
        m=[Q(d)]
        for k in range(1,d+2):
            if k<=d:
                mk=-sum(c[j]*m[k-j] for j in range(1,k))-k*c[k]
            else:
                mk=-sum(c[j]*m[k-j] for j in range(1,d+1))
            m.append(mk)
        eta=(d+1-t)*t**d/factorial(d)
        assert m[1]==1-t
        assert all(m[k]==1 for k in range(2,d+1))
        assert 1-m[d+1]==eta
        assert all(Q(0)<=mk<=1 for mk in m[1:])
        out.append({"d":d,"t":str(t),"first_trace":str(m[1]),"last_defect":str(1-m[d+1]),"positive_at_one":sum(c)>0})
print(json.dumps({"exact_cases":len(out),"all_checks":True,"rows":out},indent=2))
