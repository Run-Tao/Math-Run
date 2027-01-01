import Std

/- Integer identities for C3-Codex-15. No asymptotic estimate is formalized. -/
namespace C3HarmonicWindows
set_option maxHeartbeats 2000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))


theorem cone_square (a b c d : Int) :
    (a-b)^2-(c+d)^2 =
    a^2+b^2-c^2-d^2-2*(a*b+c*d) := by poly_int

theorem shared_factor (g q r u v : Int) :
    (g*q*u^2)*(g*r*v^2) = (q*r)*(g*u*v)^2 := by poly_int

theorem nearest_norm (h m d e : Int) (hh : h ≠ 0)
    (he : m^2-4*h^2*d = m^2-4*h^2*e) : d = e := by
  have hn : 4*h^2 ≠ 0 := by
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
    exact Int.mul_ne_zero (by decide) (Int.mul_ne_zero hh hh)
  exact Int.eq_of_mul_eq_mul_left hn (by omega)

theorem gap_identity (a q v : Int) :
    (q*(v+a)^2-q*v^2-a^2*q)^2-4*a^2*q*(q*v^2) = 0 := by poly_int

theorem pair_norm (p r u v q : Int) :
    (p-r)^2-4*q*(u-v)^2 =
    p^2+r^2-2*p*r-4*q*(u^2+v^2-2*u*v) := by poly_int

theorem unordered_pair (x y z t : Int) (hs : x+y=z+t) (hp : x*y=z*t) :
    x = z ∨ x = t := by
  have eq : (x-z)*(x-t) = 0 := by
    calc
      _ = x*x - x*(z+t) + z*t := by poly_int
      _ = 0 := by rw [← hs, ← hp]; poly_int
  rcases Int.mul_eq_zero.mp eq with h | h
  · left; omega
  · right; omega

-- Multiply exponent differences by 108. The symbols T0, d and m
-- stand for the common unit, delta and eta after clearing denominators.
theorem full_zero_mode (T0 d m : Int) :
    108*(7*T0) + 36*d + (144*T0-10*d-54*m) - (144*T0+26*d)
      = 756*T0-54*m := by omega

theorem full_short_progression (T0 d m : Int) :
    540*T0+15*d+(216*T0-15*d-81*m) = 756*T0-81*m := by omega

theorem margin (T0 m : Int) (hm : 0 ≤ m) :
    756*T0-81*m ≤ 756*T0-54*m := by omega

#print axioms cone_square
#print axioms shared_factor
#print axioms nearest_norm
#print axioms gap_identity
#print axioms pair_norm
#print axioms unordered_pair
#print axioms full_zero_mode
#print axioms full_short_progression
#print axioms margin
end C3HarmonicWindows
