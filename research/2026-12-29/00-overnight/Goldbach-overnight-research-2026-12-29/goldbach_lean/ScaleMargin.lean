import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace GoldbachScale

/-- Four-way balance with N=t^4, Q=t, eta=1/t^3. All powers here are
exact real algebra, including sqrt N; this does not assert that the
manuscript error estimates hold uniformly for this parameter choice. -/
theorem four_way (t : ℝ) (ht : 0 < t) :
    t^2*t^4*(1/t^3) = t^3 ∧ t*Real.sqrt (t^4) = t^3 ∧
    (1/t^3)⁻¹ = t^3 ∧ t^4/t = t^3 := by
  have hr : Real.sqrt (t^4) = t^2 := by
    rw [show t^4 = (t^2)^2 by ring, Real.sqrt_sq (sq_nonneg t)]
  rw [hr]
  constructor
  · field_simp [ht.ne']; ring
  constructor
  · ring
  constructor
  · simp
  · field_simp [ht.ne']; ring

/-- Two of the four costs already force the 3/4 power for any Q.
Thus the balance is optimal *for this envelope*. -/
theorem minimax_floor (t Q : ℝ) (ht : 0 < t) (hQ : 0 < Q) :
    t^3 ≤ max (Q*t^2) (t^4/Q) := by
  rcases le_total t Q with h|h
  · apply le_trans _ (le_max_left _ _)
    calc t^3 = t*t^2 := by ring
         _ ≤ Q*t^2 := mul_le_mul_of_nonneg_right h (sq_nonneg t)
  · apply le_trans _ (le_max_right _ _)
    apply (le_div_iff₀ hQ).mpr
    calc t^3*Q ≤ t^3*t := mul_le_mul_of_nonneg_left h (by positivity)
         _ = t^4 := by ring

/-- Finite-N margin test. Inputs R (weighted count), M (main term), Z
(signed remainder), A (error budget) and B (higher prime-power contamination)
are explicitly separated; no analytic estimate is proved by this lemma. -/
theorem margin_test (R M Z A B K : ℝ)
    (hreduction : M+Z-A ≤ R) (hneg : -M+K ≤ Z) (hbudget : A+B < K) :
    0 < R-B := by linarith

end GoldbachScale

#print axioms GoldbachScale.four_way
#print axioms GoldbachScale.minimax_floor
#print axioms GoldbachScale.margin_test
