import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped BigOperators
namespace CutoffSigns

noncomputable def pos (x : ℝ) : ℝ := max x 0
noncomputable def neg (x : ℝ) : ℝ := max (-x) 0

/-- No positivity assumption on the truncated weight P. The negative
part of W-P is at least P on a zero of W. -/
theorem negpart_of_zero (W P : ℝ) (hw : W=0) :
    P ≤ neg (W-P) := by
  rw [hw]
  simp only [zero_sub,neg,neg_neg]
  exact le_max_left _ _

/-- At a retained nonnegative reference, the positive part of W-P
equals the reference exactly. -/
theorem pospart_on_reference (W P V : ℝ) (hw : W=V) (hp : P=0) (hv : 0≤V) :
    pos (W-P) = V := by
  simp [hw,hp,pos,max_eq_left hv]

/-- A nonnegative cross-mass dominates a designated mixed sum over
pairs where W=0 on one side and W=V, P=0, V≥0 on the other.
The reflection/complement map j is arbitrary here. -/
theorem cross_mass_bound {ι : Type*} (s good : Finset ι) (j : ι → ι)
    (W P V : ι → ℝ) (hs : good ⊆ s)
    (hz : ∀ n ∈ good, W n=0)
    (hm : ∀ n ∈ good, W (j n)=V (j n))
    (hp : ∀ n ∈ good, P (j n)=0)
    (hv : ∀ n ∈ good, 0≤V (j n)) :
    (∑ n ∈ good, P n*V (j n)) ≤
      ∑ n ∈ s, neg (W n-P n)*pos (W (j n)-P (j n)) := by
  calc
    _ ≤ ∑ n ∈ good, neg (W n-P n)*pos (W (j n)-P (j n)) := by
      apply Finset.sum_le_sum
      intro n hn
      rw [pospart_on_reference _ _ _ (hm n hn) (hp n hn) (hv n hn)]
      exact mul_le_mul_of_nonneg_right (negpart_of_zero _ _ (hz n hn)) (hv n hn)
    _ ≤ _ := by
      apply Finset.sum_le_sum_of_subset_of_nonneg hs
      intro n hn hng
      exact mul_nonneg (le_max_right _ _) (le_max_right _ _)

/-- Exact signed splitting at the scalar level. -/
theorem scalar_split (u : ℝ) : u = pos u-neg u := by
  unfold pos neg
  by_cases h : 0≤u
  · rw [max_eq_left h,max_eq_right (by linarith)]
    ring
  · rw [max_eq_right (by linarith),max_eq_left (by linarith)]
    ring

/-- For finite reflection convolution combine the two cross terms
when they are equal by symmetry. The equality of those two sums is
explicit input and was verified for the reflected natural-index
convolution separately in round6. -/
theorem signed_mass_split {ι : Type*} (s : Finset ι) (j : ι → ι) (L : ι → ℝ)
    (hcross : (∑ n ∈ s, pos (L n)*neg (L (j n))) =
              ∑ n ∈ s, neg (L n)*pos (L (j n))) :
    (∑ n ∈ s, L n*L (j n)) =
      (∑ n ∈ s, pos (L n)*pos (L (j n))) +
      (∑ n ∈ s, neg (L n)*neg (L (j n))) -
      2*(∑ n ∈ s, neg (L n)*pos (L (j n))) := by
  have ht : ∀ a b : ℝ, a*b =
      pos a*pos b + neg a*neg b - pos a*neg b - neg a*pos b := by
    intro a b
    calc
      a*b = (pos a-neg a)*(pos b-neg b) := by
        conv_lhs => rw [scalar_split a, scalar_split b]
      _ = _ := by ring
  calc
    _ = ∑ n ∈ s, (pos (L n)*pos (L (j n)) +
          neg (L n)*neg (L (j n)) - pos (L n)*neg (L (j n)) -
          neg (L n)*pos (L (j n))) :=
      Finset.sum_congr rfl (fun n hn => ht _ _)
    _ = _ := by
      simp only [Finset.sum_sub_distrib,Finset.sum_add_distrib,hcross]
      ring

/-- If the mixed nonnegative cross-mass is already ≥G−ε, attaining
the desired signed bound requires this quantitatively large same-sign
mass. This does NOT establish that such compensation actually occurs. -/
theorem required_compensation (G e η Cross Same Total : ℝ)
    (hc : G-e ≤ Cross)
    (hs : Total=Same-2*Cross)
    (ht : -(1-η)*G ≤ Total) :
    (1+η)*G-2*e ≤ Same := by linarith

/-- The rank-one main-term coefficient cannot improve by scalar
rescaling alone. -/
theorem rank_one_bound (t G : ℝ) (hG : 0≤G) : (2*t-t^2)*G ≤ G := by
  have h : 2*t-t^2 ≤ 1 := by nlinarith [sq_nonneg (t-1)]
  simpa using mul_le_mul_of_nonneg_right h hG

end CutoffSigns
#print axioms CutoffSigns.negpart_of_zero
#print axioms CutoffSigns.pospart_on_reference
#print axioms CutoffSigns.cross_mass_bound
#print axioms CutoffSigns.scalar_split
#print axioms CutoffSigns.signed_mass_split
#print axioms CutoffSigns.required_compensation
#print axioms CutoffSigns.rank_one_bound
