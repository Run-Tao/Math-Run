import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.ByContra
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
Finite algebraic certificates supporting the critical Farey-window argument.
These lemmas are not a formalization of the zeta zero sums, the Fresnel
integral, the prime number theorem, Mertens, or any analytic limit.
The inequality for pi is taken as an explicit hypothesis.
-/

namespace CriticalTailAlgebra

/-- Numerical gap used to force a negative even Fourier coefficient.
The variable p is any real number larger than 3.14. -/
theorem fresnel_gap (m p : ℝ) (hm₀ : 0 ≤ m) (hm : m ≤ 11/10)
    (hp : (157/50 : ℝ) < p) :
    (1 + m / (Real.sqrt 2 * p)) / 2 < 1 - m / p := by
  have hs : (4/3 : ℝ) < Real.sqrt 2 := by
    have hs0 := Real.sqrt_nonneg (2 : ℝ)
    have hs2 := Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)
    by_contra! h
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (show (0 : ℝ) ≤ 4/3 + Real.sqrt 2 by linarith)]
  have hsp : 0 < Real.sqrt (2 : ℝ) := by linarith
  have hpos : (0 : ℝ) < p := by linarith
  have hinv : 1 / Real.sqrt (2 : ℝ) ≤ 3/4 := by
    apply (div_le_iff₀ hsp).2
    linarith
  have hmrat : m / Real.sqrt (2 : ℝ) ≤ (3/4) * m := by
    calc
      m / Real.sqrt (2 : ℝ) = (1 / Real.sqrt 2) * m := by ring
      _ ≤ (3/4) * m := mul_le_mul_of_nonneg_right hinv hm₀
  have hgap : m / Real.sqrt (2 : ℝ) + 2*m < p := by linarith
  have hdiv : (m / Real.sqrt 2 + 2*m) / p < 1 :=
    (div_lt_iff₀ hpos).2 (by simpa only [one_mul] using hgap)
  rw [add_div] at hdiv
  rw [div_div] at hdiv
  rw [mul_div_assoc] at hdiv
  linarith


/-- Stronger scalar gap using the positive real part of the Fresnel
factor at pi: this needs only m ≤ 2 and p > 3, not a narrowed bump.
The analytic Fresnel lower bound is an input to the main proof. -/
theorem fresnel_gap_all_mass (m p : ℝ) (_hm₀ : 0 ≤ m) (hm : m ≤ 2)
    (hp : 3 < p) :
    (1 - m / (2*p)) / 2 < 1 - m / p := by
  have hp₀ : 0 < p := by linarith
  have hmdiv : m / p < (2/3 : ℝ) := by
    apply (div_lt_iff₀ hp₀).2
    linarith
  have hrew : m / (2*p) = (m/p)/2 := by
    rw [div_div, mul_comm p 2]
  rw [hrew]
  linarith

/-- A negative weighted finite mean with nonnegative weights implies an
actual negative summand. -/
theorem exists_neg_of_weighted_sum_neg {ι : Type*} (S : Finset ι)
    (w z : ι → ℝ) (hw : ∀ i ∈ S, 0 ≤ w i)
    (hneg : (∑ i ∈ S, w i * z i) < 0) :
    ∃ i ∈ S, z i < 0 := by
  by_contra! h
  have hn : 0 ≤ ∑ i ∈ S, w i * z i :=
    Finset.sum_nonneg (fun i hi => mul_nonneg (hw i hi) (h i hi))
  linarith

