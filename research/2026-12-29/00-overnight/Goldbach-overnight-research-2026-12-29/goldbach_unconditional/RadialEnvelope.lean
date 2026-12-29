import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace GoldbachRadial

theorem envelope_low (d t : ℝ) (hd : d ≤ 13/30) (ht : 13/30 ≤ t) :
    1-d+(t*(30/13)*d-t/2) ≤ 17/30+t/2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hd) (sub_nonneg.mpr ht)]

theorem envelope_high (d t : ℝ) (hd : 13/30 ≤ d) (ht : t ≤ 13/15) :
    1-d+t*(30/13)*d/2 ≤ 17/30+t/2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hd) (sub_nonneg.mpr ht)]

theorem crossover_values :
    (17/30+(1/2:ℝ)/2 = 49/60) ∧ ((49/60:ℝ)<5/6) ∧
    (17/30+(8/15:ℝ)/2=5/6) := by norm_num

end GoldbachRadial
#print axioms GoldbachRadial.envelope_low
#print axioms GoldbachRadial.envelope_high
#print axioms GoldbachRadial.crossover_values
