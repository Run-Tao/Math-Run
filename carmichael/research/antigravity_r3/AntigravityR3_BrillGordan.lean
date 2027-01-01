import Std

/- Exact integer identities and rational budget inequalities for Round 3
   (Brill-Gordan / Hodge-star + Mahler excess-height determinant on Codex-07).
   No analytic, asymptotic, Mahler-measure, or point-counting theorem is formalized here. -/
namespace AntigravityR3BrillGordan
set_option maxHeartbeats 1000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))

-- 6 * (binom(D+3, 3) - binom(D, 3)) = 3 * (3*D^2 + 3*D + 2), i.e., n = (3*D^2 + 3*D + 2)/2.
theorem simplex_count_diff (D : Int) :
    (D + 3) * (D + 2) * (D + 1) - D * (D - 1) * (D - 2) =
    3 * (3 * D ^ 2 + 3 * D + 2) := by poly_int

-- 24 * (binom(D+3, 4) - binom(D, 4)) = 12 * (D^3 + D), i.e., Delta S / L = (D^3 + D)/2.
theorem simplex_weight_diff (D : Int) :
    (D + 3) * (D + 2) * (D + 1) * D - D * (D - 1) * (D - 2) * (D - 3) =
    12 * (D ^ 3 + D) := by poly_int

-- Expanded lifted cubic around an occupied anchor (h*Q - N = 0).
theorem lift_cubic_anchor (a b c h t r i j l : Int) :
    (h + r * l) * ((b + r * i) * (c + r * j) + a * (b + r * i + c + r * j)) -
      t * (b + r * i + c + r * j) - a =
    (h * (b * c + a * (b + c)) - t * (b + c) - a) +
      r * ((h * (a + c) - t) * i + (h * (a + b) - t) * j + (b * c + a * (b + c)) * l) +
      r ^ 2 * (h * i * j + (a + b) * j * l + (a + c) * i * l) +
      r ^ 3 * (i * j * l) := by poly_int

-- Algebraic identities for global content divisibility c0 * e | gcd(U, V, Q) | gcd(P, 4t-1).
theorem edge_sq_identity (a b c h t : Int) :
    (b + c) * (h * b - (t - a * h)) - (h * b ^ 2 + a) =
    h * (b * c + a * (b + c)) - (t * (b + c) + a) := by poly_int

theorem u_times_q_identity (a b c h t : Int) :
    (a + b) * (h * (b * c + a * (b + c))) - t * (b * c + a * (b + c)) -
      (a + b) * (h * (b * c + a * (b + c)) - (t * (b + c) + a)) =
    t * b ^ 2 + a * b + a ^ 2 := by poly_int

theorem neg_two_a_eval (a b t : Int) :
    t * b ^ 2 + a * b + a ^ 2 - a ^ 2 * (4 * t - 1) =
    (b + 2 * a) * (t * (b - 2 * a) + a) := by poly_int

theorem resultant_4t_minus_1 (a b t : Int) :
    (2 * t - 1) * (b + 2 * a) - ((2 * t - 1) * b - a) = a * (4 * t - 1) := by poly_int

-- Exact rational majorant: 1/sqrt(27) < 192451/1000000.
theorem rational_majorant_27 : (27 : Int) * 192451 ^ 2 > 1000000 ^ 2 := by decide

-- Exponent combination: L = 16 - 4p + 2*tau, H_F = 16 - 2p - tau
-- => 3*L - H_F = 32 - 10p + 7*tau  (in units of tau = 1/100000).
theorem excess_height_numerator (p tau : Int) :
    3 * (1600000 - 4 * p + 2 * tau) - (1600000 - 2 * p - tau) =
    3200000 - 10 * p + 7 * tau := by omega

-- All three budgets clear margin 6/1000 (= 600 in units of tau = 1/100000)
-- across the entire interval [63/50 - 3*tau, 302/100].
theorem brill_gordan_budgets (p : Int) (lo : 125997 ≤ p) (hi : p ≤ 302000) :
    -- (1) low-rank R3 < 1: p + tau/2 + (6 - p)/2 < 5 - 6/1000
    2 * p + 1 + (600000 - p) < 2 * 499400 ∧
    -- (2) non-persistent: p + tau/2 + 2 * R_hi < 5 - 6/1000
    (2 * p + 1) * 1000000 + 2 * 192451 * (3200007 - 10 * p) < 2 * 499400 * 1000000 ∧
    -- (3) persistent deg >= 3: p + tau/2 + R_hi + (6 - p + tau)/3 < 5 - 6/1000
    (2 * p + 1) * 3000000 + 3 * 192451 * (3200007 - 10 * p) + 2000000 * (600001 - p) <
      6 * 499400 * 1000000 := by omega

-- Extra slack check: even with H_F = 16 - 2p - 2*tau (so 3L - H_F = 32 - 10p + 8*tau),
-- margin at p = 63/50 - 3*tau still strictly clears 6/1000!
theorem brill_gordan_budgets_extra_tau (p : Int) (lo : 125997 ≤ p) (hi : p ≤ 302000) :
    (2 * p + 1) * 1000000 + 2 * 192451 * (3200008 - 10 * p) < 2 * 499400 * 1000000 := by omega

-- Tight rational bracketing of the critical endpoint (tau = 1/100000, u = 192451/10^6):
-- p = 125305 clears 5, p = 125304 does not!
theorem brill_gordan_crit_bracket :
    (2 * (125305 : Int) + 1) * 1000000 + 2 * 192451 * (3200007 - 10 * 125305) <
      2 * 500000 * 1000000 ∧
    (2 * (125304 : Int) + 1) * 1000000 + 2 * 192451 * (3200007 - 10 * 125304) >
      2 * 500000 * 1000000 := by decide

-- Also ideal (tau = 0) rational bracket of (32 - 5*sqrt(27))/(10 - sqrt(27)) in (1.253003, 1.253004):
-- Equivalently, check exact algebraic inequality 5 - p - (32 - 10p)/sqrt(27) > 0 at p=1253004/1e6
-- and < 0 at p=1253003/1e6:
-- (32 - 10p)^2 vs 27*(5 - p)^2  (both sides > 0 for p < 3.2).
theorem ideal_p_min_bracket :
    (32000000 - 10 * (1253004 : Int)) ^ 2 < 27 * (5000000 - 1253004) ^ 2 ∧
    (32000000 - 10 * (1253003 : Int)) ^ 2 > 27 * (5000000 - 1253003) ^ 2 := by decide

#print axioms simplex_count_diff
#print axioms simplex_weight_diff
#print axioms lift_cubic_anchor
#print axioms edge_sq_identity
#print axioms u_times_q_identity
#print axioms neg_two_a_eval
#print axioms resultant_4t_minus_1
#print axioms rational_majorant_27
#print axioms excess_height_numerator
#print axioms brill_gordan_budgets
#print axioms brill_gordan_budgets_extra_tau
#print axioms brill_gordan_crit_bracket
#print axioms ideal_p_min_bracket
end AntigravityR3BrillGordan
