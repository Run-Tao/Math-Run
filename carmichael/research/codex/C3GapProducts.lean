import Std

/- Integer identities for C3-Codex-06. No asymptotic estimate is formalized. -/
namespace C3GapProducts
set_option maxHeartbeats 1000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))

theorem exact_gap (a b c h t : Int) :
    h*((b+c)^2+4*a*(b+c))-4*t*(b+c)-4*a-h*(c-b)^2 =
    4*(h*(b*c+a*(b+c))-(t*(b+c)+a)) := by poly_int

theorem residue_polynomial (a b k m l w : Int) :
    l*a*k*b^2+(w-2*l)*b+(2*w-l)*a =
     l*((a*k-m)*b^2-2*(a*m+1)*b-a) + (l*m*b+w)*(b+2*a) := by poly_int

theorem overlap_class (a b l w m : Int) :
    l*b-(w-l)*a = l*((a*m+1)*b+a)-a*(l*m*b+w) := by poly_int

theorem overlap_projection (a b l w t : Int) :
    l^2*(t*b^2+a*b+a^2) - a^2*(t*(w-l)^2+l*w) =
    (l*b-(w-l)*a)*(t*(l*b+(w-l)*a)+a*l) := by poly_int

theorem lift_identity (a h s r t i j : Int) :
    (h+r*j)*((s+r*i)^2+4*a*(s+r*i))-4*t*(s+r*i)-4*a =
    h*(s^2+4*a*s)-4*t*s-4*a +
    r*((2*h*(s+2*a)-4*t)*i+s*(s+4*a)*j) +
    r^2*(h*i^2+2*j*i*(s+2*a)+r*j*i^2) := by poly_int

theorem derivative_control (a b t : Int) :
    2*t*b+a=2*t*(b+2*a)-a*(4*t-1) := by poly_int

theorem weight_identity (j d : Int) :
    (5*d-j)*(7*d+j) = 35*d^2-2*d*j-j^2 := by poly_int

theorem graph_margin : (175:Int)*50^2 < 32*117^2 := by decide
theorem split_cost : (7:Int)*25+2+121 = 12*25-2 := by decide

#print axioms exact_gap
#print axioms residue_polynomial
#print axioms overlap_projection
#print axioms lift_identity
end C3GapProducts
