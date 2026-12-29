import Mathlib
open scoped BigOperators

namespace MultiplicativeGeometry

theorem triangle_reconstruct (x a b : ℝ) :
    ((x+a)+(x+b)-(a+b))/2=x := by ring

theorem triangle_sos (x a b : ℝ) :
    (x+a)^2+(x+b)^2+(a+b)^2 =
      x^2+a^2+b^2+(x+a+b)^2 := by ring

theorem weighted_leaf {ι : Type} [Fintype ι] (x : ι → ℝ) (a b : ℝ) :
    (∑ i, (x i)^2) ≤
      ∑ i, ((x i+a)^2+(x i+b)^2+(a+b)^2) := by
  apply Finset.sum_le_sum
  intro i _
  nlinarith [triangle_sos (x i) a b, sq_nonneg a, sq_nonneg b, sq_nonneg (x i+a+b)]

theorem zero_pair_distance_lower (g h x y : ℝ) (hz : x*y=0) :
    min (g^2) (h^2) ≤ (x-g)^2+(y-h)^2 := by
  rcases mul_eq_zero.mp hz with h0 | h0
  · rw [h0]
    nlinarith [min_le_left (g^2) (h^2), sq_nonneg (y-h)]
  · rw [h0]
    nlinarith [min_le_right (g^2) (h^2), sq_nonneg (x-g)]

#print axioms triangle_reconstruct
#print axioms triangle_sos
#print axioms weighted_leaf
#print axioms zero_pair_distance_lower
end MultiplicativeGeometry

