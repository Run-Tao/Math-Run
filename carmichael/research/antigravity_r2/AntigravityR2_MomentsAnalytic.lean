import Std

/-!
# Antigravity Round 2 — Moments & Analytic Certification (Lean 4.19.0)

Formalizes exact algebraic identities, rational barrier inequalities, and integer
congruence identities requested in board #54 (`c3-r2-moments-analytic`).
Note: analytic bounds (Weil, Deligne, Parseval, large sieve, GKR) are outside this file.
-/
namespace AntigravityR2MomentsAnalytic
set_option linter.unusedVariables false

/-- Helper ring-free tactic alternative: expand Int expressions cleanly and evaluate small constant products. -/
private theorem int_mul_two (x : Int) : x * 2 = 2 * x := Int.mul_comm x 2
private theorem int_two_mul (x : Int) : 2 * x = x + x := by omega
private theorem int_mul_three (x : Int) : x * 3 = x + x + x := by omega
private theorem int_three_mul (x : Int) : 3 * x = x + x + x := by omega
private theorem int_four_mul (x : Int) : 4 * x = x + x + x + x := by omega
private theorem int_mul_four (x : Int) : x * 4 = x + x + x + x := by omega
private theorem int_mul_six (x : Int) : x * 6 = x + x + x + x + x + x := by omega
private theorem int_six_mul (x : Int) : 6 * x = x + x + x + x + x + x := by omega
private theorem int_mul_eight (x : Int) : x * 8 = 8 * x := Int.mul_comm x 8
private theorem int_eight_mul (x : Int) : 8 * x = 4 * x + 4 * x := by omega
private theorem int_mul_nine (x : Int) : x * 9 = 9 * x := Int.mul_comm x 9
private theorem int_mul_eleven (x : Int) : x * 11 = 11 * x := Int.mul_comm x 11
private theorem int_mul_33 (x : Int) : x * 33 = 33 * x := Int.mul_comm x 33
private theorem int_mul_66 (x : Int) : x * 66 = 66 * x := Int.mul_comm x 66
private theorem int_mul_121 (x : Int) : x * 121 = 121 * x := Int.mul_comm x 121
private theorem const_pull (a b : Int) : a * (b * 2) = 2 * (a * b) := by
  rw [Int.mul_comm b 2, ← Int.mul_assoc, Int.mul_comm a 2, Int.mul_assoc]
private theorem mul_const_eq (x y : Int) : x * y = y * x := Int.mul_comm x y

private theorem mul_sub_int (a b c : Int) : a * (b - c) = a * b - a * c := Int.mul_sub a b c

/-! ## 1. Chart II barriers -/

/-- Auxiliary lower bound `2^(k+2) ≥ 6` for `k ≥ 2`. -/
private theorem pow2_ge_16 (k : Nat) (hk : 2 ≤ k) : 16 ≤ 2 ^ (k + 2) := by
  induction k with
  | zero => omega
  | succ n ih =>
    by_cases hn : 2 ≤ n
    · have h := ih hn
      rw [show n + 1 + 2 = (n + 2) + 1 by omega, Nat.pow_succ]
      omega
    · have : n = 1 := by omega
      subst this
      decide

/-- Chart II k-step q-van der Corput infeasibility for all k ≥ 2:
    6k + 14 - 2^(k+2) ≤ 10 < 11, stated without Nat subtraction as 6k + 14 ≤ 2^(k+2) + 10. -/
theorem chart2_kstep_bound (k : Nat) (hk : 2 ≤ k) :
    6 * k + 14 ≤ 2 ^ (k + 2) + 10 := by
  induction k with
  | zero => omega
  | succ n ih =>
    by_cases hn : 2 ≤ n
    · have h1 := ih hn
      have h2 := pow2_ge_16 n hn
      rw [show n + 1 + 2 = (n + 2) + 1 by omega, Nat.pow_succ]
      omega
    · have : n = 1 := by omega
      subst this
      decide

