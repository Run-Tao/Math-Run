import Std
namespace GeometryCore

/-- Exact anchor triangle inversion, before divide by two. -/
theorem triangle_linear (x a b : Int) :
    (x+a)+(x+b)-(a+b) = 2*x := by omega

/-- The square-sum identity for one leaf and its two anchors (integer version). -/
theorem triangle_square (x a b : Int) :
    (x+a)*(x+a)+(x+b)*(x+b)+(a+b)*(a+b) =
    x*x+a*a+b*b+(x+a+b)*(x+a+b) := by
  simp only [Int.add_mul, Int.mul_add]
  omega

theorem triangle_lower (x a b : Int) :
    x*x+a*a+b*b ≤ (x+a)*(x+a)+(x+b)*(x+b)+(a+b)*(a+b) := by
  rw [triangle_square]
  have h : 0 ≤ (x+a+b)*(x+a+b) := by
    by_cases h0 : 0 ≤ x+a+b
    · exact Int.mul_nonneg h0 h0
    · have h1 : x+a+b ≤ 0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos h1 h1
  omega

/-- Realification of one complex symmetric bilinear mode has opposite signs under iz. -/
def qform (a b x y : Int) : Int := a*(x*x-y*y)-2*b*x*y
theorem complex_structure_flip (a b x y : Int) :
    qform a b (-y) x = -qform a b x y := by
  unfold qform
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.mul_sub]
  have h : 2*b*y*x=2*b*x*y := by ac_rfl
  omega

theorem int_square_nonnegative (w : Int) : 0 ≤ w*w := by
  by_cases h : 0 ≤ w
  · exact Int.mul_nonneg h h
  · have h1 : w ≤ 0 := by omega
    exact Int.mul_nonneg_of_nonpos_of_nonpos h1 h1

theorem zero_coordinate_face_distance (g h x y : Int)
    (hz : x*y=0) : min (g*g) (h*h) ≤ (x-g)*(x-g)+(y-h)*(y-h) := by
  rcases Int.mul_eq_zero.mp hz with hx | hy
  · rw [hx,Int.zero_sub,Int.neg_mul_neg]
    have hm := Int.min_le_left (g*g) (h*h)
    have hh := int_square_nonnegative (y-h)
    omega
  · rw [hy,Int.zero_sub,Int.neg_mul_neg]
    have hm := Int.min_le_right (g*g) (h*h)
    have hh := int_square_nonnegative (x-g)
    omega

#print axioms triangle_linear
#print axioms triangle_square
#print axioms triangle_lower
#print axioms complex_structure_flip
#print axioms int_square_nonnegative
#print axioms zero_coordinate_face_distance
end GeometryCore
