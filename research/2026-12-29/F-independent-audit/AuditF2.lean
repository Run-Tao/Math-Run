import Std

namespace GoldbachAuditF2

def pos (x : Int) : Int := max x 0
def tent (x a b : Int) : Int := pos x - pos (x-a) - pos (x-b) + pos (x-a-b)

-- Four pieces for ordered increments. Covers both endpoints, no assumed
-- distribution of input coordinates. Scaled integer coordinates only.
theorem tent_pieces (x a b : Int) (ha : 0 ≤ a) (hab : a ≤ b) :
    tent x a b = if x ≤ 0 then 0 else if x ≤ a then x else if x ≤ b then a
                 else if x ≤ a + b then a + b - x else 0 := by
  unfold tent pos
  split <;> (repeat' split) <;> omega

theorem tent_bounds (x a b : Int) (ha : 0 ≤ a) (hab : a ≤ b) :
    0 ≤ tent x a b ∧ tent x a b ≤ a := by
  rw [tent_pieces x a b ha hab]
  repeat' split <;> omega

theorem tent_support (x a b : Int) (ha : 0 ≤ a) (hab : a ≤ b)
    (h : x ≤ 0 ∨ a+b ≤ x) : tent x a b = 0 := by
  rw [tent_pieces x a b ha hab]
  repeat' split <;> omega

#print axioms tent_pieces
#print axioms tent_bounds
#print axioms tent_support

end GoldbachAuditF2
