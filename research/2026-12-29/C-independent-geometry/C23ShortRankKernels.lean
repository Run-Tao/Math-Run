import Std

namespace GoldbachC23

def pos (t : Int) : Int := max t 0

def ramp4 (a b c d t : Int) : Int :=
  pos t - pos (t-a) - pos (t-b) - pos (t-c) - pos (t-d)
  + pos (t-a-b) + pos (t-a-c) + pos (t-a-d)
  + pos (t-b-c) + pos (t-b-d) + pos (t-c-d)
  - pos (t-a-b-c) - pos (t-a-b-d) - pos (t-a-c-d) - pos (t-b-c-d)
  + pos (t-a-b-c-d)

set_option maxHeartbeats 500000 in
theorem centered_quartic (a b c d t : Int) (ha : 0 ≤ a) (hab : a ≤ b)
    (hbc : b ≤ c) (hcd : c ≤ d) (hs : 2*t = a+b+c+d) :
    ramp4 a b c d t = -2 * min a (max (t-d) 0) := by
  unfold ramp4 pos
  by_cases hd : d ≥ t
  · simp (disch := omega) only [Int.max_eq_left, Int.max_eq_right, Int.min_eq_left, Int.min_eq_right]
    omega
  · by_cases hp : a+d ≤ t <;>
      simp (disch := omega) only [Int.max_eq_left, Int.max_eq_right, Int.min_eq_left, Int.min_eq_right] <;>
      omega

def twoDiff (f : Int → Int) (a b t : Int) : Int :=
  f t - f (t-a) - f (t-b) + f (t-a-b)

theorem short_two_mark_inversion (f : Int → Int) (z : ∀ t ≤ 0, f t = 0)
    (a b t : Int) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (haa : t ≤ 2*a) (hbb : t ≤ 2*b) (hab : t ≤ a+b) :
    twoDiff f a b t + twoDiff f a b (t-a) + twoDiff f a b (t-b) = f t := by
  unfold twoDiff
  have hz1 := z (t-a-b) (by omega)
  have hz2 := z (t-a-a) (by omega)
  have hz3 := z (t-b-b) (by omega)
  have hz4 := z (t-b-a) (by omega)
  have hz5 := z (t-a-a-b) (by omega)
  have hz6 := z (t-b-a-b) (by omega)
  omega

-- A proper divisor term is linear throughout the last interval all of whose
-- points exceed its log; the top divisor never activates in the interval.
theorem proper_term_step (t d e : Int) (h : d ≤ t-e) (he : 0 ≤ e) :
    pos (t-d) - pos (t-e-d) = e := by
  unfold pos
  omega

theorem top_term_step (t e : Int) (he : 0 ≤ e) :
    pos (t-t) - pos (t-e-t) = 0 := by
  unfold pos
  omega

#print axioms centered_quartic
#print axioms short_two_mark_inversion
#print axioms proper_term_step
#print axioms top_term_step
end GoldbachC23
