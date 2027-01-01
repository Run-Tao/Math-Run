import Std

/- Integer identities in C3-Codex-01. This file does not formalize
   real roots, divisor bounds, the energy asymptotic or the global theorem. -/
namespace C3CodexAffine
set_option maxHeartbeats 1500000

local macro "poly_int" : tactic => `(tactic|
  (simp only [show (16:Int) = 12+4 by decide, show (12:Int) = 4+4+4 by decide,
    show (4:Int) = 1+1+1+1 by decide, Int.sub_eq_add_neg, Int.mul_add, Int.add_mul,
    Int.pow_succ, Int.pow_zero, Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> omega))

theorem fixed_sum_identity (s a k q : Int) :
    k*q^2 + s^2 - q =
    s*((1+k*a^2)*s + a) + (k*(q-a*s)-1)*(q+a*s) := by
  poly_int

theorem fixed_sum_divides (s a k q h : Int)
    (heq : (1+k*a^2)*s + a = h*(q+a*s)) :
    q+a*s ∣ k*q^2 + s^2 - q := by
  rw [fixed_sum_identity, heq]
  exact ⟨s*h + (k*(q-a*s)-1), by poly_int⟩

theorem separated_identity (s a k D : Int) :
    16*s*((1+k*a^2)*s+a) - (k*(D-s^2)^2+12*s^2+4*D)
    = (s^2+4*a*s-D)*(k*(4*a*s+D-s^2)+4) := by
  poly_int

theorem eliminate_plane (s a h k u v w l D : Int) :
    h*(v*s^2+(4*a*v+4*a^2*u)*s-v*D) -
      4*((a^2*l+v)*s-a^2*w*s^2+a*v) =
    v*(h*(s^2+4*a*s-D)-4*((1+k*a^2)*s+a)) +
      4*a^2*s*(u*h+v*k+w*s-l) := by
  poly_int

theorem plane_equation (s a h k u v w l D : Int)
    (hc : h*(s^2+4*a*s-D) = 4*((1+k*a^2)*s+a))
    (hp : u*h+v*k+w*s = l) :
    h*(v*s^2+(4*a*v+4*a^2*u)*s-v*D) =
      4*((a^2*l+v)*s-a^2*w*s^2+a*v) := by
  have eq := eliminate_plane s a h k u v w l D
  rw [hc, hp] at eq
  simp only [Int.sub_self, Int.mul_zero, Int.add_zero] at eq
  omega

theorem carry_identity (a h s D t : Int) :
    h*D+4*a + (h*(s^2+4*a*s-D)-4*(t*s+a)) =
      s*(h*(s+4*a)-4*t) := by
  poly_int

theorem carry_divides (a h s D t : Int)
    (heq : h*(s^2+4*a*s-D) = 4*(t*s+a)) :
    s ∣ h*D+4*a := by
  have eq := carry_identity a h s D t
  rw [heq, Int.sub_self, Int.add_zero] at eq
  exact ⟨_,eq⟩

theorem zero_v_divides (a h s D t u w l : Int)
    (heq : h*(s^2+4*a*s-D) = 4*(t*s+a))
    (hp : u*h+w*s=l) :
    s ∣ l*D+4*a*u := by
  obtain ⟨j,hj⟩ := carry_divides a h s D t heq
  refine ⟨u*j + w*D, ?_⟩
  calc
    _ = u*(h*D+4*a) + w*s*D := by rw [← hp]; poly_int
    _ = _ := by rw [hj]; poly_int

theorem degenerate_slope (a h s D u w l j : Int)
    (hp : u*h+w*s=l) (hz : l*D+4*a*u=0) (hj : h*D+4*a=s*j) :
    s*(u*j+w*D)=0 := by
  calc
    _ = u*(s*j)+w*s*D := by poly_int
    _ = l*D+4*a*u := by rw [← hj, ← hp]; poly_int
    _ = 0 := hz

#print axioms fixed_sum_divides
#print axioms separated_identity
#print axioms plane_equation
#print axioms zero_v_divides
#print axioms degenerate_slope
end C3CodexAffine
