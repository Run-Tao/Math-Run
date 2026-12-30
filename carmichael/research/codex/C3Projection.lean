import Std

/- Only the integral congruence identities behind C3-Codex-02.
   The divisor bound and the estimates in dyadic boxes are external. -/
namespace C3CodexProjection
set_option maxHeartbeats 1000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> omega))

theorem sum_identity (a b c h t : Int) :
    h*b^2+a + (h*(b*c+a*(b+c))-(t*(b+c)+a)) =
      (b+c)*(h*(a+b)-t) := by poly_int

theorem sum_factor (a b c h t : Int)
    (hf : h*(b*c+a*(b+c))=t*(b+c)+a) :
    h*b^2+a = (b+c)*(h*(a+b)-t) := by
  have hh := sum_identity a b c h t
  rw [hf, Int.sub_self, Int.add_zero] at hh
  exact hh

theorem projection (a b s h z w : Int)
    (ha : s ∣ h*b^2+a) (hw : s ∣ z*h+w) :
    s ∣ b^2*w-a*z := by
  obtain ⟨j,hj⟩ := ha
  obtain ⟨n,hn⟩ := hw
  refine ⟨n*b^2-j*z, ?_⟩
  calc
    _ = (z*h+w)*b^2-(h*b^2+a)*z := by poly_int
    _ = _ := by rw [hj,hn]; poly_int

theorem rational_remainder (a b c h n t z e : Int)
    (hf : h*(b*c+a*(b+c))=t*(b+c)+a)
    (hr : n*(c-b)=h*z+e) :
    b+c ∣ b^2*(n*b+n*b+e)-a*z := by
  apply projection a b (b+c) h z (n*b+n*b+e)
  · exact ⟨_, sum_factor a b c h t hf⟩
  · refine ⟨n, ?_⟩
    calc
      _ = (h*z+e)+n*b+n*b := by poly_int
      _ = _ := by rw [← hr]; poly_int

theorem exceptional_divisor (a b w z x y : Int)
    (bez : x*a+y*b^2=1) (zero : b^2*w-a*z=0) :
    b^2 ∣ z := by
  have he : b^2*w=a*z := by omega
  refine ⟨x*w+y*z, ?_⟩
  calc
    _ = (x*a+y*b^2)*z := by rw [bez, Int.one_mul]
    _ = x*(a*z)+y*b^2*z := by poly_int
    _ = _ := by rw [← he]; poly_int

theorem fixed_abk (a b c m k : Int)
    (hf : m*(a*b+b*c+c*a)+a+b+c=a*b*c*k) :
    (a*b+(a+b)*c)*(a*b*k-(a+b)*m-1) =
    k*a^2*b^2 + a^2 + a*b + b^2 := by
  calc
    _ = k*a^2*b^2 + a^2 + a*b + b^2 +
        (a+b)*(a*b*c*k-(m*(a*b+b*c+c*a)+a+b+c)) := by poly_int
    _ = _ := by rw [hf, Int.sub_self, Int.mul_zero, Int.add_zero]

#print axioms rational_remainder
#print axioms exceptional_divisor
#print axioms fixed_abk
end C3CodexProjection
