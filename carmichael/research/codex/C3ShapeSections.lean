import Std

/- Integer identities for C3-Codex-17. No asymptotic estimate is formalized. -/
namespace C3ShapeSections
set_option maxHeartbeats 2000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))


theorem level_digit (a b c k m : Int) :
    (a*k-m)*(a*b+a*c+b*c)-((1+a^2*k)*(b+c)+a) =
    k*a*b*c-m*(a*b+a*c+b*c)-(a+b+c) := by poly_int

theorem product_shift (a b c : Int) :
    (a+b)*(a+c) = a*b+a*c+b*c + a^2 := by poly_int

theorem pole_sum (a b c h L : Int) (hr : h*(a*(b+c)+b*c) = L*(b+c)+a) :
    L*(b+c)+a = (a*(b+c)+b*c)*h := by rw [← hr, Int.mul_comm h]

theorem pole_product (a b c h L : Int) (hr : h*(a*(b+c)+b*c) = L*(b+c)+a) :
    L*(b*c)-a^2 = (L-h*a)*(a*(b+c)+b*c) := by
  calc
    _ = (L-h*a)*(a*(b+c)+b*c) + a*(h*(a*(b+c)+b*c)-(L*(b+c)+a)) := by poly_int
    _ = _ := by rw [hr]; simp

theorem conic_divisor (V Q L h j : Int) (hq : Q ≠ 0)
    (hn : L = h*Q) (hg : V*Q + L*j = 0) : h ∣ V := by
  have hz : (V+h*j)*Q = 0 := by
    calc
      _ = V*Q+(h*Q)*j := by poly_int
      _ = 0 := by rw [← hn]; exact hg
  have hv := (Int.mul_eq_zero.mp hz).resolve_right hq
  refine ⟨-j, ?_⟩
  rw [Int.mul_neg]
  omega

theorem signed_factorization (a b c h r : Int) :
    (h*b+r)*(h*c+r)-(r^2+a*h) = h*(h*b*c+r*(b+c)-a) := by poly_int

theorem fixed_minimum (a b c h L : Int) :
    (h*a-L+h*b)*(b+c)-(a+h*b^2) =
    h*(a*(b+c)+b*c)-L*(b+c)-a := by poly_int

theorem fixed_level (a b c k m : Int) :
    (a*b)^2*k+(a+b)^2-a*b -
      (a*b*k-(a+b)*m-1)*(a*b+(a+b)*c) =
    -(a+b)*(k*a*b*c-m*(a*b+(a+b)*c)-(a+b+c)) := by poly_int

-- All variables here are integer exponents with a common denominator.
theorem nonvertical_cap (A B C M X N : Int)
    (hx : A+B+C+3*M ≤ X) (hm : A ≤ M)
    (hb : N ≤ A+B) (hc : 3*N ≤ 3*A+C) : 4*N ≤ X := by omega

theorem first_cap (A B C M X : Int) (hx : A+B+C+3*M ≤ X)
    (hm : M ≤ A+B+C) : 4*M ≤ X := by omega

theorem fixed_minimum_cap (A B C M X N : Int)
    (hx : A+B+C+3*M ≤ X) (hbc : B ≤ C)
    (hv : N ≤ B+C) (hh : N ≤ M+A) (hk : N ≤ M+B-A) : 7*N ≤ 2*X := by omega

theorem cap_tie : 7*(2+2 : Int) = 2*(1+2+2+3*3) := by decide

#print axioms level_digit
#print axioms product_shift
#print axioms pole_sum
#print axioms pole_product
#print axioms conic_divisor
#print axioms signed_factorization
#print axioms fixed_minimum
#print axioms fixed_level
#print axioms nonvertical_cap
#print axioms first_cap
#print axioms fixed_minimum_cap
#print axioms cap_tie
end C3ShapeSections
