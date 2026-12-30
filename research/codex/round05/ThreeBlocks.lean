import Std

namespace GoldbachCodex05

/-- The first four coordinates of a sorted partition. If there are others,
    their sum is at least the fourth one. No eligible single implies either
    the four-coordinate deletion or an eligible pair with margins. -/
theorem classify (S b x y z t tail : Nat)
    (_hS : 0 < S) (hb : b ≤ 277700*S)
    (hx : 145000*S < x) (hxy : x ≤ y) (hyz : y ≤ z) (hzt : z ≤ t)
    (hunsplit : t < b+3*S ∨ t > 428900*S)
    (hextra : tail = 0 ∨ t ≤ tail)
    (htot : x+y+z+t+tail = 1000000*S) :
    (tail = 0 ∧ t < b+3*S) ∨
    (b+4*S < x+y ∧ x+y ≤ 400000*S) := by omega

theorem classify_list (S b x y z t : Nat) (xs : List Nat)
    (hS : 0 < S) (hb : b ≤ 277700*S)
    (hx : 145000*S < x) (hxy : x ≤ y) (hyz : y ≤ z) (hzt : z ≤ t)
    (hunsplit : t < b+3*S ∨ t > 428900*S)
    (hord : ∀ a ∈ xs, t ≤ a)
    (htot : (x::y::z::t::xs).sum = 1000000*S) :
    (xs = [] ∧ t < b+3*S) ∨
    (b+4*S < x+y ∧ x+y ≤ 400000*S) := by
  simp only [List.sum_cons] at htot
  have extra : xs.sum = 0 ∨ t ≤ xs.sum := by
    cases xs with
    | nil => simp
    | cons a as =>
      have h := hord a (by simp)
      simp only [List.sum_cons]
      omega
  rcases classify S b x y z t xs.sum hS hb hx hxy hyz hzt hunsplit extra
      (by omega) with ⟨he, ht⟩ | hp
  · left
    refine ⟨?_, ht⟩
    cases xs with
    | nil => rfl
    | cons a as =>
      have h := hord a (by simp)
      simp only [List.sum_cons] at he
      omega
  · exact Or.inr hp

theorem cap_is_prime (S b d e : Int) (hS : 0 < S) (hb : b ≤ 277700*S)
    (hd : 144000*S ≤ d) (he : 144000*S ≤ e) : b+6*S < d+e := by omega

theorem stop_prefix (S d p : Int) (_hS : 0 < S) (hd : d < 5*S)
    (hp : p ≤ 144000*S) (hh : 5*S ≤ d+p) :
    S < d+p ∧ d+p < 145000*S := by omega

theorem short_product (S d₁ d₂ d₃ e : Int) (_hS : 0 < S)
    (ha : d₁ < 5*S) (hb : d₂ < 5*S) (hc : d₃ < 5*S) (he : e ≤ 4*S) :
    d₁+d₂+d₃+e < 20*S := by omega

/-- Both conditions in Maynard's Proposition 5.4, with log_x(QR) = H'
    and 2*delta = 2*H' - 1 in scaled units. -/
theorem maynard (S a b H q r m : Int)
    (hS : 0 < S) (h₁ : 3*(H+70*S) ≤ 2000000*S-b)
    (h₂ : 4*(H+70*S) ≤ 2000000*S+a)
    (hlo : a-S ≤ q) (hhi : q ≤ b+S)
    (hsum : q+r ≤ H) (hm : m ≤ 20*S) :
    m+4*(q+r)-2000000*S+150*S < r ∧
    2*m+4*(q+r)-2000000*S+150*S < q := by omega

theorem non_coprime (n N q d : Int)
    (hdiv : d ∣ n) (hq : d ∣ q)
    (hcong : q ∣ N-n) : d ∣ N := by
  have hh := Int.dvd_trans hq hcong
  have h := Int.dvd_add hh hdiv
  simpa using h

theorem rectangle_saving (S H d₁ d₂ : Int) (hS : 0 < S)
    (hH : H ≤ 570980*S) (ha : d₁ ≤ 5*S) (hb : d₂ ≤ 5*S) :
    3*H+2*(d₁+d₂) < 2*(1000000-140000)*S := by omega

#print axioms classify
#print axioms classify_list
#print axioms cap_is_prime
#print axioms stop_prefix
#print axioms short_product
#print axioms maynard
#print axioms non_coprime
#print axioms rectangle_saving
end GoldbachCodex05
