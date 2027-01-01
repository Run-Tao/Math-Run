import Std

/- Integer identities for C3-Codex-16. No asymptotic estimate is formalized. -/
namespace C3FirstResiduePairs
set_option maxHeartbeats 2000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))


def residual (a b c k m u : Int) :=
  k*(a*b*c) - m*(a*b+(a+b)*c) - u*(a+b+c)

def chart (a b k m u : Int) := a*b*k - (a+b)*m - u

theorem signed_lift (a b c k m u : Int) :
    chart a b k m u*c - (a*b*m + u*(a+b)) = residual a b c k m u := by
  unfold chart residual
  poly_int

theorem first_congruence (a b c k m u : Int) :
    chart a b k m u*(c+a) - u*b - a^2*(b*k-m) = residual a b c k m u := by
  unfold chart residual
  poly_int

theorem second_congruence (a b c k m u : Int) :
    chart a b k m u*(c+b) - u*a - b^2*(a*k-m) = residual a b c k m u := by
  unfold chart residual
  poly_int

theorem inverse_free (a b k m u : Int) :
    (chart a b k m u+u)*(b-a) = (a*k-m)*b^2 - (b*k-m)*a^2 := by
  unfold chart
  poly_int

theorem full_resultant (a b c k m u : Int) :
    chart a b k m u*(a*b+(a+b)*c) - ((a*b)^2*k+u*((a+b)^2-a*b)) =
    (a+b)*residual a b c k m u := by
  unfold chart residual
  poly_int

theorem reconstruction (a b c k m u z : Int)
    (h1 : z*c = a*b*m+u*(a+b)) (h2 : a*b*k = (a+b)*m+u+z) :
    residual a b c k m u = 0 := by
  have h : residual a b c k m u =
      (a*b*k - ((a+b)*m+u+z))*c + (z*c - (a*b*m+u*(a+b))) := by
    unfold residual
    poly_int
  rw [h, h1, h2]
  simp

theorem signed_shift (q s x k m u l : Int) :
    q*(k+(q+s*x)*l)-s*(m+q*x*l)-u = q*k-s*m-u+q^2*l := by poly_int

theorem resultant_shift (q s x k u l : Int) :
    q^2*(k+l*(q+s*x))+u*(s^2-q) =
    q^2*k+u*(s^2-q)+q^2*l*(q+s*x) := by poly_int

theorem pole_substitution (q s a k u : Int) :
    s*((u+a^2*k)*s+u*a) - (q^2*k+u*(s^2-q)) =
    (q+s*a)*(u+(s*a-q)*k) := by poly_int

-- Exponents multiplied by 6 after writing d = D/T0.
theorem moment_one (T0 D : Int) :
    (18*T0-6*D)+18*T0+(6*T0+8*D)=42*T0+2*D := by omega

theorem moment_pair (T0 D : Int) (hd : 2*D ≤ T0) :
    (18*T0-6*D)+18*T0+(6*T0+8*D)+(3*T0+4*D) ≤ 48*T0 := by omega

theorem moment_pole (T0 D : Int) (h0 : 0 ≤ T0) (hd : 2*D ≤ T0) :
    36*T0+(6*T0+8*D) ≤ 48*T0 := by omega

#print axioms signed_lift
#print axioms first_congruence
#print axioms second_congruence
#print axioms inverse_free
#print axioms full_resultant
#print axioms reconstruction
#print axioms signed_shift
#print axioms resultant_shift
#print axioms pole_substitution
#print axioms moment_one
#print axioms moment_pair
#print axioms moment_pole
end C3FirstResiduePairs