/-- Chart II k=1..5 explicit exact upper bounds on sum of factor exponents. -/
theorem chart2_kstep_values :
    (6 * 1 + 14 = 2 ^ (1 + 2) + 12) ∧
    (6 * 2 + 14 = 2 ^ (2 + 2) + 10) ∧
    (6 * 3 + 14 = 2 ^ (3 + 2) + 0) ∧
    (6 * 4 + 14 + 26 = 2 ^ (4 + 2)) ∧
    (6 * 5 + 14 + 84 = 2 ^ (5 + 2)) := by decide

/-- Chart II 1-step 2r-Hölder empty window for all r ≥ 2: off-diag `κ > 4r - 1 ≥ 7 > 4`. -/
theorem chart2_holder_empty (r : Nat) (hr : 2 ≤ r) :
    4 < 4 * r - 1 ∧ 7 ≤ 4 * r - 1 := by omega

/-- Chart II balanced semiprime symmetric (r, s)-Hölder exact values at (3, 3) and (11/3, 11/3). -/
theorem chart2_sym_holder_special :
    ((6 * 18 - 3 * 6 - 3 * 6 + (11 + 9 + 9)) = 101 ∧ 101 > 5 * 18) ∧
    ((6 * 22 - 12 - 12 + 15) = 123 ∧ 123 > 5 * 22) := by decide

/-- Exact universal lower bound for Chart II symmetric (r, s)-Hölder over ALL rationals r, s ≥ 1.
    Writing a = 1/r = ad/an, b = 1/s = bd/bn with 0 < ad ≤ an, 0 < bd ≤ bn (integers),
    the cleared difference `22*an*bn*(f(a,b) - 123/22)` is:
      `9*an*bn - 66*ad*bn - 66*an*bd + 121*ad*bd + 11*bd*max(3*an, 6*an-11*ad) + 11*ad*max(3*bn, 6*bn-11*bd)`.
    We prove it is ≥ 0 unconditionally for all integers with `0 ≤ ad ≤ an` and `0 ≤ bd ≤ bn`. -/
