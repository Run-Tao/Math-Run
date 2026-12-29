from fractions import Fraction as F
from math import factorial
import json

def coeffs(d, z):
    m=[0,0]+[1+z]*(d-2)+[1-z,1-z]
    a=[F(1)]
    for n in range(1,d+2):
        a.append(-sum(m[k]*a[n-k] for k in range(1,n+1))/n)
    return a
def run(d):
    unit=F(1,factorial(d-1))
    lo,hi=0*unit,unit
    assert coeffs(d,lo)[-1]<0<=coeffs(d,hi)[-1]
    for _ in range(38):
        mid=(lo+hi)/2
        if coeffs(d,mid)[-1]<0: lo=mid
        else: hi=mid
    a=coeffs(d,hi); last=1-hi+(d+1)*a[-1]
    assert min(-x for x in a[1:-1])>=0
    assert sum(a[:-1])>0
    assert abs(last-1)<=hi
    return {'d':d,'certified_ratio_upper':str(hi/unit),'ratio_decimal':float(hi/unit),'d_factorial_times_P1':float(factorial(d)*sum(a[:-1]))}
if __name__=='__main__':
    print(json.dumps([run(d) for d in (3,4,5,6,8,10,12,16,20)],indent=2))
