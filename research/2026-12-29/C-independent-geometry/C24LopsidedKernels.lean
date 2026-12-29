import Std
namespace GoldbachC24
def pos (x : Int) : Int := max x 0
def f1 (a t : Int) : Int := pos t - pos (t-a)
def f2 (a b t : Int) : Int := f1 a t - f1 a (t-b)
def f3 (a b c t : Int) : Int := f2 a b t - f2 a b (t-c)

theorem semi_nonnegative (a b t : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ f2 a b t := by
  unfold f2 f1 pos
  omega

theorem semi_flat_after (a b t : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) (ht : a+b ≤ t) :
    f2 a b t = 0 := by
  unfold f2 f1 pos
  omega

theorem triple_flat_after (a b c t : Int) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (ht : a+b+c ≤ t) : f3 a b c t = 0 := by
  unfold f3 f2 f1 pos
  simp (disch := omega) only [Int.max_eq_left]
  omega

theorem triple_left_of_endpoint (a b c e : Int) (he : 0 ≤ e)
    (ha : e ≤ a) (hb : e ≤ b) (hc : e ≤ c) :
    f3 a b c (a+b+c-e) = -e := by
  unfold f3 f2 f1 pos
  simp (disch := omega) only [Int.max_eq_left, Int.max_eq_right]
  omega

theorem single_flat_after (a t : Int) (ha : 0 ≤ a) (ht : a ≤ t) :
    f1 a t = a := by
  unfold f1 pos
  omega

#print axioms semi_nonnegative
#print axioms semi_flat_after
#print axioms triple_flat_after
#print axioms triple_left_of_endpoint
#print axioms single_flat_after
end GoldbachC24
