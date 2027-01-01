import Std

/- Integer identities for C3-Codex-18. No asymptotic estimate is formalized. -/
namespace C3LiftedLoci
set_option maxHeartbeats 2000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))


def shape (a b c : Int) := a*b+a*c+b*c
def equation (a b c m k : Int) := k*a*b*c-m*shape a b c-(a+b+c)

theorem substitution (a b c m k : Int) (hr : equation a b c m k = 0) :
    m*shape a b c = k*a*b*c-a-b-c := by
  unfold equation at hr
  omega

theorem switched_level (a b c m k : Int) :
    (a*k-m)*shape a b c-(b+c)-a-a^2*(b+c)*k = equation a b c m k := by
  unfold equation shape
  poly_int

theorem switch_back (a b c k h : Int) :
    equation a b c (a*k-h) k =
    h*shape a b c-a^2*(b+c)*k-(b+c)-a := by
  unfold equation shape
  poly_int

theorem lower_digit (a b c h k : Int) :
    (b+c)*(h*(a+b)-1-a^2*k)-(a+h*b^2) =
    h*shape a b c-a^2*(b+c)*k-(b+c)-a := by
  unfold shape
  poly_int

theorem quadratic_progression (a b h k ell : Int)
    (hx : ell = h*(a+b)-1-a^2*k) : a^2 ∣ h*b-1-ell+a*h := by
  refine ⟨k, ?_⟩
  rw [hx]
  poly_int

theorem divisor_pair (a b c h r : Int) :
    (h*b+r)*(h*c+r)-(r^2+a*h)=h*(h*b*c+r*(b+c)-a) := by poly_int

theorem progression_difference (a b b' h k k' : Int)
    (he : h*(a+b)-1-a^2*k = h*(a+b')-1-a^2*k') :
    h*(b-b') = a^2*(k-k') := by
  simp only [Int.mul_add, Int.mul_sub] at *
  omega

-- The next identities are for integer exponents with the same scale.
theorem envelopes (A B C R : Int) (h1 : 2*R ≤ B) (h2 : 3*R ≤ C)
    (h3 : 2*R ≤ 4*A-B) : 6*R ≤ A+B+C := by omega

theorem regular_cap (V M N X R : Int) (hx : V+3*M ≤ X) (hn : N ≤ V)
    (hm : N ≤ M+R) (hr : 6*R ≤ V) : 7*N ≤ 2*X := by omega

theorem whole_levels (A B C M N : Int) (hbc : B ≤ C) (hm : A ≤ M)
    (hk : N ≤ A+B) (hh : N ≤ 2*A+M-B) :
    3*N ≤ 3*M+A+B+C := by omega

theorem switched_scale (A B M : Int) :
    A+(A+M-B)+(B-2*A) = M := by omega

theorem tie : 7*(1+2+3 : Int) = 2*(1+2+3+3*5) := by decide

#print axioms substitution
#print axioms switched_level
#print axioms switch_back
#print axioms lower_digit
#print axioms quadratic_progression
#print axioms divisor_pair
#print axioms progression_difference
#print axioms envelopes
#print axioms regular_cap
#print axioms whole_levels
#print axioms switched_scale
#print axioms tie
end C3LiftedLoci
