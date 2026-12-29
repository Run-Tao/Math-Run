import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

open scoped BigOperators
namespace OddLags

/-- Only the even index 2 may be present; no index below 2 is present.
Weights may take values in any semiring. For a finite summation window
containing 2, an odd lag has exactly one potentially nonzero summand.
-/
theorem odd_lag {R : Type*} [Semiring R] (a : ℕ → R) (s : Finset ℕ)
    (h2 : 2 ∈ s) (d : ℕ) (hd : d%2=1)
    (hl : ∀ n<2, a n=0)
    (he : ∀ n, n%2=0 → n≠2 → a n=0) :
    (∑ n ∈ s, a (n+d)*a n) = a (d+2)*a 2 := by
  have zz : ∀ n ∈ s, n≠2 → a (n+d)*a n=0 := by
    intro n hn hne
    by_cases hlt : n<2
    · rw [hl n hlt,mul_zero]
    · by_cases hev : n%2=0
      · rw [he n hev hne,mul_zero]
      · have hnd : (n+d)%2=0 := by omega
        have hn2 : n+d ≠ 2 := by omega
        rw [he (n+d) hnd hn2,zero_mul]
  calc
    _ = a (2+d)*a 2 := Finset.sum_eq_single_of_mem 2 h2 zz
    _ = _ := by rw [Nat.add_comm 2 d]

/-- A finite summation window already suffices to reconstruct all odd
indices, provided the even reference is known and nonzero and the same
support restrictions hold. Compare two arbitrary real sequences.
-/
theorem odd_lags_injective (a b : ℕ → ℝ) (s : Finset ℕ) (h2 : 2∈s)
    (hla : ∀ n<2, a n=0) (hlb : ∀ n<2, b n=0)
    (hea : ∀ n, n%2=0 → n≠2 → a n=0)
    (heb : ∀ n, n%2=0 → n≠2 → b n=0)
    (hanchor : a 2=b 2) (hne : a 2≠0)
    (hc : ∀ d, d%2=1 →
      (∑ n ∈ s, a (n+d)*a n) = ∑ n ∈ s, b (n+d)*b n) : a=b := by
  funext n
  by_cases hlt : n<2
  · rw [hla n hlt,hlb n hlt]
  · by_cases hn2 : n=2
    · simpa [hn2] using hanchor
    · by_cases hev : n%2=0
      · rw [hea n hev hn2,heb n hev hn2]
      · let d := n-2
        have hd : d%2=1 := by dsimp [d]; omega
        have hnd : d+2=n := by dsimp [d]; omega
        have h := hc d hd
        rw [odd_lag a s h2 d hd hla hea, odd_lag b s h2 d hd hlb heb,hnd,← hanchor] at h
        exact mul_right_cancel₀ hne h

/-- Direct finite trial division; no assertion about untested integers
is made by the following concrete checks. -/
def trialPrime (n : Nat) : Bool :=
  decide (2≤n) && (List.range n).all (fun d => decide (d<2 ∨ n%d≠0))

/-- This is exactly the elementary remainder-test definition. -/
theorem trialPrime_spec (n : Nat) :
    trialPrime n = true ↔ 2≤n ∧ ∀ d<n, 2≤d → n%d≠0 := by
  simp only [trialPrime,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range]
  constructor
  · intro h; exact ⟨h.1,fun d hd h2 => (h.2 d hd).resolve_left (Nat.not_lt.mpr h2)⟩
  · intro h; refine ⟨h.1,?_⟩
    intro d hd
    by_cases hh : d<2
    · exact Or.inl hh
    · exact Or.inr (h.2 d hd (Nat.le_of_not_gt hh))

def primeWeight (n : Nat) : Nat := if n≤20 ∧ trialPrime n=true then n else 0
def lag (d : Nat) : Nat :=
  ((List.range 21).map (fun n => primeWeight (n+d)*primeWeight n)).sum

theorem true_prime_list :
    (List.range 21).filter trialPrime = [2,3,5,7,11,13,17,19] := by decide

/- With arithmetic weights equal to the prime p, the odd-lag vector
d=1,3,...,17 reads 2*(3,5,7,0,11,13,0,17,19). -/
set_option maxRecDepth 20000 in
set_option maxHeartbeats 3000000 in
theorem concrete_prime_lags :
    (List.range 9).map (fun k => lag (2*k+1)) = [6,10,14,0,22,26,0,34,38] := by decide

end OddLags
#print axioms OddLags.odd_lag
#print axioms OddLags.odd_lags_injective
#print axioms OddLags.trialPrime_spec
#print axioms OddLags.true_prime_list
#print axioms OddLags.concrete_prime_lags
