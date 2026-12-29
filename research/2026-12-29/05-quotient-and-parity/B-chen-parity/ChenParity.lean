import Std
namespace ChenParity
def w (a : Nat) (two : Bool) : Int :=
  2 - (a : Int) - (if a = 0 then (if two then 2 else 0) else 0)
    - (if a = 1 then (if two then 1 else 0) else 0) + ((a - 2 : Nat) : Int)
theorem w_zero_if_three_factors (a : Nat) : w a true = 0 := by
  by_cases h0 : a = 0
  · subst a; decide
  · by_cases h1 : a = 1
    · subst a; decide
    · simp [w, h0, h1]
      omega
theorem w_bounds (a : Nat) (b : Bool) : 0 ≤ w a b ∧ w a b ≤ 2 := by
  cases b
  · by_cases h0 : a = 0
    · subst a; decide
    · by_cases h1 : a = 1
      · subst a; decide
      · simp [w, h0, h1]; omega
  · rw [w_zero_if_three_factors]; decide
def liouvilleSign (k : Nat) : Int := if k % 2 = 0 then 1 else -1
theorem parity_lift (k : Nat) (W : Int) (h : 1 ≤ k)
    (hzero : 3 ≤ k → W = 0) :
    W - W * liouvilleSign k = if k = 1 then 2*W else 0 := by
  by_cases h1 : k = 1
  · subst k; simp [liouvilleSign]; omega
  · by_cases h2 : k = 2
    · subst k; simp [liouvilleSign]
    · have hz := hzero (by omega)
      simp [hz, h1]
#print axioms w_zero_if_three_factors
#print axioms w_bounds
#print axioms parity_lift
end ChenParity

