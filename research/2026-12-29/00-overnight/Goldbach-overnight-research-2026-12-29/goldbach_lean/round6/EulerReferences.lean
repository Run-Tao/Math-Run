import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.Ring

open ComplexConjugate
open Complex
namespace EulerReferences

/-! Exact pointwise algebra for arbitrary complex references E2,E3.
Their identification with two Euler factors of ζ is external number-
theoretic input; no claim about independence of references on an arc.
-/

/-- The reference h is obtained directly from deleted-spectrum
intensities, including the reference's own intensity. -/
theorem intensity_difference (S E : ℂ) :
    (normSq S - normSq (S-E) + normSq E)/2 = (S*conj E).re := by
  rw [normSq_sub]
  ring

/-- In the even-support half-period identity, the reference can be
read from just the two phase-shifted intensities. -/
theorem half_period_reference (S E : ℂ) :
    normSq E + (normSq S - normSq (2*E-S))/4 = (S*conj E).re := by
  simp [normSq_apply, Complex.mul_re,Complex.mul_im]
  ring

theorem one_reference_discriminant (S E : ℂ) :
    normSq S * normSq E - ((S*conj E).re)^2 = ((S*conj E).im)^2 := by
  calc
    _ = normSq (S*conj E) - ((S*conj E).re)^2 := by rw [normSq_mul,normSq_conj]
    _ = _ := by rw [normSq_apply]; ring

/-- The determinant relation is valid even at Δ=0; it contains the
exact sign and orientation of the imaginary unit. -/
theorem two_reference_numerator (S E₂ E₃ : ℂ) :
    I*(((S*conj E₃).re : ℂ)*E₂-((S*conj E₂).re : ℂ)*E₃) =
      ((E₃*conj E₂).im : ℂ)*S := by
  apply Complex.ext <;>
    simp [Complex.mul_re,Complex.mul_im] <;> ring

theorem two_reference_recovery (S E₂ E₃ : ℂ) (h : (E₃*conj E₂).im ≠ 0) :
    (I*(((S*conj E₃).re : ℂ)*E₂-((S*conj E₂).re : ℂ)*E₃))/
      ((E₃*conj E₂).im : ℂ) = S := by
  apply (div_eq_iff (Complex.ofReal_ne_zero.mpr h)).mpr
  rw [two_reference_numerator]
  ring

/-- The full recovery with deleted intensities as the two inputs, not
the unknown projections themselves. -/
theorem deleted_intensity_recovery (S E₂ E₃ : ℂ) (h : (E₃*conj E₂).im ≠ 0) :
    let h₂ := (normSq S - normSq (S-E₂) + normSq E₂)/2
    let h₃ := (normSq S - normSq (S-E₃) + normSq E₃)/2
    (I*((h₃ : ℂ)*E₂-(h₂ : ℂ)*E₃))/((E₃*conj E₂).im : ℂ) = S := by
  dsimp only
  rw [intensity_difference, intensity_difference]
  exact two_reference_recovery S E₂ E₃ h

end EulerReferences
#print axioms EulerReferences.intensity_difference
#print axioms EulerReferences.half_period_reference
#print axioms EulerReferences.one_reference_discriminant
#print axioms EulerReferences.two_reference_numerator
#print axioms EulerReferences.two_reference_recovery
#print axioms EulerReferences.deleted_intensity_recovery
