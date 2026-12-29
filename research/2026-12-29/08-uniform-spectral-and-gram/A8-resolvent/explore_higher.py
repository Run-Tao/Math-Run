"""Only exploratory floating-point test, NOT a proof of all RP constraints."""
import numpy as np
from scipy.optimize import brentq, differential_evolution
from math import comb
import json
from pathlib import Path
phi=brentq(lambda x:(np.pi-x)*np.tan(x)-np.log(2*np.cos(x)),.22,.23)
d=np.log(2*np.cos(phi));g=np.pi-phi
def excess(z,m):
  a,b=z;x=a+d
  w=np.array([1]+[2*comb(2*m,m-k)/comb(2*m,m) for k in range(1,m+1)])
  odd=np.arange(1,m+1,2);even=np.arange(2,m+1,2);bb=odd*b
  r=x/(x*x+(bb-g)**2)+x/(x*x+(bb+g)**2)
  lhs=(w[odd]*r).sum();rhs=1/a+(w[even]*a/(a*a+even**2*b*b)).sum()+w[odd].sum()/8
  return (lhs-rhs)/w[odd].sum()
result={'status':'exploratory only, no uniform RP conclusion', 'phi':float(phi),'d':float(d),'g':float(g),'tests':[]}
for m in range(1,21):
    res=differential_evolution(lambda z:-excess(z,m),[(.04,32),(0,20)],seed=0,popsize=12,maxiter=150,tol=1e-9)
    result['tests'].append({'power':m,'largest_numeric_excess':float(-res.fun),'a':float(res.x[0]),'b':float(res.x[1])})
print(json.dumps(result,indent=2))
Path(__file__).with_name('exploratory_higher.json').write_text(json.dumps(result,indent=2)+'\n')
