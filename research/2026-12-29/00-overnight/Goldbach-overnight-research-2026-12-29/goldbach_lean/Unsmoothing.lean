import Std.Tactic

/-!
An explicit nonnegative sequence with infinitely many holes despite very accurate
triangular sums. This is a counterexample to a generic unsmoothing inference,
not to a bound with additional arithmetic or pointwise hypotheses.
-/
namespace Unsmoothing

/-- Each block 4j,...,4j+3 has baseline j+1. -/
def base (n : Nat) : Int := ((n/4 : Nat) : Int)+1

/-- The four values after perturbation are 0,2(j+1),2(j+1),0. -/
def testSeq (n : Nat) : Int :=
  if n%4 = 1 ∨ n%4 = 2 then 2*base n else 0

/-- Left endpoint omitted at n=0; cumulative sum through n-1 otherwise. -/
def cumulative (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => cumulative f n + f n

/-- Double cumulative weighted as Σ_{k<n} (n-k) f(k). -/
def triangle (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => triangle f n + cumulative f (n+1)

/-- Pointwise recovery requires taking TWO differences. -/
theorem second_difference (f : Nat → Int) (n : Nat) :
    triangle f (n+2) - 2*triangle f (n+1) + triangle f n = f (n+1) := by
  simp [triangle,cumulative]; omega

private theorem block_values (j : Nat) :
    testSeq (4*j) = 0 ∧ testSeq (4*j+1) = 2*base (4*j) ∧
    testSeq (4*j+2) = 2*base (4*j) ∧ testSeq (4*j+3) = 0 ∧
    base (4*j+1) = base (4*j) ∧ base (4*j+2) = base (4*j) ∧
    base (4*j+3) = base (4*j) := by
  simp [testSeq,base,Nat.mul_comm 4 j,Nat.add_mod,Nat.mul_mod] <;> omega

theorem all_nonnegative (n : Nat) : 0 ≤ testSeq n := by
  unfold testSeq base
  split <;> omega

theorem every_fourth_missing (j : Nat) :
    testSeq (4*j) = 0 ∧ 0 < base (4*j) := by
  exact ⟨(block_values j).1, by unfold base; omega⟩

private theorem boundary (j : Nat) :
    cumulative testSeq (4*j) = cumulative base (4*j) ∧
    triangle testSeq (4*j) = triangle base (4*j) := by
  induction j with
  | zero => exact ⟨rfl,rfl⟩
  | succ j ih =>
    obtain ⟨v0,v1,v2,v3,b1,b2,b3⟩ := block_values j
    rw [Nat.mul_succ]
    simp only [triangle,cumulative,v0,v1,v2,v3,b1,b2,b3,ih.1,ih.2]
    constructor <;> omega

/-- Exact error profile: only two nonzero residues, both of size j+1. -/
theorem block_triangle_error (j : Nat) :
    let e := fun n => triangle testSeq n - triangle base n
    e (4*j) = 0 ∧ e (4*j+1) = -base (4*j) ∧
    e (4*j+2) = -base (4*j) ∧ e (4*j+3) = 0 := by
  obtain ⟨p,t⟩ := boundary j
  obtain ⟨v0,v1,v2,v3,b1,b2,b3⟩ := block_values j
  dsimp only
  simp only [triangle,cumulative,v0,v1,v2,v3,b1,b2,b3,p,t]
  omega

/-- Thus the triangular sums differ by at most n/4+1 at EVERY cutoff,
even though the nonnegative test sequence is zero at every fourth index. -/
theorem sharp_uniform_bound (n : Nat) :
    -base n ≤ triangle testSeq n - triangle base n ∧
    triangle testSeq n - triangle base n ≤ 0 := by
  let j := n/4
  obtain ⟨h0,h1,h2,h3⟩ := block_triangle_error j
  obtain ⟨_,_,_,_,b1,b2,b3⟩ := block_values j
  dsimp only at h0 h1 h2 h3
  have hj : 0 ≤ base (4*j) := by unfold base; omega
  have cases' : n = 4*j ∨ n = 4*j+1 ∨ n = 4*j+2 ∨ n = 4*j+3 := by
    dsimp [j]; omega
  rcases cases' with h|h|h|h <;> rw [h] <;> omega

end Unsmoothing

#print axioms Unsmoothing.second_difference
#print axioms Unsmoothing.all_nonnegative
#print axioms Unsmoothing.every_fourth_missing
#print axioms Unsmoothing.block_triangle_error
#print axioms Unsmoothing.sharp_uniform_bound
