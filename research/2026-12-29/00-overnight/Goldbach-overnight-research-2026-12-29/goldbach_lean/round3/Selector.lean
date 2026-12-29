import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped BigOperators
namespace GoldbachSelector

/-- Abstract finite-sum separator, with a potentially signed statistic.
For nonexceptional terms there must be an explicit upper bound by zero;
exceptional terms have the nonnegative upper bound B. -/
theorem exceptional_sum_bound {ι : Type*} (s exc : Finset ι)
    (D : ι → ℝ) (B : ℝ) (K : ℕ) (hB : 0 ≤ B)
    (hk : exc.card ≤ K) (he : ∀ i ∈ s, D i ≤ B)
    (hr : ∀ i ∈ s, i ∉ exc → D i ≤ 0) :
    (∑ i ∈ s, D i) ≤ (K : ℝ)*B := by
  classical
  have hs : s.filter (· ∈ exc) ⊆ exc := by
    intro i hi
    exact (Finset.mem_filter.mp hi).2
  calc
    (∑ i ∈ s, D i) ≤ ∑ i ∈ s, (if i ∈ exc then B else 0) := by
      apply Finset.sum_le_sum
      intro i hi
      by_cases H : i ∈ exc
      · simpa [H] using he i hi
      · simpa [H] using hr i hi H
    _ = ∑ i ∈ s.filter (· ∈ exc), B := (Finset.sum_filter ..).symm
    _ = ((s.filter (· ∈ exc)).card : ℝ)*B := by simp [nsmul_eq_mul]
    _ ≤ (K : ℝ)*B := by
      exact mul_le_mul_of_nonneg_right
        (Nat.cast_le.mpr ((Finset.card_le_card hs).trans hk)) hB

/-- The proposed selector, assuming exactly the stated termwise bounds.
All arithmetic or sieve estimates which provide those bounds must be
separately justified. -/
theorem finite_selector_bound {ι : Type*} (s exc : Finset ι)
    (F H : ι → ℝ) (r : ι → ℕ) (c : ℝ) (K : ℕ)
    (hk : exc.card ≤ K)
    (hf : ∀ i ∈ s, 0 ≤ F i)
    (h2 : ∀ i ∈ s, r i = 2 → H i ≤ c^2/4)
    (h3 : ∀ i ∈ s, 3 ≤ r i → H i ≤ F i/6)
    (htot : ∀ i ∈ s, 2 ≤ r i)
    (hno : ∀ i ∈ s, r i = 2 → i ∈ exc) :
    (∑ i ∈ s, (H i - (3/16 : ℝ)*F i)) ≤ (K : ℝ)*c^2/4 := by
  have local_upper : ∀ i ∈ s, 3 ≤ r i →
      H i - (3/16 : ℝ)*F i ≤ 0 := by
    intro i hi hri
    linarith [hf i hi,h3 i hi hri]
  have hh := exceptional_sum_bound s exc
    (fun i => H i - (3/16 : ℝ)*F i) (c^2/4) K
    (by linarith [sq_nonneg c]) hk
    (by intro i hi
        by_cases Hri : r i = 2
        · linarith [h2 i hi Hri,hf i hi]
        · have h := local_upper i hi (by have := htot i hi; omega)
          linarith [sq_nonneg c])
    (by intro i hi he
        have Hri : 3 ≤ r i := by
          have := htot i hi
          by_contra hn
          have heq : r i = 2 := by omega
          exact he (hno i hi heq)
        exact local_upper i hi Hri)
  calc
    _ ≤ (K : ℝ)*(c^2/4) := hh
    _ = (K : ℝ)*c^2/4 := by ring

/-- A strictly positive selector beyond the exception budget witnesses
a rank-2 term not in the given exceptional set. -/
theorem finite_selector_cert {ι : Type*} (s exc : Finset ι)
    (F H : ι → ℝ) (r : ι → ℕ) (c : ℝ) (K : ℕ)
    (hk : exc.card ≤ K)
    (hf : ∀ i ∈ s, 0 ≤ F i)
    (h2 : ∀ i ∈ s, r i = 2 → H i ≤ c^2/4)
    (h3 : ∀ i ∈ s, 3 ≤ r i → H i ≤ F i/6)
    (htot : ∀ i ∈ s, 2 ≤ r i)
    (hcert : (K : ℝ)*c^2/4 < ∑ i ∈ s, (H i-(3/16 : ℝ)*F i)) :
    ∃ i ∈ s, r i=2 ∧ i ∉ exc := by
  classical
  by_contra he
  have hno : ∀ i ∈ s, r i=2 → i ∈ exc := by
    intro i hi hri
    by_contra hh
    exact he ⟨i,hi,hri,hh⟩
  exact not_lt_of_ge (finite_selector_bound s exc F H r c K hk hf h2 h3 htot hno) hcert

end GoldbachSelector
#print axioms GoldbachSelector.exceptional_sum_bound
#print axioms GoldbachSelector.finite_selector_bound
#print axioms GoldbachSelector.finite_selector_cert
