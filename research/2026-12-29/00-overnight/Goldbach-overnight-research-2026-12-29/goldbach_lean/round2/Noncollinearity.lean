import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Algebraic finite positivity certificates. No unproved zeta-zero estimates
enter the proofs. In applications, the pointwise reconstruction identity
and the numerical enclosures are hypotheses that must be independently met.
-/
namespace GoldbachCertificates

private theorem abs_sub_triangle (a b : ℝ) : |a-b| ≤ |a| + |b| := by
  calc
    |a-b| = |a-(-(-b))| := by rw [neg_neg]
    _ ≤ |a-0| + |0-(-(-b))| := abs_sub_le _ _ _
    _ = |a| + |b| := by simp

/-- The known compensator vector cancels exactly, independently of the
signs of all modes. -/
theorem det_cancel (z₁ z₂ c₁ c₂ r₁ r₂ : ℝ)
    (h₁ : r₁=z₁+c₁) (h₂ : r₂=z₂+c₂) :
    c₂*z₁-c₁*z₂ = c₂*r₁-c₁*r₂ := by rw [h₁,h₂]; ring

theorem det_bound (z₁ z₂ c₁ c₂ r₁ r₂ R : ℝ)
    (h₁ : r₁=z₁+c₁) (h₂ : r₂=z₂+c₂) (b₁ : |r₁| ≤ R) (b₂ : |r₂| ≤ R) :
    |c₂*z₁-c₁*z₂| ≤ (|c₁| + |c₂|)*R := by
  rw [det_cancel z₁ z₂ c₁ c₂ r₁ r₂ h₁ h₂]
  calc
    |c₂*r₁-c₁*r₂| ≤ |c₂*r₁| + |c₁*r₂| := abs_sub_triangle _ _
    _ = |c₂| *|r₁| + |c₁| *|r₂| := by simp [abs_mul]
    _ ≤ |c₂| *R+|c₁| *R := add_le_add
      (mul_le_mul_of_nonneg_left b₁ (abs_nonneg _))
      (mul_le_mul_of_nonneg_left b₂ (abs_nonneg _))
    _ = (|c₁| + |c₂|)*R := by ring

theorem det_cert (z₁ z₂ c₁ c₂ r₁ r₂ R : ℝ)
    (h₁ : r₁=z₁+c₁) (h₂ : r₂=z₂+c₂) (b₁ : |r₁| ≤ R) (b₂ : |r₂| ≤ R)
    (hD : c₂*z₁-c₁*z₂ ≠ 0) : 0 < R := by
  have hd := det_bound z₁ z₂ c₁ c₂ r₁ r₂ R h₁ h₂ b₁ b₂
  have hp := (abs_pos.mpr hD).trans_le hd
  by_contra hn
  exact (not_lt_of_ge (mul_nonpos_of_nonneg_of_nonpos (add_nonneg (abs_nonneg _) (abs_nonneg _))
      (le_of_not_gt hn))) hp

/-- Spectral enclosure only: c is known exactly. A useful lower bound
without division and valid even in the degenerate c=0 case. -/
theorem det_error_bound (z₁ z₂ w₁ w₂ c₁ c₂ e₁ e₂ : ℝ)
    (h₁ : |z₁-w₁| ≤ e₁) (h₂ : |z₂-w₂| ≤ e₂) :
    |(c₂*z₁-c₁*z₂) - (c₂*w₁-c₁*w₂)| ≤ |c₂| *e₁+|c₁| *e₂ := by
  rw [show (c₂*z₁-c₁*z₂)-(c₂*w₁-c₁*w₂) =
      c₂*(z₁-w₁)-c₁*(z₂-w₂) by ring]
  calc
    |c₂*(z₁-w₁)-c₁*(z₂-w₂)| ≤ |c₂*(z₁-w₁)| + |c₁*(z₂-w₂)| := abs_sub_triangle _ _
    _ = |c₂| *|z₁-w₁| + |c₁| *|z₂-w₂| := by simp [abs_mul]
    _ ≤ |c₂| *e₁+|c₁| *e₂ := add_le_add
      (mul_le_mul_of_nonneg_left h₁ (abs_nonneg _))
      (mul_le_mul_of_nonneg_left h₂ (abs_nonneg _))

/-- Positive-part lower bound, accounting for spectral enclosures.
The strict positivity condition uses no division or floating-point sign
assumption. -/
theorem interval_lower (z₁ z₂ w₁ w₂ c₁ c₂ r₁ r₂ R e₁ e₂ : ℝ)
    (h₁ : r₁=z₁+c₁) (h₂ : r₂=z₂+c₂) (b₁ : |r₁| ≤ R) (b₂ : |r₂| ≤ R)
    (ez₁ : |z₁-w₁| ≤ e₁) (ez₂ : |z₂-w₂| ≤ e₂) :
    max 0 (|c₂*w₁-c₁*w₂| - |c₂| *e₁-|c₁| *e₂) ≤ (|c₁| + |c₂|)*R := by
  have hD := det_bound z₁ z₂ c₁ c₂ r₁ r₂ R h₁ h₂ b₁ b₂
  have he := det_error_bound z₁ z₂ w₁ w₂ c₁ c₂ e₁ e₂ ez₁ ez₂
  have he' : |(c₂*w₁-c₁*w₂)-(c₂*z₁-c₁*z₂)| ≤ |c₂| *e₁+|c₁| *e₂ :=
    by rw [abs_sub_comm]; exact he
  have hx : |c₂*w₁-c₁*w₂| ≤
      |(c₂*w₁-c₁*w₂)-(c₂*z₁-c₁*z₂)| + |c₂*z₁-c₁*z₂| := by
    simpa using abs_sub_le (c₂*w₁-c₁*w₂) (c₂*z₁-c₁*z₂) 0
  have hR := (abs_nonneg r₁).trans b₁
  apply max_le
  · exact mul_nonneg (add_nonneg (abs_nonneg _) (abs_nonneg _)) hR
  · linarith

