import Std

/- The signed determinant identities only. No assertion about the
   distribution of the remaining inverses is made here. -/
namespace C3TwoIntegers
set_option maxHeartbeats 1000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> omega))

variable (a b c d f q r t l : Int)
variable (hq : q ≠ 0)
variable (h12 : q*r=a*b*d+a-b)
variable (h23 : q*t=b*c*f+b-c)
variable (h13 : q*l=a*c*(d+f)+a-c)

include hq h12 h23 h13 in
theorem syzygy : b*l=a*t+c*r := by
  apply Int.eq_of_mul_eq_mul_left hq
  calc
    q*(b*l) = b*(q*l) := by poly_int
    _ = a*(q*t)+c*(q*r) := by rw [h13,h23,h12]; poly_int
    _ = q*(a*t+c*r) := by poly_int

include hq h12 h23 h13 in
theorem signed_lift : (a*t)*d-(c*r)*f = r+t-l := by
  apply Int.eq_of_mul_eq_mul_left hq
  calc
    q*((a*t)*d-(c*r)*f) = a*(q*t)*d-c*(q*r)*f := by poly_int
    _ = q*r+q*t-q*l := by rw [h12,h13,h23]; poly_int
    _ = q*(r+t-l) := by poly_int

include hq h12 h23 h13 in
theorem primitive_congruence : c*r ∣ (a*t)*d - (r+t-l) := by
  have hs := signed_lift a b c d f q r t l hq h12 h23 h13
  exact ⟨f, by omega⟩

theorem small_area (a b c r t l : Int) (h : b*l=a*t+c*r) :
    (c-a)*r=(b-a)*l-a*(r+t-l) := by
  calc
    _ = b*l-a*t-a*r := by rw [h]; poly_int
    _ = _ := by poly_int

#print axioms syzygy
#print axioms signed_lift
#print axioms primitive_congruence
#print axioms small_area
end C3TwoIntegers
