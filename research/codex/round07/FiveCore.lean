import Std

namespace GoldbachCodex07
def hit (x s : Int) : Prop := 250*s ≤ x ∧ x ≤ 360*s

theorem long_block (s a b : Int)
    (_hs : 0 < s) (ha : 86*s < a) (hab : a ≤ b) (hb : b < 250*s) :
    (170*s ≤ b ∧ b < 250*s) ∨ (170*s ≤ a+b ∧ a+b < 250*s) ∨
    hit (a+b) s := by
  unfold hit
  omega

theorem five (s a b c d e : Int)
    (_hs : 0 < s) (hc : c ≤ d) (hd : d ≤ e) (he : e < 250*s)
    (ht : a+b+c+d+e = 1000*s) :
    hit (a+b) s ∨ 360*s < a+b := by
  unfold hit
  omega

theorem six (s a b c d e f : Int)
    (_hs : 0 < s) (ha : 86*s < a)
    (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d) (hde : d ≤ e) (hef : e ≤ f)
    (hf : f < 250*s) (ht : a+b+c+d+e+f = 1000*s) :
    hit (a+b) s ∨ hit (a+d) s ∨ hit (a+f) s ∨ hit (c+d) s ∨ hit (e+f) s := by
  unfold hit
  omega

theorem seven (s a b c d e f g : Int)
    (_hs : 0 < s) (ha : 86*s < a)
    (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d) (hde : d ≤ e) (hef : e ≤ f)
    (hfg : f ≤ g) (hg : g < 250*s) (ht : a+b+c+d+e+f+g = 1000*s) :
    hit (a+b) s ∨ hit (a+f) s ∨ hit (a+g) s ∨ hit (e+f) s ∨ hit (f+g) s := by
  unfold hit
  omega

theorem eight (s a b c d e f g h : Int)
    (_hs : 0 < s) (ha : 86*s < a)
    (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d) (hde : d ≤ e) (hef : e ≤ f)
    (hfg : f ≤ g) (hgh : g ≤ h) (hh : h < 250*s) (ht : a+b+c+d+e+f+g+h = 1000*s) :
    hit (a+h) s ∨ hit (g+h) s := by
  unfold hit
  omega

theorem nine_more (s a b c z : Int)
    (_hs : 0 < s) (ha : 86*s < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hz : 6*c ≤ z) (ht : a+b+c+z = 1000*s) : hit (a+b+c) s := by
  unfold hit
  omega

theorem gaps (s a b c d e : Int)
    (ht : a+b+c+d+e = 1000*s) :
    5*(400*s-a-b) = 3*(b-a)+6*(c-b)+4*(d-c)+2*(e-d) ∧
    5*(600*s-a-b-c) = 2*(b-a)+4*(c-b)+6*(d-c)+3*(e-d) := by omega

theorem p7m (s b d t v : Int) (_hs : s > 0)
    (hu : b+10*d+t ≤ 2999980*s) (hv : v ≤ d+s) :
    3*v+b+t+7*d ≤ 2999983*s := by omega

theorem long_cost (s k w q : Int) (hs : 0 < s)
    (hk : k ≤ 250*s) (hw : 360*s ≤ w) (hq : q ≤ 527*s) :
    160*k+96*q+39000*s-96*(1000*s+w) < -960*s ∧
    192*k+192*q+39000*s-192000*s < -3744*s := by omega

/-- Products use integral indicator and sieve weights before normalization. -/
theorem lower_weight (p r B lo z hi : Int)
    (hp : 0 ≤ p) (hr : 0 ≤ r) (_hb : 0 ≤ B) (hc : B ≤ 24*r)
    (hl : lo ≤ z) (hu : z ≤ hi) :
    (p-B)*lo - 24*r*(hi-lo) + B*z ≤ p*z := by
  have a := Int.mul_nonneg hp (show 0 ≤ z-lo by omega)
  have b := Int.mul_le_mul_of_nonneg_right hc (show 0 ≤ z-lo by omega)
  have c := Int.mul_le_mul_of_nonneg_left hu (show 0 ≤ 24*r by omega)
  simp only [Int.sub_mul, Int.mul_sub] at a b ⊢
  omega

#print axioms long_block
#print axioms five
#print axioms six
#print axioms seven
#print axioms eight
#print axioms nine_more
#print axioms gaps
#print axioms p7m
#print axioms long_cost
#print axioms lower_weight
end GoldbachCodex07
