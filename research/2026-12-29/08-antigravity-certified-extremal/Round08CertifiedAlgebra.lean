/-
  Round08CertifiedAlgebra.lean

  STATUS: UNCOMPILED DRAFT
  (lean / lake / Mathlib are not installed in this VM environment; per AGENTS.md,
   this file is explicitly labeled as an uncompiled draft and MUST NOT be cited as
   machine-checked Lean.)

  Formalizes the new algebraic cores of Round 08:
  1. Theorem 1.4 (Blaschke Conformal Map Psi(w) = w(w - sqrt 2)/(sqrt 2 * w - 1)):
     - Exact unit modulus |Psi(e^{i alpha})|^2 = 1 for c^2 + s^2 = 1.
     - Exact non-positive real part Re(Psi(e^{i alpha})) = -(sqrt 2 * c - 1)^2 / (3 - 2 sqrt 2 * c) <= 0.
     - Exact derivative numerator factorization (2w - r)(rw - 1) - r(w^2 - rw) = r(w^2 - rw + 1) when r^2 = 2.
     - Exact Hardy-space constant identity (3 + 2r)(2 + r) = r(7 + 5r) when r^2 = 2.
  2. Review A Point 2 (Conservative Discrete Semicircle Clipping):
     - If 0 <= eta <= 1/Z and 3 <= Z, then eta / (1 - eta) <= 3 / (2 * Z).
  3. Theorem 2.2 & 2.4 (Exact Partial-Fraction Splits for Fraction Certification):
     - (V - t) / (t * (theta - t)) = (V / theta) / t - ((theta - V) / theta) / (theta - t).
     - 1 / (t * (theta - t)) = (1 / theta) * (1 / t + 1 / (theta - t)).
-/

import Mathlib.Tactic

namespace GoldbachRound08

/-! ### Part 1: Theorem 1.4 — Exact Algebraic Identities for Psi(w) = w(w - sqrt 2)/(sqrt 2*w - 1) -/

/-- Exact denominator identity on |w| = 1 (w = c + i s, c^2 + s^2 = 1, r^2 = 2):
    |r*w - 1|^2 = (r*c - 1)^2 + (r*s)^2 = 3 - 2*r*c. -/
theorem blaschke_denom_sq (r c s : ℝ) (hr : r ^ 2 = 2) (hcs : c ^ 2 + s ^ 2 = 1) :
    (r * c - 1) ^ 2 + (r * s) ^ 2 = 3 - 2 * r * c := by
  nlinarith

/-- Strict positivity of the denominator 3 - 2*r*c on |w| = 1 (for r = sqrt 2, c <= 1). -/
theorem blaschke_denom_pos (r c : ℝ) (hr : r ^ 2 = 2) (hrpos : 0 < r) (hc : c ≤ 1) :
    0 < 3 - 2 * r * c := by
  have hrlt : r < 3 / 2 := by nlinarith
  have h1 : 2 * r * c ≤ 2 * r := by nlinarith
  have h2 : 2 * r < 3 := by linarith
  linarith

/-- Exact unit-modulus numerator = denominator identity on |w| = 1:
    |w(w - r)|^2 = |r*w - 1|^2 whenever r^2 = 2 and c^2 + s^2 = 1. -/
theorem blaschke_unit_modulus (r c s : ℝ) (hr : r ^ 2 = 2) (hcs : c ^ 2 + s ^ 2 = 1) :
    (c ^ 2 - s ^ 2 - r * c) ^ 2 + (2 * c * s - r * s) ^ 2
      = (r * c - 1) ^ 2 + (r * s) ^ 2 := by
  have h1 : (c ^ 2 - s ^ 2 - r * c) ^ 2 + (2 * c * s - r * s) ^ 2
          = (c ^ 2 + s ^ 2) ^ 2 - 2 * r * c * (c ^ 2 + s ^ 2) + r ^ 2 * (c ^ 2 + s ^ 2) := by
    ring
  rw [h1, hcs, hr]
  nlinarith

/-- Exact real-part numerator of Psi(e^{i alpha}) = w(w - r)/(rw - 1):
    Re(w(w - r) * conj(rw - 1)) = -(r*c - 1)^2 <= 0!
    This proves Psi(|w| = 1) lies entirely in the left semicircle E_- = {Re(zeta) <= 0}. -/
