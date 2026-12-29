import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped BigOperators
namespace ConeDistance

/-! Exact finite distance to the nonnegative no-pair cone. The cone
is a union of rays, not a convex cone. All calculations are in ℝ.
-/
noncomputable def up (a : ℝ) : ℝ := max a 0
noncomputable def down (a : ℝ) : ℝ := max (-a) 0
noncomputable def pairCost (a b : ℝ) : ℝ :=
  (down a)^2+(down b)^2+min ((up a)^2) ((up b)^2)

theorem ray_lower (a x : ℝ) (hx : 0≤x) :
    (down a)^2 ≤ (a-x)^2 := by
  unfold down
  by_cases ha : 0≤a
  · rw [max_eq_right (by linarith)]
    simpa using sq_nonneg (a-x)
  · rw [max_eq_left (by linarith)]
    nlinarith [mul_nonneg (show 0≤ -a by linarith) hx,sq_nonneg x]

theorem ray_attained (a : ℝ) : (a-up a)^2=(down a)^2 := by
  unfold up down
  by_cases h : 0≤a
  · rw [max_eq_left h,max_eq_right (by linarith)]
    ring
  · rw [max_eq_right (by linarith),max_eq_left (by linarith)]
    ring

theorem energy_split (a : ℝ) : a^2=(up a)^2+(down a)^2 := by
  unfold up down
  by_cases h : 0≤a
  · rw [max_eq_left h,max_eq_right (by linarith)]
    ring
  · rw [max_eq_right (by linarith),max_eq_left (by linarith)]
    ring

/-- Every point on either permitted nonnegative coordinate ray
has squared error at least the explicit formula. -/
theorem pair_lower (a b x y : ℝ) (hx : 0≤x) (hy : 0≤y) (hxy : x*y=0) :
    pairCost a b ≤ (a-x)^2+(b-y)^2 := by
  unfold pairCost
  rcases mul_eq_zero.mp hxy with hz|hz
  · subst x
    rw [sub_zero]
    have h := ray_lower b y hy
    have ha := energy_split a
    have hm := min_le_left ((up a)^2) ((up b)^2)
    linarith
  · subst y
    rw [sub_zero]
    have h := ray_lower a x hx
    have hb := energy_split b
    have hm := min_le_right ((up a)^2) ((up b)^2)
    linarith

/-- An explicit optimal choice always exists for arbitrary signed
approximate coordinates, without convexity assumptions. -/
theorem pair_attained (a b : ℝ) :
    ∃ x y : ℝ, 0≤x ∧ 0≤y ∧ x*y=0 ∧
      (a-x)^2+(b-y)^2=pairCost a b := by
  rcases le_total ((up a)^2) ((up b)^2) with h|h
  · refine ⟨0,up b,le_rfl,le_max_right _ _,by simp,?_⟩
    unfold pairCost
    rw [sub_zero,ray_attained,min_eq_left h,energy_split a]
    ring
  · refine ⟨up a,0,le_max_right _ _,le_rfl,by simp,?_⟩
    unfold pairCost
    rw [sub_zero,ray_attained,min_eq_right h,energy_split b]
    ring

/-- For nonnegative true coordinates the squared optimal distance
is exactly the smaller square. -/
theorem nonnegative_pair_cost (a b : ℝ) (ha : 0≤a) (hb : 0≤b) :
    pairCost a b = min (a^2) (b^2) := by
  simp [pairCost,up,down,max_eq_left ha,max_eq_left hb,
    max_eq_right (show -a≤0 by linarith),max_eq_right (show -b≤0 by linarith)]

theorem min_square_le_product (a b : ℝ) (ha : 0≤a) (hb : 0≤b) :
    min (a^2) (b^2) ≤ a*b := by
  rcases le_total a b with h|h
  · exact (min_le_left _ _).trans (by nlinarith [mul_nonneg ha (sub_nonneg.mpr h)])
  · exact (min_le_right _ _).trans (by nlinarith [mul_nonneg hb (sub_nonneg.mpr h)])

/-- Sum over *unordered* pairs; the central coordinate is separate
and enters with factor one, not two. If no central coordinate is
present, set c=0. -/
theorem finite_ordered_pair_bound {ι : Type*} (s : Finset ι) (a b : ι → ℝ) (c : ℝ)
    (ha : ∀ i ∈ s, 0≤a i) (hb : ∀ i ∈ s, 0≤b i) :
    2*(∑ i ∈ s, pairCost (a i) (b i)) + c^2 ≤
      2*(∑ i ∈ s, a i*b i) + c^2 := by
  have h : (∑ i ∈ s, pairCost (a i) (b i)) ≤ ∑ i ∈ s, a i*b i := by
    apply Finset.sum_le_sum
    intro i hi
    rw [nonnegative_pair_cost _ _ (ha i hi) (hb i hi)]
    exact min_square_le_product _ _ (ha i hi) (hb i hi)
  linarith