/-- A verifiable strict inequality in the central estimates and error
budgets suffices. -/
theorem interval_cert (z₁ z₂ w₁ w₂ c₁ c₂ r₁ r₂ R e₁ e₂ : ℝ)
    (h₁ : r₁=z₁+c₁) (h₂ : r₂=z₂+c₂) (b₁ : |r₁| ≤ R) (b₂ : |r₂| ≤ R)
    (ez₁ : |z₁-w₁| ≤ e₁) (ez₂ : |z₂-w₂| ≤ e₂)
    (hcert : |c₂| *e₁+|c₁| *e₂ < |c₂*w₁-c₁*w₂|) : 0 < R := by
  have hh := interval_lower z₁ z₂ w₁ w₂ c₁ c₂ r₁ r₂ R e₁ e₂ h₁ h₂ b₁ b₂ ez₁ ez₂
  have hp : 0 < |c₂*w₁-c₁*w₂| - |c₂| *e₁-|c₁| *e₂ := by linarith
  have hp' := hp.trans_le ((le_max_right 0 _).trans hh)
  by_contra hn
  exact (not_lt_of_ge (mul_nonpos_of_nonneg_of_nonpos (add_nonneg (abs_nonneg _) (abs_nonneg _))
      (le_of_not_gt hn))) hp'

/-- Both spectral and compensator estimates may be inexact. The
multiplication enclosures include both cross-error terms. -/
theorem product_enclosure (x y a b e f : ℝ)
    (hx : |x-a| ≤ e) (hy : |y-b| ≤ f) :
    |x*y-a*b| ≤ (|a| + e)*f + |b| *e := by
  have hx' : |x| ≤ |a| + e := by
    have h := abs_sub_le x a 0
    simp only [sub_zero] at h
    linarith
  have hf := (abs_nonneg (y-b)).trans hy
  rw [show x*y-a*b = x*(y-b)+b*(x-a) by ring]
  calc
    |x*(y-b)+b*(x-a)| ≤ |x*(y-b)| + |b*(x-a)| := abs_add_le _ _
    _ = |x| *|y-b| + |b| *|x-a| := by simp [abs_mul]
    _ ≤ |x| *f + |b| *e := add_le_add
      (mul_le_mul_of_nonneg_left hy (abs_nonneg _))
      (mul_le_mul_of_nonneg_left hx (abs_nonneg _))
    _ ≤ (|a| + e)*f + |b| *e := add_le_add_right
      (mul_le_mul_of_nonneg_right hx' hf) _

/-- Explicit usable numerator margin when both the spectral and known
compensator vectors have certified interval errors. -/
theorem both_intervals_cert (z₁ z₂ w₁ w₂ c₁ c₂ a₁ a₂ r₁ r₂ R e₁ e₂ f₁ f₂ : ℝ)
    (h₁ : r₁=z₁+c₁) (h₂ : r₂=z₂+c₂) (b₁ : |r₁| ≤ R) (b₂ : |r₂| ≤ R)
    (ez₁ : |z₁-w₁| ≤ e₁) (ez₂ : |z₂-w₂| ≤ e₂)
    (ec₁ : |c₁-a₁| ≤ f₁) (ec₂ : |c₂-a₂| ≤ f₂)
    (hcert : (|a₂| + f₂)*e₁ + |w₁| *f₂ +
      ((|a₁| + f₁)*e₂ + |w₂| *f₁) < |a₂*w₁-a₁*w₂|) : 0 < R := by
  apply det_cert z₁ z₂ c₁ c₂ r₁ r₂ R h₁ h₂ b₁ b₂
  intro hz
  have hp1 := product_enclosure c₂ z₁ a₂ w₁ f₂ e₁ ec₂ ez₁
  have hp2 := product_enclosure c₁ z₂ a₁ w₂ f₁ e₂ ec₁ ez₂
  have h := abs_sub_triangle (c₂*z₁-a₂*w₁) (c₁*z₂-a₁*w₂)
  have hrev : |(c₂*z₁-a₂*w₁)-(c₁*z₂-a₁*w₂)| = |a₂*w₁-a₁*w₂| := by
    calc
      |(c₂*z₁-a₂*w₁)-(c₁*z₂-a₁*w₂)| =
       |(c₂*z₁-c₁*z₂)-(a₂*w₁-a₁*w₂)| := by congr 1; ring
      _ = |a₂*w₁-a₁*w₂| := by rw [hz,abs_sub_comm]; simp
  rw [hrev] at h
  linarith

end GoldbachCertificates
#print axioms GoldbachCertificates.det_cancel
#print axioms GoldbachCertificates.det_bound
#print axioms GoldbachCertificates.det_cert
#print axioms GoldbachCertificates.det_error_bound
#print axioms GoldbachCertificates.interval_lower
#print axioms GoldbachCertificates.interval_cert

#print axioms GoldbachCertificates.product_enclosure
#print axioms GoldbachCertificates.both_intervals_cert
