import Mathlib.Data.Complex.Norm
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Four-point opposite-sign selection and exact error composition.
This finite algebraic result applies to arbitrary nonnegative predictor
weights (including unequal weights) in two disjoint reflection pairs.
It does not assert that any arithmetic sequence has this construction. -/
namespace ReflectionBlock
noncomputable section

def eps {R : Type*} [Ring R] (s : Bool) : R := if s then 1 else -1

/-- Exact total of four weighted test entries after the paired selection.
The entries a,b,c,d already include the original weights; reflection pairs
are (a,c) and (b,d). -/
theorem opposite_test {R : Type*} [CommRing R] (s : Bool) (a b c d : R) :
    ((1+eps s)*a + (1-eps s)*b + (1-eps s)*c + (1+eps s)*d)
      - (a+b+c+d) = eps s * ((a-b)-(c-d)) := by
  ring

/-- At most one member of each reflection pair receives nonzero weight,
even when the two original weights differ. -/
theorem no_reflected_products {R : Type*} [CommRing R] (s : Bool) (a b c d : R) :
    ((1+eps s)*a) * ((1-eps s)*c) = 0 ∧
    ((1-eps s)*b) * ((1+eps s)*d) = 0 := by
  cases s <;> simp [eps]

theorem nonnegative_weights (s : Bool) (a b c d : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) :
    0 ≤ (1+eps s)*a ∧ 0 ≤ (1-eps s)*b ∧
      0 ≤ (1-eps s)*c ∧ 0 ≤ (1+eps s)*d := by
  cases s <;> simp [eps] <;> constructor <;> linarith

theorem norm_of_signed_difference_le (s : Bool) (a b c d : ℂ) :
    ‖eps s * ((a-b)-(c-d))‖ ≤ ‖a-b‖ + ‖c-d‖ := by
  calc
    ‖eps s * ((a-b)-(c-d))‖ = ‖(a-b)-(c-d)‖ := by cases s <;> simp [eps] <;> rw [norm_sub_rev]
    _ ≤ _ := norm_sub_le _ _

/-- The sum of chord lengths selected by disjoint consecutive pairs. -/
def spanNorm : List (ℂ × ℂ) → ℝ
  | [] => 0
  | (a,b)::xs => ‖a-b‖ + spanNorm xs

/-- The flattened sequence of endpoints. It is a valid monotone partition
whenever the reflection intervals are disjoint and listed in order. -/
def endpoints : List (ℂ × ℂ) → List ℂ
  | [] => []
  | (a,b)::xs => a::b::endpoints xs

def tvFrom (a : ℂ) : List ℂ → ℝ
  | [] => 0
  | b::xs => ‖b-a‖ + tvFrom b xs

def variation : List ℂ → ℝ
  | [] => 0
  | a::xs => tvFrom a xs

theorem selected_chords_le_variation_from (a : ℂ) (xs : List (ℂ × ℂ)) :
    spanNorm xs ≤ tvFrom a (endpoints xs) := by
  induction xs generalizing a with
  | nil => simp [spanNorm,tvFrom,endpoints]
  | cons x xs ih =>
    rcases x with ⟨b,c⟩
    change ‖b-c‖ + spanNorm xs ≤ ‖b-a‖ + (‖c-b‖ + tvFrom c (endpoints xs))
    rw [norm_sub_rev c b]
    have hi := ih c
    have hn := norm_nonneg (b-a)
    linarith

theorem selected_chords_le_variation (xs : List (ℂ × ℂ)) :
    spanNorm xs ≤ variation (endpoints xs) := by
  cases xs with
  | nil => simp [spanNorm,variation,endpoints]
  | cons x xs =>
    rcases x with ⟨b,c⟩
    change ‖b-c‖ + spanNorm xs ≤ ‖c-b‖ + tvFrom c (endpoints xs)
    rw [norm_sub_rev c b]
    linarith [selected_chords_le_variation_from c xs]

structure Group where
  s : Bool
  a : ℂ
  b : ℂ
  c : ℂ
  d : ℂ

def totalError : List Group → ℂ
  | [] => 0
  | g::gs => eps g.s * ((g.a-g.b) - (g.c-g.d)) + totalError gs

def lefts : List Group → List (ℂ × ℂ)
  | [] => []
  | g::gs => (g.a,g.b)::lefts gs

def rights : List Group → List (ℂ × ℂ)
  | [] => []
  | g::gs => (g.c,g.d)::rights gs

theorem total_error_bound (gs : List Group) :
    ‖totalError gs‖ ≤ spanNorm (lefts gs) + spanNorm (rights gs) := by
  induction gs with
  | nil => simp [totalError,spanNorm,lefts,rights]
  | cons g gs ih =>
    have h := norm_of_signed_difference_le g.s g.a g.b g.c g.d
    change ‖eps g.s * ((g.a-g.b)-(g.c-g.d)) + totalError gs‖ ≤
      (‖g.a-g.b‖ + spanNorm (lefts gs)) + (‖g.c-g.d‖ + spanNorm (rights gs))
    calc
      _ ≤ ‖eps g.s * ((g.a-g.b)-(g.c-g.d))‖ + ‖totalError gs‖ := norm_add_le _ _
      _ ≤ _ := by linarith

/-- Full complex linear-test error bound by the two total variations.
No stochastic cancellation assumption is needed. -/
theorem deterministic_variation_bound (gs : List Group) :
    ‖totalError gs‖ ≤ variation (endpoints (lefts gs)) +
                     variation (endpoints (rights gs)) := by
  linarith [total_error_bound gs,selected_chords_le_variation (lefts gs),
    selected_chords_le_variation (rights gs)]

#print axioms opposite_test
#print axioms no_reflected_products
#print axioms nonnegative_weights
#print axioms norm_of_signed_difference_le
#print axioms selected_chords_le_variation_from
#print axioms selected_chords_le_variation
#print axioms total_error_bound
#print axioms deterministic_variation_bound
end
end ReflectionBlock
