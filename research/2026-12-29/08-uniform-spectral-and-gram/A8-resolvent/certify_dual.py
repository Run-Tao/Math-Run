"""Exact rational certificates. No floating-point arithmetic in any asserted inequality."""
from fractions import Fraction as F
from math import factorial
import json
from functools import lru_cache
from pathlib import Path

Q=10**12
def floor_out(x): return F((x*Q).__floor__(), Q)
def ceil_out(x): return F((x*Q).__ceil__(), Q)
def add(x,y): return x[0]+y[0],x[1]+y[1]
def mul(x,y):
    v=[a*b for a in x for b in y];return min(v),max(v)
def scale(x,a):return tuple(sorted((x[0]*a,x[1]*a)))
def point(x):return x,x

@lru_cache(None)
def tay(x,fn):
    """Taylor degree 80 about zero with Lagrange remainder.
    On x>=0, each derivative of exp(-x), sin x, cos x has |.|<=1.
    """
    n=80
    coeff={'exp':(1,-1),'cos':(1,0,-1,0),'sin':(0,1,0,-1)}[fn]
    term=F(1);v=F(0)
    for j in range(n+1):
      v+=coeff[j%len(coeff)]*term
      term*=x/F(j+1)
    e=abs(term)
    return floor_out(v-e),ceil_out(v+e)

D=F(69,50)
G=F(12)
H=F(7,200)
SPECS=[
  (1,-H,[(7,6,F(9,4)),(7,7,F(3,2))]),
  (-1,-F(23,1000),[(6,8,F(33,20)),(7,7,F(2))])]
def r2_budget(a,b):
  return F(3,4*a)+F(a,4*(a*a+4*b*b))+F(1,8)
def r2_kernel(a,b,d,g):
  x=a+d
  return x/F(2)*(1/(x*x+(b-g)**2)+1/(x*x+(b+g)**2))

def cert_duals():
  # e^(-1.38) < 13/50 from exp Taylor lower bound.
  assert sum(D**k/F(factorial(k)) for k in range(6))>F(50,13)
  # Derivatives (in d or g) of LHS <= (13/50)*(1+H*(5+12)).
  # Derivatives of each kernel <= 1/(a+d)^2 <= 1/49.
  assert F(13,50)*(1+H*17)+F(15,4*49)<F(1,2)
  # For all d>=6, g<=12, x=a+d>=12 and |b+-g|<=20,
  # y^2<=3*x^2; hence each r>=1/(4*(d+7)).
  # Total weights >= 73/20.  (d+7)(1+H(d+12))exp(-d) decreases
  # for d>=6: derivative of its log =1/(d+7)+H/(1+H(d+12))-1<0.
  assert 1/F(13)+H<1
  e6=tay(F(6),'exp')[1]
  assert 13*(1+18*H)*e6<F(73,80)
  # Grid step 1/50 fits exactly on d=69/50..6, g=0..12.
  ds=[F(i,50) for i in range(69,301)]
  gs=[F(i,50) for i in range(601)]
  out=[]
  for sign,h,rows in SPECS:
    min_slack=F(100);where=None
    for d in ds:
      ed=tay(d,'exp')
      for g in gs:
        c=tay(g,'cos');s=tay(g,'sin')
        v=add(scale(c,sign-h*d),scale(s,-h*g))
        ub=mul(ed,v)[1]
        rhs=sum(p*r2_kernel(a,b,d,g) for a,b,p in rows)
        margin=rhs-ub
        assert margin>=F(3,250),(sign,d,g,margin)
        if margin<min_slack:min_slack=margin;where=(d,g)
    cost=sum(p*r2_budget(a,b) for a,b,p in rows)
    assert cost<F(451,500)
    out.append({'sign':sign,'h':str(h),'rows':[(a,b,str(p)) for a,b,p in rows],
      'grid_points':len(ds)*len(gs),'certified_grid_slack_at_least':'3/250',
      'certified_continuous_slack_at_least':'1/500',
      'min_exact_grid_slack_floor_1e12':str(floor_out(min_slack)),
      'min_grid_at':[str(x) for x in where],
      'budget':str(cost),'budget_upper':'451/500','tail':'d>=6 analytic'})
  return out

def r_ub(xlo,xhi,ylo):
  # max x/(x^2+y^2) over x in [xlo,xhi], |y|>=ylo
  assert xlo>0 and ylo>=0
  x=min(max(ylo,xlo),xhi)
  return x/(x*x+ylo*ylo)
def abs_min(l,h):
  if l<=0<=h:return F(0)
  return min(abs(l),abs(h))
