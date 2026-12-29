import Std
namespace CouplingQuotientFinite

def freq (j : Nat) : Nat := [0,1,51,4,29][j]!
def row (a b c d j : Nat) : Int :=
    (if a=j then 1 else 0) + (if b=j then 1 else 0)
    - (if c=j then 1 else 0) - (if d=j then 1 else 0)
def coll (n a b c d : Nat) : Bool :=
    (freq a+freq b)%n == (freq c+freq d)%n
def check (n : Nat) (span2 : Bool) : Bool :=
  (List.range 5).all fun a => (List.range 5).all fun b =>
  (List.range 5).all fun c => (List.range 5).all fun d =>
    if coll n a b c d then
       if span2 then row a b c d 1 + row a b c d 2 == 0 &&
         row a b c d 3 + row a b c d 4 == 0
       else row a b c d 1 + row a b c d 2 == 0 &&
         row a b c d 3 == 0 && row a b c d 4 == 0
    else true

set_option maxRecDepth 12000
set_option maxHeartbeats 10000000

theorem initial_collision_span : check 100 false = true := by decide
theorem second_collision_span : check 50 true = true := by decide
theorem final_collision_span : check 25 true = true := by decide
theorem activation_witness :
  coll 100 1 1 2 2 = true ∧ coll 100 3 3 4 4 = false ∧
  coll 50 3 3 4 4 = true := by decide
theorem difference_orders :
  100 / Nat.gcd 100 (freq 2-freq 1) = 2 ∧
  100 / Nat.gcd 100 (freq 4-freq 3) = 4 := by decide

def smallrows : List (Int × Int) :=
  ((List.range 3).flatMap fun a => (List.range 3).flatMap fun b =>
  (List.range 3).flatMap fun c => (List.range 3).map fun d =>
    (row a b c d 1,row a b c d 2)).eraseDups
def det2 (a b : Int × Int) : Int := a.1*b.2-a.2*b.1

theorem all_K2_minors :
  (smallrows.all fun a => (smallrows.all fun b => (det2 a b).natAbs ≤ 4)) = true := by decide
theorem sharp_K2_minor : det2 (2,0) (0,2) = 4 := by decide

#print axioms initial_collision_span
#print axioms second_collision_span
#print axioms final_collision_span
#print axioms activation_witness
#print axioms difference_orders
#print axioms all_K2_minors
#print axioms sharp_K2_minor
end CouplingQuotientFinite

