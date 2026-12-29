import Std
import Lean

/-! Independent exact finite and elementary algebra checks for research rounds
    A26–A29 and B25–B30. These are NOT formal proofs of the asymptotic
    estimates, GRH, or the Goldbach conjecture. -/

namespace GoldbachFiniteChecks

-- The radial subset geometry uses integer surrogates for log-prime coordinates.
def subsets : List Int → List (Int × Int)
  | [] => [(0, 1)]
  | a :: rest =>
    let sub := subsets rest
    sub ++ sub.map (fun x => (x.1 + a, -x.2))

def total (a : List Int) : Int := a.sum

def centeredRampTwice (a : List Int) : Int :=
  ((subsets a).map (fun x => x.2 * max 0 (total a - 2*x.1))).sum

-- B25: exact opposite signs, not a claim about actual primes.
theorem sixFactorNegative :
    centeredRampTwice [14,9,27,43,17,91] = -36 := by native_decide

theorem sixFactorPositive :
    centeredRampTwice [10,11,12,13,14,15] = 112 := by native_decide

def logs : List Int := (List.range 8).map (fun (n : Nat) => Int.ofNat n + 1)

def checkOdd3 : Bool :=
  logs.all fun a => logs.all fun b => logs.all fun c =>
    centeredRampTwice [a,b,c] == 0

def checkEven4 : Bool :=
  logs.all fun a => logs.all fun b => logs.all fun c => logs.all fun d =>
    decide (centeredRampTwice [a,b,c,d] ≤ 0)

def checkOdd5 : Bool :=
  logs.all fun a => logs.all fun b => logs.all fun c => logs.all fun d =>
    logs.all fun e => centeredRampTwice [a,b,c,d,e] == 0

theorem finiteOdd3 : checkOdd3 = true := by native_decide
theorem finiteEven4 : checkEven4 = true := by native_decide
theorem finiteOdd5 : checkOdd5 = true := by native_decide

-- A general finite-set sign cancellation, not a statement about a prime sum.
def subsetSigns : Nat → List Int
  | 0 => [1]
  | n+1 => let xs := subsetSigns n; xs ++ xs.map (fun x => -x)

theorem listSumNeg (xs : List Int) :
    (xs.map (fun x => -x)).sum = -xs.sum := by
  induction xs with
  | nil => simp
  | cons a as ih => simp [ih, Int.neg_add]

theorem listSumAppend (xs ys : List Int) :
    (xs ++ ys).sum = xs.sum + ys.sum := by
  induction xs with
  | nil => simp
  | cons a as ih => simp [ih, Int.add_assoc]

theorem nonemptySubsetSignsCancel (n : Nat) :
    (subsetSigns (n+1)).sum = 0 := by
  simp [subsetSigns, listSumAppend, listSumNeg]
  omega

-- B29/B30: complement relation between the two truncated divisor ramps,
-- checked on positive integer-log coordinates.
def shortRamp (a : List Int) (cut : Int) : Int :=
  ((subsets a).map (fun x => x.2 * max 0 (cut-x.1))).sum

def longRamp (a : List Int) (cut : Int) : Int :=
  shortRamp a (total a-cut)

def parity (a : List Int) : Int := if a.length % 2 == 0 then 1 else -1

def primeTerm (a : List Int) : Int := if a.length == 1 then total a else 0

def complementCheck (a : List Int) (cut : Int) : Bool :=
  parity a * longRamp a cut == shortRamp a cut - primeTerm a

def checkComplement : Bool :=
  let vectors : List (List Int) :=
    [[2],[3,7],[1,4,9],[2,3,5,6],[1,3,5,7,9],
     [14,9,27,43,17,91],[10,11,12,13,14,15]]
  vectors.all fun a =>
    (List.range (Int.toNat (total a)+2)).all fun c => complementCheck a (c:Int)

theorem finiteComplement : checkComplement = true := by native_decide

