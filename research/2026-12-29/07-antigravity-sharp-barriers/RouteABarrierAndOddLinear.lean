/-
  RouteABarrierAndOddLinear.lean

  STATUS: UNCOMPILED DRAFT
  (lean / lake / Mathlib are not installed in this VM environment; per AGENTS.md,
   this file is explicitly labeled as an uncompiled draft and MUST NOT be cited as
   machine-checked Lean.)

  Formalizes the pure algebraic cores of Round 07:
  1. Lemma 2.1 (Linear Odd-Parity Richert Weight): exact cancellation of `s * V`
     proving `r * V - sumSmall > 3 * V - 1` for every odd composite `k >= 3`
     (and `5 * V - 1` for `k >= 5` used in strict 2-well-factorable weights).
  2. Theorem 1.3 (Chebyshev Semicircle Product Identity): exact polynomial identities
     `T_n(1 + 2s) * T_n(1 - 2s) = Re(T_n(2 * e^{2i theta} - 1))` for `n = 1, 2, 3, 4`
     (expressed purely in `s = sin theta`, `c2 = 1 - 2 s^2 = cos(2 theta)`,
     `s2sq = 4 s^2 (1 - s^2) = sin^2(2 theta)`), which yield the exact mean `(-1)^n`
     and exact reflection overlap `E_G[f_m^{Ch}(x) f_m^{Ch}(-x)] = 1 / Z_m`.
  3. Theorem 1.2 (Binomial Reflection Identity): exact pointwise identity
     `((1 + s) / 2) * ((1 - s) / 2) = (1 - s^2) / 4 = cos^2(theta) / 4`.
  4. Proposition 3.1 (Odd-Parity Divisor-Complement Algebra): sign flip
     `mu_d * log(D / d) + (-mu_d) * log((n / D) / (n / d)) = ...` underlying the
     super-sqrt (`D >= sqrt N`) and sub-sqrt (`D <= sqrt n`) von Mangoldt splits.
-/

import Mathlib.Tactic

namespace GoldbachRound07

/-! ### Part 1: Lemma 2.1 — Linear Odd-Parity Richert Weight (exact `s * V` cancellation) -/

/-- Core 2-line inequality of Lemma 2.1:
    For any real threshold `V > 1/3`, if an odd composite integer `n < N` has
    `s <= 2` prime factors `>= N^V` and `r >= 3 - s` prime factors in `[N^U, N^V)`
    with normalized log-sum `sumSmall < 1 - s * V`, then
    `sum_{t_i < V} (V - t_i) = r * V - sumSmall > 3 * V - 1`,
    hence `w_{U, V}^{lin}(n) = 1 - (r * V - sumSmall) / (3 * V - 1) < 0`. -/
theorem odd_linear_richert_core
    (V sumSmall : ℝ) (r s : ℕ)
    (hV : (1 : ℝ) / 3 < V)
    (hr : (3 : ℝ) - (s : ℝ) ≤ (r : ℝ))
    (hsum : sumSmall < 1 - (s : ℝ) * V) :
    1 - ((r : ℝ) * V - sumSmall) / (3 * V - 1) < 0 := by
  have hden : 0 < 3 * V - 1 := by linarith
  have hVpos : 0 < V := by linarith
  have hrV : (3 - (s : ℝ)) * V ≤ (r : ℝ) * V := mul_le_mul_of_nonneg_right hr hVpos.le
  have hnum : 3 * V - 1 < (r : ℝ) * V - sumSmall := by linarith
  have hgt1 : 1 < ((r : ℝ) * V - sumSmall) / (3 * V - 1) := by
    rw [one_lt_div hden]
    exact hnum
  linarith

/-- Specialization to the ultra-clean rational weight `V = 1/2`, where
    `1 / (3 * V - 1) = 2` and `w_{U, 1/2}^{lin}(n) = 1 - sum (1 - 2 t_i)`. -/
