import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# The exact second shifted-Legendre mode of a beta weight

The input is the rational moment expression obtained by applying the beta
recurrence twice.  No evaluation of a gamma function, and no infinite
sum/integral or application to zeta zeros, is assumed or claimed here.
-/
namespace GoldbachPhase
open Complex

def p₂ (r : ℝ) : ℝ := 6*r^2-6*r+1

/-- The second shifted Legendre factor collapses to a real numerator.
The identity is valid also at s=0 as a polynomially extended identity;
r=γ₁/s has a literal interpretation only at s≠0. -/
theorem beta_second_mode (r s : ℝ) :
    let a : ℂ := 1/2 + (r*s : ℝ)*I
    let d : ℂ := 1 + (s : ℝ)*I
    1 - 6*a/d + 6*a*(a+1)/(d*(d+1)) =
      (1/2 - (s : ℂ)^2*(p₂ r : ℝ))/(d*(d+1)) := by
  dsimp only
  have hd : (1+(s:ℂ)*I) ≠ 0 := by
    intro h
    have hh := congrArg Complex.re h
    simp at hh
  have he : (1+(s:ℂ)*I+1) ≠ 0 := by
    intro h
    have hh := congrArg Complex.re h
    simp at hh
  field_simp [hd,he]
  apply Complex.ext <;>
    simp [Complex.mul_re, Complex.mul_im, p₂, pow_two] <;> ring

end GoldbachPhase
#print axioms GoldbachPhase.beta_second_mode