theorem chart2_sym_holder_universal (ad an bd bn : Int)
    (had0 : 0 ≤ ad) (had1 : ad ≤ an) (hbd0 : 0 ≤ bd) (hbd1 : bd ≤ bn) :
    0 ≤ 9 * an * bn - 66 * ad * bn - 66 * an * bd + 121 * ad * bd
        + 11 * bd * max (3 * an) (6 * an - 11 * ad)
        + 11 * ad * max (3 * bn) (6 * bn - 11 * bd) := by
  by_cases ha : 3 * an ≤ 11 * ad
  · have hma : max (3 * an) (6 * an - 11 * ad) = 3 * an := by
      exact Int.max_eq_left (by omega)
    rw [hma]
    by_cases hb : 3 * bn ≤ 11 * bd
    · have hmb : max (3 * bn) (6 * bn - 11 * bd) = 3 * bn := by
        exact Int.max_eq_left (by omega)
      rw [hmb]
      -- Equals (11*ad - 3*an) * (11*bd - 3*bn) ≥ 0
      have hid :
          9 * an * bn - 66 * ad * bn - 66 * an * bd + 121 * ad * bd
          + 11 * bd * (3 * an) + 11 * ad * (3 * bn)
          = (11 * ad - 3 * an) * (11 * bd - 3 * bn) := by
        have e1 : 9 * an * bn = 9 * (an * bn) := by ac_rfl
        have e2 : 66 * ad * bn = 66 * (ad * bn) := by ac_rfl
        have e3 : 66 * an * bd = 66 * (an * bd) := by ac_rfl
        have e4 : 121 * ad * bd = 121 * (ad * bd) := by ac_rfl
        have e5 : 11 * bd * (3 * an) = 33 * (an * bd) := by
          calc 11 * bd * (3 * an) = (11 * 3) * (an * bd) := by ac_rfl
            _ = 33 * (an * bd) := by rfl
        have e6 : 11 * ad * (3 * bn) = 33 * (ad * bn) := by
          calc 11 * ad * (3 * bn) = (11 * 3) * (ad * bn) := by ac_rfl
            _ = 33 * (ad * bn) := by rfl
        have e7 : (11 * ad - 3 * an) * (11 * bd - 3 * bn) =
            121 * (ad * bd) - 33 * (ad * bn) - 33 * (an * bd) + 9 * (an * bn) := by
          simp only [Int.mul_sub, Int.sub_mul]
          have p1 : 11 * ad * (11 * bd) = 121 * (ad * bd) := by
            calc 11 * ad * (11 * bd) = (11 * 11) * (ad * bd) := by ac_rfl
              _ = 121 * (ad * bd) := by rfl
          have p2 : 11 * ad * (3 * bn) = 33 * (ad * bn) := e6
          have p3 : 3 * an * (11 * bd) = 33 * (an * bd) := by
            calc 3 * an * (11 * bd) = (3 * 11) * (an * bd) := by ac_rfl
              _ = 33 * (an * bd) := by rfl
          have p4 : 3 * an * (3 * bn) = 9 * (an * bn) := by
            calc 3 * an * (3 * bn) = (3 * 3) * (an * bn) := by ac_rfl
              _ = 9 * (an * bn) := by rfl
          rw [p1, p2, p3, p4]; omega
        rw [e1, e2, e3, e4, e5, e6, e7]; omega
      rw [hid]
      exact Int.mul_nonneg (by omega) (by omega)
    · have hmb : max (3 * bn) (6 * bn - 11 * bd) = 6 * bn - 11 * bd := by
        exact Int.max_eq_right (by omega)
      rw [hmb]
      -- Equals 3 * an * (3*bn - 11*bd) ≥ 0
      have hid :
          9 * an * bn - 66 * ad * bn - 66 * an * bd + 121 * ad * bd
          + 11 * bd * (3 * an) + 11 * ad * (6 * bn - 11 * bd)
          = 3 * an * (3 * bn - 11 * bd) := by
        have e1 : 9 * an * bn = 9 * (an * bn) := by ac_rfl
        have e2 : 66 * ad * bn = 66 * (ad * bn) := by ac_rfl
        have e3 : 66 * an * bd = 66 * (an * bd) := by ac_rfl
        have e4 : 121 * ad * bd = 121 * (ad * bd) := by ac_rfl
        have e5 : 11 * bd * (3 * an) = 33 * (an * bd) := by
          calc 11 * bd * (3 * an) = (11 * 3) * (an * bd) := by ac_rfl
            _ = 33 * (an * bd) := by rfl
        have e6 : 11 * ad * (6 * bn - 11 * bd) = 66 * (ad * bn) - 121 * (ad * bd) := by
          rw [Int.mul_sub]
          have p1 : 11 * ad * (6 * bn) = 66 * (ad * bn) := by
            calc 11 * ad * (6 * bn) = (11 * 6) * (ad * bn) := by ac_rfl
              _ = 66 * (ad * bn) := by rfl
          have p2 : 11 * ad * (11 * bd) = 121 * (ad * bd) := by
            calc 11 * ad * (11 * bd) = (11 * 11) * (ad * bd) := by ac_rfl
              _ = 121 * (ad * bd) := by rfl
          rw [p1, p2]
        have e7 : 3 * an * (3 * bn - 11 * bd) = 9 * (an * bn) - 33 * (an * bd) := by
          rw [Int.mul_sub]
          have p1 : 3 * an * (3 * bn) = 9 * (an * bn) := by
            calc 3 * an * (3 * bn) = (3 * 3) * (an * bn) := by ac_rfl
              _ = 9 * (an * bn) := by rfl
          have p2 : 3 * an * (11 * bd) = 33 * (an * bd) := by
            calc 3 * an * (11 * bd) = (3 * 11) * (an * bd) := by ac_rfl
              _ = 33 * (an * bd) := by rfl
          rw [p1, p2]
        rw [e1, e2, e3, e4, e5, e6, e7]; omega
      rw [hid]
      exact Int.mul_nonneg (by omega) (by omega)
  · have hma : max (3 * an) (6 * an - 11 * ad) = 6 * an - 11 * ad := by
      exact Int.max_eq_right (by omega)
    rw [hma]
    by_cases hb : 3 * bn ≤ 11 * bd
    · have hmb : max (3 * bn) (6 * bn - 11 * bd) = 3 * bn := by
        exact Int.max_eq_left (by omega)
      rw [hmb]
      -- Equals 3 * bn * (3*an - 11*ad) ≥ 0
      have hid :
          9 * an * bn - 66 * ad * bn - 66 * an * bd + 121 * ad * bd
          + 11 * bd * (6 * an - 11 * ad) + 11 * ad * (3 * bn)
          = 3 * bn * (3 * an - 11 * ad) := by
        have e1 : 9 * an * bn = 9 * (an * bn) := by ac_rfl
        have e2 : 66 * ad * bn = 66 * (ad * bn) := by ac_rfl
        have e3 : 66 * an * bd = 66 * (an * bd) := by ac_rfl
        have e4 : 121 * ad * bd = 121 * (ad * bd) := by ac_rfl
        have e5 : 11 * bd * (6 * an - 11 * ad) = 66 * (an * bd) - 121 * (ad * bd) := by
          rw [Int.mul_sub]
          have p1 : 11 * bd * (6 * an) = 66 * (an * bd) := by
            calc 11 * bd * (6 * an) = (11 * 6) * (an * bd) := by ac_rfl
              _ = 66 * (an * bd) := by rfl
          have p2 : 11 * bd * (11 * ad) = 121 * (ad * bd) := by
            calc 11 * bd * (11 * ad) = (11 * 11) * (ad * bd) := by ac_rfl
              _ = 121 * (ad * bd) := by rfl
          rw [p1, p2]
        have e6 : 11 * ad * (3 * bn) = 33 * (ad * bn) := by
          calc 11 * ad * (3 * bn) = (11 * 3) * (ad * bn) := by ac_rfl
            _ = 33 * (ad * bn) := by rfl
        have e7 : 3 * bn * (3 * an - 11 * ad) = 9 * (an * bn) - 33 * (ad * bn) := by
          rw [Int.mul_sub]
          have p1 : 3 * bn * (3 * an) = 9 * (an * bn) := by
            calc 3 * bn * (3 * an) = (3 * 3) * (an * bn) := by ac_rfl
              _ = 9 * (an * bn) := by rfl
          have p2 : 3 * bn * (11 * ad) = 33 * (ad * bn) := by
            calc 3 * bn * (11 * ad) = (3 * 11) * (ad * bn) := by ac_rfl
              _ = 33 * (ad * bn) := by rfl
          rw [p1, p2]
        rw [e1, e2, e3, e4, e5, e6, e7]; omega
      rw [hid]
      exact Int.mul_nonneg (by omega) (by omega)
    · have hmb : max (3 * bn) (6 * bn - 11 * bd) = 6 * bn - 11 * bd := by
        exact Int.max_eq_right (by omega)
      rw [hmb]
      -- Equals 9*an*bn - 121*ad*bd = 3*bn*(3*an - 11*ad) + 11*ad*(3*bn - 11*bd) ≥ 0
      have hid :
          9 * an * bn - 66 * ad * bn - 66 * an * bd + 121 * ad * bd
          + 11 * bd * (6 * an - 11 * ad) + 11 * ad * (6 * bn - 11 * bd)
          = 3 * bn * (3 * an - 11 * ad) + 11 * ad * (3 * bn - 11 * bd) := by
        have e1 : 9 * an * bn = 9 * (an * bn) := by ac_rfl
        have e2 : 66 * ad * bn = 66 * (ad * bn) := by ac_rfl
        have e3 : 66 * an * bd = 66 * (an * bd) := by ac_rfl
        have e4 : 121 * ad * bd = 121 * (ad * bd) := by ac_rfl
        have e5 : 11 * bd * (6 * an - 11 * ad) = 66 * (an * bd) - 121 * (ad * bd) := by
          rw [Int.mul_sub]
          have p1 : 11 * bd * (6 * an) = 66 * (an * bd) := by
            calc 11 * bd * (6 * an) = (11 * 6) * (an * bd) := by ac_rfl
              _ = 66 * (an * bd) := by rfl
          have p2 : 11 * bd * (11 * ad) = 121 * (ad * bd) := by
            calc 11 * bd * (11 * ad) = (11 * 11) * (ad * bd) := by ac_rfl
              _ = 121 * (ad * bd) := by rfl
          rw [p1, p2]
        have e6 : 11 * ad * (6 * bn - 11 * bd) = 66 * (ad * bn) - 121 * (ad * bd) := by
          rw [Int.mul_sub]
          have p1 : 11 * ad * (6 * bn) = 66 * (ad * bn) := by
            calc 11 * ad * (6 * bn) = (11 * 6) * (ad * bn) := by ac_rfl
              _ = 66 * (ad * bn) := by rfl
          have p2 : 11 * ad * (11 * bd) = 121 * (ad * bd) := by
            calc 11 * ad * (11 * bd) = (11 * 11) * (ad * bd) := by ac_rfl
              _ = 121 * (ad * bd) := by rfl
          rw [p1, p2]
        have e7 : 3 * bn * (3 * an - 11 * ad) = 9 * (an * bn) - 33 * (ad * bn) := by
          rw [Int.mul_sub]
          have p1 : 3 * bn * (3 * an) = 9 * (an * bn) := by
            calc 3 * bn * (3 * an) = (3 * 3) * (an * bn) := by ac_rfl
              _ = 9 * (an * bn) := by rfl
          have p2 : 3 * bn * (11 * ad) = 33 * (ad * bn) := by
            calc 3 * bn * (11 * ad) = (3 * 11) * (ad * bn) := by ac_rfl
              _ = 33 * (ad * bn) := by rfl
          rw [p1, p2]
        have e8 : 11 * ad * (3 * bn - 11 * bd) = 33 * (ad * bn) - 121 * (ad * bd) := by
          rw [Int.mul_sub]
          have p1 : 11 * ad * (3 * bn) = 33 * (ad * bn) := by
            calc 11 * ad * (3 * bn) = (11 * 3) * (ad * bn) := by ac_rfl
              _ = 33 * (ad * bn) := by rfl
          have p2 : 11 * ad * (11 * bd) = 121 * (ad * bd) := by
            calc 11 * ad * (11 * bd) = (11 * 11) * (ad * bd) := by ac_rfl
              _ = 121 * (ad * bd) := by rfl
          rw [p1, p2]
        rw [e1, e2, e3, e4, e5, e6, e7, e8]; omega
      rw [hid]
      exact Int.add_nonneg (Int.mul_nonneg (by omega) (by omega))
                           (Int.mul_nonneg (by omega) (by omega))

