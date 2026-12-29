import Mathlib.Data.Complex.Exponential
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

open scoped BigOperators
namespace GoldbachSelector
open Real

noncomputable def factor (x : ℝ) : ℝ := 1-exp (-x)
noncomputable def weight {ι : Type*} (s : Finset ι) (a : ι → ℝ) (c : ℝ) : ℝ :=
  ∏ i ∈ s, factor (c*a i)

theorem factor_nonneg (x : ℝ) (hx : 0 ≤ x) : 0 ≤ factor x := by
  unfold factor
  exact sub_nonneg.mpr (exp_le_one_iff.mpr (by linarith))

theorem factor_upper (x : ℝ) : factor x ≤ x := by
  unfold factor
  linarith [one_sub_le_exp_neg x]

theorem factor_half_upper (x : ℝ) (hx : 0 ≤ x) :
    factor (x/2) ≤ (1/2 : ℝ)*exp (x/4)*factor x := by
  let u := exp (-x/4)
  let v := exp (x/4)
  have hu : 0 < u := exp_pos _
  have hv : 0 < v := exp_pos _
  have huv : u*v = 1 := by dsimp [u,v]; rw [← exp_add,show (-x/4+x/4) = 0 by ring, exp_zero]
  have h2 : u*u = exp (- (x/2)) := by
    dsimp [u]; rw [← exp_add,show (-x/4 + -x/4) = -(x/2) by ring]
  have hh : exp (-x) = exp (-(x/2))*exp (-(x/2)) := by rw [← exp_add]; congr 1; ring
  have hAM : 2*u ≤ 1+exp (-(x/2)) := by rw [← h2]; nlinarith [sq_nonneg (1-u)]
  have hF : 0 ≤ factor (x/2) := factor_nonneg _ (by linarith)
  have hmul := mul_le_mul_of_nonneg_right hAM hF
  have hprod : (1+exp (-(x/2)))*factor (x/2) = factor x := by
    unfold factor
    rw [hh]
    ring
  rw [hprod] at hmul
  have mm := mul_le_mul_of_nonneg_left hmul (show 0 ≤ v/2 by linarith)
  have hcv : (v/2)*(2*u*factor (x/2)) = factor (x/2) := by
    calc
      _ = u*v*factor (x/2) := by ring
      _ = _ := by rw [huv,one_mul]
  rw [hcv] at mm
  calc
    _ ≤ v/2*factor x := mm
    _ = _ := by dsimp [v]; ring

theorem weight_nonneg {ι : Type*} (s : Finset ι) (a : ι → ℝ) (c : ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hc : 0 ≤ c) : 0 ≤ weight s a c :=
  Finset.prod_nonneg fun i hi => factor_nonneg _ (mul_nonneg hc (ha i hi))

