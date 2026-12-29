import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

open scoped BigOperators
namespace RRNormalization

/-! Exact finite bookkeeping of a target-dependent normalized predictor.
The genuine prime/rough-number asymptotics are not used or proved.
-/
noncomputable def mean {ι : Type*} (s : Finset ι) (v : ι → ℝ) : ℝ :=
  (∑ i ∈ s,v i)/(s.card:ℝ)

theorem mean_times_card {ι : Type*} (s : Finset ι) (v : ι → ℝ) (h : s.card≠0) :
    mean s v*(s.card:ℝ)=∑ i ∈ s,v i := by
  exact div_mul_cancel₀ _ (Nat.cast_ne_zero.mpr h)

theorem mean_residual_cross {ι : Type*} (s : Finset ι) (v : ι → ℝ) (h : s.card≠0) :
    (∑ i ∈ s,(v i-mean s v)*mean s v)=0 := by
  rw [← Finset.sum_mul,Finset.sum_sub_distrib,Finset.sum_const,nsmul_eq_mul]
  rw [mul_comm (s.card:ℝ),mean_times_card s v h,sub_self,zero_mul]

/-- Predictor constant W/C on the rough-rough set and zero elsewhere. -/
noncomputable def predictor {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (v : ι → ℝ) (i : ι) : ℝ := if i∈s then mean s v else 0

/-- For any containing finite set t, the ordinary cross term vanishes.
No mean asymptotic or positivity of v is needed. -/
theorem ordinary_cross_zero {ι : Type*} [DecidableEq ι] (s t : Finset ι)
    (v : ι → ℝ) (hs : s⊆t) (h : s.card≠0) :
    (∑ i ∈ t,(v i-predictor s v i)*predictor s v i)=0 := by
  calc
    _ = ∑ i ∈ s,(v i-predictor s v i)*predictor s v i :=
      (Finset.sum_subset hs (by intro i hi hnot; simp [predictor,hnot])).symm
    _ = ∑ i ∈ s,(v i-mean s v)*mean s v := by
      apply Finset.sum_congr rfl
      intro i hi
      simp [predictor,hi]
    _ = 0 := mean_residual_cross s v h

/-- If the reflection preserves membership in s, then Q*(j i)=Q*(i)
and the reflected cross term also vanishes exactly. -/
theorem reflected_cross_zero {ι : Type*} [DecidableEq ι] (s t : Finset ι)
    (j : ι → ι) (v : ι → ℝ) (hs : s⊆t) (h : s.card≠0)
    (hR : ∀ i ∈ t, j i∈s ↔ i∈s) :
    (∑ i ∈ t,(v i-predictor s v i)*predictor s v (j i))=0 := by
  calc
    _ = ∑ i ∈ t,(v i-predictor s v i)*predictor s v i := by
      apply Finset.sum_congr rfl
      intro i hi
      simp only [predictor,hR i hi]
    _ = 0 := ordinary_cross_zero s t v hs h

/-- The predictor's criterion is precisely W²/C, not a substituted
asymptotic for W or C. -/
theorem exact_G_star {ι : Type*} [DecidableEq ι] (s t : Finset ι)
    (v : ι → ℝ) (hs : s⊆t) (h : s.card≠0) :
    (∑ i ∈ t, (predictor s v i)^2)=(∑ i ∈ s,v i)^2/(s.card:ℝ) := by
  calc
    _ = ∑ i ∈ s,(predictor s v i)^2 :=
      (Finset.sum_subset hs (by intro i hi hnot; simp [predictor,hnot])).symm
    _ = ∑ _i ∈ s,(mean s v)^2 := by
      apply Finset.sum_congr rfl
      intro i hi
      simp [predictor,hi]
    _ = _ := by
      rw [Finset.sum_const,nsmul_eq_mul]
      unfold mean
      field_simp [Nat.cast_ne_zero.mpr h] <;> ring

theorem reflected_G_star {ι : Type*} [DecidableEq ι] (s t : Finset ι)
    (j : ι → ι) (v : ι → ℝ) (hs : s⊆t) (h : s.card≠0)
    (hR : ∀ i ∈ t, j i∈s ↔ i∈s) :
    (∑ i ∈ t,predictor s v i * predictor s v (j i)) =
      (∑ i ∈ s,v i)^2/(s.card:ℝ) := by
  calc
    _ = ∑ i ∈ t,(predictor s v i)^2 := by
      apply Finset.sum_congr rfl
      intro i hi
      simp only [predictor,hR i hi,pow_two]
    _ = _ := exact_G_star s t v hs h

/-- Squared error in two conjugate odd-frequency coefficients, after
the exact even anchor has been fixed. The two real-coordinate errors
are equal; the sum is twice the squared anchor times the coefficient
error. -/
theorem odd_lag_error_square (a trueCoeff approxCoeff : ℝ) :
    (a*trueCoeff-a*approxCoeff)^2+(a*trueCoeff-a*approxCoeff)^2 =
      2*a^2*(trueCoeff-approxCoeff)^2 := by ring

theorem finite_odd_energy {ι : Type*} (s : Finset ι) (a : ℝ)
    (f g : ι → ℝ) :
    (∑ i ∈ s, ((a*f i-a*g i)^2+(a*f i-a*g i)^2)) =
      (2*a^2)*(∑ i ∈ s,(f i-g i)^2) := by
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  exact odd_lag_error_square a (f i) (g i)

end RRNormalization
#print axioms RRNormalization.mean_times_card
#print axioms RRNormalization.mean_residual_cross
#print axioms RRNormalization.ordinary_cross_zero
#print axioms RRNormalization.reflected_cross_zero
#print axioms RRNormalization.exact_G_star
#print axioms RRNormalization.odd_lag_error_square

#print axioms RRNormalization.reflected_G_star
#print axioms RRNormalization.finite_odd_energy
