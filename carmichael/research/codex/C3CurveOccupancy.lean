import Std

/- Integer identities for C3-Codex-14. No asymptotic estimate is formalized. -/
namespace C3CurveOccupancy
set_option maxHeartbeats 2000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))

theorem divisor_transition (a k q s : Int) :
    s*((1+a^2*k)*s+a)-(q^2*k+s^2-q) =
    (q+s*a)*(1+(s*a-q)*k) := by poly_int

theorem specialized (q s u z g k D : Int) :
    q^2*(k*g+u)-q*s*(z+s*D)+s^2*(g+q*D)-(q^2*k+s^2-q)*g =
    q*(q*u+g-s*z) := by poly_int

theorem curve_lift (a q s u z g k D : Int) :
    s*((k*g+u)*a^2+(z+s*D)*a+g+q*D)
       -g*((1+a^2*k)*s+a)-(q+s*a)*(u*a+s*D) =
    a*(s*z-g-q*u) := by poly_int

def W (s g h D : Int) := -g*h-s*D
def F (s g h D u z k : Int) :=
  u*(W s g h D*h+z*h+D-u)-k*(W s g h D)^2

theorem projection (q s u z g k D h : Int) :
    (k*g+u)*(W s g h D)^2+u*(z+s*D)*(W s g h D)+u^2*(g+q*D)
         +g*F s g h D u z k = u*D*(q*u+g-s*z) := by
  unfold F W
  poly_int

theorem expanded (s u z g k D h : Int) :
    F s g h D u z k = -(u*g+k*g^2)*h^2
       +(u*(z-s*D)-2*k*g*s*D)*h + u*(D-u)-k*s^2*D^2 := by
  unfold F W
  poly_int

private theorem self_nonneg (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h' : 0 ≤ -x := by omega
    have hn := Int.mul_nonneg h' h'
    simpa only [Int.neg_mul, Int.mul_neg, Int.neg_neg] using hn

theorem uniform_weight (w : Int) :
    16*w-w^2 ≤ 64 := by
  have h : 0 ≤ (w-8)*(w-8) := self_nonneg _
  have he : (w-8)*(w-8) = w^2-16*w+64 := by poly_int
  omega

-- Logarithmic exponents multiplied by 100 for W and v.
theorem weight_gap (w : Int) (hw : w ≤ 816) :
    1800*w-w^2 < 900*894 := by
  have h : 0 ≤ (816-w)*(816-w) := self_nonneg _
  have he : (816-w)*(816-w) = w^2-1632*w+665856 := by poly_int
  omega

theorem projected_margin (v : Int) (hv : v ≤ 102) :
    3*(1500+15*v-2*1095) < 25*v := by omega

theorem monomial_gap (i j v : Nat) (hv : 100 ≤ v) (hh : v ≤ 102)
    (hw : 300*i+v*j < 900) : 300*i+v*j ≤ 816 := by
  have l := Nat.mul_le_mul_right j hv
  have r := Nat.mul_le_mul_right j hh
  omega

#print axioms divisor_transition
#print axioms specialized
#print axioms curve_lift
#print axioms projection
#print axioms expanded
#print axioms uniform_weight
#print axioms weight_gap
#print axioms projected_margin
#print axioms monomial_gap
end C3CurveOccupancy
