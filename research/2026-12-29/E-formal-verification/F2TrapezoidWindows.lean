import Std
import Lean

/-!
F2 integer algebra: an exact trapezoid for the second difference of the
positive-part ramp. Arbitrary lists and repeated subset sums are included.
These are elementary finite-difference bounds, not prime or zero estimates.

This standalone module uses the same recursive difference convention as
B38B36SignedRamps.lean, so it can also compile without building Mathlib.
-/
namespace GoldbachEF2

def pos (t : Int) : Int := max t 0

def delta : List Int → (Int → Int) → Int → Int
  | [], f, t => f t
  | x :: xs, f, t => delta xs f t - delta xs f (t-x)

/-- Difference with respect to a and b. -/
def trapezoid (a b t : Int) : Int := delta [a,b] pos t

theorem trapezoidFormula (a b t : Int) :
    trapezoid a b t =
      pos t-pos (t-b)-pos (t-a)+pos (t-a-b) := by
  simp [trapezoid, delta]; omega

/-- Complete piecewise expression, using closed seams on one side. -/
theorem trapezoidPiecewise (a b t : Int) (ha : 0≤a) (hab : a≤b) :
    trapezoid a b t =
      if t≤0 then 0
      else if t≤a then t
      else if t≤b then a
      else if t≤a+b then a+b-t
      else 0 := by
  rw [trapezoidFormula]
  unfold pos
  split <;> first
    | omega
    | split <;> first
      | omega
      | split <;> first
        | omega
        | split <;> omega

/-- Every seam agrees, including the degenerate a=0 or a=b cases. -/
theorem trapezoidSeams (a b : Int) (ha : 0≤a) (hab : a≤b) :
    trapezoid a b 0 = 0 ∧ trapezoid a b a = a ∧
    trapezoid a b b = a ∧ trapezoid a b (a+b)=0 := by
  simp only [trapezoidFormula, pos]; omega

theorem trapezoidBound (a b t : Int) (ha : 0≤a) (hab : a≤b) :
    0 ≤ trapezoid a b t ∧ trapezoid a b t ≤ a := by
  rw [trapezoidFormula]
  unfold pos
  omega

theorem trapezoidSupport (a b t : Int) (ha : 0≤a) (hab : a≤b)
    (ht : t≤0 ∨ a+b≤t) : trapezoid a b t=0 := by
  rw [trapezoidFormula]
  unfold pos; omega

/-- Difference lists concatenate in the usual order. -/
theorem deltaAppend (xs ys : List Int) (f : Int → Int) (t : Int) :
    delta (xs++ys) f t = delta xs (delta ys f) t := by
  induction xs generalizing t with
  | nil => rfl
  | cons a xs ih =>
    change delta (xs++ys) f t - delta (xs++ys) f (t-a) = _
    rw [ih t, ih (t-a)]
    rfl

/-- Counts the eligible subsets with multiplicity; each index is selected or omitted.
A subset is eligible precisely if t-a-b < its sum < t. -/
def nearCount (a b : Int) : List Int → Int → Nat
  | [], t => if 0<t ∧ t<a+b then 1 else 0
  | x::xs, t => nearCount a b xs t + nearCount a b xs (t-x)

/-- Subsets can have equal sums. This list retains all their multiplicities. -/
def subsetSums : List Int → List Int
  | [] => [0]
  | x::xs => subsetSums xs ++ (subsetSums xs).map (fun s => s+x)

def countWindow (a b t : Int) (ss : List Int) : Nat :=
  (ss.filter (fun s => decide (t-a-b < s ∧ s < t))).length

theorem windowShift (a b t x : Int) (ss : List Int) :
    countWindow a b t (ss.map (fun s => s+x)) = countWindow a b (t-x) ss := by
  induction ss with
  | nil => simp [countWindow]
  | cons s ss ih =>
    have h : (t-a-b < s+x ∧ s+x < t) ↔ (t-x-a-b < s ∧ s < t-x) := by omega
    simp only [List.map_cons, countWindow, List.filter_cons, h]
    change countWindow a b t (ss.map (fun s => s+x)) =
      countWindow a b (t-x) ss at ih
    split <;> simpa [countWindow] using ih

