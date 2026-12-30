import Std
namespace C3Round2Lattice

/-- Exact integer-cleared dual certificate for the final lattice branch. -/
theorem lattice_dual (a b c m : Int) :
    17 * (b + m) + 3 * (2*m + a - b) + (6*a + 4*(c+m)) =
      9 * (a+b+c+3*m) + 5*(b-c) := by omega

/-- Arbitrarily scaled integer logarithms; the third bound is 3z ≤ 6a+2m. -/
theorem concentrated_box
    (a b c m z X : Int)
    (hvol : a+b+c+3*m ≤ X) (horder : b ≤ c)
    (h1 : z ≤ b+m) (h2 : z ≤ 2*m+a-b) (h3 : 3*z ≤ 6*a+2*m)
    (hz : 9*X ≤ 26*z) :
    11*X ≤ 104*a ∧ 26*a ≤ 3*X ∧
    15*X ≤ 104*b ∧ 13*b ≤ 2*X ∧
    15*X ≤ 104*c ∧ 32*c ≤ 5*X ∧
    26*m ≥ 5*X ∧ 104*m ≤ 21*X := by omega

/-- Width bounds needed for all minors. -/
theorem width_bounds (a b c m X : Int)
    (ha1 : 11*X ≤ 104*a) (ha2 : 26*a ≤ 3*X)
    (hb1 : 15*X ≤ 104*b) (hb2 : 13*b ≤ 2*X)
    (hc1 : 15*X ≤ 104*c) (hc2 : 32*c ≤ 5*X)
    (hm1 : 26*m ≥ 5*X) (hm2 : 104*m ≤ 21*X) :
    3*X ≤ 104*(b-a) ∧ 52*(b-a) ≤ 3*X ∧
    3*X ≤ 104*(c-a) ∧ 52*(c-a) ≤ 3*X ∧
    3*X ≤ 104*(m-b) ∧ 52*(m-b) ≤ 3*X := by omega

/-- Uniform strict power margin in the 2-by-2 minors.
    Three times (a − log_X(r₀² U_i U_j)) ≥ 5X/104. -/
theorem minor_margin (a u v w X : Int)
    (ha : 11*X ≤ 104*a)
    (hu : 104*u ≤ 6*X) (hv : 104*v ≤ 6*X) (hw : 3*X ≤ 104*w) :
    5*X ≤ 104*(a-u-v+2*w) := by omega

theorem exception_exponents :
    69*26 < 9*200 ∧ 3569*26 < 9*10400 ∧ 33*26 < 9*104 ∧
    9*52 > 3*130 := by decide

theorem exponent_order :
    10*26 < 9*29 ∧ 9*23 < 8*26 ∧ 8*20 < 7*23 := by decide

/-- Cross-multiplied rational recurrence and decrease for any k≥0. -/
theorem recurrence_cross (k : Int) :
    4*(7+k)-(20+3*k) = 8+k ∧
    9*(7+k)-2*(20+3*k)=23+3*k := by omega

end C3Round2Lattice
