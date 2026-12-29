import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DensityArithmetic

/-- The algebraic exponent-envelope bound. D(x)=3(1-x)/(2-x)
is merely an explicitly specified function here: the zero-density
theorem itself is NOT assumed or proved by this Lean certificate. -/
theorem density_bound (r : ℝ) (hl : 0 ≤ r) (hu : r ≤ 1/2) :
    3*(1-(1/2+r))/(2-(1/2+r))+r ≤ 1-r/3 := by
  have hd : 0 < 2-(1/2+r) := by linarith
  have hab := (div_le_iff₀ hd).mpr (show
      3*(1-(1/2+r)) ≤ (1-r/3-r)*(2-(1/2+r)) by
    nlinarith [sq_nonneg r])
  linarith

/-- Numerical exponent comparison in the audited bulk error budget. -/
theorem exponent_comparison : 5-2*Real.sqrt 6 < (1/2 : ℝ) := by
  have h := Real.sq_sqrt (show (0 : ℝ) ≤ 6 by norm_num)
  have hp := Real.sqrt_nonneg (6 : ℝ)
  by_contra hn
  have hx : Real.sqrt 6 ≤ 9/4 := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hx) hp]

end DensityArithmetic
#print axioms DensityArithmetic.density_bound
#print axioms DensityArithmetic.exponent_comparison