/-! ## 2. Chart I & Dot-C3-47 rational identities -/

theorem chart1_and_dot47_rational_identities :
    ((7 : Int) + 5 - 3 * 4 = 0) ∧
    ((4 + 2 : Int) = 4 + (6 - 2) / 2 ∧ (4 + 2 : Int) = 2 * 3) ∧
    ((9 + 4 : Int) = 13 ∧ (17 : Int) + 2 * 4 = 25) := by decide

theorem dense_4th_moment_identity (a b c m : Int) :
    2 * (m + b - 3 * a) = 2 * ((c + m - 3 * a) - (c - b)) := by omega

theorem joint_u_grouping_exponents :
    ((3 + 2 + 3 + 2 : Int) = 2 * 5) ∧
    ((3 + 2 + 6 : Int) = 11) ∧
    ((3 + 2 + 10 : Int) = 15) ∧
    (2 * (3 + 2 + 10) - 3 = 27) := by decide

/-! ## 3. Exact Dot-C3-47/51 φ_a(h0 + a*v, k) mod a^3 identities -/

/-- Odd-a expansion mod a^3 (using 2*inv2 ≡ 1 mod a^3). -/
theorem phi_a_odd_mod_a3 (a h0 v k inv2 q : Int)
    (hinv : 2 * inv2 - 1 = a * a * a * q) :
    ((h0 + a * v) + a * inv2 * ((h0 + a * v) * (h0 + a * v)) - a * a * k * (h0 + a * v))
      - (h0 + a * inv2 * (h0 * h0) + a * (1 + a * h0) * v - a * a * k * h0)
    = (a * a * a) * (a * a * h0 * v * q + inv2 * v * v - k * v) := by
  have h1 :
      ((h0 + a * v) + a * inv2 * ((h0 + a * v) * (h0 + a * v)) - a * a * k * (h0 + a * v))
        - (h0 + a * inv2 * (h0 * h0) + a * (1 + a * h0) * v - a * a * k * h0)
      = a * a * h0 * v * (2 * inv2 - 1) + (a * a * a) * (inv2 * v * v - k * v) := by
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
               Int.mul_one, Int.one_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    have ht : a * (a * (h0 * (v * (inv2 * 2)))) = 2 * (a * (a * (h0 * (v * inv2)))) := by
      rw [Int.mul_comm inv2 2, Int.mul_left_comm v 2, Int.mul_left_comm h0 2,
          Int.mul_left_comm a 2, Int.mul_left_comm a 2]
    rw [ht]
    omega
  rw [h1, hinv]
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.mul_one, Int.one_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- Helper: v^2 - v = v*(v - 1) is always even for any integer v. -/
private theorem int_sq_sub_self_even (v : Int) : ∃ t : Int, v * v - v = 2 * t := by
  have hmod : (v % 2 = 0) ∨ (v % 2 = 1) := by omega
  rcases hmod with h0 | h1
  · refine ⟨(v / 2) * (v - 1), ?_⟩
    have hv : v = 2 * (v / 2) := by omega
    calc v * v - v = v * (v - 1) := by simp only [Int.mul_sub, Int.mul_one]
      _ = (2 * (v / 2)) * (v - 1) := by conv => lhs; arg 1; rw [hv]
      _ = 2 * ((v / 2) * (v - 1)) := by rw [Int.mul_assoc]
  · refine ⟨v * ((v - 1) / 2), ?_⟩
    have hv : v - 1 = 2 * ((v - 1) / 2) := by omega
    calc v * v - v = v * (v - 1) := by simp only [Int.mul_sub, Int.mul_one]
      _ = v * (2 * ((v - 1) / 2)) := by conv => lhs; arg 2; rw [hv]
      _ = 2 * (v * ((v - 1) / 2)) := by rw [Int.mul_left_comm]