def atan_bounds(x,n=16):
   # alternating arctan series for 0<=x<=1; n even gives lower partial sum.
   v=sum((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(n))
   next_term=x**(2*n+1)/F(2*n+1)
   if n%2==0:return v,v+next_term
   return v-next_term,v

def endpoint_certificates():
   # Machin's identity, pi=16 arctan(1/5)-4 arctan(1/239).
   a=atan_bounds(F(1,5)); b=atan_bounds(F(1,239))
   pil,pih=16*a[0]-4*b[1],16*a[1]-4*b[0]
   assert pil>F(314159,100000) and pih<F(314160,100000)
   pil,pih=F(314159,100000),F(314160,100000)
   phi_lo,phi_hi=F(22,100),F(23,100)
   for phi,sign in [(phi_lo,1),(phi_hi,-1)]:
       sl,sh=tay(phi,'sin');cl,ch=tay(phi,'cos')
       al,ah=(pil-phi)*sl/ch,(pih-phi)*sh/cl
       ratio=mul((2*cl,2*ch),(tay(ah,'exp')[0],tay(al,'exp')[1]))
       if sign==1: assert ratio[0]>1
       else: assert ratio[1]<1
   assert pil-phi_hi>F(291,100) and pih-phi_lo<F(293,100)
   assert 2*tay(phi_hi,'cos')[0]*tay(F(33,50),'exp')[0]>1
   assert 2*tay(phi_lo,'cos')[1]*tay(F(17,25),'exp')[1]<1
   assert 2*tay(F(99,100),'exp')[1]<1
   # DH d_e in (0,69/50], D=4 log((19/5)/d_e).
   # D>=4; at d_e=69/50, D<4.1. Ratio tail/d_e increases
   # with u=d_e/(19/5), since derivative of u^3(22-4log u)
   # equals u^2(62-12log u)>0 for 0<u<1.
   u=F(69,190)
   assert tay(F(1),'exp')[0]>u>tay(F(41,40),'exp')[1]
   bound=F(3,8)*u**4*F(261,10)/F(69,50)
   assert bound<F(1,8)
   assert 1/(1+F(69,50))-F(1,8)>F(1,4)
   return {'phi_interval':[str(phi_lo),str(phi_hi)],
     'pi_bounds':[str(pil),str(pih)],'DH_tail_over_exception_parameter_upper':str(bound)}

def certify_pair():
  dlo,dhi=F(33,50),F(17,25)
  glo,ghi=F(291,100),F(293,100)
  # Small a<=1: one denominator has |b+g|>=2.91, so R <= 1/(a+dlo)+1/(2*glo).
  # 3/(4a)-1/(a+dlo) >= (3*dlo/4-1/4)/(1+dlo).
  assert (3*dlo/4-F(1,4))/(1+dlo)>=1/(2*glo)-F(1,8)
  # Large a>=16, R<=2/a<=1/8; b>=16, each term <=1/(2*|b +- g|).
  assert 1/(16-ghi)<F(1,8)
  mn=F(100);where=None;n=0
  for i in range(10,160):
    al,ah=F(i,10),F(i+1,10)
    xl,xh=al+dlo,ah+dhi
    for j in range(160):
      bl,bh=F(j,10),F(j+1,10)
      y1=abs_min(bl-ghi,bh-glo);y2=bl+glo
      lhs=r_ub(xl,xh,y1)+r_ub(xl,xh,y2)
      # a/(a^2+4b^2) has a single maximum in a>=0;
      # min in a-interval is at an endpoint, and decreases in b>=0.
      rhs=F(3,4)/ah+F(1,8)+min(al/(al*al+4*bh*bh),ah/(ah*ah+4*bh*bh))/4
      gap=rhs-lhs
      assert gap>F(1,100),(al,bl,gap)
      n+=1
      if gap<mn:mn=gap;where=(al,bl)
  return {'compact_boxes':n,'compact_gap_gt':'1/100','min_gap_floor_1e12':str(floor_out(mn)),
    'min_box_lower_corner':[str(x) for x in where], 'parameter_d':[str(dlo),str(dhi)],
    'parameter_g':[str(glo),str(ghi)],'outside':'a<=1, a>=16 and |b|>=16 analytically'}

if __name__=='__main__':
 data={'duals':cert_duals(),'double_root_all_R2':certify_pair(), 'endpoint_checks':endpoint_certificates()}
 print(json.dumps(data,indent=2))
 Path(__file__).with_name('certificate_results.json').write_text(json.dumps(data,indent=2)+'\n')
