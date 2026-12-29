import Std
import Lean

/-! General elementary formal proof of the odd-centered-ramp cancellation.
    This is the integer-coordinate version of the B29 geometric lemma.
    The analytic transfer to actual prime-weighted sums is NOT formalized here. -/
namespace GoldbachCenterGeneral

def evaluate : List Int → (Int → Int) → Int → Int
  | [], f, t => f t
  | a :: rest, f, t => evaluate rest f (t+a) - evaluate rest f (t-a)

def sign : Nat → Int
  | 0 => 1
  | n+1 => -sign n

theorem signEq (n : Nat) : sign n = if n % 2 = 0 then 1 else -1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    by_cases h : n % 2 = 0
    · have hn : (n+1) % 2 = 1 := by omega
      simp [sign, ih, h, hn]
    · have hn : (n+1) % 2 = 0 := by omega
      simp [sign, ih, h, hn]

-- Complementing all centered coordinates reflects t and flips one sign per factor.
theorem reflect (xs : List Int) (f : Int → Int) (t : Int) :
    evaluate xs (fun x => f (-x)) t =
      sign xs.length * evaluate xs f (-t) := by
  induction xs generalizing t with
  | nil => simp [evaluate, sign]
  | cons a rest ih =>
    simp only [evaluate, List.length_cons, sign, ih]
    have h₁ : -(t+a) = -t-a := by omega
    have h₂ : -(t-a) = -t+a := by omega
    rw [h₁, h₂]
    simp [Int.mul_sub, Int.neg_mul]
    omega

theorem evaluateSub (xs : List Int) (f g : Int → Int) (t : Int) :
    evaluate xs (fun x => f x - g x) t =
      evaluate xs f t - evaluate xs g t := by
  induction xs generalizing t with
  | nil => rfl
  | cons a rest ih =>
    simp only [evaluate, ih]
    omega

def pos (x : Int) : Int := max x 0

theorem posDiff (x : Int) : pos x - pos (-x) = x := by
  unfold pos
  omega

theorem linearOnTwo (xs : List Int) (hlen : 2 ≤ xs.length) (t : Int) :
    evaluate xs (fun x => x) t = 0 := by
  induction xs generalizing t with
  | nil => simp at hlen
  | cons a rest ih =>
    cases rest with
    | nil => simp at hlen
    | cons b tail =>
      cases tail with
      | nil =>
        simp only [evaluate]
        omega
      | cons c more =>
        have h : 2 ≤ (b :: c :: more).length := by simp
        change evaluate (b :: c :: more) (fun x => x) (t+a) -
            evaluate (b :: c :: more) (fun x => x) (t-a) = 0
        rw [ih h (t+a), ih h (t-a)] <;> decide

-- Centered ramp (twice-log coordinates): odd factor count ≥ 3 gives an exact zero.
theorem oddCenteredRamp (xs : List Int) (hodd : xs.length % 2 = 1)
    (hlen : 2 ≤ xs.length) : evaluate xs pos 0 = 0 := by
  have hn : ¬ xs.length % 2 = 0 := by omega
  have href := reflect xs pos 0
  simp [signEq, hn] at href
  have hlin := linearOnTwo xs hlen 0
  have hsub := evaluateSub xs pos (fun x => pos (-x)) 0
  have hfun : (fun x => pos x - pos (-x)) = (fun x : Int => x) :=
    funext posDiff
  rw [hfun, hlin] at hsub
  omega


-- Explicit signed subset-coordinate list, with +a for an omitted factor
-- and -a for a selected factor. Starting t=0 yields total(a)-2*subsetSum.
def coordinates : List Int → Int → List (Int × Int)
  | [], t => [(t,1)]
  | a :: rest, t => coordinates rest (t+a) ++
      (coordinates rest (t-a)).map (fun z => (z.1, -z.2))

def weightedSum (ls : List (Int × Int)) (f : Int → Int) : Int :=
  (ls.map (fun z => z.2 * f z.1)).sum

theorem listSumAppend (xs ys : List Int) :
    (xs ++ ys).sum = xs.sum + ys.sum := by
  induction xs with
  | nil => simp
  | cons a as ih => simp [ih, Int.add_assoc]

theorem sumNeg (xs : List Int) :
    (xs.map (fun x => -x)).sum = -xs.sum := by
  induction xs with
  | nil => simp
  | cons a as ih => simp [ih, Int.neg_add]

theorem weightedAppend (xs ys : List (Int × Int)) (f : Int → Int) :
    weightedSum (xs ++ ys) f = weightedSum xs f + weightedSum ys f := by
  simp [weightedSum, List.map_append, listSumAppend]

theorem weightedFlip (xs : List (Int × Int)) (f : Int → Int) :
    weightedSum (xs.map (fun z => (z.1,-z.2))) f = -weightedSum xs f := by
  induction xs with
  | nil => simp [weightedSum]
  | cons a as ih =>
    change (-a.2)*f a.1 + weightedSum (as.map (fun z => (z.1,-z.2))) f =
      -(a.2*f a.1 + weightedSum as f)
    rw [ih, Int.neg_mul]
    omega

theorem evaluateCoordinates (xs : List Int) (f : Int → Int) (t : Int) :
    evaluate xs f t = weightedSum (coordinates xs t) f := by
  induction xs generalizing t with
  | nil => simp [evaluate, coordinates, weightedSum]
  | cons a rest ih =>
    simp only [evaluate, coordinates, weightedAppend, weightedFlip, ih]
    omega

theorem oddCenterSignedSubsetSum (xs : List Int)
    (hodd : xs.length % 2 = 1) (hlen : 2 ≤ xs.length) :
    weightedSum (coordinates xs 0) pos = 0 := by
  rw [← evaluateCoordinates]
  exact oddCenteredRamp xs hodd hlen


-- B25/B29 k=4: a nonpositive centered ramp for four ordered nonnegative logs.
-- Integers here represent exact coordinate values (twice-log convention).
def absI (x : Int) : Int := pos x + pos (-x)

theorem absDiffLe (x a : Int) (ha : 0 ≤ a) :
    absI (x+a) - absI (x-a) ≤ 2*a := by
  unfold absI pos
  omega

set_option maxHeartbeats 4000000 in
theorem fourCenterFormula (a b c d : Int) (ha : 0 ≤ a)
    (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d) :
    evaluate [a,b,c,d] pos 0 =
      -2*a + absI (d-b-c+a) - absI (d-b-c-a) := by
  simp [evaluate, absI, pos]
  omega

theorem fourCenterNonpositive (a b c d : Int) (ha : 0 ≤ a)
    (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d) :
    weightedSum (coordinates [a,b,c,d] 0) pos ≤ 0 := by
  rw [← evaluateCoordinates, fourCenterFormula a b c d ha hab hbc hcd]
  have h := absDiffLe (d-b-c) a ha
  omega

end GoldbachCenterGeneral
