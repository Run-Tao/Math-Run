import Std

/- Integer identities for C3-Codex-10. No asymptotic estimate is formalized. -/
namespace C3NonlinearMixed
set_option maxHeartbeats 1000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))

theorem conic_division (a b c t A B C D E F : Int) :
    t^2*(A*b^2+B*b*c+C*c^2+D*b+E*c+F) =
      (t^2*(A-B+C)*b^2+t*(-a*B+2*a*C+t*D-t*E)*b+a^2*C-a*t*E+t^2*F) +
      (t*(b+c)+a)*(t*B*b+C*(t*(c-b)-a)+t*E) := by poly_int

theorem conic_base (a b c t : Int) :
    t*(b*c+a*(b+c))+(t*b^2+a*b+a^2) =
      (t*(b+c)+a)*(b+a) := by poly_int

theorem multiplier_count (d : Int) :
    (d+1)*(d+2)*(d+3)-d*(d-1)*(d-2) = 3*(3*d^2+3*d+2) := by poly_int

theorem simplex_weight (d : Int) :
    (d+3)*(d+2)*(d+1)*d-d*(d-1)*(d-2)*(d-3) =
      12*(d^3+d) := by poly_int

theorem delta_coefficient : 27*(192450:Int)^2 < 1000000^2 ∧
    27*(192451:Int)^2 > 1000000^2 ∧
    5*192450*1000 - 500*1000000 - 500000 - 8*192451 >
      450*1000000 := by decide

-- 2*(16-5p) < (5-p)*sqrt(27) at p=627/500.
theorem explicit_threshold :
    (2*(16*500-5*627):Int)^2 < 27*(5*500-627)^2 := by decide

-- For p=P/T, tau=U/T. Use the upper rational bound on 1/sqrt(27).
theorem persistent_budget (P T U : Int) (pos : 0 < T)
    (hi : 100*P ≤ 304*T) (small : 100000*U ≤ T) :
    6000000*(5*T-P) - 3000000*U - 10000000*T -
       6*192451*(16*T-5*P+4*U) > 780000*T := by omega

#print axioms conic_division
#print axioms conic_base
#print axioms multiplier_count
#print axioms simplex_weight
#print axioms delta_coefficient
#print axioms explicit_threshold
#print axioms persistent_budget
end C3NonlinearMixed
