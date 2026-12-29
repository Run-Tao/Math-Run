import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace GoldbachFirstDensityMoment

/-- This elementary density-envelope calculation, and not the zero-density
estimate used to supply it, is formally verified here. -/
theorem exponent_envelope (x : ℝ) (hx : x ≤ 1) :
    x - 1/2 + 3*(1-x)/(2-x) ≤ 1-(x-1/2)/3 := by
  have h : 0 < 2 - x := by linarith
  have hi : 3*(1-x)/(2-x) ≤ (1 - (x-1/2)/3) - (x-1/2) := by
    apply (div_le_iff₀ h).2
    nlinarith [sq_nonneg (2*x-1)]
  linarith

theorem quarter_hole (x d : ℝ) (hx : x ≤ 1) (hd : d ≤ 3*(1-x)) :
    x + (1/4)*(d-1) ≤ 3/4 := by linarith

end GoldbachFirstDensityMoment
#print axioms GoldbachFirstDensityMoment.exponent_envelope
#print axioms GoldbachFirstDensityMoment.quarter_hole