/-- A finite Fourier gap identity forces a negative coefficient of the
residue class selected by that identity. The analytic infinite Fourier
expansion and its absolute convergence are not proved here. -/
theorem negative_residue_coefficient (S : Finset ℤ) (ell : ℤ → ℝ)
    (gap : ℝ) (hgap : 0 < gap)
    (hident : gap = -2 * ∑ j ∈ S.filter (fun j => j % 4 = 2), ell j) :
    ∃ j ∈ S, j % 4 = 2 ∧ ell j < 0 := by
  have hsum : (∑ j ∈ S.filter (fun j => j % 4 = 2), (1 : ℝ) * ell j) < 0 := by
    simpa only [one_mul] using (show
      (∑ j ∈ S.filter (fun j => j % 4 = 2), ell j) < 0 by linarith)
  obtain ⟨j, hj, hjneg⟩ :=
    exists_neg_of_weighted_sum_neg (S.filter (fun j => j % 4 = 2))
      (fun _ => 1) ell (fun _ _ => zero_le_one) hsum
  exact ⟨j, (Finset.mem_filter.mp hj).1, (Finset.mem_filter.mp hj).2, hjneg⟩

/-- The finite algebra behind isolating one negative coefficient by
normalized primorial ratios. Tail control and the ratio limits are
analytic inputs, not proved in this lemma. -/
theorem normalized_finite_bound {ι : Type*} [DecidableEq ι]
    (S : Finset ι) (k : ι) (a r : ι → ℝ) (δ : ℝ)
    (hk : k ∈ S) (hrk : r k = 1)
    (hr : ∀ i ∈ S.erase k, 0 ≤ r i ∧ r i ≤ δ) :
    (∑ i ∈ S, a i * r i) ≤
      a k + δ * ∑ i ∈ S.erase k, |a i| := by
  have hpoint : ∀ i ∈ S.erase k, a i * r i ≤ δ * |a i| := by
    intro i hi
    calc
      a i * r i ≤ |a i| * r i :=
        mul_le_mul_of_nonneg_right (le_abs_self (a i)) (hr i hi).1
      _ ≤ |a i| * δ :=
        mul_le_mul_of_nonneg_left (hr i hi).2 (abs_nonneg (a i))
      _ = δ * |a i| := mul_comm _ _
  have hsum :
      (∑ i ∈ S.erase k, a i * r i) ≤ δ * ∑ i ∈ S.erase k, |a i| := by
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum hpoint
  have hs :
      (∑ i ∈ S.erase k, a i * r i) + a k * r k = ∑ i ∈ S, a i * r i :=
    Finset.sum_erase_add S (fun i => a i * r i) hk
  rw [← hs, hrk, mul_one]
  linarith

/-- Given a finite block and an absolute tail bound, a sufficiently
isolated negative coefficient forces the complete normalized expression
to be negative. -/
theorem isolated_negative_margin {ι : Type*} [DecidableEq ι]
    (S : Finset ι) (k : ι) (a r : ι → ℝ) (δ tail B : ℝ)
    (hk : k ∈ S) (hrk : r k = 1)
    (hr : ∀ i ∈ S.erase k, 0 ≤ r i ∧ r i ≤ δ)
    (htail : tail ≤ B)
    (hmargin : δ * (∑ i ∈ S.erase k, |a i|) + B < -a k) :
    (∑ i ∈ S, a i * r i) + tail < 0 := by
  have h := normalized_finite_bound S k a r δ hk hrk hr
  linarith

/-- The elementary ratio amplification after a negative normalized
coefficient is established and the reference denominator grows. -/
theorem negative_ratio (a S s B c δ : ℝ)
    (hs : 0 < s) (hsB : s ≤ B) (hc : 0 ≤ c)
    (ha : a ≤ -δ * S) (hmargin : c * B < δ * S) :
    a / s < -c := by
  have hcs := mul_le_mul_of_nonneg_left hsB hc
  apply (div_lt_iff₀ hs).2
  linarith

end CriticalTailAlgebra

#print axioms CriticalTailAlgebra.fresnel_gap
#print axioms CriticalTailAlgebra.fresnel_gap_all_mass
#print axioms CriticalTailAlgebra.exists_neg_of_weighted_sum_neg
#print axioms CriticalTailAlgebra.negative_residue_coefficient
#print axioms CriticalTailAlgebra.normalized_finite_bound
#print axioms CriticalTailAlgebra.isolated_negative_margin
#print axioms CriticalTailAlgebra.negative_ratio