theorem blaschke_real_part_nonpos (r c s : ℝ) (hr : r ^ 2 = 2) (hcs : c ^ 2 + s ^ 2 = 1) :
    (c ^ 2 - s ^ 2 - r * c) * (r * c - 1) + (2 * c * s - r * s) * (r * s)
      = -(r * c - 1) ^ 2 := by
  have h1 : (c ^ 2 - s ^ 2 - r * c) * (r * c - 1) + (2 * c * s - r * s) * (r * s)
          = r * c * (c ^ 2 + s ^ 2) - (c ^ 2 - s ^ 2) - r ^ 2 * c ^ 2 + r * c - r ^ 2 * s ^ 2 := by
    ring
  rw [h1, hcs, hr]
  nlinarith

/-- Exact numerator factorization of Psi'(w):
    (2w - r)(rw - 1) - r(w^2 - rw) = r(w^2 - rw + 1) whenever r^2 = 2. -/
theorem blaschke_deriv_numerator (r w : ℝ) (hr : r ^ 2 = 2) :
    (2 * w - r) * (r * w - 1) - r * (w ^ 2 - r * w) = r * (w ^ 2 - r * w + 1) := by
  nlinarith

/-- Exact algebraic constant in the Hardy-space Jacobian bound:
    (3 + 2r)(2 + r) = r(7 + 5r) when r^2 = 2. -/
theorem hardy_jacobian_constant (r : ℝ) (hr : r ^ 2 = 2) :
    (3 + 2 * r) * (2 + r) = r * (7 + 5 * r) := by
  nlinarith

/-! ### Part 2: Review A Point 2 — Conservative Discrete Semicircle Clipping -/

/-- For any discrete cyclic group G with eta <= 1/Z and Z >= 3,
    eta / (1 - eta) <= 3 / (2 * Z) without assuming #{sin <= 0}/|G| = 1/2. -/
theorem discrete_clip_ratio_bound (eta Z : ℝ)
    (hZ : 3 ≤ Z) (heta0 : 0 ≤ eta) (heta : eta ≤ 1 / Z) :
    eta / (1 - eta) ≤ 3 / (2 * Z) := by
  have hZpos : 0 < Z := by linarith
  have h1Z : 1 / Z ≤ 1 / 3 := by
    rw [div_le_div_iff₀ hZpos (by norm_num : (0 : ℝ) < 3)]
    linarith
  have h1me : (2 : ℝ) / 3 ≤ 1 - eta := by linarith
  have h1me_pos : 0 < 1 - eta := by linarith
  rw [div_le_div_iff₀ h1me_pos (by linarith : 0 < 2 * Z)]
  have hmul : eta * (2 * Z) ≤ 2 := by
    have := mul_le_mul_of_nonneg_right heta (by linarith : (0 : ℝ) ≤ 2 * Z)
    have hsimp : (1 / Z) * (2 * Z) = 2 := by field_simp [hZpos.ne']
    linarith
  linarith

/-! ### Part 3: Theorems 2.2 & 2.4 — Exact Partial Fractions for Fraction Certification -/

/-- Exact partial-fraction identity enabling zero-discretization closed-form integration
    of the main 2/s term in Theorem 2.2:
    (V - t) / (t * (theta - t)) = (V / theta) / t - ((theta - V) / theta) / (theta - t). -/
theorem thm22_partial_fraction (V t theta : ℝ)
    (ht : t ≠ 0) (hth : theta ≠ 0) (hd : theta - t ≠ 0) :
    (V - t) / (t * (theta - t))
      = (V / theta) / t - ((theta - V) / theta) / (theta - t) := by
  field_simp [ht, hth, hd]
  ring

/-- Exact partial-fraction identity for the closed-form T_2 integral in Theorem 2.4
    (pure strict 2-well-factorable witness at U = 21/100, V = 59/200, theta = 119/200). -/
theorem thm24_T2_partial_fraction (t theta : ℝ)
    (ht : t ≠ 0) (hth : theta ≠ 0) (hd : theta - t ≠ 0) :
    1 / (t * (theta - t)) = (1 / theta) * (1 / t + 1 / (theta - t)) := by
  field_simp [ht, hth, hd]
  ring

end GoldbachRound08
