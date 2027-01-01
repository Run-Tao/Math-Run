/-
  STATUS: UNCOMPILED DRAFT
  Lean 4 / lake is not installed in the current cloud VM; this file has NOT been compiled
  and is NOT counted as machine-checked proof (per AGENTS.md rules).
  It formalizes the pure integer-combinatorial cores of Theorem 1 (Wu 2008 Lemma 2.2 /
  Li 2026 Lemma 3.1 exact identity, counterexample, and Repair A) and Lemma 3.1
  (Odd-Parity Weighted Sieve pointwise inequality on A^-).
-/
import Std

namespace AntigravityRound06

/-- Pointwise Wu weight w_{k,s}(n) as a function of a = #{p|n : k <= t_p < s} and b = 1_{p1*p2^2 < N}. -/
def wWu (a : Nat) (b : Bool) : Int :=
  2 - (a : Int)
    - (if a = 0 then (if b then 2 else 0) else 0)
    - (if a = 1 then (if b then 1 else 0) else 0)
    + ((a - 2 : Nat) : Int)

/-- Sum W = w_{k1,1/3} + w_{k2,s2} expressed in terms of (c1, c2, c3) and b12, b11, b13.
    Here c1 = #[k1, k2), c2 = #[k2, s2), c3 = #[s2, 1/3);
    s12 = 1_{a1=1, b=1}, s11 = 1_{c1=0, c2=0, b=1}, s13full = 1_{c1=0, c2=1, b=1}. -/
def WCombined (c1 c2 c3 : Nat) (s11 s12 s13full : Bool) : Int :=
  let a1 := c1 + c2 + c3
  let w1 : Int := 2 - (a1 : Int) - (if a1 = 1 ∧ s12 then 1 else 0) + ((a1 - 2 : Nat) : Int)
  let w2 : Int :=
    if c1 = 0 then
      2 - (c2 : Int)
        - (if c2 = 0 ∧ s11 then 2 else 0)
        - (if c2 = 1 ∧ s13full then 1 else 0)
        + ((c2 - 2 : Nat) : Int)
    else 0
  w1 + w2