/-- Exact finite cone-distance lower bound against any no-pair candidate. -/
theorem finite_cone_lower {ι : Type*} (s : Finset ι)
    (a b x y : ι → ℝ) (c : ℝ)
    (hx : ∀ i ∈ s, 0≤x i) (hy : ∀ i ∈ s, 0≤y i)
    (hz : ∀ i ∈ s, x i*y i=0) :
    (∑ i ∈ s, pairCost (a i) (b i))+c^2 ≤
      (∑ i ∈ s, ((a i-x i)^2+(b i-y i)^2))+c^2 := by
  exact add_le_add_right (Finset.sum_le_sum (fun i hi =>
    pair_lower _ _ _ _ (hx i hi) (hy i hi) (hz i hi))) _

/-- The finite distance formula is attained simultaneously at all
coordinates; each independent pair can use its own optimal ray. The
central coordinate of every no-pair candidate is exactly zero. -/
theorem finite_cone_attained {ι : Type*} (s : Finset ι)
    (a b : ι → ℝ) (c : ℝ) :
    ∃ x y : ι → ℝ,
      (∀ i ∈ s, 0≤x i) ∧ (∀ i ∈ s, 0≤y i) ∧
      (∀ i ∈ s, x i*y i=0) ∧
      (∑ i ∈ s, ((a i-x i)^2+(b i-y i)^2))+c^2 =
        (∑ i ∈ s, pairCost (a i) (b i))+c^2 := by
  let x : ι → ℝ := fun i => Classical.choose (pair_attained (a i) (b i))
  let y : ι → ℝ := fun i => Classical.choose (Classical.choose_spec (pair_attained (a i) (b i)))
  have hh (i : ι) : 0≤x i ∧ 0≤y i ∧ x i*y i=0 ∧
      (a i-x i)^2+(b i-y i)^2=pairCost (a i) (b i) :=
    Classical.choose_spec (Classical.choose_spec (pair_attained (a i) (b i)))
  refine ⟨x,y,fun i _ => (hh i).1,fun i _ => (hh i).2.1,
    fun i _ => (hh i).2.2.1,?_⟩
  rw [show (∑ i ∈ s, ((a i-x i)^2+(b i-y i)^2)) =
      (∑ i ∈ s, pairCost (a i) (b i)) from
      Finset.sum_congr rfl (fun i _ => (hh i).2.2.2)]

/-- Purely algebraic strict positivity certificate. Error is an
independently certified bound on the squared coordinate errors.
This rule needs no square root, division, or approximate sign test. -/
theorem finite_positive_cert {ι : Type*} (s : Finset ι)
    (a b x y : ι → ℝ) (c z errorSq : ℝ)
    (hx : ∀ i ∈ s, 0≤x i) (hy : ∀ i ∈ s, 0≤y i)
    (herr : (∑ i ∈ s, ((a i-x i)^2+(b i-y i)^2))+(c-z)^2 ≤ errorSq)
    (hcert : errorSq < (∑ i ∈ s, pairCost (a i) (b i))+c^2) :
    0 < 2*(∑ i ∈ s, x i*y i)+z^2 := by
  by_contra hn
  have hh : ∀ i ∈ s, 0≤x i*y i := fun i hi => mul_nonneg (hx i hi) (hy i hi)
  have hs : 0≤∑ i ∈ s, x i*y i := Finset.sum_nonneg hh
  have hR : 2*(∑ i ∈ s, x i*y i)+z^2 ≤ 0 := le_of_not_gt hn
  have hzsq : z^2=0 := by linarith [sq_nonneg z]
  have hz : z=0 := sq_eq_zero_iff.mp hzsq
  have hs0 : (∑ i ∈ s, x i*y i)=0 := by linarith
  have hp : ∀ i ∈ s, x i*y i=0 := (Finset.sum_eq_zero_iff_of_nonneg hh).mp hs0
  have hcone := finite_cone_lower s a b x y c hx hy hp
  rw [hz,sub_zero] at herr
  linarith

/-- A quantitative scalar margin once the distance error budget is
known. This is the algebraic last step of the norm triangle argument,
not a proof of that functional-analytic error estimate. -/
theorem positive_part_margin (D e q R : ℝ)
    (hD : D≤q+e) (hq : 0≤q) (hR : q^2≤R) :
    (max 0 (D-e))^2≤R := by
  have hm : max 0 (D-e) ≤ q := max_le hq (by linarith)
  have h0 : 0 ≤ max 0 (D-e) := le_max_left _ _
  have hh := mul_nonneg (sub_nonneg.mpr hm) (add_nonneg hq h0)
  nlinarith

end ConeDistance
#print axioms ConeDistance.ray_lower
#print axioms ConeDistance.ray_attained
#print axioms ConeDistance.energy_split
#print axioms ConeDistance.pair_lower
#print axioms ConeDistance.pair_attained
#print axioms ConeDistance.nonnegative_pair_cost
#print axioms ConeDistance.min_square_le_product
#print axioms ConeDistance.finite_ordered_pair_bound
#print axioms ConeDistance.finite_cone_lower
#print axioms ConeDistance.finite_positive_cert
#print axioms ConeDistance.positive_part_margin

#print axioms ConeDistance.finite_cone_attained
