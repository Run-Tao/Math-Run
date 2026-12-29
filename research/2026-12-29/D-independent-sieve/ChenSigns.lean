import Std
namespace ChenSigns

/-- If each sign has marked plus unmarked mass at least b and at most
k total points were removed, the signed imbalance of the unmarked data
is bounded from both sides with margin 2*(b-k). Quantities are integral. -/
theorem survivingSigns
    (pos neg removedPos removedNeg b k : Int)
    (rp : 0 ≤ removedPos) (rn : 0 ≤ removedNeg)
    (drop : removedPos + removedNeg ≤ k)
    (hp : b ≤ pos + removedPos) (hn : b ≤ neg + removedNeg) :
    2 * (b-k) - (pos+neg) ≤ pos-neg ∧
    pos-neg ≤ (pos+neg) - 2*(b-k) := by
  constructor <;> omega

#print axioms survivingSigns
end ChenSigns
