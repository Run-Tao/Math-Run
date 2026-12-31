import Std

/- Integer identities for C3-Codex-11. No asymptotic estimate is formalized. -/
namespace C3RowStrips
set_option maxHeartbeats 1000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))

theorem split_disc (a b c d : Int) :
    (a*d+b*c)^2 - 4*(a*c)*(b*d) = (a*d-b*c)^2 := by poly_int

theorem gap_identity (H S P k r t : Int) :
    (H*r^2+2*S*P*k*r-3*P^2*k^2) - (H*t^2+2*S*P*k*t-3*P^2*k^2)
      = (r-t)*((H*r+S*P*k)+(H*t+S*P*k)) := by poly_int

theorem root_identity (H S P k r : Int) :
    (H*r+S*P*k)^2 - H*(H*r^2+2*S*P*k*r-3*P^2*k^2)
      = (S^2+3*H)*(P*k)^2 := by poly_int

theorem inertia (x y z : Int) :
    (-x+y+z)^2 + 3*((x-y+z)^2+4*x*y)
      = 4*((x+z)^2+(x+z)*(y-z)+(y-z)^2) := by poly_int

def delta (x y z k r : Int) :=
  ((x-y+z)^2+4*x*y)*r^2+2*(-x+y+z)*(x*y*z)*k*r-3*(x*y*z)^2*k^2

theorem ref_a (x y z k : Int) :
    delta x y z k (k*x*y) = (k*x*y*(x+y))^2 := by
  unfold delta
  poly_int

theorem ref_b (x y z k : Int) :
    delta x y z k (k*x*z) = (k*x*z*(x+z))^2 := by
  unfold delta
  poly_int

theorem ref_c (x y z k : Int) :
    delta x y z k (-k*y*z) = (k*y*z*(y-z))^2 := by
  unfold delta
  poly_int

-- All symbols here are scaled logarithms. D, U are the thresholds in (3).
theorem exponents (a b c m R K X Z target D U : Int)
    (hK : K = m-a) (hX : 2*X = a+b+c+R-m-2*c)
    (hZ : 2*Z = a+b+c+R-m-2*a) (ht : 3*target = 3*m+a+b+c)
    (hD : 15*D = 18*m+14*a-4*b+8*c)
    (hU : 6*U = 6*m+18*a-6*b-5*(a+b+c)+9*(m-R)) :
    8*target = 2*K+4*b+5*D ∧ 2*target = K+U+b+c+2*Z+X := by omega

#print axioms split_disc
#print axioms gap_identity
#print axioms root_identity
#print axioms inertia
#print axioms ref_a
#print axioms ref_b
#print axioms ref_c
#print axioms exponents
end C3RowStrips
