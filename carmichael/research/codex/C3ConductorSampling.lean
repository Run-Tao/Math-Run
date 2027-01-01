import Std

/- Auxiliary inequalities for Codex 13. The analytic estimates are in the note. -/
namespace C3ConductorSampling

theorem mixed_normalization (f k ku kv : Nat) (hu : k ≤ ku) (hv : k ≤ kv) :
    f*(k*(k*k)) ≤ (f*k)*(ku*kv) := by
  rw [← Nat.mul_assoc f k]
  exact Nat.mul_le_mul_left _ (Nat.mul_le_mul hu hv)

theorem quadratic_step (D Y : Nat) (h : D*D ≤ Y*Y+D*Y) : D ≤ 2*Y := by
  by_cases hdy : D ≤ 2*Y
  · exact hdy
  · have h₁ := Nat.mul_le_mul_right Y (show Y ≤ D by omega)
    have h₂ := Nat.mul_lt_mul_of_pos_right (Nat.lt_of_not_ge hdy) (show 0 < D by omega)
    rw [Nat.mul_assoc, Nat.mul_comm Y D] at h₂
    omega

-- Scaled logarithms below. Q is the interval scale and L represents L0.
theorem low_conductor (q L lam t H f u : Int)
    (hf : 2*f ≤ t+lam+H) (hu : u ≤ f) :
    q+L-lam+2*u-2*t ≤ q+L+H-t := by omega

theorem fourth_budget (q j H t k ku u : Int) (h : k ≤ ku) (ht : u+ku=t) :
    q+2*H+3*k+2*j-2*ku+u ≤ q+2*H+2*j+t := by omega

theorem sample_cost (q L H lam : Int) :
    (q+2*lam)+(q+2*H+2*L-2*lam) = 2*(q+L+H) := by omega

theorem gcd_cost (L H lam G k ku Y : Int) (h : k ≤ ku)
    (hg : 2*G = max 0 (L-H-2*k)) (hy : 2*Y=L+H-2*lam) :
    L-lam-G-ku ≤ Y := by omega

theorem short_denominator (b H k d1 d2 : Int)
    (h₁ : 4*d1 ≤ 2*b+2*H+3*k) (h₂ : 4*d2 ≤ 2*b+2*H+3*k) :
    2*(d1+d2) ≤ 2*b+2*H+3*k := by omega

#print axioms mixed_normalization
#print axioms quadratic_step
#print axioms low_conductor
#print axioms fourth_budget
#print axioms sample_cost
#print axioms gcd_cost
#print axioms short_denominator
end C3ConductorSampling