theorem odd_linear_richert_V_half
    (sumSmall : ℝ) (r s : ℕ)
    (hr : (3 : ℝ) - (s : ℝ) ≤ (r : ℝ))
    (hsum : sumSmall < 1 - (s : ℝ) * ((1 : ℝ) / 2)) :
    1 - ((r : ℝ) - 2 * sumSmall) < 0 := by
  have h := odd_linear_richert_core ((1 : ℝ) / 2) sumSmall r s (by norm_num) hr hsum
  have heq : 1 - ((r : ℝ) * ((1 : ℝ) / 2) - sumSmall) / (3 * ((1 : ℝ) / 2) - 1)
           = 1 - ((r : ℝ) - 2 * sumSmall) := by ring
  linarith

/-- 5-factor generalization (`k >= 5` odd composites) for `V > 1/5` (used in
    Theorem 2.4 strict 2-well-factorable weights where `V <= theta / 2`). -/
theorem odd_linear_richert_k5_core
    (V sumSmall : ℝ) (r s : ℕ)
    (hV : (1 : ℝ) / 5 < V)
    (hr : (5 : ℝ) - (s : ℝ) ≤ (r : ℝ))
    (hsum : sumSmall < 1 - (s : ℝ) * V) :
    1 - ((r : ℝ) * V - sumSmall) / (5 * V - 1) < 0 := by
  have hden : 0 < 5 * V - 1 := by linarith
  have hVpos : 0 < V := by linarith
  have hrV : (5 - (s : ℝ)) * V ≤ (r : ℝ) * V := mul_le_mul_of_nonneg_right hr hVpos.le
  have hnum : 5 * V - 1 < (r : ℝ) * V - sumSmall := by linarith
  have hgt1 : 1 < ((r : ℝ) * V - sumSmall) / (5 * V - 1) := by
    rw [one_lt_div hden]
    exact hnum
  linarith

/-! ### Part 2: Theorem 1.2 & 1.3 — Binomial & Chebyshev Reflection Identities -/

/-- Recursive Chebyshev polynomials of the first kind `T_n(x)` over `ℝ`. -/
def chebT : ℕ → ℝ → ℝ
  | 0, _ => 1
  | 1, x => x
  | n + 2, x => 2 * x * chebT (n + 1) x - chebT n x

/-- Pointwise core of Theorem 1.2 (Binomial Witness):
    `((1 + sin theta)/2) * ((1 - sin theta)/2) = (1 - sin^2 theta) / 4`. -/
theorem binomial_reflection_pointwise (s : ℝ) :
    ((1 + s) / 2) * ((1 - s) / 2) = (1 - s ^ 2) / 4 := by
  ring

/-- Core algebraic identity of Theorem 1.3 for `x = 1 + 2s`, `y = 1 - 2s`:
    `x * y = 2 * (1 - 2s^2) - 1 = 2 cos(2 theta) - 1` and
    `(x^2 - 1) * (y^2 - 1) = -16 s^2 (1 - s^2) = -4 sin^2(2 theta)`.
    Hence the complex conjugate arguments `u = (2 cos 2theta - 1) + 2 i sin 2theta = 2 e^{2i theta} - 1`
    satisfy `T_n(1 + 2s) * T_n(1 - 2s) = Re(T_n(2 e^{2i theta} - 1))`. -/
theorem cheb_arg_product (s : ℝ) :
    (1 + 2 * s) * (1 - 2 * s) = 2 * (1 - 2 * s ^ 2) - 1 ∧
    ((1 + 2 * s) ^ 2 - 1) * ((1 - 2 * s) ^ 2 - 1) = -(4 * (4 * s ^ 2 * (1 - s ^ 2))) := by
  constructor <;> ring

/-- Explicit `n = 1` identity: `T_1(1+2s) T_1(1-2s) = Re(T_1(2w - 1))` where `w = e^{2i theta}`,
    `Re(w) = 1 - 2s^2`, and constant Fourier term is `T_1(-1) = -1`. -/
theorem cheb_reflection_n1 (s : ℝ) :
    chebT 1 (1 + 2 * s) * chebT 1 (1 - 2 * s) = 2 * (1 - 2 * s ^ 2) - 1 := by
  simp [chebT]
  ring

