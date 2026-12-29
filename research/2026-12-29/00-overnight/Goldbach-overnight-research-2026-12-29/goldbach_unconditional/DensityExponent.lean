import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace GoldbachDensityCertificate

/-- Scalar optimization only; Ingham and Guth--Maynard are analytic inputs, not axioms here. -/
theorem ingham_branch (x : ℝ) (hx : x ≤ 7 / 10) :
    2*x - 1 + 3*(1-x)/(2-x) ≤ 71 / 65 := by
  have hpos : 0 < 2 - x := by linarith
  have hprod : 0 ≤ (7-10*x)*(11-13*x) := mul_nonneg (by linarith) (by linarith)
  have hu : 3*(1-x)/(2-x) ≤ 71/65-(2*x-1) := by
    apply (div_le_iff₀ hpos).2
    nlinarith
  linarith

theorem guth_maynard_branch (x : ℝ) (hx : 7 / 10 ≤ x) :
    2*x - 1 + 30*(1-x)/13 ≤ 71 / 65 := by linarith

theorem at_crossover :
    (2*(7/10 : ℝ)-1+3*(1-7/10)/(2-7/10)=71/65) ∧
    (2*(7/10 : ℝ)-1+30*(1-7/10)/13=71/65) ∧
    (71/65-(1/2 : ℝ)=77/130) ∧ ((77/130 : ℝ)<2/3) := by norm_num

end GoldbachDensityCertificate

#print axioms GoldbachDensityCertificate.ingham_branch
#print axioms GoldbachDensityCertificate.guth_maynard_branch
#print axioms GoldbachDensityCertificate.at_crossover
