import Mathlib.Data.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

open scoped BigOperators
open ComplexConjugate
namespace MidpointRecovery
open Complex

/-! The algebra needed for the centered phase-rate identity. For actual
trigonometric polynomials the variables z_i stand for f_i exp(i x_i α),
G=∑x_i z_i and the derivative F'=iG. The real-axis integration and
removable-zero theorem for arbitrary trigonometric polynomials are
analytic statements, not consequences of the algebra in this file alone.
-/

/-- The weighted midpoint Fourier sum is exactly a symmetric combination
of two ordinary sums.  There is no approximation or truncation here. -/
theorem midpoint_pair_factor {ι : Type*} (s : Finset ι) (x : ι → ℝ)
    (z : ι → ℂ) (N : ℝ) :
    let F := ∑ i ∈ s, z i
    let G := ∑ i ∈ s, (x i : ℂ)*z i
    (∑ i ∈ s, ∑ j ∈ s, (((x i : ℂ)+(x j : ℂ)-(N : ℂ))*z i)*conj (z j)) =
      G*conj F+F*conj G-(N : ℂ)*(F*conj F) := by
  dsimp only
  simp only [map_sum,map_mul,Complex.conj_ofReal]
  simp only [Finset.sum_mul]
  simp only [Finset.mul_sum]
  rw [← Finset.sum_add_distrib,← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  rw [← Finset.sum_add_distrib,← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro j hj
  ring

/-- The unweighted pair-sum C is the squared modulus of the finite sum. -/
theorem correlation_pair_factor {ι : Type*} (s : Finset ι) (z : ι → ℂ) :
    (∑ i ∈ s, ∑ j ∈ s, z i * conj (z j)) =
    (normSq (∑ i ∈ s, z i) : ℂ) := by
  rw [← Complex.mul_conj,map_sum,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i hi
  rw [Finset.mul_sum]

/-- Algebra linking the derivative to the real midpoint sum:
when F'=iG, the right hand side is 2 Im(F' conj F) − N |F|². -/
theorem midpoint_real_form (F G : ℂ) (N : ℝ) :
    G*conj F + F*conj G - (N : ℂ)*(F*conj F) =
    ((2*((I*G)*conj F).im-N*normSq F : ℝ) : ℂ) := by
  have hconj : F*conj G = conj (G*conj F) := by simp [map_mul,mul_comm]
  have him : ((I*G)*conj F).im = (G*conj F).re := by
    rw [mul_assoc]
    simp [Complex.mul_im]
  rw [hconj,Complex.add_conj,Complex.mul_conj,him]
  push_cast
  ring

/-- Full finite pair-sum expression M in terms of F and its derivative
variable F'=iG. -/
theorem midpoint_is_centered_phase_rate {ι : Type*} (s : Finset ι) (x : ι → ℝ)
    (z : ι → ℂ) (N : ℝ) :
    let F := ∑ i ∈ s, z i
    let G := ∑ i ∈ s, (x i : ℂ)*z i
    (∑ i ∈ s, ∑ j ∈ s, (((x i : ℂ)+(x j : ℂ)-(N : ℂ))*z i)*conj (z j)) =
      ((2*((I*G)*conj F).im-N*normSq F : ℝ) : ℂ) := by
  dsimp only
  exact (midpoint_pair_factor s x z N).trans (midpoint_real_form _ _ N)

/-- Conjugate logarithmic rate, with the centering frequency N:
the numerator is purely imaginary, even for arbitrary complex F and F'. -/
theorem centered_rate_numerator (F Fp : ℂ) (N : ℝ) :
    Fp*conj F - F*conj Fp - (I*(N : ℂ))*(F*conj F) =
      I*((2*(Fp*conj F).im-N*normSq F : ℝ) : ℂ) := by
  have hc : F*conj Fp = conj (Fp*conj F) := by simp [map_mul,mul_comm]
  rw [hc,Complex.sub_conj,Complex.mul_conj]
  push_cast
  ring

/-- If F is nonzero, this is the exact algebraic logarithmic derivative
of exp(-i N α)F/conj F, expressed using the data C and M. -/
theorem centered_phase_rate (F Fp : ℂ) (N : ℝ) (hn : F ≠ 0) :
    (Fp*conj F-F*conj Fp)/(F*conj F)-I*(N : ℂ) =
      (I*((2*(Fp*conj F).im-N*normSq F : ℝ) : ℂ))/(F*conj F) := by
  have hp : F*conj F ≠ 0 := by
    rw [Complex.mul_conj,Complex.ofReal_ne_zero]
    exact normSq_eq_zero.not.mpr hn
  apply (eq_div_iff hp).mpr
  rw [sub_mul, div_mul_cancel₀ _ hp]
  exact centered_rate_numerator F Fp N

/-- The concrete f=(1,3,2), N=1 example has
C(t)=14+18 t+4(2t²−1), M(t)=20+24t+4(2t²−1), t=cos α.
Both share the real-zero factor 2+2t. -/
theorem removable_factor (t : ℝ) :
    14+18*t+4*(2*t^2-1)=(2+2*t)*(5+4*t) ∧
    20+24*t+4*(2*t^2-1)=(2+2*t)*(8+4*t) := by constructor <;> ring

/-- Off the real zero section, the ratio cancels exactly. -/
theorem cancel_real_zero (t : ℝ) (ht : 2+2*t ≠ 0) :
    (20+24*t+4*(2*t^2-1))/(14+18*t+4*(2*t^2-1)) =
    (8+4*t)/(5+4*t) := by
  rw [(removable_factor t).1,(removable_factor t).2]
  exact mul_div_mul_left _ _ ht

/-- The nonvanishing denominator of the extension at t=-1 and its
exact value. This is an algebraic value, not a formalized limit rule. -/
theorem extension_at_zero :
    (5+4*(-1) : ℝ) ≠ 0 ∧ (8+4*(-1))/(5+4*(-1))=(4 : ℝ) := by norm_num

end MidpointRecovery
#print axioms MidpointRecovery.midpoint_pair_factor
#print axioms MidpointRecovery.midpoint_real_form
#print axioms MidpointRecovery.centered_rate_numerator
#print axioms MidpointRecovery.centered_phase_rate
#print axioms MidpointRecovery.removable_factor
#print axioms MidpointRecovery.cancel_real_zero
#print axioms MidpointRecovery.extension_at_zero

#print axioms MidpointRecovery.correlation_pair_factor
#print axioms MidpointRecovery.midpoint_is_centered_phase_rate
