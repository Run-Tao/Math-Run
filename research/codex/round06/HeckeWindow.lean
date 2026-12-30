import Std

namespace GoldbachCodex06

def hit (u S : Int) : Prop := 278600*S ≤ u ∧ u ≤ 375050*S

/-- For six sorted blocks it suffices to inspect four sums. -/
theorem six (S a b c d e f : Int)
    (_hs : S > 0) (ha : 96000*S < a)
    (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d) (hde : d ≤ e) (hef : e ≤ f)
    (ht : a+b+c+d+e+f = 1000000*S) :
    hit f S ∨ hit (a+b+c) S ∨ hit (a+e) S ∨ hit (d+e) S := by
  unfold hit
  omega

theorem seven (S a b c d e f g : Int)
    (_hs : S > 0) (ha : 96000*S < a)
    (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d) (hde : d ≤ e) (hef : e ≤ f)
    (hfg : f ≤ g) (ht : a+b+c+d+e+f+g = 1000000*S) :
    hit (a+b+c) S ∨ hit (a+g) S ∨ hit (f+g) S := by
  unfold hit
  omega

theorem tail_bound (c : Int) (xs : List Int)
    (ho : ∀ v ∈ xs, c ≤ v) : (xs.length : Int)*c ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := ho a (by simp)
    have hh := ih (fun v hv => ho v (List.mem_cons_of_mem a hv))
    simp only [List.sum_cons, List.length_cons, Int.natCast_add, Int.natCast_one,
               Int.add_mul, Int.one_mul]
    omega

theorem eight_more (S a b c : Int) (xs : List Int)
    (hs : S > 0) (ha : 96000*S < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hcount : 5 ≤ xs.length) (ho : ∀ v ∈ xs, c ≤ v)
    (ht : a+b+c+xs.sum = 1000000*S) : hit (a+b+c) S := by
  have h₁ := tail_bound c xs ho
  have h₂ : 5*c ≤ (xs.length : Int)*c :=
    Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
  unfold hit
  omega

theorem no_middle_quarters_old (S a b : Int)
    (hs : S > 0) (ha : 246000*S ≤ a) (hb : 277600*S ≤ b) :
    2000000*S < 250000*S + a + 5*b + 218750*S ∧
    250000*S < b ∧
    1000000*S < 2*(250000*S) + a + 2*b := by omega

theorem middle_quarters_new (S a b c v : Int)
    (hs : S > 0) (ha : a ≤ 246850*S) (hb : a+5*b ≤ 1639100*S)
    (hc : c ≤ 200*S) (hv : 246950*S ≤ v) (hu : v ≤ 251000*S) :
    a < v ∧ v+a+5*b+2*c+109375*S ≤ 1999875*S := by omega

/-- Remove d from the weighted fourth moment. The 1/rad(d) factor
    comes from counting the available levels. This is log bookkeeping. -/
theorem conductor_loss (D L R : Int) (hd : 0 ≤ D) :
    max (2*R) (L+D) ≤ max (2*R) L + D := by omega

theorem diagonal_exponent (u v q r s : Int) :
    (u+r+s)+(u+r)+(u-q)+(q+2*r+2*s-v)+s- (2*u+2*r+3*s) =
    2*u+2*r+s-(u+v) := by omega

theorem off_diagonal_exponent (u v q r s loss : Int) :
    (u+r+s)+(u+r)+4*s+loss+2*(q+2*r+3*s-v)+(u-q)-2*(2*u+2*r+3*s) =
    u+q+2*r+5*s+loss-2*(u+v) := by omega

theorem short_frequency (u v q r s : Int)
    (ha : q < u) (hb : 2*u+2*r+s < u+v) :
    q+2*r+2*s-v < s ∧ (u-q)+(q+2*r+2*s-v)+s < 2*s := by omega

theorem marker_deficit (value base cap left fourth fifth : Int)
    (h : base+4*fifth-5*fourth ≤ value)
    (model : value ≤ cap-left) :
    base-cap+left ≤ 5*fourth-4*fifth := by omega

#print axioms six
#print axioms seven
#print axioms tail_bound
#print axioms eight_more
#print axioms no_middle_quarters_old
#print axioms middle_quarters_new
#print axioms conductor_loss
#print axioms diagonal_exponent
#print axioms off_diagonal_exponent
#print axioms short_frequency
#print axioms marker_deficit
end GoldbachCodex06