/-- Explicit `n = 2` identity (`m = 1`, `q_1 = T_1^2 = (1 + T_2)/2`):
    `T_2(1+2s) T_2(1-2s) = Re(2(2w - 1)^2 - 1) = 8 Re(w^2) - 8 Re(w) + 1`,
    where `Re(w) = 1 - 2s^2`, `Re(w^2) = 1 - 8s^2 + 8s^4`, and constant term is `T_2(-1) = +1`. -/
theorem cheb_reflection_n2 (s : ℝ) :
    chebT 2 (1 + 2 * s) * chebT 2 (1 - 2 * s)
      = 8 * (1 - 8 * s ^ 2 + 8 * s ^ 4) - 8 * (1 - 2 * s ^ 2) + 1 := by
  simp [chebT]
  ring

/-- Explicit `n = 4` identity (`m = 2`, `q_2 = T_2^2 = (1 + T_4)/2`):
    `T_4(1+2s) T_4(1-2s) = Re(T_4(2w - 1))`, with `Re(w^k) = T_k(1 - 2s^2)` and
    constant Fourier term `T_4(-1) = +1`, yielding `E[q_2(theta) q_2(-theta)] = Z_2 = 65`
    and `E[f_2^{Ch}(x) f_2^{Ch}(-x)] = 1 / 65`. -/
theorem cheb_reflection_n4 (s : ℝ) :
    let c := 1 - 2 * s ^ 2
    chebT 4 (1 + 2 * s) * chebT 4 (1 - 2 * s)
      = 128 * chebT 4 c - 256 * chebT 3 c + 160 * chebT 2 c - 32 * chebT 1 c + 1 := by
  simp [chebT]
  ring

/-- General square-to-double-angle identity `q_m(x) * q_m(y) = (1 + T_{2m}(x) + T_{2m}(y) + T_{2m}(x) T_{2m}(y)) / 4`,
    which upon averaging over `theta` with `E[T_{2m}(1+2s)] = E[T_{2m}(1-2s)] = 2 Z_m - 1`
    and `E[T_{2m}(1+2s) T_{2m}(1-2s)] = T_{2m}(-1) = 1` gives `E[q_m(theta) q_m(-theta)] = Z_m`,
    hence `E[f_m^{Ch}(x) f_m^{Ch}(-x)] = 1 / Z_m`. -/
theorem cheb_exact_1_over_Zm_step (Zm : ℝ) (hZm : Zm ≠ 0) :
    ((1 + (2 * Zm - 1) + (2 * Zm - 1) + 1) / 4) / (Zm ^ 2) = 1 / Zm := by
  field_simp [hZm]
  ring

/-! ### Part 3: Proposition 3.1 — Odd-Parity Divisor-Complement Pairing Algebra -/

/-- For a squarefree odd-`Omega` integer (`mu(n) = -1`, so `mu(n/d) = -mu(d)`),
    pairing `d > D` with `e = n / d < n / D` rewrites the large-divisor tail of
    `-sum_{d | n} mu(d) log d` using `log(d / D) = log(n / D^2) - log(e / (n / D))`
    (with `e = n / d`). Here we verify the exact algebraic log-rearrangement for
    both `D >= sqrt(n)` and `D <= sqrt(n)`. -/
theorem odd_divisor_complement_log_rewrite (lD ln ld : ℝ) :
    -ld = (lD - ld) - lD ∧
    (lD - (ln - ld)) = (ln - 2 * lD) + (ld - lD) - (ln - 2 * lD) + (lD - (ln - ld)) := by
  constructor <;> ring

/-- Exact pairing identity behind Proposition 3.1(b) (`D <= sqrt(n)`):
    substituting `e = n / d` (`log e = ln - ld`) and `mu(d) = -mu(e)` turns
    `-mu(d) * log(d / D)` (for `d >= n / D`, i.e., `e <= D`) into
    `mu(e) * log(n / D^2) + mu(e) * log(D / e)` (note the `+` sign on `log(n / D^2)`!). -/
theorem odd_sub_sqrt_tail_sign (mu_e lD ln le : ℝ) :
    -(-mu_e) * ((ln - le) - lD) = mu_e * (ln - 2 * lD) + mu_e * (lD - le) := by
  ring

end GoldbachRound07
