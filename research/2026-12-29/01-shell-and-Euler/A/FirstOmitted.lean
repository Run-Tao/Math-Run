import Std

/-! Finite or algebraic checks only. No analytic theorem or Goldbach formalization. -/
namespace FirstOmitted

-- Given a lower bound for total absolute mass and a two-sided estimate for
-- the signed mass, both positive and negative mass must be present.
theorem signed_split (p m l u : Int)
    (ht : 2*l + u ≤ p+m) (hu : p-m ≤ u) (hv : m-p ≤ u) :
    l ≤ p ∧ l ≤ m := by omega

-- The correction to the coprime Ramanujan value when exactly one prime
-- divisor of a squarefree modulus divides n. The cofactor sign is ±1.
theorem single_prime_correction (p s : Int) :
    (p-1)*s - (-s) = p*s := by simp [Int.sub_mul]

-- Ramanujan's divisor sum at q=3*5*7. No complex-number libraries needed.
def r105 (n : Nat) : Int :=
  -1 + (if n%3=0 then 3 else 0) + (if n%5=0 then 5 else 0)
     + (if n%7=0 then 7 else 0) - (if n%15=0 then 15 else 0)
     - (if n%21=0 then 21 else 0) - (if n%35=0 then 35 else 0)
     + (if n%105=0 then 105 else 0)

theorem coprime_case (n : Nat) (a : n%3 ≠ 0) (b : n%5 ≠ 0) (c : n%7 ≠ 0) :
    r105 n = -1 := by
  have h15 : n%15 ≠ 0 := by omega
  have h21 : n%21 ≠ 0 := by omega
  have h35 : n%35 ≠ 0 := by omega
  have h105 : n%105 ≠ 0 := by omega
  simp [r105,a,b,c,h15,h21,h35,h105]

theorem exceptional_three (n : Nat) (a : n%3 = 0) (b : n%5 ≠ 0) (c : n%7 ≠ 0) :
    r105 n = 2 := by
  have h15 : n%15 ≠ 0 := by omega
  have h21 : n%21 ≠ 0 := by omega
  have h35 : n%35 ≠ 0 := by omega
  have h105 : n%105 ≠ 0 := by omega
  simp [r105,a,b,c,h15,h21,h35,h105]

-- With log(Y)/log(X)≤1/6−δ, the Q√(XY) and Q²Y² terms save
-- δ/2 and 2δ respectively (x,y,d denote scaled exponents).
theorem shell_width_scale (x y d : Int) (h : 6*y ≤ x-6*d) :
    9*x+6*y ≤ 10*x-6*d ∧ 3*x+12*y ≤ 5*x-12*d := by omega

#print axioms signed_split
#print axioms single_prime_correction
#print axioms coprime_case
#print axioms exceptional_three
#print axioms shell_width_scale
end FirstOmitted

