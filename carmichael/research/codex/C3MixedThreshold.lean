import Std

/- Integer identities for C3-Codex-07. No asymptotic estimate is formalized. -/
namespace C3MixedThreshold
set_option maxHeartbeats 1000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))

theorem lift_row (a b c h t r i j l : Int) :
    (h+r*l)*((b+r*i)*(c+r*j)+a*(b+r*i+c+r*j))-t*(b+r*i+c+r*j)-a =
    h*(b*c+a*(b+c))-t*(b+c)-a +
      r*((h*(a+c)-t)*i+(h*(a+b)-t)*j+(b*c+a*(b+c))*l) +
      r^2*(h*i*j+l*((a+c)*i+(a+b)*j)+r*l*i*j) := by poly_int

theorem dual_identity (a t h v w : Int) :
    (w*t+v*a^2)^2-w*(w*t+v*a^2)+w^2*t -
      w^2*((t-a*h)^2-(t-a*h)+t) =
    a*(v*a+w*h)*((w*t+v*a^2)+w*(t-a*h)-w) := by poly_int

theorem simultaneous_gap (p t : Int) :
    (p^2-p+t)-(t+2) = (p-2)*(p+1) := by poly_int

theorem ramified_identity (b a t : Int) :
    t*b^2+a*b+a^2-a^2*(4*t-1) = (b+2*a)*(t*(b-2*a)+a) := by poly_int

theorem rational_majorant : (27:Int)*192451^2 > 1000000^2 := by decide

-- p in units of tau = 1/100000. All three budgets clear 1/1000.
theorem three_budgets (p : Int) (lo : 214997 ≤ p) (hi : p ≤ 302000) :
    2*p+1+20000+(600000-p) < 2*499900 ∧
    (2*p+1)*1000000+4*192451*(1600002-4*p) < 2*499900*1000000 ∧
    (2*p+1)*3000000+6*192451*(1600002-4*p)+2000000*(600001-p) <
      6*499900*1000000 := by omega

#print axioms lift_row
#print axioms dual_identity
#print axioms rational_majorant
#print axioms three_budgets
end C3MixedThreshold
