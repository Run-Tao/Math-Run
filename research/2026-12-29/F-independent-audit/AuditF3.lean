import Std

namespace GoldbachAuditF3

def D : List Int → (Int → Int) → Int → Int
  | [], g, x => g x
  | u :: us, g, x => D us g x - D us g (x-u)

theorem commute_one (us : List Int) (g : Int → Int) (a x : Int) :
    D us (fun t => g t - g (t-a)) x = D us g x - D us g (x-a) := by
  induction us generalizing x with
  | nil => rfl
  | cons u us ih =>
    simp only [D, ih]
    have h : x-u-a = x-a-u := by omega
    rw [h]
    omega

theorem peel_two (us : List Int) (g : Int → Int) (a b x : Int) :
    D (a::b::us) g x =
      D us (fun t => (g t - g (t-b)) - (g (t-a) - g (t-a-b))) x := by
  change (D us g x - D us g (x-b)) - (D us g (x-a) - D us g (x-a-b)) = _
  rw [commute_one us (fun t => g t - g (t-b)) a x,
      commute_one us g b x, commute_one us g b (x-a)]

theorem translate_outside {g : Int → Int} {x : Int} (us : List Int)
    (h : ∀ t, t ≤ x → g t = 0) (nn : ∀ t ∈ us, 0 ≤ t) : D us g x = 0 := by
  induction us generalizing x with
  | nil => exact h x (by omega)
  | cons u us ih =>
    have hu : 0 ≤ u := nn u (by simp)
    have ht : ∀ t ∈ us, 0 ≤ t := fun t p => nn t (by simp [p])
    have h2 : ∀ t, t ≤ x-u → g t = 0 := fun t htu => h t (by omega)
    simp only [D, ih h ht, ih h2 ht, Int.sub_self]

#print axioms commute_one
#print axioms peel_two
#print axioms translate_outside

end GoldbachAuditF3
