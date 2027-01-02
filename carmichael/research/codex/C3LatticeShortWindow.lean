import Std

/- Selected exact algebra for Codex 30–33. No analytic estimates, Fourier
   inequalities or completeness of the box cover are formalized. -/
namespace C3LatticeShortWindow
set_option maxHeartbeats 2000000

theorem latticePoint (v L w s z : Int) (h : v*w - s = L*z) :
    v*v*w + (L*L-v)*s = L*(v*z+L*s) := by
  have e := congrArg (fun t : Int => v*t) h
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul,
    Int.mul_left_comm, Int.mul_comm, Int.mul_assoc] at e ⊢
  omega

-- A homogeneous cubic with Taylor divisibilities at the distinguished point.
theorem cubicValue (a b c d L s y z : Int) (h : y = L*z) :
    L*L*L ∣ a*y*y*y + b*L*y*y*s + c*L*L*y*s*s + d*L*L*L*s*s*s := by
  refine ⟨a*z*z*z+b*z*z*s+c*z*s*s+d*s*s*s, ?_⟩
  rw [h]
  simp only [Int.mul_add, Int.mul_left_comm, Int.mul_comm, Int.mul_assoc]

-- Denominators can be cancelled by an explicit Bezout identity.
theorem clearDenom (x L D a b t : Int) (h : a*D+b*L = 1) (e : D*x = L*t) :
    L ∣ x := by
  refine ⟨a*t+b*x, ?_⟩
  calc
    x = (a*D+b*L)*x := by rw [h, Int.one_mul]
    _ = a*(D*x)+b*L*x := by rw [Int.add_mul, Int.mul_assoc a D x]
    _ = L*(a*t+b*x) := by
      rw [e]
      simp only [Int.mul_add, Int.mul_left_comm, Int.mul_comm, Int.mul_assoc]

-- Corrected transposed estimate uses interpolation to the constant coefficient.
theorem transposedExponent (r h a B u : Int) :
    r*B+(r-h)*(a+a-B)+h*(u-a) = r*a+r*a+h*(B+u-a-a-a) := by
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub,
    Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

theorem areaLine (q s x y u v : Int) :
    (q*u-s*v)*(y-1)-v*(q*x-s*y) = q*(u*y-v*x)-(q*u-s*v) := by
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub, Int.mul_one,
    Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

theorem gapFactor (d L a b : Int) :
    (d*a-L)*(d*b+L) = d*(d*(a*b)-(b-a)*L)-L*L := by
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub,
    Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

-- Two same-ratio congruences force a zero determinant at small size.
theorem smallMultiple (n L k : Int) (pos : 0 < L)
    (lo : -L < n) (hi : n < L) (h : n = L*k) : n = 0 := by
  by_cases hp : 1 ≤ k
  · have aux := Int.mul_le_mul_of_nonneg_left hp (Int.le_of_lt pos)
    rw [Int.mul_one] at aux
    omega
  by_cases hm : k ≤ -1
  · have aux := Int.mul_le_mul_of_nonneg_left hm (Int.le_of_lt pos)
    rw [Int.mul_neg, Int.mul_one] at aux
    omega
  have zero : k = 0 := by omega
  rw [h, zero, Int.mul_zero]

theorem rectangleMultiple (x y z w b c L h k : Int)
    (e : b*x-c*z=L*h) (f : b*y-c*w=L*k) :
    b*(x*w-y*z)=L*(h*w-k*z) := by
  calc
    _ = (b*x-c*z)*w - (b*y-c*w)*z := by
      simp only [Int.sub_mul, Int.mul_sub, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
      omega
    _ = _ := by rw [e,f,Int.mul_sub L,Int.mul_assoc L,Int.mul_assoc L]

def denom : Int := (3*25+4*49)^2
def corner (t z a b c m u r : Int) : Bool :=
  let D := 2*(a+b)
  let J := D+m-a-b-c
  let w := z-a-b-c+u-r
  let hx := 4*D-7*(b+c-u)
  let num := (73*25*3+4*49^2)*u + 625*(7*J-3*D) - 73*25*hx
  decide (0<t ∧ 3*z>t ∧ 309034224*z<104208155*t ∧
    0<a ∧ a<b ∧ b=c ∧ c<m ∧ m<a+b+c ∧ b+m-a<4*a ∧
    a+b+c+3*m=t ∧ b+m=z ∧ a-b+2*m≥z ∧
    6*a+2*m≥3*z ∧ 3*a+b+c+2*m≥3*z ∧
    2*z=a-3*b+5*m ∧ 0<u ∧ u<c ∧ 0<r ∧
    23447*r=14497*u+11450*J-8950*D ∧
    w≥r ∧ w≥m-a-b ∧ 30*w≥u ∧ 30*w≥m-a ∧
    w*denom≥num)

theorem corners :
    corner 734711815341000000 247635209136000000 96765018696000000
      104958830763000000 104958830763000000 142676378373000000
      63821108302184659 2386731700461509 = true ∧
    corner 613688768 206842485 80831137 87669824 87669824
      119172661 53298500 1985100 = true ∧
    (807:Int)*247635209136000000 = 272*734711815341000000 ∧
    (206842485:Int)=80831137+2*87669824-53298500+2*1985100 ∧
    (1985100:Int)*denom =
      (73*25*3+4*49^2)*53298500+
      625*(7*(2*(80831137+87669824)+119172661-80831137-2*87669824)
      -3*2*(80831137+87669824))-
      73*25*(8*(80831137+87669824)-7*(2*87669824-53298500)) := by decide

theorem localBudgets :
    (1849:Int)*2180<1063*4000 ∧ (37:Int)*2180<1063*80 ∧
    (1063:Int)<1090 ∧ (44:Int)+7-5=2*34-17-5 ∧
    (34:Int)+49-18-5=60 ∧ (39:Int)+13+3*12=88 ∧
    (2:Int)*12<26 ∧ (2:Int)*26-32>12 := by decide

#print axioms latticePoint
#print axioms cubicValue
#print axioms clearDenom
#print axioms transposedExponent
#print axioms areaLine
#print axioms gapFactor
#print axioms smallMultiple
#print axioms rectangleMultiple
#print axioms corners
#print axioms localBudgets
end C3LatticeShortWindow
