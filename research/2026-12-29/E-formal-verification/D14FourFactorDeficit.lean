import Std
import Lean
set_option maxRecDepth 4096
set_option maxHeartbeats 1000000

namespace D14FourFactor

/- Exact four-factor centered signed ramp. All quantities are scaled
   integers in one common unit. The ramp below is DOUBLED to avoid
   a fractional center. Analytic prime masses are not asserted. -/

def ramp (s : Int) (xs : List Int) : Int := match xs with
  | [] => max 0 s
  | x::rest => ramp s rest - ramp (s-2*x) rest

def total (a b c d : Int) : Int := a+b+c+d

/-- For sorted nonnegative log coordinates with largest at most half
    the total, twice the centered ramp equals the exact claimed minimum.
    All singles are active and all triple/quad terms are inactive. -/
theorem four_factor_center_formula (a b c d : Int)
    (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d)
    (hd : 2*d ≤ total a b c d) :
    ramp (total a b c d) [a,b,c,d] =
      -(2*min (2*a) (total a b c d-2*d)) := by
  unfold total at *
  have ht : 0 ≤ a+b+c+d := by omega
  have hsingA : 0 ≤ a+b+c+d-2*a := by omega
  have hsingB : 0 ≤ a+b+c+d-2*b := by omega
  have hsingC : 0 ≤ a+b+c+d-2*c := by omega
  have hsingD : 0 ≤ a+b+c+d-2*d := by omega
  have hAB : 0 ≤ a+b+c+d-2*a-2*b := by omega
  have hAC : 0 ≤ a+b+c+d-2*a-2*c := by omega
  have hBD : a+b+c+d-2*b-2*d ≤ 0 := by omega
  have hCD : a+b+c+d-2*c-2*d ≤ 0 := by omega
  have hABC : a+b+c+d-2*a-2*b-2*c ≤ 0 := by omega
  have hABD : a+b+c+d-2*a-2*b-2*d ≤ 0 := by omega
  have hACD : a+b+c+d-2*a-2*c-2*d ≤ 0 := by omega
  have hBCD : a+b+c+d-2*b-2*c-2*d ≤ 0 := by omega
  have hABCD : a+b+c+d-2*a-2*b-2*c-2*d ≤ 0 := by omega
  simp only [ramp]
  rw [Int.max_eq_right ht, Int.max_eq_right hsingA, Int.max_eq_right hsingB,
    Int.max_eq_right hsingC, Int.max_eq_right hsingD,
    Int.max_eq_right hAB, Int.max_eq_right hAC,
    Int.max_eq_left hBD, Int.max_eq_left hCD,
    Int.max_eq_left hABC, Int.max_eq_left hABD, Int.max_eq_left hACD,
    Int.max_eq_left hBCD, Int.max_eq_left hABCD]
  by_cases h : a+d ≤ b+c
  · have hAD : 0 ≤ a+b+c+d-2*a-2*d := by omega
    have hBC : a+b+c+d-2*b-2*c ≤ 0 := by omega
    have hm : 2*a ≤ a+b+c+d-2*d := by omega
    rw [Int.max_eq_right hAD, Int.max_eq_left hBC, Int.min_eq_left hm]
    omega
  · have hAD : a+b+c+d-2*a-2*d ≤ 0 := by omega
    have hBC : 0 ≤ a+b+c+d-2*b-2*c := by omega
    have hm : a+b+c+d-2*d ≤ 2*a := by omega
    rw [Int.max_eq_left hAD, Int.max_eq_right hBC, Int.min_eq_right hm]
    omega

/-- At roughness cutoff 9/50, the largest factor is at most 23/50
    and the two centered linear bounds both exceed 2/25 of total.
    The undoubled signed value is at most -(2/25) total. -/
theorem four_factor_rough_negative (a b c d : Int)
    (ht : 0 ≤ total a b c d) (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d)
    (hcut : 9*total a b c d ≤ 50*a) :
    25*ramp (total a b c d) [a,b,c,d] ≤ -4*total a b c d := by
  have hd : 2*d ≤ total a b c d := by
    unfold total at *
    omega
  rw [four_factor_center_formula a b c d hab hbc hcd hd]
  have h1 : 2*total a b c d ≤ 25*(2*a) := by omega
  have h2 : 2*total a b c d ≤ 25*(total a b c d-2*d) := by
    unfold total at *
    omega
  by_cases hm : 2*a ≤ total a b c d-2*d
  · rw [Int.min_eq_left hm]
    omega
  · rw [Int.min_eq_right (show total a b c d-2*d ≤ 2*a by omega)]
    omega

/-- The constant 2/25 is sharp at the continuous cutoff edge
    (9,9,9,23)/50; this integer witness is exact, not empirical. -/
theorem rough_constant_sharp :
    25*ramp 50 [9,9,9,23] = -4*50 := by decide

structure FourMass where
  a : Int
  b : Int
  c : Int
  d : Int
  weight : Int

def deficit (r : FourMass) : Int :=
  -r.weight*ramp (total r.a r.b r.c r.d) [r.a,r.b,r.c,r.d]

def radialWeight (r : FourMass) : Int :=
  r.weight * total r.a r.b r.c r.d

def admissible (r : FourMass) : Prop :=
  0 ≤ total r.a r.b r.c r.d ∧
  r.a ≤ r.b ∧ r.b ≤ r.c ∧ r.c ≤ r.d ∧
  9*total r.a r.b r.c r.d ≤ 50*r.a ∧ 0 ≤ r.weight

/-- Nonnegative weighting preserves the doubled 4/25 budget
    pointwise; no unsigned total is used to substitute a signed one. -/
theorem weighted_four_deficit (r : FourMass) (h : admissible r) :
    4*radialWeight r ≤ 25*deficit r := by
  obtain ⟨ht,hab,hbc,hcd,hcut,hw⟩ := h
  have h0 := four_factor_rough_negative r.a r.b r.c r.d ht hab hbc hcd hcut
  have h1 := Int.mul_le_mul_of_nonneg_left h0 hw
  unfold radialWeight deficit
  simp only [Int.mul_neg, Int.neg_mul, Int.mul_comm, Int.mul_left_comm, Int.mul_assoc] at h1 ⊢
  omega

/-- Arbitrary finite weighted rank-four sum; exact positive deficit
    once each actual rank-four record meets the rough cutoff. -/
theorem finite_four_deficit (rs : List FourMass)
    (h : ∀ r ∈ rs, admissible r) :
    4*(rs.map radialWeight).sum ≤ 25*(rs.map deficit).sum := by
  induction rs with
  | nil => simp
  | cons r rs ih =>
    have hr := weighted_four_deficit r (h r (by simp))
    have ht := ih (by
      intro x hx
      exact h x (by simp [hx]))
    simp [List.sum_cons, Int.mul_add]
    omega

end D14FourFactor