/-- Repaired Li Lemma 3.1 RHS (Repair A: S15_full with full upper limit N^{s2},
    keeping Li's S13 = s13full - deltaS13). -/
def RLiRepairA (c1 c2 c3 : Nat) (s11 s12 s13full : Bool) (deltaS13 : Nat) : Int :=
  let a1 := c1 + c2 + c3
  let termS1 : Int := 3
  let termS2 : Int := if c1 = 0 then 1 else 0
  let singlePrimes : Int := (a1 : Int) + (c1 : Int) + (c2 : Int)
  let s8 : Int := ((c1 * (c1 - 1) / 2 : Nat) : Int)
  let s9_10 : Int := ((c1 * c2 : Nat) : Int)
  let s11_t : Int := if c1 = 0 ∧ c2 = 0 ∧ s11 then 2 else 0
  let s12_t : Int := if a1 = 1 ∧ s12 then 1 else 0
  let s13_t : Int := (if c1 = 0 ∧ c2 = 1 ∧ s13full then 1 else 0) - (deltaS13 : Int)
  let s14 : Int := (((c1 - 2) * (c1 - 3) / 2 : Nat) : Int)
  let s15_full : Int := (((c1 - 2) * c2 : Nat) : Int)
  termS1 + termS2 - singlePrimes + s8 + s9_10 - s11_t - s12_t - s13_t - s14 - s15_full

/-- Nonnegative surplus D_+(c1, c2, c3, deltaS13). -/
def DPlus (c1 c2 c3 deltaS13 : Nat) : Int :=
  if c1 = 0 then
    ((c2 + c3 - 2 : Nat) : Int) + ((c2 - 2 : Nat) : Int) - (deltaS13 : Int)
  else if c1 = 1 then
    ((c2 + c3 - 1 : Nat) : Int)
  else
    (c3 : Int)

/-- Algebraic cancellation identity for C(c1,2) - C(c1-2,2) when c1 >= 2. -/
theorem binom_diff_two (c1 : Nat) (h : 2 ≤ c1) :
    ((c1 * (c1 - 1) / 2 : Nat) : Int) - (((c1 - 2) * (c1 - 3) / 2 : Nat) : Int) = 2 * (c1 : Int) - 3 := by
  omega

/-- Theorem 1 (Combinatorial Core): Exact identity W - R_Li^RepairA = D_+,
    and D_+ >= 0 whenever deltaS13 is supported on (c1 = 0 ∧ c2 = 1 ∧ c3 >= 2) with deltaS13 <= 1. -/
theorem wu_li_repairA_identity (c1 c2 c3 deltaS13 : Nat) (s11 s12 s13full : Bool) :
    WCombined c1 c2 c3 s11 s12 s13full - RLiRepairA c1 c2 c3 s11 s12 s13full deltaS13
      = DPlus c1 c2 c3 deltaS13 := by
  by_cases h0 : c1 = 0
  · subst h0; simp [WCombined, RLiRepairA, DPlus]; omega
  · by_cases h1 : c1 = 1
    · subst h1; simp [WCombined, RLiRepairA, DPlus]; omega
    · have h2 : 2 ≤ c1 := by omega
      have hb := binom_diff_two c1 h2
      simp [WCombined, RLiRepairA, DPlus, h0, h1]
      omega

theorem wu_li_repairA_le_W (c1 c2 c3 deltaS13 : Nat) (s11 s12 s13full : Bool)
    (h13 : deltaS13 ≤ if c1 = 0 ∧ c2 = 1 ∧ 2 ≤ c3 then 1 else 0) :
    RLiRepairA c1 c2 c3 s11 s12 s13full deltaS13 ≤ WCombined c1 c2 c3 s11 s12 s13full := by
  have hid := wu_li_repairA_identity c1 c2 c3 deltaS13 s11 s12 s13full
  have hdp : 0 ≤ DPlus c1 c2 c3 deltaS13 := by
    by_cases h0 : c1 = 0
    · subst h0; simp [DPlus] at *; split_ifs at h13 <;> omega
    · by_cases h1 : c1 = 1
      · subst h1; simp [DPlus]; omega
      · simp [DPlus, h0, h1]
  omega

/-- Concrete counterexample core: at (c1, c2, c3) = (3, 1, 0), s11=s12=s13=false,
    dropping deltaS15 = 1 yields R_orig = R_RepairA + 1 = +1 > 0 = W. -/
theorem wu_li_orig_counterexample_core :
    WCombined 3 1 0 false false false = 0 ∧
    RLiRepairA 3 1 0 false false false 0 + 1 = 1 := by
  decide

/-- Doubled Odd-Parity Weight 2 * w_{U,V}^{odd}(n) = 2 - a - p3Ind.
    Lemma 3.1: for odd k = Omega(n), 2 * w_{U,V}^{odd} <= 2 * 1_{k=1},
    under the geometric consequences of p_1 * ... * p_k < N with V >= 1/3:
      - if k = 3, either a >= 2 or (a = 1 ∧ p3Ind = 1);
      - if k >= 5 (odd), at least 3 primes are < N^{1/3} <= N^V so a >= 3. -/
def twoWOdd (a : Nat) (p3Ind : Bool) : Int :=
  2 - (a : Int) - (if p3Ind then 1 else 0)

theorem odd_parity_weight_le_prime (k a : Nat) (p3Ind : Bool)
    (hodd : k % 2 = 1)
    (hk3 : k = 3 → 2 ≤ a ∨ (a = 1 ∧ p3Ind = true))
    (hk5 : 5 ≤ k → 3 ≤ a) :
    twoWOdd a p3Ind ≤ if k = 1 then 2 else 0 := by
  by_cases h1 : k = 1
  · subst h1; simp [twoWOdd]; cases p3Ind <;> omega
  · by_cases h3 : k = 3
    · subst h3; simp [twoWOdd]
      rcases hk3 rfl with ha | ⟨ha, hp⟩
      · cases p3Ind <;> omega
      · subst ha; subst hp; omega
    · have h5 : 5 ≤ k := by omega
      have ha := hk5 h5
      simp [twoWOdd, h1]
      cases p3Ind <;> omega

end AntigravityRound06
