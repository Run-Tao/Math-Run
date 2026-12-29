import Std
namespace GoldbachAuditF5
/-- Finite signed-test duality, the combinatorial part behind the integral witness. -/
def rhs (x : Int) (s : Bool) : Int := x + (if s then x else -x)
theorem witness_term (x : Int) (s : Bool) : rhs x s ≤ 2 * max 0 x := by
  cases s <;> simp [rhs] <;> omega

def witnessSum : List (Int × Bool) → Int
  | [] => 0
  | (x,s)::xs => rhs x s + witnessSum xs

def twicePositive : List (Int × Bool) → Int
  | [] => 0
  | (x,_)::xs => 2 * max 0 x + twicePositive xs

theorem finite_witness (xs : List (Int × Bool)) : witnessSum xs ≤ twicePositive xs := by
  induction xs with
  | nil => simp [witnessSum, twicePositive]
  | cons p ps ih =>
    obtain ⟨x,s⟩ := p
    simp only [witnessSum, twicePositive]
    have h := witness_term x s
    omega

/-- Final combination of the fixed-point rounded endpoints; denominator 10^10.
Hypotheses that these endpoints bound analytic integrals are not formalized here. -/
theorem exact_endpoint_aggregation :
    (2 * 6931471791 + 2 * 516568027 + 143554936 - 69022699
       + 52343314 + 6044931 + 20139239 - 382523 : Int) = 2 * 7524378417 := by decide
theorem certificate_crosses_three_quarters :
    (4 * 7524378417 : Nat) > 3 * 10000000000 := by decide
#print axioms witness_term
#print axioms finite_witness
#print axioms exact_endpoint_aggregation
#print axioms certificate_crosses_three_quarters
end GoldbachAuditF5