theorem exactNearCount (a b : Int) (xs : List Int) (t : Int) :
    nearCount a b xs t = countWindow a b t (subsetSums xs) := by
  induction xs generalizing t with
  | nil =>
    by_cases ht : 0<t ∧ t<a+b
    · have h1 : t-a-b<0 := by omega
      have h2 : 0<t := ht.1
      simp [nearCount, subsetSums, countWindow, ht, h1, h2]
    · by_cases h1 : t-a-b<0
      · have h2 : ¬ 0<t := by omega
        simp [nearCount, subsetSums, countWindow, ht, h1, h2]
      · simp [nearCount, subsetSums, countWindow, ht, h1]
  | cons x xs ih =>
    simp only [nearCount, subsetSums, ih]
    rw [←windowShift a b t x]
    simp [countWindow, List.filter_append]

/-- The complete alternating sum of the trapezoid is bounded by its actual
number of eligible subset choices, including multiplicities. -/
theorem signedWindowBound (a b : Int) (ha : 0≤a) (hab : a≤b) (xs : List Int) (t : Int) :
    -(nearCount a b xs t:Int)*a ≤ delta xs (trapezoid a b) t ∧
    delta xs (trapezoid a b) t ≤ (nearCount a b xs t:Int)*a := by
  induction xs generalizing t with
  | nil =>
    by_cases h : 0<t ∧ t<a+b
    · simp [nearCount,h,delta]
      have := trapezoidBound a b t ha hab
      omega
    · have ht : t≤0 ∨ a+b≤t := by omega
      simp [nearCount,h,delta,trapezoidSupport a b t ha hab ht]
  | cons x xs ih =>
    have hx := ih t
    have hy := ih (t-x)
    simp only [nearCount, delta, Int.natCast_add, Int.add_mul, Int.neg_mul]
    simp only [Int.neg_mul] at hx hy
    omega

theorem countPowBound (a b : Int) (xs : List Int) (t : Int) :
    nearCount a b xs t ≤ 2^xs.length := by
  induction xs generalizing t with
  | nil =>
    simp [nearCount]
    split <;> decide
  | cons x xs ih =>
    simp only [nearCount, List.length_cons, Nat.pow_succ, Nat.mul_two]
    have h1 := ih t
    have h2 := ih (t-x)
    omega

theorem signedFullBound (a b : Int) (ha : 0≤a) (hab : a≤b) (xs : List Int) (t : Int) :
    -(2^xs.length:Int)*a ≤ delta (xs++[a,b]) pos t ∧
    delta (xs++[a,b]) pos t ≤ (2^xs.length:Int)*a := by
  rw [deltaAppend]
  change -(2^xs.length:Int)*a ≤ delta xs (trapezoid a b) t ∧
    delta xs (trapezoid a b) t ≤ (2^xs.length:Int)*a
  have h := signedWindowBound a b ha hab xs t
  have hn := countPowBound a b xs t
  have hz : (nearCount a b xs t:Int) ≤ (2^xs.length:Int) := by exact_mod_cast hn
  have hm := Int.mul_le_mul_of_nonneg_right hz ha
  simp only [Int.neg_mul] at h ⊢
  omega

/-- General exact support bound stated directly for the original positive-part
difference and the filter cardinality rather than recursive count. -/
theorem originalRampWindowBound (a b : Int) (ha : 0≤a) (hab : a≤b)
    (xs : List Int) (t : Int) :
    -(countWindow a b t (subsetSums xs):Int)*a ≤ delta (xs++[a,b]) pos t ∧
    delta (xs++[a,b]) pos t ≤ (countWindow a b t (subsetSums xs):Int)*a := by
  rw [deltaAppend, ←exactNearCount]
  exact signedWindowBound a b ha hab xs t


/-- Adjacent differences commute for any function, including signed coordinates. -/
theorem adjacentCommute (a b : Int) (xs : List Int) (f : Int → Int) (t : Int) :
    delta (a::b::xs) f t = delta (b::a::xs) f t := by
  simp only [delta]
  rw [show t-a-b=t-b-a by omega]
  omega

/-- Any chosen coordinate can be moved past an arbitrary finite collection. -/
theorem moveCoordinate (a : Int) (xs : List Int) (f : Int → Int) (t : Int) :
    delta (a::xs) f t = delta (xs++[a]) f t := by
  induction xs generalizing t with
  | nil => rfl
  | cons x xs ih =>
    rw [adjacentCommute]
    change delta (a::xs) f t - delta (a::xs) f (t-x) = _
    rw [ih t, ih (t-x)]
    rfl

theorem movePair (a b : Int) (xs : List Int) (f : Int → Int) (t : Int) :
    delta (a::b::xs) f t = delta (xs++[a,b]) f t := by
  rw [moveCoordinate a (b::xs)]
  change delta (b::(xs++[a])) f t = _
  rw [moveCoordinate b (xs++[a])]
  rw [List.append_assoc]
  rfl

