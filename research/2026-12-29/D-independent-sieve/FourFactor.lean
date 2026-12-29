import Std

namespace DSeven

/-- Twice the centered ramp, expanded over all subsets. -/
def ramp2 (a b c d : Int) : Int :=
  max 0 ((a+b+c+d) - 2 * (0))
  - max 0 ((a+b+c+d) - 2 * (a))
  - max 0 ((a+b+c+d) - 2 * (b))
  + max 0 ((a+b+c+d) - 2 * (a + b))
  - max 0 ((a+b+c+d) - 2 * (c))
  + max 0 ((a+b+c+d) - 2 * (a + c))
  + max 0 ((a+b+c+d) - 2 * (b + c))
  - max 0 ((a+b+c+d) - 2 * (a + b + c))
  - max 0 ((a+b+c+d) - 2 * (d))
  + max 0 ((a+b+c+d) - 2 * (a + d))
  + max 0 ((a+b+c+d) - 2 * (b + d))
  - max 0 ((a+b+c+d) - 2 * (a + b + d))
  + max 0 ((a+b+c+d) - 2 * (c + d))
  - max 0 ((a+b+c+d) - 2 * (a + c + d))
  - max 0 ((a+b+c+d) - 2 * (b + c + d))
  + max 0 ((a+b+c+d) - 2 * (a + b + c + d))

 theorem fourFactor (a b c d : Int) (ha : 0 ≤ a) (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d) :
    -(ramp2 a b c d) = 2 * min (2*a) (max 0 ((a+b+c+d) - 2 * (d))) := by
  unfold ramp2
  by_cases h : a+b+c ≤ d
  ·
    have h0 : 0 ≤ ((a+b+c+d) - 2 * (0)) := by omega
    have h1 : 0 ≤ ((a+b+c+d) - 2 * (a)) := by omega
    have h2 : 0 ≤ ((a+b+c+d) - 2 * (b)) := by omega
    have h3 : 0 ≤ ((a+b+c+d) - 2 * (a + b)) := by omega
    have h4 : 0 ≤ ((a+b+c+d) - 2 * (c)) := by omega
    have h5 : 0 ≤ ((a+b+c+d) - 2 * (a + c)) := by omega
    have h6 : 0 ≤ ((a+b+c+d) - 2 * (b + c)) := by omega
    have h7 : 0 ≤ ((a+b+c+d) - 2 * (a + b + c)) := by omega
    have h8 : ((a+b+c+d) - 2 * (d)) ≤ 0 := by omega
    have h9 : ((a+b+c+d) - 2 * (a + d)) ≤ 0 := by omega
    have h10 : ((a+b+c+d) - 2 * (b + d)) ≤ 0 := by omega
    have h11 : ((a+b+c+d) - 2 * (a + b + d)) ≤ 0 := by omega
    have h12 : ((a+b+c+d) - 2 * (c + d)) ≤ 0 := by omega
    have h13 : ((a+b+c+d) - 2 * (a + c + d)) ≤ 0 := by omega
    have h14 : ((a+b+c+d) - 2 * (b + c + d)) ≤ 0 := by omega
    have h15 : ((a+b+c+d) - 2 * (a + b + c + d)) ≤ 0 := by omega
    simp only [Int.max_eq_right h0, Int.max_eq_right h1, Int.max_eq_right h2, Int.max_eq_right h3, Int.max_eq_right h4, Int.max_eq_right h5, Int.max_eq_right h6, Int.max_eq_right h7, Int.max_eq_left h8, Int.max_eq_left h9, Int.max_eq_left h10, Int.max_eq_left h11, Int.max_eq_left h12, Int.max_eq_left h13, Int.max_eq_left h14, Int.max_eq_left h15]
    omega
  · by_cases k : a+d ≤ b+c
    ·
      have h0 : 0 ≤ ((a+b+c+d) - 2 * (0)) := by omega
      have h1 : 0 ≤ ((a+b+c+d) - 2 * (a)) := by omega
      have h2 : 0 ≤ ((a+b+c+d) - 2 * (b)) := by omega
      have h3 : 0 ≤ ((a+b+c+d) - 2 * (a + b)) := by omega
      have h4 : 0 ≤ ((a+b+c+d) - 2 * (c)) := by omega
      have h5 : 0 ≤ ((a+b+c+d) - 2 * (a + c)) := by omega
      have h6 : ((a+b+c+d) - 2 * (b + c)) ≤ 0 := by omega
      have h7 : ((a+b+c+d) - 2 * (a + b + c)) ≤ 0 := by omega
      have h8 : 0 ≤ ((a+b+c+d) - 2 * (d)) := by omega
      have h9 : 0 ≤ ((a+b+c+d) - 2 * (a + d)) := by omega
      have h10 : ((a+b+c+d) - 2 * (b + d)) ≤ 0 := by omega
      have h11 : ((a+b+c+d) - 2 * (a + b + d)) ≤ 0 := by omega
      have h12 : ((a+b+c+d) - 2 * (c + d)) ≤ 0 := by omega
      have h13 : ((a+b+c+d) - 2 * (a + c + d)) ≤ 0 := by omega
      have h14 : ((a+b+c+d) - 2 * (b + c + d)) ≤ 0 := by omega
      have h15 : ((a+b+c+d) - 2 * (a + b + c + d)) ≤ 0 := by omega
      simp only [Int.max_eq_right h0, Int.max_eq_right h1, Int.max_eq_right h2, Int.max_eq_right h3, Int.max_eq_right h4, Int.max_eq_right h5, Int.max_eq_left h6, Int.max_eq_left h7, Int.max_eq_right h8, Int.max_eq_right h9, Int.max_eq_left h10, Int.max_eq_left h11, Int.max_eq_left h12, Int.max_eq_left h13, Int.max_eq_left h14, Int.max_eq_left h15]
      omega
    ·
      have h0 : 0 ≤ ((a+b+c+d) - 2 * (0)) := by omega
      have h1 : 0 ≤ ((a+b+c+d) - 2 * (a)) := by omega
      have h2 : 0 ≤ ((a+b+c+d) - 2 * (b)) := by omega
      have h3 : 0 ≤ ((a+b+c+d) - 2 * (a + b)) := by omega
      have h4 : 0 ≤ ((a+b+c+d) - 2 * (c)) := by omega
      have h5 : 0 ≤ ((a+b+c+d) - 2 * (a + c)) := by omega
      have h6 : 0 ≤ ((a+b+c+d) - 2 * (b + c)) := by omega
      have h7 : ((a+b+c+d) - 2 * (a + b + c)) ≤ 0 := by omega
      have h8 : 0 ≤ ((a+b+c+d) - 2 * (d)) := by omega
      have h9 : ((a+b+c+d) - 2 * (a + d)) ≤ 0 := by omega
      have h10 : ((a+b+c+d) - 2 * (b + d)) ≤ 0 := by omega
      have h11 : ((a+b+c+d) - 2 * (a + b + d)) ≤ 0 := by omega
      have h12 : ((a+b+c+d) - 2 * (c + d)) ≤ 0 := by omega
      have h13 : ((a+b+c+d) - 2 * (a + c + d)) ≤ 0 := by omega
      have h14 : ((a+b+c+d) - 2 * (b + c + d)) ≤ 0 := by omega
      have h15 : ((a+b+c+d) - 2 * (a + b + c + d)) ≤ 0 := by omega
      simp only [Int.max_eq_right h0, Int.max_eq_right h1, Int.max_eq_right h2, Int.max_eq_right h3, Int.max_eq_right h4, Int.max_eq_right h5, Int.max_eq_right h6, Int.max_eq_left h7, Int.max_eq_right h8, Int.max_eq_left h9, Int.max_eq_left h10, Int.max_eq_left h11, Int.max_eq_left h12, Int.max_eq_left h13, Int.max_eq_left h14, Int.max_eq_left h15]
      omega

#print axioms fourFactor
end DSeven