/-- Even-a (a = 2*u) expansion mod 8*u^3 = a^3 (using v^2 ≡ v mod 2). -/
theorem phi_a_even_mod_a3 (u h0 v k : Int) :
    ∃ w : Int,
      ((h0 + 2 * u * v) + u * ((h0 + 2 * u * v) * (h0 + 2 * u * v))
        - 4 * u * u * k * (h0 + 2 * u * v))
        - (h0 + u * (h0 * h0) + 2 * u * (1 + 2 * u * h0) * v + 4 * u * u * u * v
           - 4 * u * u * k * h0)
      = (8 * u * u * u) * w := by
  obtain ⟨t, ht⟩ := int_sq_sub_self_even v
  refine ⟨t - k * v, ?_⟩
  have h1 :
      ((h0 + 2 * u * v) + u * ((h0 + 2 * u * v) * (h0 + 2 * u * v))
        - 4 * u * u * k * (h0 + 2 * u * v))
        - (h0 + u * (h0 * h0) + 2 * u * (1 + 2 * u * h0) * v + 4 * u * u * u * v
           - 4 * u * u * k * h0)
      = 4 * u * u * u * (v * v - v) - 8 * u * u * u * k * v := by
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
               Int.mul_one, Int.one_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm,
               Int.reduceMul]
    have c1 : u * (u * (u * (v * (v * 4)))) = 4 * (u * (u * (u * (v * v)))) := by ac_rfl
    have c2 : u * (u * (u * (v * (k * 8)))) = 8 * (u * (u * (u * (v * k)))) := by ac_rfl
    have c3 : u * (u * (u * (v * 4))) = 4 * (u * (u * (u * v))) := by ac_rfl
    have c4 : u * (u * (h0 * (v * 4))) = 4 * (u * (u * (h0 * v))) := by ac_rfl
    have c5 : u * (v * 2) = 2 * (u * v) := by ac_rfl
    have c6 : u * (u * (h0 * (v * 2))) = 2 * (u * (u * (h0 * v))) := by ac_rfl
    rw [c1, c2, c3, c4, c5, c6]
    omega
  rw [h1, ht, Int.mul_sub]
  have e1 : 4 * u * u * u * (2 * t) = 8 * (u * (u * (u * t))) := by
    calc 4 * u * u * u * (2 * t) = (4 * 2) * (u * (u * (u * t))) := by ac_rfl
      _ = 8 * (u * (u * (u * t))) := by rfl
  have e2 : 8 * u * u * u * t = 8 * (u * (u * (u * t))) := by ac_rfl
  have e3 : 8 * u * u * u * k * v = 8 * (u * (u * (u * (k * v)))) := by ac_rfl
  have e4 : 8 * u * u * u * (k * v) = 8 * (u * (u * (u * (k * v)))) := by ac_rfl
  rw [e1, e2, e3, e4]

