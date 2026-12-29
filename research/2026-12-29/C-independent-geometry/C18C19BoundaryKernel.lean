import Std

namespace CBoundary

/-- Finite divisor ramp in additive log-coordinates, with arbitrary integer scaling. -/
def ramp : List Int → Int → Int
  | [], t => max t 0
  | a :: ts, t => ramp ts t - ramp ts (t-a)

def lip : Nat → Int
  | 0 => 1
  | n+1 => lip n + lip n

theorem lipIsPow (n : Nat) : lip n = (2:Int)^n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [lip, ih, Int.pow_succ]; omega

theorem rampLipschitz (xs : List Int) (h : Int) (hh : 0 ≤ h) :
    ∀ t : Int, -(lip xs.length * h) ≤ ramp xs (t+h) - ramp xs t ∧
                  ramp xs (t+h) - ramp xs t ≤ lip xs.length * h := by
  induction xs with
  | nil =>
    intro t
    simp only [ramp, List.length_nil, lip, Int.one_mul]
    omega
  | cons x xs ih =>
    intro t
    have h₁ := ih t
    have h₂ := ih (t-x)
    have he : t+h-x=t-x+h := by omega
    simp only [List.length_cons, lip, Int.add_mul, ramp, he]
    omega

/-- One small prime with log h makes the entire signed ramp small, at every cut. -/
theorem dustErasure (xs : List Int) (r t : Int) (hr : 0 ≤ r) :
    -((2:Int)^xs.length * r) ≤ ramp (r::xs) t ∧
    ramp (r::xs) t ≤ (2:Int)^xs.length * r := by
  have e := rampLipschitz xs r hr (t-r)
  have ht : t-r+r=t := by omega
  simpa only [ramp, lipIsPow, ht] using e

def countGt (g x y z : Int) : Int :=
  (if g<x then 1 else 0)+(if g<y then 1 else 0)+(if g<z then 1 else 0)

def allGt (g x y z : Int) : Int := if g<x ∧ g<y ∧ g<z then 1 else 0

/-- At most one coordinate falls below the cut when every pair sum exceeds 2g. -/
theorem survivorPacket (g x y z : Int)
    (hxy : 2*g<x+y) (hxz : 2*g<x+z) (hyz : 2*g<y+z) :
    countGt g x y z = 2+allGt g x y z := by
  by_cases hx : g<x <;> by_cases hy : g<y <;> by_cases hz : g<z <;>
    simp [countGt, allGt, hx, hy, hz] <;> omega

theorem chenPacket (g x y z : Int)
    (hxy : 2*g<x+y) (hxz : 2*g<x+z) (hyz : 2*g<y+z) :
    0 ≤ countGt g x y z - 2 := by
  rw [survivorPacket g x y z hxy hxz hyz]
  unfold allGt
  split <;> decide

theorem signedPacket (g x y z : Int)
    (hxy : 2*g<x+y) (hxz : 2*g<x+z) (hyz : 2*g<y+z) :
    2 + allGt g x y z + countGt g x y z = 4 + 2*allGt g x y z := by
  rw [survivorPacket g x y z hxy hxz hyz]; omega

theorem thresholdComparison : 5*3200 < 16362 := by decide

#print axioms survivorPacket
#print axioms chenPacket
#print axioms signedPacket
#print axioms dustErasure
#print axioms thresholdComparison

end CBoundary
