import Std

/- Integer identities for C3-Codex-19. No asymptotic estimate is formalized. -/
namespace C3CenterLists
set_option maxHeartbeats 2000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))


theorem scale_factor (a k m : Int) :
    a^2*k-a*(a*k-m)=a*m := by poly_int

theorem common_divisors (a k m f : Int) (hh : f ∣ a*k-m) :
    f ∣ a*m ↔ f ∣ a^2*k := by
  have ha : f ∣ a*(a*k-m) := by
    obtain ⟨z, hz⟩ := hh
    refine ⟨a*z, ?_⟩
    rw [hz]
    poly_int
  constructor
  · intro hm
    have sum := Int.dvd_add hm ha
    have e : a*m+a*(a*k-m) = a^2*k := by poly_int
    rwa [e] at sum
  · intro hk
    have diff := Int.dvd_sub hk ha
    rwa [scale_factor] at diff

theorem actual_reduction (a s q m k : Int) :
    (a*k-m)*q-s*(a*m+1)-a = a*q*k-(q+a*s)*m-(a+s) := by poly_int

theorem actual_sum (a q s h k : Int)
    (hh : h*(q+a*s)=(1+a^2*k)*s+a) : a+s = h*(q+a*s)-a^2*k*s := by
  rw [hh]
  poly_int

theorem scale_divisor (a q s h k f : Int)
    (hh : h*(q+a*s)=(1+a^2*k)*s+a)
    (hf : f ∣ h) (hk : f ∣ a^2*k) : f ∣ a+s := by
  rw [actual_sum a q s h k hh]
  obtain ⟨z, hz⟩ := hf
  obtain ⟨w, hw⟩ := hk
  refine ⟨z*(q+a*s)-w*s, ?_⟩
  rw [hz, hw]
  poly_int

theorem determinant (u v w z d t : Int) :
    d*u*(t*z+1)-t*w*(d*v+1)=d*t*(u*z-w*v)+d*u-t*w := by poly_int

theorem determinant_line (u v w z j : Int) :
    u*(z+j*v)-(w+j*u)*v=u*z-w*v := by poly_int

theorem near_step (u v w z d t j : Int) :
    d*u*(t*(z+j*v)+1)-t*(w+j*u)*(d*v+1) =
    d*u*(t*z+1)-t*w*(d*v+1)-t*u*j := by poly_int

theorem equal_slope (u v d t : Int) :
    d*u*(t*v+1)-t*u*(d*v+1)=(d-t)*u := by poly_int

theorem short_product (u d t w j v e r : Int) :
    (w*d-t*(w*j+r))*u =
    w*(d*t*e+d*u-t*(v+j*u))+t*(w*(v-d*e)-r*u) := by poly_int

-- Exponents are scaled by three.
theorem actual_budget (T0 D : Int) :
    (12*T0+D)+9*T0-D=21*T0 := by omega

theorem list_budget (T0 D : Int) :
    (9*T0-3*D)+2*(12*T0+D)-9*T0+D=24*T0 := by omega

theorem anchor_budget (T0 D : Int) :
    (12*T0+D)+9*T0+(3*T0-D)=24*T0 := by omega

#print axioms scale_factor
#print axioms common_divisors
#print axioms actual_reduction
#print axioms actual_sum
#print axioms scale_divisor
#print axioms determinant
#print axioms determinant_line
#print axioms near_step
#print axioms equal_slope
#print axioms short_product
#print axioms actual_budget
#print axioms list_budget
#print axioms anchor_budget
end C3CenterLists