/-! ## 4. Exact S_2^full and S_4 integer identities -/

/-- Full Korselt collision identity 1: `t12 * s = h2 * a1 - h1 * a2`. -/
theorem s2_full_t12_s (h1 h2 a1 a2 k1 k2 q s m1 m2 t12 : Int)
    (hq : q ≠ 0)
    (heq1 : h1 * (q + a1 * s) = (1 + k1 * a1 * a1) * s + a1)
    (heq2 : h2 * (q + a2 * s) = (1 + k2 * a2 * a2) * s + a2)
    (hm1 : m1 = a1 * k1 - h1)
    (hm2 : m2 = a2 * k2 - h2)
    (ht12 : q * t12 = a1 * a2 * (m2 - m1) + a1 - a2) :
    t12 * s = h2 * a1 - h1 * a2 := by
  apply Int.eq_of_mul_eq_mul_left hq
  rw [hm1, hm2] at ht12
  have hL : q * (t12 * s) = (a1 * a2 * (a2 * k2 - h2 - (a1 * k1 - h1)) + a1 - a2) * s := by
    rw [← Int.mul_assoc, ht12]
  have hR : q * (h2 * a1 - h1 * a2) = a1 * (h2 * q) - a2 * (h1 * q) := by
    simp only [Int.mul_sub, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  have hq1 : h1 * q = (1 + k1 * a1 * a1) * s + a1 - h1 * a1 * s := by
    have : h1 * q + h1 * a1 * s = (1 + k1 * a1 * a1) * s + a1 := by
      have hx : h1 * (q + a1 * s) = h1 * q + h1 * a1 * s := by
        simp only [Int.mul_add, Int.mul_assoc]
      rw [← hx]; exact heq1
    omega
  have hq2 : h2 * q = (1 + k2 * a2 * a2) * s + a2 - h2 * a2 * s := by
    have : h2 * q + h2 * a2 * s = (1 + k2 * a2 * a2) * s + a2 := by
      have hx : h2 * (q + a2 * s) = h2 * q + h2 * a2 * s := by
        simp only [Int.mul_add, Int.mul_assoc]
      rw [← hx]; exact heq2
    omega
  rw [hL, hR, hq1, hq2]
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.mul_one, Int.one_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- Full Korselt collision identity 2: `t12 = h1*t2 - h2*t1 + (a1 - a2)*h1*h2` (requires `s ≠ 0`). -/
theorem s2_full_t12_eq (h1 h2 a1 a2 k1 k2 q s m1 m2 t12 : Int)
    (hq : q ≠ 0) (hs : s ≠ 0)
    (heq1 : h1 * (q + a1 * s) = (1 + k1 * a1 * a1) * s + a1)
    (heq2 : h2 * (q + a2 * s) = (1 + k2 * a2 * a2) * s + a2)
    (hm1 : m1 = a1 * k1 - h1)
    (hm2 : m2 = a2 * k2 - h2)
    (ht12 : q * t12 = a1 * a2 * (m2 - m1) + a1 - a2) :
    t12 = h1 * (1 + k2 * a2 * a2) - h2 * (1 + k1 * a1 * a1) + (a1 - a2) * h1 * h2 := by
  have hts := s2_full_t12_s h1 h2 a1 a2 k1 k2 q s m1 m2 t12 hq heq1 heq2 hm1 hm2 ht12
  apply Int.eq_of_mul_eq_mul_right hs
  have hcomb : h1 * (h2 * (q + a2 * s)) - h2 * (h1 * (q + a1 * s)) =
      h1 * ((1 + k2 * a2 * a2) * s + a2) - h2 * ((1 + k1 * a1 * a1) * s + a1) := by
    rw [heq1, heq2]
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] at hcomb hts ⊢
  omega

