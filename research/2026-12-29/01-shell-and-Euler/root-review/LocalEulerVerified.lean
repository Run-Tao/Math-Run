import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Data.Complex.Basic
import Mathlib.Data.Real.Basic

namespace EulerFingerprint

/-- Exact rank-two version of the local fingerprint identity. -/
theorem rank_two_newton (a b : ℂ) :
    (a+b-1)^2 * (a+b+2) =
      3*(a+b)*(a^2+b^2-1) - 2*(a^3+b^3-1) := by ring

/-- A deleted first trace at rank two forces its third trace to vanish. -/
theorem deleted_rank_two (a b : ℂ) (h : a+b=0) :
    a^3+b^3=0 := by
  have hb : b = -a := by
    calc
      b = -a + (a+b) := by ring
      _ = -a := by rw [h]; simp
  rw [hb]
  ring

/-- Elementary non-circular pointwise inequality used in the transfer argument. -/
theorem product_defect (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    1-x*y ≤ max (1-x) 0 + max (1-y) 0 := by
  by_cases h : x ≤ 1
  · rw [max_eq_left (by linarith : 0 ≤ 1-x)]
    by_cases t : y ≤ 1
    · rw [max_eq_left (by linarith : 0 ≤ 1-y)]
      nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr t)]
    · rw [max_eq_right (by linarith : 1-y ≤ 0)]
      nlinarith [mul_nonneg hx (by linarith : 0 ≤ y-1)]
  · rw [max_eq_right (by linarith : 1-x ≤ 0)]
    by_cases t : y ≤ 1
    · rw [max_eq_left (by linarith : 0 ≤ 1-y)]
      nlinarith [mul_nonneg hy (by linarith : 0 ≤ x-1)]
    · rw [max_eq_right (by linarith : 1-y ≤ 0)]
      nlinarith [mul_nonneg (by linarith : 0 ≤ x-1) hy]

#print axioms rank_two_newton
#print axioms deleted_rank_two
#print axioms product_defect
end EulerFingerprint
