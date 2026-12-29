import Std
namespace DEight
def T (a b d : Int) := min (2*a) (max 0 (a+b-max d (-d)))
def U (a b d : Int) := max 0 (a+b+d) - max 0 (-a+b+d) - max 0 (a-b+d) + max 0 (-a-b+d)
theorem pair (a b d : Int) (ha : 0 ≤ a) (hb : a ≤ b) : U a b d = T a b d := by
 unfold U T
 omega


def both (a b d : Int) := U a b d + U a b (-d)
theorem pair2 (a b d : Int) (ha : 0 ≤ a) (hb : a ≤ b) : both a b d = 2*T a b d := by
 unfold both
 rw [pair a b d ha hb, pair a b (-d) ha hb]
 have e : T a b (-d) = T a b d := by unfold T; omega
 rw [e]; omega
def six2 (a b c d e f : Int) :=
    both a b (c+d+e+f)
  - both a b (c+d+e-f) - both a b (c+d-e+f)
  - both a b (c-d+e+f) - both a b (-c+d+e+f)
  + both a b (f+e-c-d) + both a b (f+d-c-e) + both a b (f+c-d-e)
theorem sixUpper (a b c d e f : Int) (ha : 0 ≤ a) (hab : a ≤ b)
    (hbc : b ≤ c) (hcd : c ≤ d) (hde : d ≤ e) (hef : e ≤ f) :
    max 0 (six2 a b c d e f) ≤ 2*(T a b (f+e-c-d)+T a b (f+d-c-e)+T a b (f+c-d-e)) := by
 have nonneg (u : Int) : 0 ≤ T a b u := by unfold T; omega
 have van : T a b (c+d+e+f) = 0 := by unfold T; omega
 unfold six2
 simp only [pair2 a b _ ha hab, van]
 have e1 := nonneg (c+d+e-f)
 have e2 := nonneg (c+d-e+f)
 have e3 := nonneg (c-d+e+f)
 have e4 := nonneg (-c+d+e+f)
 have e5 := nonneg (f+e-c-d)
 have e6 := nonneg (f+d-c-e)
 have e7 := nonneg (f+c-d-e)
 omega
#print axioms sixUpper
end DEight