/-- The bounded logarithmic mass of the prime-factor lists is sufficient
for the 1/6 upper bound. No hypothesis about primes is made here. -/
theorem rank_three_ratio {ι : Type*} (s : Finset ι) (a : ι → ℝ) (c : ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hc : 0 ≤ c) (hc' : c ≤ 1/2)
    (hm : (∑ i ∈ s, a i) ≤ 2) (hr : 3 ≤ s.card) :
    weight s a (c/2) ≤ weight s a c / 6 := by
  have hp := weight_nonneg s a c ha hc
  have h := Finset.prod_le_prod
    (s := s) (f := fun i => factor ((c/2)*a i))
    (g := fun i => ((1/2 : ℝ)*exp (c*a i/4))*factor (c*a i))
    (fun i hi => factor_nonneg _ (mul_nonneg (by linarith) (ha i hi)))
    (fun i hi => by
      dsimp only
      rw [show (c/2)*a i = c*a i/2 by ring]
      exact factor_half_upper _ (mul_nonneg hc (ha i hi)))
  have hprod : (∏ i ∈ s, ((1/2 : ℝ)*exp (c*a i/4))*factor (c*a i)) =
      (1/2 : ℝ)^s.card * exp (∑ i ∈ s, c*a i/4) * weight s a c := by
    unfold weight
    rw [Finset.prod_mul_distrib,Finset.prod_mul_distrib,Finset.prod_const,← exp_sum]
  rw [hprod] at h
  have hmass : (∑ i ∈ s, c*a i/4) ≤ 1/4 := by
    have hsum : (∑ i ∈ s, c*a i/4) = (c/4)*(∑ i ∈ s,a i) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i hi; ring
    rw [hsum]
    have h₁ := mul_le_mul_of_nonneg_left hm (show 0 ≤ c/4 by linarith)
    linarith
  have he : exp (∑ i ∈ s,c*a i/4) ≤ (4/3 : ℝ) := by
    apply le_trans (exp_le_exp_of_le hmass)
    have hb := exp_bound_div_one_sub_of_interval (show (0:ℝ) ≤ 1/4 by norm_num)
      (show (1/4:ℝ) < 1 by norm_num)
    norm_num at hb ⊢
    exact hb
  have hb : (1/2 : ℝ)^s.card ≤ 1/8 := by
    have hh := pow_le_pow_of_le_one (show (0:ℝ) ≤ 1/2 by norm_num)
      (show (1/2:ℝ) ≤ 1 by norm_num) hr
    norm_num at hh
    exact hh
  have hbc : (1/2:ℝ)^s.card * exp (∑ i ∈ s,c*a i/4) ≤ (1/6:ℝ) := by
    calc
      _ ≤ (1/8:ℝ) * exp (∑ i ∈ s,c*a i/4) :=
        mul_le_mul_of_nonneg_right hb (exp_nonneg _)
      _ ≤ (1/8:ℝ)*(4/3) := mul_le_mul_of_nonneg_left he (by norm_num)
      _ = _ := by norm_num
  calc
    weight s a (c/2) ≤ (1/2 : ℝ)^s.card * exp (∑ i ∈ s,c*a i/4) * weight s a c := h
    _ ≤ (1/6 : ℝ)*weight s a c := mul_le_mul_of_nonneg_right hbc hp
    _ = _ := by ring

/-- The rank-two weight bound, allowing two equal *values* on different
indices (a shared prime factor counted once per side). -/
theorem rank_two_cap {ι : Type*} (s : Finset ι) (a : ι → ℝ) (c : ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hc : 0 ≤ c)
    (hm : (∑ i ∈ s,a i) ≤ 2) (hr : s.card=2) :
    weight s a (c/2) ≤ c^2/4 := by
  classical
  obtain ⟨i,j,hij,hs⟩ := Finset.card_eq_two.mp hr
  subst s
  have hai := ha i (by simp)
  have haj := ha j (by simp)
  simp [hij] at hm
  have hAM : a i*a j ≤ 1 := by
    have hh := mul_nonneg (show 0 ≤ 2-(a i+a j) by linarith)
      (show 0 ≤ 2+(a i+a j) by linarith)
    nlinarith [sq_nonneg (a i-a j)]
  simp [weight,hij]
  calc
    _ ≤ ((c/2)*a i)*factor ((c/2)*a j) := mul_le_mul_of_nonneg_right
      (factor_upper _) (factor_nonneg _ (mul_nonneg (by linarith) haj))
    _ ≤ ((c/2)*a i)*((c/2)*a j) := mul_le_mul_of_nonneg_left
      (factor_upper _) (mul_nonneg (by linarith) hai)
    _ = (c^2/4)*(a i*a j) := by ring
    _ ≤ (c^2/4)*1 := mul_le_mul_of_nonneg_left hAM (by linarith [sq_nonneg c])
    _ = c^2/4 := mul_one _

/-- Complementary lower ratio: for each factor,
(1-exp(-x))/2 ≤ 1-exp(-x/2), from a square identity. -/
theorem factor_half_lower (x : ℝ) : (1/2 : ℝ)*factor x ≤ factor (x/2) := by
  have hh : exp (-x) = exp (-(x/2))*exp (-(x/2)) := by rw [← exp_add]; congr 1; ring
  unfold factor
  rw [hh]
  nlinarith [sq_nonneg (1-exp (-(x/2)))]

theorem rank_two_gap {ι : Type*} (s : Finset ι) (a : ι → ℝ) (c : ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hc : 0 ≤ c) (hr : s.card=2) :
    weight s a c / 16 ≤ weight s a (c/2) - (3/16 : ℝ)*weight s a c := by
  have hh := Finset.prod_le_prod (s := s)
    (f := fun i => (1/2 : ℝ)*factor (c*a i))
    (g := fun i => factor ((c/2)*a i))
    (fun i hi => mul_nonneg (by norm_num) (factor_nonneg _ (mul_nonneg hc (ha i hi))))
    (fun i hi => by
      dsimp only
      rw [show (c/2)*a i = c*a i/2 by ring]
      exact factor_half_lower _)
  change (∏ i ∈ s, (1/2 : ℝ)*factor (c*a i)) ≤ weight s a (c/2) at hh
  rw [Finset.prod_mul_distrib, Finset.prod_const,hr] at hh
  change (1/2 : ℝ)^2 * weight s a c ≤ weight s a (c/2) at hh
  linarith

end GoldbachSelector
#print axioms GoldbachSelector.factor_nonneg
#print axioms GoldbachSelector.factor_upper
#print axioms GoldbachSelector.factor_half_upper
#print axioms GoldbachSelector.weight_nonneg
#print axioms GoldbachSelector.rank_three_ratio
#print axioms GoldbachSelector.rank_two_cap

#print axioms GoldbachSelector.factor_half_lower
#print axioms GoldbachSelector.rank_two_gap
