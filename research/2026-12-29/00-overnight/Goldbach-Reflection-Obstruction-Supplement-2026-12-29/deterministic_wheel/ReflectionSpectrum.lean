import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.Ring

/-! Real, nonnegative weights can avoid a binary target despite preserving pair
mass; pointwise centered Fourier error has nonpositive square.
The phase input is an arbitrary list of conjugate pairs of complex numbers,
so specializes in particular to all unit complex phases (not a grid). -/

open scoped ComplexConjugate
namespace ReflectionSpectrum
noncomputable section

/-- The signed term contributed by a reflection orbit at a fixed Fourier frequency. -/
def oddSum : List (ℝ × ℂ) → ℂ
  | [] => 0
  | (c,z)::zs => (c : ℂ)*(z - conj z) + oddSum zs

/-- The corresponding even sum, for a symmetric baseline. -/
def evenSum : List (ℝ × ℂ) → ℂ
  | [] => 0
  | (c,z)::zs => (c : ℂ)*(z + conj z) + evenSum zs

theorem oddSum_re (xs : List (ℝ × ℂ)) : (oddSum xs).re = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rcases x with ⟨c,z⟩
    simp [oddSum, Complex.mul_re, ih]

theorem evenSum_im (xs : List (ℝ × ℂ)) : (evenSum xs).im = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rcases x with ⟨c,z⟩
    simp [evenSum, Complex.mul_im, ih]

/-- Equality of complex numbers, not just of their real parts. -/
theorem centered_square (xs : List (ℝ × ℂ)) :
    oddSum xs ^ 2 = -((Complex.normSq (oddSum xs) : ℝ) : ℂ) := by
  apply Complex.ext <;> simp [pow_two,Complex.mul_re,Complex.mul_im,
                               Complex.normSq_apply,oddSum_re]

theorem centered_square_nonpositive (xs : List (ℝ × ℂ)) :
    (oddSum xs ^ 2).re ≤ 0 := by
  rw [centered_square]
  simpa using neg_nonpos.mpr (Complex.normSq_nonneg (oddSum xs))

theorem mixed_re_zero (xs ys : List (ℝ × ℂ)) :
    (evenSum xs * oddSum ys).re = 0 := by
  simp [Complex.mul_re,evenSum_im,oddSum_re]

theorem full_centered_square_re (xs ys : List (ℝ × ℂ)) :
    ((evenSum xs + oddSum ys)^2).re =
       (evenSum xs).re^2 - Complex.normSq (oddSum ys) := by
  simp [pow_two,Complex.mul_re,Complex.normSq_apply,oddSum_re,evenSum_im]

#print axioms oddSum_re
#print axioms evenSum_im
#print axioms centered_square
#print axioms centered_square_nonpositive
#print axioms mixed_re_zero
#print axioms full_centered_square_re
end
end ReflectionSpectrum
