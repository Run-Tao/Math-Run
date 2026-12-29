import Mathlib.Analysis.Complex.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! The algebraic phase locking and the scalar perturbation bound are
formalized here; not the Pearson integration by parts, identification as
continuous Hahn, matrix-norm estimate, or Weyl eigenvalue inequality. -/
namespace GoldbachModes
open Complex

/-- Real form of the rising-factorial-normalized recurrence. -/
noncomputable def realMode (A B : ℕ → ℝ) (k : ℝ) : ℕ → ℝ
| 0 => 1
| 1 => k
| n+2 => A n * realMode A B k (n+1) - B n * realMode A B k n

/-- Complex form before extracting the exact power of i. -/
noncomputable def complexMode (A B : ℕ → ℝ) (k : ℝ) : ℕ → ℂ
| 0 => 1
| 1 => I*(k : ℂ)
| n+2 => I*(A n : ℂ)*complexMode A B k (n+1) + (B n : ℂ)*complexMode A B k n

private theorem phase_step (z a b h g : ℂ) :
    I*a*(z*I*h)+b*(z*g) = (z*I*I)*(a*h-b*g) := by
  calc
    I*a*(z*I*h)+b*(z*g) = (I*I)*(z*a*h)+z*b*g := by ring
    _ = (z*I*I)*(a*h-b*g) := by rw [mul_assoc z I I, I_mul_I]; ring

/-- Extracting the power of i is exact for every order and any real
three-term coefficients, with no assumption on the zero process. -/
theorem phase_lock (A B : ℕ → ℝ) (k : ℝ) : ∀ n : ℕ,
    complexMode A B k n = I^n * (realMode A B k n : ℂ) := by
  apply Nat.twoStepInduction
  · simp [complexMode,realMode]
  · simp [complexMode,realMode]
  · intro n h g
    rw [complexMode,realMode,h,g]
    push_cast
    simp only [pow_succ]
    apply phase_step

/-- The coefficients after setting m=n+1, s=γ₁+γ₂, k=γ₁−γ₂. -/
noncomputable def hahnA (k : ℝ) (n : ℕ) : ℝ :=
  (2*((n:ℝ)+1)+1)*k/((n:ℝ)+2)
noncomputable def hahnB (s : ℝ) (n : ℕ) : ℝ :=
  ((n:ℝ)+1)*(((n:ℝ)+1)^2+s^2)/((n:ℝ)+2)

theorem hahn_phase_lock (s k : ℝ) (n : ℕ) :
   complexMode (hahnA k) (hahnB s) k n =
   I^n * (realMode (hahnA k) (hahnB s) k n : ℂ) :=
   phase_lock _ _ _ _

/-- Local multiplicative distortion of each Jacobi coefficient:
0 ≤ sqrt(1+u)-1 ≤ u/2 (in the application u=(n/s)^2). -/
theorem sqrt_perturbation (u : ℝ) (hu : 0 ≤ u) :
    0 ≤ Real.sqrt (1+u)-1 ∧ Real.sqrt (1+u)-1 ≤ u/2 := by
  have hs := Real.sq_sqrt (show 0 ≤ 1+u by linarith)
  have hp := Real.sqrt_nonneg (1+u)
  constructor
  · have H := Real.sqrt_le_sqrt (show 1 ≤ 1+u by linarith)
    rw [Real.sqrt_one] at H
    linarith
  · nlinarith [sq_nonneg (Real.sqrt (1+u)-1)]

end GoldbachModes
#print axioms GoldbachModes.phase_lock
#print axioms GoldbachModes.hahn_phase_lock
#print axioms GoldbachModes.sqrt_perturbation
