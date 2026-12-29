import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Elementary support-preserving finite moment adjustment.
Solvability and size of c are assumptions, not conclusions. -/
open scoped BigOperators
namespace MomentRepair
noncomputable section

def corrected {R : Type*} [Ring R] (w c : R) : R := w*(1+c)

theorem corrected_bounds (w c : ℝ) (hw : 0 ≤ w) (hl : -(1/2 : ℝ) ≤ c)
    (hu : c ≤ (1/2 : ℝ)) :
    (1/2 : ℝ)*w ≤ corrected w c ∧ corrected w c ≤ (3/2 : ℝ)*w := by
  unfold corrected
  have hlo : 0 ≤ w*(c+1/2) := mul_nonneg hw (by linarith)
  have hhi : 0 ≤ w*(1/2-c) := mul_nonneg hw (by linarith)
  constructor <;> linarith

theorem corrected_nonnegative (w c : ℝ) (hw : 0 ≤ w) (hl : -(1/2 : ℝ) ≤ c)
    (hu : c ≤ (1/2 : ℝ)) : 0 ≤ corrected w c := by
  have h := (corrected_bounds w c hw hl hu).1
  linarith

theorem corrected_same_support (w c : ℝ) (hw : 0 ≤ w) (hl : -(1/2 : ℝ) ≤ c)
    (hu : c ≤ (1/2 : ℝ)) : corrected w c = 0 ↔ w = 0 := by
  constructor
  · intro h
    have h' := (corrected_bounds w c hw hl hu).1
    linarith
  · intro h
    simp [h,corrected]

/-- Exactly correct arbitrary linear functionals when the finite linear
system for c has been solved. -/
theorem exact_linear_test {R I : Type*} [CommRing R] (S : Finset I)
    (w c y : I → R) (target : R)
    (h : ∑ i ∈ S, w i*c i*y i = target - ∑ i ∈ S, w i*y i) :
    ∑ i ∈ S, corrected (w i) (c i)*y i = target := by
  calc
    _ = ∑ i ∈ S, (w i*y i + w i*c i*y i) := by
      apply Finset.sum_congr rfl
      intro i hi
      unfold corrected
      ring
    _ = (∑ i ∈ S, w i*y i) + (∑ i ∈ S, w i*c i*y i) := Finset.sum_add_distrib
    _ = target := by rw [h]; ring

theorem exact_moment {R I : Type*} [CommRing R] (S : Finset I)
    (w c y : I → R) (m : ℕ) (target : R)
    (h : ∑ i ∈ S, w i*c i*y i^m = target - ∑ i ∈ S, w i*y i^m) :
    ∑ i ∈ S, corrected (w i) (c i)*y i^m = target :=
  exact_linear_test S w c (fun i => y i^m) target h

theorem exact_moment_family {R I : Type*} [CommRing R] (S : Finset I) (M : Finset ℕ)
    (w c y : I → R) (target : ℕ → R)
    (h : ∀ m ∈ M, ∑ i ∈ S, w i*c i*y i^m = target m - ∑ i ∈ S, w i*y i^m) :
    ∀ m ∈ M, ∑ i ∈ S, corrected (w i) (c i)*y i^m = target m := by
  intro m hm
  exact exact_moment S w c y m (target m) (h m hm)

#print axioms corrected_bounds
#print axioms corrected_nonnegative
#print axioms corrected_same_support
#print axioms exact_linear_test
#print axioms exact_moment
#print axioms exact_moment_family
end
end MomentRepair