theorem leadingPairWindowBound (a b : Int) (ha : 0≤a) (hab : a≤b)
    (xs : List Int) (t : Int) :
    -(countWindow a b t (subsetSums xs):Int)*a ≤ delta (a::b::xs) pos t ∧
    delta (a::b::xs) pos t ≤ (countWindow a b t (subsetSums xs):Int)*a := by
  rw [movePair]
  exact originalRampWindowBound a b ha hab xs t

/-- Refined count: even/odd sign choices in the eligible subset window.
Omitting the head preserves parity; selecting it swaps parity. -/
def parityWindows (a b : Int) : List Int → Int → Nat × Nat
  | [], t => (if 0<t ∧ t<a+b then 1 else 0, 0)
  | x::xs, t =>
    let p := parityWindows a b xs t
    let q := parityWindows a b xs (t-x)
    (p.1+q.2, p.2+q.1)

theorem parityWindowTotal (a b : Int) (xs : List Int) (t : Int) :
    (parityWindows a b xs t).1+(parityWindows a b xs t).2 = nearCount a b xs t := by
  induction xs generalizing t with
  | nil => simp [parityWindows, nearCount]
  | cons x xs ih =>
    simp only [parityWindows, nearCount]
    have h1 := ih t
    have h2 := ih (t-x)
    omega

/-- Even/odd eligible subsets give separate upper/lower estimates. -/
theorem signedParityBound (a b : Int) (ha : 0≤a) (hab : a≤b) (xs : List Int) (t : Int) :
    -((parityWindows a b xs t).2:Int)*a ≤ delta xs (trapezoid a b) t ∧
    delta xs (trapezoid a b) t ≤ ((parityWindows a b xs t).1:Int)*a := by
  induction xs generalizing t with
  | nil =>
    by_cases ht : 0<t ∧ t<a+b
    · simp [parityWindows,ht,delta]
      exact trapezoidBound a b t ha hab
    · have hs : t≤0 ∨ a+b≤t := by omega
      simp [parityWindows,ht,delta,trapezoidSupport a b t ha hab hs]
  | cons x xs ih =>
    have h1 := ih t
    have h2 := ih (t-x)
    simp only [parityWindows,delta,Int.natCast_add,Int.add_mul,Int.neg_mul]
    simp only [Int.neg_mul] at h1 h2
    omega

theorem originalRampParityBound (a b : Int) (ha : 0≤a) (hab : a≤b)
    (xs : List Int) (t : Int) :
    -((parityWindows a b xs t).2:Int)*a ≤ delta (a::b::xs) pos t ∧
    delta (a::b::xs) pos t ≤ ((parityWindows a b xs t).1:Int)*a := by
  rw [movePair,deltaAppend]
  exact signedParityBound a b ha hab xs t

theorem parityHalfCube (a b : Int) (xs : List Int) (t : Int) :
    (parityWindows a b xs t).1 ≤ 2^(xs.length-1) ∧
    (parityWindows a b xs t).2 ≤ 2^(xs.length-1) := by
  induction xs generalizing t with
  | nil =>
    simp [parityWindows]
    split <;> decide
  | cons x xs ih =>
    cases xs with
    | nil =>
      simp [parityWindows]
      split <;> split <;> decide
    | cons y ys =>
      have h1 := ih t
      have h2 := ih (t-x)
      simp only [parityWindows] at h1 h2 ⊢
      simp only [List.length_cons, Nat.add_sub_cancel] at h1 h2 ⊢
      rw [Nat.pow_succ, Nat.mul_two]
      omega

/-- Half-cube sharpening of the coarse absolute bound:
for r extra coordinates the universal constant is a*2^(r-1) (r=0 gives a). -/
theorem halfCubeRampBound (a b : Int) (ha : 0≤a) (hab : a≤b)
    (xs : List Int) (t : Int) :
    -(2^(xs.length-1):Int)*a ≤ delta (a::b::xs) pos t ∧
    delta (a::b::xs) pos t ≤ (2^(xs.length-1):Int)*a := by
  have hs := originalRampParityBound a b ha hab xs t
  have hc := parityHalfCube a b xs t
  have he : ((parityWindows a b xs t).1:Int) ≤ (2^(xs.length-1):Int) := by exact_mod_cast hc.1
  have ho : ((parityWindows a b xs t).2:Int) ≤ (2^(xs.length-1):Int) := by exact_mod_cast hc.2
  have h1 := Int.mul_le_mul_of_nonneg_right he ha
  have h2 := Int.mul_le_mul_of_nonneg_right ho ha
  simp only [Int.neg_mul] at hs ⊢
  omega

end GoldbachEF2