-- A28: for ANY function c and c(0)=phi, both centered axes vanish.
-- This is an algebraic theorem, separate from the actual Ramanujan definition.
def centered (c : Int → Int) (φ z1 z2 : Int) : Int :=
  φ * c (z1+z2) - c z1 * c z2

theorem centeredAxisLeft (c : Int → Int) (φ z : Int) (h : c 0 = φ) :
    centered c φ 0 z = 0 := by
  simp [centered, h]

theorem centeredAxisRight (c : Int → Int) (φ z : Int) (h : c 0 = φ) :
    centered c φ z 0 = 0 := by
  simp [centered, h, Int.mul_comm]

-- Small exact Ramanujan regrouping instances (A28).
def primeTrial (n : Nat) : Bool :=
  decide (n ≥ 2) && (List.range (n-2)).all (fun j => n % (j+2) != 0)

def smallMu (n : Nat) : Int :=
  if n == 0 then 0 else
    let ps := (List.range (n+1)).filter (fun p => primeTrial p && n % p == 0)
    if ps.any (fun p => n % (p*p) == 0) then 0
    else if ps.length % 2 == 0 then 1 else -1

def divisors (n : Nat) : List Nat :=
  ((List.range n).map (fun d => d+1)).filter (fun d => n % d == 0)

def ramanujan (n : Nat) (z : Int) : Int :=
  ((divisors n).map (fun (d : Nat) =>
    if z % (Int.ofNat d) == 0 then Int.ofNat d * smallMu (Nat.div n d) else 0)).sum

def congruenceNumerator (n : Nat) (z : Int) : Int :=
  ((divisors n).flatMap (fun s =>
    (divisors n).map (fun t =>
      let l := s*t / Nat.gcd s t
      let q := n/l
      if z % (q:Int) == 0 then smallMu s * smallMu t * (q:Int) else 0))).sum

def backgroundNumerator (n : Nat) (z : Int) : Int :=
  ((divisors n).map (fun (s : Nat) =>
    if z % (Int.ofNat (Nat.div n s)) == 0 then smallMu s * Int.ofNat (Nat.div n s) else 0)).sum

def checkRamanujan : Bool :=
  ([2,6,12,30,60,90,120,210] : List Nat).all fun n =>
    (List.range 31).all fun a =>
      let z := (a:Int)-15
      (congruenceNumerator n z == ramanujan n z) &&
      (backgroundNumerator n z == ramanujan n z)

theorem finiteRamanujanRegrouping : checkRamanujan = true := by native_decide


-- B33: centered polynomial/truncated-power complement on integer ratios.
def centeredPowerTwice (a : List Int) (k : Nat) : Int :=
  ((subsets a).map (fun x => x.2 * (max 0 (total a - 2*x.1))^k)).sum

def fullPowerTwice (a : List Int) (k : Nat) : Int :=
  ((subsets a).map (fun x => x.2 * (total a - 2*x.1)^k)).sum

def powVectors : List (List Int) :=
  [[2],[2,5],[3,4,8],[1,5,6,8],[2,3,6,10,11],
    [14,9,27,43,17,91],[10,11,12,13,14,15],
    [1,2,3,4,5,6,7,8]]

def checkPowerSymmetry : Bool :=
  powVectors.all fun a =>
    (List.range 12).all fun j =>
      let k := j+1
      let pk : Int := if k % 2 == 0 then 1 else -1
      fullPowerTwice a k == (1 + pk*parity a)*centeredPowerTwice a k

def checkFiniteDifference : Bool :=
  powVectors.all fun a =>
    (List.range 8).all fun j =>
      let k := a.length+j
      decide (0 ≤ centeredPowerTwice a k)

theorem finitePowerParity : checkPowerSymmetry = true := by native_decide
theorem finiteDifferenceNonnegative : checkFiniteDifference = true := by native_decide

end GoldbachFiniteChecks

