import numpy as np
from scipy.optimize import linprog
import sys
def solve(d0,G,s,physical=False,step=.1,dmax=5):
    ds=np.arange(d0,dmax+step*.5,step); gs=np.arange(0,G+step*.5,step)
    d,g=np.meshgrid(ds,gs,indexing='ij')
    d=d.ravel();g=g.ravel()
    pairs=[(a,b) for a in [.5,1,2,3,4,5,6,7,8,10,12,16,20,24] for b in np.arange(0,G+1,1.)]
    rows=[];bounds=[];rnames=[]
    for a,b in pairs:
      x=a+d
      rows.append(.5*x*(1/(x*x+(b-g)**2)+1/(x*x+(b+g)**2)))
      bounds.append(3/(4*a)+a/(4*(a*a+4*b*b))+.125)
      rnames.append((a,b))
    if physical:
      for t in np.arange(.5,2.01,.1):
        if abs(t-1)<1e-6:continue
        row=np.exp(-d*t)*np.cos(g*t)
        rows.extend([row,-row]);bounds.extend([1,1])
        rnames.extend([('pos',t),('neg',t)])
    der=np.exp(-d)*(-d*np.cos(g)-g*np.sin(g))
    val=s*np.exp(-d)*np.cos(g)
    sol=linprog(-val,A_ub=np.array(rows),b_ub=bounds,A_eq=[der],b_eq=[0],bounds=(0,None),method='highs')
    if not sol.success:return [sol.message]
    pts=[(float(d[i]),float(g[i]),float(sol.x[i])) for i in np.flatnonzero(sol.x>1e-5)]
    duals=[(rnames[i],float(-sol.ineqlin.marginals[i])) for i in np.flatnonzero(-sol.ineqlin.marginals>1e-5)]
    return {'opt':-sol.fun,'h':float(sol.eqlin.marginals[0]),'pts':pts,'duals':duals,'d_min':d0,'G':G,'s':s,'physical':physical}
if __name__=='__main__':
    for G in [4,8,12,16]:
      for d0 in [.3,.5,.7,.8,1.,1.2,1.4,1.6]:
        for s in [-1,1]:
          print(solve(d0,G,s,False,step=.2),flush=True)
