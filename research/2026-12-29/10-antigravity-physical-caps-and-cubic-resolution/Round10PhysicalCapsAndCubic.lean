/-
  Round10PhysicalCapsAndCubic.lean

  STATUS: UNCOMPILED DRAFT
  (lean / lake are not installed in this VM environment; per AGENTS.md,
   this file is explicitly labeled as an uncompiled draft and MUST NOT be cited as
   machine-checked Lean. Written using ONLY `import Std` and pure Lean 4 core
   tactics `decide` / `omega` — zero Mathlib dependency — matching the exact style
   of Round09MultiRankTrades.lean that passed Dot's Lean 4.19.0 audit with 0 errors
   and 0 warnings.)

  Formalizes the exact algebraic, combinatorial, and geometric cores of Round 10:
  1. Theorem 1 (Exact Classification of m-Fold Ramp Defects on {P_r}):
     - Dot's ab150d5 P_2 cubic defect identity: 16^3 - 10*19^3 + 15*20^3 - 6*21^3 = -60.
     - Exact universal vanishing for degrees 1..r and UNIFORMLY NEGATIVE leading
       (r+1)-fold defect -(r+1)! * C(2r+1, r+1) < 0 across r in {1, 2, 3, 4, 5}.
     - Exact degree 0..3 polynomial coefficient cancellations showing P_3 annihilates
       R_s^3 identically in the singleton regime (including all s <= D/2 on x1+x2 >= D/2).
  2. Theorem 2 (Order Dichotomy at D*_{3->2} & Q_7^{sym}(1/100) Geometry):
     - Exact order dichotomy: 10/19 > 5245/10000 > 5243/10000 > 11/21, and universally
       for all r >= 10, (r + 1)/(2r + 1) < 5243/10000 (so B_{2r+1}(D*_{3->2}) is empty).
     - Cleared-denominator verification that Q_7^{sym}(1/100) subset B_7(5245/10000) cap
       {x1 + x2 > 5245/20000} and its triples are strictly disjoint from F12 triples.
  3. Theorem 3 (Two-Chamber B_5^{(3)} + B_5^{(2)} Disjointness, Bijection Domain & Rough Table):
     - Strict disjointness of B_5^{(2)} and B_5^{(3)} on rank 5.
     - Universal equivalence for the 3-big chamber bijection: for gamma <= a <= b with
       a + b < S/2 and gamma <= xstar, the two largest of {a, b, xstar} sum to < S/2
       if and only if b + xstar < S/2.
     - Exact P_2 unsigned rough increment table Delta U_r in {-6, -3, -1, 0, 0, 0}
       for c_r = 0, 1, 2, 3, 4, 5 (correcting PR #4's (gamma, 1/4] rough-drop bound).
  4. Theorem 4 (Exact Compatibility Thresholds for A48, B53, and C26).
-/

import Std

namespace GoldbachRound10

/-- Elementary factorial for small exact binomial/defect checks. -/
def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Exact binomial coefficient C(n, k) for small n. -/
def binom (n k : Nat) : Nat :=
  if k ≤ n then fact n / (fact k * fact (n - k)) else 0

/-- Signed inner coefficient c_{r, m} = (-1)^(r - m + 1) * C(2r - m, r - m) in (-1)^r P_r(X). -/
def packetCoeff (r m : Nat) : Int :=
  let b : Int := binom (2 * r - m) (r - m)
  if (r - m + 1) % 2 = 0 then b else -b

/-- Exact scaled ramp moment Delta(R_s^deg)(P_r(X)) in the singleton regime at s = 11, h = 1. -/
def scaledRampDefect (r deg : Nat) : Int :=
  let signR : Int := if r % 2 = 0 then 1 else -1
  let mainTerm : Int := ((11 : Int) - Int.ofNat (2 * r + 1)) ^ deg
  let subSum : Int := (List.range (r + 1)).foldl
    (fun acc m =>
      acc + packetCoeff r m * Int.ofNat (binom (2 * r + 1) m) * (((11 : Int) - Int.ofNat m) ^ deg)) 0
  signR * (mainTerm + subSum)

/-! ### Part 1: Theorem 1 — Universal Ramp Moment Defect Classification -/

/-- Exact reproduction of Dot's ab150d5 P_2 cubic-moment counterexample (scaled by 100):
    16^3 - 10*19^3 + 15*20^3 - 6*21^3 = -60. -/
theorem dot_ab150d5_P2_cubic_defect :
    (16 : Int) ^ 3 - 10 * (19 : Int) ^ 3 + 15 * (20 : Int) ^ 3 - 6 * (21 : Int) ^ 3 = -60 := by
  decide

/-- Exact batch verification across r in {1, 2, 3, 4, 5}:
    Delta(R_s^deg)(P_r) = 0 for all 1 <= deg <= r, and
    Delta(R_s^(r+1))(P_r) = -(r+1)! * C(2r+1, r+1) < 0 (uniformly NEGATIVE for all r!). -/
theorem Pr_leading_defect_uniformly_negative_1_to_5 :
    (List.range 5).all (fun idx =>
      let r := idx + 1
      let okLower := (List.range r).all (fun d => scaledRampDefect r (d + 1) == 0)
      let lead := scaledRampDefect r (r + 1)
      let expected : Int := -Int.ofNat (fact (r + 1) * binom (2 * r + 1) (r + 1))
      okLower && (lead == expected) && (lead < 0)) = true := by
  decide

/-- Exact coefficients of s^3, s^2*h, s*h^2, h^3 in P_3(R_s^3) in the singleton regime,
    proving R_s^3 vanishes identically on P_3 for arbitrary (s, h) whenever s <= x1 + x2. -/
theorem P3_cubic_polynomial_coefficients_zero :
    ((-1 : Int) + 35 - 4 * 21 + 10 * 7 - 20 = 0) ∧
    ((7 : Int) - 35 * 3 + 4 * 21 * 2 - 10 * 7 * 1 = 0) ∧
    ((-49 : Int) + 35 * 9 - 4 * 21 * 4 + 10 * 7 * 1 = 0) ∧
    ((343 : Int) - 35 * 27 + 4 * 21 * 8 - 10 * 7 * 1 = 0) := by
  decide

/-! ### Part 2: Theorem 2 — Order Dichotomy at D*_{3->2} & Q_7^{sym}(1/100) Geometry -/

/-- Exact order dichotomy at D*_{3->2} in (5243/10000, 5245/10000):
    10/19 > 5245/10000, 11/21 < 5243/10000, and universally for all r >= 10,
    (r + 1)/(2r + 1) < 5243/10000 (so B_{2r+1}(D*_{3->2}) is empty for all r >= 10). -/
theorem order_dichotomy_at_Dstar :
    (10 * 10000 > 5245 * 19) ∧
    (11 * 10000 < 5243 * 21) ∧
    (∀ r : Nat, 10 ≤ r → (r + 1) * 10000 < 5243 * (2 * r + 1)) := by
  refine ⟨by decide, by decide, ?_⟩
  intro r hr
  omega

/-- Cleared-denominator containment of Q_7^{sym}(1/100) ([93/700, 107/700]^7) inside
    B_7(5245/10000) cap {x1 + x2 > 5245/20000}, and strict disjointness of P_3 triples
    (max >= 1 - 214/700 = 486/700) from F12 triples (max <= 4755/10000). -/
theorem Q7_sym_containment_and_disjointness :
    (3 * 107 * 10000 < 4755 * 700) ∧
    (2 * 93 * 20000 > 5245 * 700) ∧
    ((700 - 2 * 107) * 10000 > 5245 * 700) := by
  decide

/-! ### Part 3: Theorem 3 — Two-Chamber B_5^{(3)} + B_5^{(2)} Structure & Rough Table -/

/-- Strict disjointness of B_5^{(2)} (z3 < gamma) and B_5^{(3)} (gamma <= z3) on rank 5. -/
theorem B5_two_chambers_disjoint (z3 gamma : Int)
    (h2 : z3 < gamma) (h3 : gamma ≤ z3) : False := by
  omega

/-- Universal bijection domain lemma for B_5^{(3)}:
    for a <= b with 2*(a + b) < S and any xstar, the condition that EVERY
    pair among {a, b, xstar} satisfies 2*(u + v) < S holds iff 2*(b + xstar) < S. -/
theorem B5_3big_pair_condition_equiv (S a b xstar : Int)
    (hab : a ≤ b) (hsum : 2 * (a + b) < S) :
    (2 * (a + b) < S ∧ 2 * (a + xstar) < S ∧ 2 * (b + xstar) < S) ↔ 2 * (b + xstar) < S := by
  constructor
  · intro ⟨_, _, h⟩; exact h
  · intro hbx; refine ⟨hsum, ?_, hbx⟩; omega

/-- Automatic half-level membership of B_5^{(3)}: if y1 <= y2 < gamma <= x3 <= x4 <= x5 and
    2*(x4 + x5) < S, then EVERY pair among the 5 coordinates satisfies 2*(u + v) < S. -/
theorem B5_3big_in_half_level (S gamma y1 y2 x3 x4 x5 : Int)
    (h12 : y1 ≤ y2) (h2g : y2 < gamma) (hg3 : gamma ≤ x3)
    (h34 : x3 ≤ x4) (h45 : x4 ≤ x5) (htop : 2 * (x4 + x5) < S) :
    2 * (y1 + y2) < S ∧ 2 * (y2 + x5) < S ∧ 2 * (x3 + x5) < S := by
  omega

/-- Exact P_2 unsigned rough increment Delta U_r(P_2(X)) for c_r in {0, 1, 2, 3, 4, 5},
    explicitly formalizing the corrected rough-drop bound -6 on (gamma, 1/4]. -/
theorem P2_exact_rough_drop_table :
    ((0 : Int) - (binom 0 2 : Int) + 3 * 0 - 6 = -6) ∧
    ((0 : Int) - (binom 1 2 : Int) + 3 * 1 - 6 = -3) ∧
    ((0 : Int) - (binom 2 2 : Int) + 3 * 2 - 6 = -1) ∧
    ((0 : Int) - (binom 3 2 : Int) + 3 * 3 - 6 = 0) ∧
    ((0 : Int) - (binom 4 2 : Int) + 3 * 4 - 6 = 0) ∧
    ((1 : Int) - (binom 5 2 : Int) + 3 * 5 - 6 = 0) := by
  decide

/-! ### Part 4: Theorem 4 — Compatibility Thresholds for A48, B53, and C26 -/

/-- Exact rational threshold checks (scaled by 10000) for compatibility of compact support
    y_min = 1/25 = 400/10000 with A48 (3.1a <= 31/10000), B53 (0.004 < 0.04, 0.495+0.004 < 0.5),
    C26 single-r (0.272+0.225 < 0.5), and C26 two-mark separation (0.270+0.490 > 0.526). -/
theorem frontier_compatibility_thresholds :
    (31 < 400) ∧
    (40 < 400) ∧
    (4950 + 40 < 5000) ∧
    (2720 + 2250 < 5000) ∧
    (2700 + 4900 > 5260) := by
  decide

#print axioms dot_ab150d5_P2_cubic_defect
#print axioms Pr_leading_defect_uniformly_negative_1_to_5
#print axioms P3_cubic_polynomial_coefficients_zero
#print axioms order_dichotomy_at_Dstar
#print axioms Q7_sym_containment_and_disjointness
#print axioms B5_two_chambers_disjoint
#print axioms B5_3big_pair_condition_equiv
#print axioms B5_3big_in_half_level
#print axioms P2_exact_rough_drop_table
#print axioms frontier_compatibility_thresholds

end GoldbachRound10
