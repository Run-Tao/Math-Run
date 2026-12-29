import Std

/-! Algebraic factor and scale checks for the local conductor kernel.
    These statements do not formalize the Gauss formula or analytic estimates. -/
namespace LocalKernelScale

theorem common_factor_gcd (h u m g : Nat)
    (hu : u*m ≤ h) (hg : m ≤ g) : u*m*m ≤ h*g := by
  exact Nat.mul_le_mul hu hg

-- With F^2=u*m^2, and product conductor t=ab*u,
-- the inequality is F^2*t ≤ (h*ab)^2.
theorem product_conductor (h u m ab : Nat)
    (hu : u*m ≤ h) (hab : 1 ≤ ab) :
    (u*m*m)*(ab*u) ≤ (h*ab)^2 := by
  have hmul : (u*m)*(u*m) ≤ h*h := Nat.mul_le_mul hu hu
  have h_ab : ab ≤ ab*ab := by
    simpa using Nat.mul_le_mul_left ab hab
  calc
    (u*m*m)*(ab*u) = ab*((u*m)*(u*m)) := by ac_rfl
    _ ≤ ab*(h*h) := Nat.mul_le_mul_left ab hmul
    _ ≤ (ab*ab)*(h*h) := Nat.mul_le_mul_right (h*h) h_ab
    _ = (h*ab)^2 := by rw [Nat.pow_succ, Nat.pow_one]; ac_rfl

theorem local_prime_power_weight (p e f : Nat) (hf : f ≤ e) :
    p^f * p^(e-f) = p^e := by
  have h : f+(e-f)=e := by omega
  rw [← Nat.pow_add, h]

theorem high_factor_forces_target_gcd (F2 h g Q L2 : Nat)
    (hf : F2 ≤ h*g) (hh : h ≤ 2*Q) (hb : L2 < F2) :
    L2 < (2*Q)*g := by
  exact Nat.lt_of_lt_of_le hb (Nat.le_trans hf (Nat.mul_le_mul_right g hh))

theorem high_factor_forces_small_product (F2 t Q L2 : Nat)
    (ht : 0 < t) (hf : F2*t ≤ (2*Q)^2) (hb : L2 < F2) :
    L2*t < (2*Q)^2 := by
  exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right hb ht) hf

#print axioms common_factor_gcd
#print axioms product_conductor
#print axioms local_prime_power_weight
#print axioms high_factor_forces_target_gcd
#print axioms high_factor_forces_small_product
end LocalKernelScale
