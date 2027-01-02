import Std

/- Finite integer checks of the two sharp corners in Note 29.
   No analytic estimates or completeness of the vertex list are formalized. -/
namespace C3IntegralQuotient
set_option maxHeartbeats 2000000

-- Scaled numerator for i=6,j=r=3, p=43/25.
def num (a b c m u : Int) : Int :=
  let D := 2*(a+b)
  let J := D + m - a - b - c
  let hx := 6*u + b - 6*(c-a)
  (61*25*3+3*43^2)*u + 625*(6*J-3*D) - 61*25*hx

def denom : Int := (3*25+3*43)^2

def check (t z a b c m u r : Int) : Bool :=
  let D := 2*(a+b)
  let J := D + m - a - b - c
  let w := z-(a+b+c)+u-r
  decide (0<t ∧ 3*z>t ∧ 528*z<179*t ∧
    0<a ∧ a<b ∧ b=c ∧ c<m ∧ 2*a>b ∧ m<a+b+c ∧
    a+b+c+3*m=t ∧ b+m=z ∧ a-b+2*m≥z ∧
    6*a+2*m≥3*z ∧ 3*a+b+c+2*m≥3*z ∧
    a-3*b+5*m=2*z ∧ c≤a+m-b ∧ 8*m+5*(a-b)>4*z ∧
    0<u ∧ u<c ∧ 0<r ∧ 23447*r=14497*u+11450*J-8950*D ∧
    w≥r ∧ w≥m-a-b ∧ 22*w≥u ∧ 22*w≥m-a ∧
    w*denom≥num a b c m u)

theorem first :
    check 3914821320900000 1320114166350000 513739010550000
      559260188700000 559260188700000 760853977650000 343628220186791 15736868527441 = true
    ∧ (86: Int)*1320114166350000 = 29*3914821320900000 := by decide

theorem limiting :
    check 6489718704 2188371255 851707611 927102672
      927102672 1261268583 569578700 26018500 = true
    ∧ (309034224: Int)*2188371255 = 104208155*6489718704
    ∧ (2188371255: Int) = 851707611+2*927102672-569578700+2*26018500
    ∧ num 851707611 927102672 927102672 1261268583 569578700 = 26018500*denom := by decide

theorem opposite_slopes :
    (2: Int)*14497>23447 ∧
    (14497-23447)*denom + 23447*((61*25*3+3*43^2)-61*25*6)<0 := by decide

theorem examples :
    (3: Int)*4 + 5*3 = 27 ∧
    (3: Int)*10 + 5*7 + 4 = 69 ∧
    (8: Int)*725 + 5*(3*155-528) = 5485 ∧
    (5485: Int)*528 > 179*14784 := by decide

#print axioms first
#print axioms limiting
#print axioms opposite_slopes
#print axioms examples
end C3IntegralQuotient