/-- Full Korselt collision identity 3 (hyperbolic factorization). -/
theorem s2_full_hyperbolic (t1 t2 h1 h2 a1 a2 t12 : Int)
    (hrel : t12 = h1 * t2 - h2 * t1 + (a1 - a2) * h1 * h2) :
    (t1 - (a1 - a2) * h1) * (t2 + (a1 - a2) * h2) = t1 * t2 - (a1 - a2) * t12 := by
  rw [hrel]
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- S_4 Plücker linear relation: `a3 * t12 + a1 * t23 - a2 * t13 = 0`. -/
theorem s4_plucker_linear (a1 a2 a3 m1 m2 m3 q t12 t13 t23 : Int)
    (hq : q ≠ 0)
    (h12 : q * t12 = a1 * a2 * (m2 - m1) + a1 - a2)
    (h13 : q * t13 = a1 * a3 * (m3 - m1) + a1 - a3)
    (h23 : q * t23 = a2 * a3 * (m3 - m2) + a2 - a3) :
    a3 * t12 + a1 * t23 - a2 * t13 = 0 := by
  apply Int.eq_of_mul_eq_mul_left hq
  have hL : q * (a3 * t12 + a1 * t23 - a2 * t13) =
      a3 * (q * t12) + a1 * (q * t23) - a2 * (q * t13) := by
    simp only [Int.mul_add, Int.mul_sub, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  rw [hL, h12, h13, h23]
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- S_4 difference relation: `a2 * t13 * (m2 - m1) - a3 * t12 * (m3 - m1) = t12 + t23 - t13`. -/
theorem s4_plucker_diff (a1 a2 a3 m1 m2 m3 q t12 t13 t23 : Int)
    (hq : q ≠ 0)
    (h12 : q * t12 = a1 * a2 * (m2 - m1) + a1 - a2)
    (h13 : q * t13 = a1 * a3 * (m3 - m1) + a1 - a3)
    (h23 : q * t23 = a2 * a3 * (m3 - m2) + a2 - a3) :
    a2 * t13 * (m2 - m1) - a3 * t12 * (m3 - m1) = t12 + t23 - t13 := by
  apply Int.eq_of_mul_eq_mul_left hq
  have hL : q * (a2 * t13 * (m2 - m1) - a3 * t12 * (m3 - m1)) =
      a2 * (q * t13) * (m2 - m1) - a3 * (q * t12) * (m3 - m1) := by
    simp only [Int.mul_sub, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  have hR : q * (t12 + t23 - t13) = q * t12 + q * t23 - q * t13 := by
    simp only [Int.mul_add, Int.mul_sub]
  rw [hL, hR, h12, h13, h23]
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

#print axioms chart2_kstep_bound
#print axioms chart2_kstep_values
#print axioms chart2_holder_empty
#print axioms chart2_sym_holder_special
#print axioms chart2_sym_holder_universal
#print axioms chart1_and_dot47_rational_identities
#print axioms dense_4th_moment_identity
#print axioms joint_u_grouping_exponents
#print axioms phi_a_odd_mod_a3
#print axioms phi_a_even_mod_a3
#print axioms s2_full_t12_s
#print axioms s2_full_t12_eq
#print axioms s2_full_hyperbolic
#print axioms s4_plucker_linear
#print axioms s4_plucker_diff

end AntigravityR2MomentsAnalytic
