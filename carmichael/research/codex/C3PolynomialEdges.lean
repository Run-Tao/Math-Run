import Std

/- Integer identities for C3-Codex-09. No asymptotic estimate is formalized. -/
namespace C3PolynomialEdges
set_option maxHeartbeats 1000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))

theorem exact_edge (a b c t h : Int) :
    (b+c)*(h*(a+b)-t)-(h*b^2+a) =
    h*(b*c+a*(b+c))-t*(b+c)-a := by poly_int

theorem line_identity (a b c t h : Int) :
    (c+a)*(h*(a+b)-t)-(t*b+a^2*h+a*(1-t)) =
    h*(b*c+a*(b+c))-t*(b+c)-a := by poly_int

theorem line_remainder (a b t h : Int) :
    (a+b)*(t*b+a^2*h+a*(1-t))-a^2*(h*(a+b)-t) =
    t*b^2+a*b+a^2 := by poly_int

theorem bad_support (a b t : Int) :
    4*(t*b^2+a*b+a^2) = (b+2*a)^2+(4*t-1)*b^2 := by poly_int

theorem line_divisor (b c u v a h : Int) :
    b*c*(u*h-v*a)-u*(b+c) = u*(h*b*c-(b+c))-v*b*c*a := by poly_int

theorem delta_linear (a k : Int) :
    4*(1+a^2*k)-1 = 4*a^2*k+3 := by poly_int

theorem budgets (t eta y : Int)
    (hi : eta ≤ 2*t) (lo : t+eta ≤ y) (cap : y ≤ 4*t) :
    2*(7*t+y) ≤ 24*t-eta ∧ 25*t-y ≤ 24*t-eta ∧
    22*t ≤ 24*t-eta := by omega

theorem perturbed_caps (w s : Int) (hw : 0 < w) (small : s ≤ w) :
    3*s ≤ 6*w ∧ 2*s ≤ 3*w ∧ 5*s ≤ 5*w ∧ 6*s ≤ 10*w := by omega

#print axioms exact_edge
#print axioms line_identity
#print axioms line_remainder
#print axioms bad_support
#print axioms line_divisor
#print axioms delta_linear
#print axioms budgets
#print axioms perturbed_caps
end C3PolynomialEdges
