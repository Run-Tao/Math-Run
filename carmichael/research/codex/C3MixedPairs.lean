import Std

/- Integer identities for C3-Codex-08. No asymptotic estimate is formalized. -/
namespace C3MixedPairs
set_option maxHeartbeats 1000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))

theorem signed_difference (a s b c : Int) :
    (b*(s-b)+a*s)-(c*(s-c)+a*s) = (b-c)*(s-b-c) := by poly_int

theorem full_lift (a b s H z t n i j : Int) :
    (H+n*j+t*z)*((b+n*i)*(s-(b+n*i))+a*s)-(s+a) =
    (H+t*z)*(b*(s-b)+a*s)-(s+a) +
    n*(j*(b*(s-b)+a*s)+(H+t*z)*(s-2*b)*i) +
    n^2*(i*j*(s-2*b)-(H+t*z)*i^2-n*j*i^2) := by poly_int

theorem row_inverse (a b c d x y : Int) :
    d*(a*x+c*y)-c*(b*x+d*y) = (a*d-b*c)*x ∧
    -b*(a*x+c*y)+a*(b*x+d*y) = (a*d-b*c)*y := by
  constructor <;> poly_int

-- Scale all exponents by t. q/t can range over [1/3,1/2].
theorem persistent_margins (t q b g : Int) (ht : 0 < t)
    (hb : 0 ≤ b) (hg : 0 ≤ g) (hq : t ≤ 3*q) (hq' : 2*q ≤ t)
    (mixed : 17*t-12*q ≤ 28*b+20*g) :
    168*(5*t-4*b-4*g)+20*t ≤ 168*10*q ∧
    168*(8*t-11*b-8*g)+18*t ≤ 168*9*q ∧
    168*(8*t-9*b-8*g)+32*t ≤ 168*16*q ∧
    168*(10*t-12*b-8*g)+32*t ≤ 168*16*q := by omega

theorem determinant_slope (t b g : Int) :
    3*(10*t-12*b-8*g)-(13*t-8*b-4*g) = 17*t-28*b-20*g := by omega

theorem lifted_margin (t q b g n : Int) (ht : 100000*n ≤ t) (hn : 0 < n)
    (hq : t ≤ 3*q) (mixed : 17*t-12*q+4*(1000-24)*n ≤ 28*b+20*g) :
    max 0 (17*t-28*b-20*g)+12*21*n ≤ 12*(q-5*n) := by omega

theorem positive_theta (t q b g n : Int)
    (ht : 100000*n ≤ t) (hn : 0 < n) (hq : t ≤ 3*q)
    (hb : 0 ≤ b) (hg : 0 ≤ g) (rows : 8*(q-n) ≤ 10*t-12*b-8*g) :
    0 < 5*t-8*b-4*g := by omega

#print axioms signed_difference
#print axioms full_lift
#print axioms row_inverse
#print axioms persistent_margins
#print axioms determinant_slope
#print axioms lifted_margin
#print axioms positive_theta
end C3MixedPairs
