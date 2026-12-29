import Std

/- Only the finite capacity step is formalized, not Chen's or Selberg's theorem. -/
namespace ChenCells

def heavy (t : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => if t ≤ x then (heavy t xs).succ else heavy t xs

theorem capacity (xs : List Nat) (t C : Nat)
    (bounded : ∀ x ∈ xs, x ≤ C) :
    xs.sum ≤ xs.length * t + heavy t xs * C := by
  induction xs with
  | nil => simp [heavy]
  | cons x xs ih =>
    have hx := bounded x (by simp)
    have ht := ih (by intro y hy; exact bounded y (by simp [hy]))
    by_cases h : t ≤ x
    · simp only [List.sum_cons, List.length_cons, heavy, if_pos h, Nat.succ_mul]
      omega
    · simp only [List.sum_cons, List.length_cons, heavy, if_neg h, Nat.succ_mul]
      omega

theorem many_cells (xs : List Nat) (t C mass : Nat)
    (bounded : ∀ x ∈ xs, x ≤ C) (lower : mass ≤ xs.sum)
    (budget : 2 * (xs.length * t) ≤ mass) :
    mass ≤ 2 * (heavy t xs * C) := by
  have h := capacity xs t C bounded
  omega

#print axioms many_cells
end ChenCells
