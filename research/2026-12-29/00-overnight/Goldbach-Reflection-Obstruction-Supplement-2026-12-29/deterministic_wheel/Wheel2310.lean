import Std

/-! Finite arithmetic checks for the actual 2*3*5*7*11 wheel model.
No external computation, native_decide, or additional axioms. -/
namespace Wheel2310

def t3 : List Int := [0, 1, -1]
def t5 : List Int := [0, 1, -1, -1, 1]
def t7 : List Int := [0, 1, 1, -1, 1, -1, -1]
def t11 : List Int := [0, 1, -1, 1, 1, 1, -1, -1, -1, 1, -1]
def err (n : Nat) : Int := if n%2 = 0 then 0 else
  t3[n%3]! * t5[n%5]! * t7[n%7]! * t11[n%11]!
def base (n : Nat) : Int := if n.gcd 2310 = 1 then 1 else 0
def oriented (n : Nat) := base n + err n

-- At depth 12 this balanced tree visits 0,...,4095 exactly once.
-- The padded region from 2310 on contributes zero.
def block (f : Nat → Int) : Nat → Nat → Int
  | 0, i => f i
  | k+1, i => block f k (2*i) + block f k (2*i+1)
def full (f : Nat → Int) := block (fun i => if i < 2310 then f i else 0) 12 0
def reflected (n : Nat) := (2310-n)%2310
def binaryAtTarget (f g : Nat → Int) := full (fun n => f n * g (reflected n))

set_option maxRecDepth 12000
set_option maxHeartbeats 5000000

theorem mass_and_base : full base = 480 ∧ full oriented = 480 := by decide
theorem no_representation : binaryAtTarget oriented oriented = 0 := by decide
theorem cancelled_energy :
  binaryAtTarget base base = 480 ∧ binaryAtTarget base err = 0 ∧
  binaryAtTarget err err = -480 := by decide

#print axioms mass_and_base
#print axioms no_representation
#print axioms cancelled_energy
end Wheel2310
