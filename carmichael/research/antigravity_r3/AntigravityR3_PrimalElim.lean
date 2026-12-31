import Std

/- Exact integer identities and budget inequalities for Round 3 IDEA 5
   (2D (b, h) / (c, h) elimination for primal forms dividing U or V, threshold 1 + eta).
   Also records the exact even-g counterexample (1,3,5,12,19,7) -> U=8, V=22, g=2
   and the proof that b + 2a stays odd whenever b is odd.
   No asymptotic or analytic estimate is formalized here. -/
namespace AntigravityR3PrimalElim
set_option maxHeartbeats 1500000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))

theorem c_mul_u (a b c h t : Int) :
    c * (h * (a + b) - t) - ((t - a * h) * b + a) =
    h * (b * c + a * (b + c)) - (t * (b + c) + a) := by poly_int

theorem psi_eq_w_u (a b c h t lam mu : Int) :
    (lam * b * (h * (a + b) - t) + mu * ((t - a * h) * b + a)) -
      (lam * b + mu * c) * (h * (a + b) - t) =
    -mu * (h * (b * c + a * (b + c)) - (t * (b + c) + a)) := by poly_int

theorem line_L_eq (a b c h t : Int) :
    (t * b + a ^ 2 * h + a * (1 - t)) - (c + a) * (h * (a + b) - t) =
    -(h * (b * c + a * (b + c)) - (t * (b + c) + a)) := by poly_int

theorem a2_u_plus_R (a b h t : Int) :
    a ^ 2 * (h * (a + b) - t) + (t * b ^ 2 + a * b + a ^ 2) =
    (a + b) * (t * b + a ^ 2 * h + a * (1 - t)) := by poly_int

theorem dpsi_db (a b h t lam mu : Int) :
    lam * (h * (a + b) - t) + lam * b * h + mu * (t - a * h) =
    (lam + mu) * h * b + (lam - mu) * (h * (a + b) - t) := by poly_int

theorem dpsi_dh_gap (a b : Int) :
    b * ((-1 : Int) * b + ((-1 : Int) - 1) * a) = -b * (b + 2 * a) := by poly_int

-- Exact Bezout witness for U(tau) | Res_tau(U, L) and closed form -(t*B1^2 + w*B1 + w^2).
theorem resultant_bezout_identity (a b0 h0 t u v tau : Int) :
    let w := t * u + a ^ 2 * v
    let L0 := t * b0 + a ^ 2 * h0 + a * (1 - t)
    let B1 := a * (v * b0 - u * h0) - u * (1 - t)
    let c2 := u * v
    let c1 := v * (a + b0) + u * h0
    let c0 := h0 * (a + b0) - t
    let Ut := c2 * tau ^ 2 + c1 * tau + c0
    let Lt := w * tau + L0
    w ^ 2 * Ut - Lt * (w * c2 * tau + (w * c1 - L0 * c2)) =
    -(t * B1 ^ 2 + w * B1 + w ^ 2) := by
  dsimp only
  have h_rem :
      (t * u + a ^ 2 * v) ^ 2 * (h0 * (a + b0) - t) -
        (t * b0 + a ^ 2 * h0 + a * (1 - t)) * (t * u + a ^ 2 * v) * (v * (a + b0) + u * h0) +
        (t * b0 + a ^ 2 * h0 + a * (1 - t)) ^ 2 * (u * v) =
      -(t * (a * (v * b0 - u * h0) - u * (1 - t)) ^ 2 +
        (t * u + a ^ 2 * v) * (a * (v * b0 - u * h0) - u * (1 - t)) +
        (t * u + a ^ 2 * v) ^ 2) := by poly_int
  have h_div :
      (t * u + a ^ 2 * v) ^ 2 * ((u * v) * tau ^ 2 + (v * (a + b0) + u * h0) * tau + (h0 * (a + b0) - t)) -
        ((t * u + a ^ 2 * v) * tau + (t * b0 + a ^ 2 * h0 + a * (1 - t))) *
          ((t * u + a ^ 2 * v) * (u * v) * tau +
            ((t * u + a ^ 2 * v) * (v * (a + b0) + u * h0) -
              (t * b0 + a ^ 2 * h0 + a * (1 - t)) * (u * v))) =
      (t * u + a ^ 2 * v) ^ 2 * (h0 * (a + b0) - t) -
        (t * b0 + a ^ 2 * h0 + a * (1 - t)) * (t * u + a ^ 2 * v) * (v * (a + b0) + u * h0) +
        (t * b0 + a ^ 2 * h0 + a * (1 - t)) ^ 2 * (u * v) := by poly_int
  exact Eq.trans h_div h_rem

-- Strict positivity of the quadratic norm form for t >= 1 and (B1, w) != (0, 0).
theorem res_quadratic_pos_identity (t B1 w : Int) :
    4 * (t * B1 ^ 2 + w * B1 + w ^ 2) = (2 * w + B1) ^ 2 + (4 * t - 1) * B1 ^ 2 := by poly_int

-- Correction to #72 parenthetical: g can be even, e.g. (a,b,c,m,k,h) = (1,3,5,12,19,7).
theorem even_g_counterexample :
    19 * (1 * 3 * 5) = 12 * (1 * 3 + 3 * 5 + 5 * 1) + (1 + 3 + 5) ∧
    (7 * 3 - (1 * 12 + 1) : Int) = 8 ∧
    (7 * 5 - (1 * 12 + 1) : Int) = 22 ∧
    Int.gcd 8 22 = 2 ∧
    (3 + 2 * 1) % 2 = 1 := by decide

-- Whenever b is odd (forced when 2 | g since b === c mod 2 and gcd(b, c) = 1), b + 2a is odd.
theorem odd_b_implies_odd_b_plus_2a (a b : Int) (hb : b % 2 = 1) :
    (b + 2 * a) % 2 = 1 := by omega

-- Also verify 4t - 1 is always odd and positive for t >= 1.
theorem four_t_minus_1_odd_pos (t : Int) (ht : t ≥ 1) :
    (4 * t - 1) % 2 = 1 ∧ 4 * t - 1 ≥ 3 := by omega

-- IDEA 5 exponent budget: on 1 + eta <= p <= 302/100 (scaled by 100000),
-- both 7 + p < 12 - eta/2 and 12.5 - p/2 <= 12 - eta/2 hold.
theorem primal_elim_budget (p eta : Int)
    (lo : 100000 + eta ≤ p) (hi : p ≤ 302000) :
    2 * (700000 + p) < 2 * 1200000 - eta ∧
    2500000 - p ≤ 2 * 1200000 - eta := by omega

#print axioms c_mul_u
#print axioms psi_eq_w_u
#print axioms line_L_eq
#print axioms a2_u_plus_R
#print axioms dpsi_db
#print axioms dpsi_dh_gap
#print axioms resultant_bezout_identity
#print axioms res_quadratic_pos_identity
#print axioms even_g_counterexample
#print axioms odd_b_implies_odd_b_plus_2a
#print axioms four_t_minus_1_odd_pos
#print axioms primal_elim_budget
end AntigravityR3PrimalElim
