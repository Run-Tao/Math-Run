import Std

/- Integer identities for C3-Codex-05. No asymptotic estimate is formalized. -/
namespace C3GlobalGraph
set_option maxHeartbeats 1000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))

theorem edge_difference (a b c k m : Int) :
    (k*b*c - m*(b+c) - 1) - (k*a*b - m*(a+b) - 1) =
    (k*b-m)*(c-a) := by poly_int

theorem common_edge_gap (G a c h x y : Int)
    (bez : x*G+y*h=1) (hd : G ∣ h*(c-a)) : G ∣ c-a := by
  obtain ⟨z,hz⟩ := hd
  refine ⟨x*(c-a)+y*z, ?_⟩
  calc
    c-a = (x*G+y*h)*(c-a) := by rw [bez, Int.one_mul]
    _ = G*(x*(c-a)) + y*(h*(c-a)) := by poly_int
    _ = _ := by rw [hz]; poly_int

theorem graph_numerator (a b c t : Int) :
    (a+b)*(t*(b+c)+a)-t*(b*c+a*(b+c)) = t*b^2+a*b+a^2 := by poly_int

theorem quotient_relations (a b c t h u G l : Int) (hc : c = a+l*G) :
    u*G*(2*a+l*G)-t*(b-a)-a-a^2*h +
    (c+a)*(h*(a+b)-t-G*u) = h*(b*c+a*(b+c))-(t*(b+c)+a) := by
  rw [hc]
  poly_int

theorem conic_elimination (t h x y z : Int)
    (bez : x*h+y*t=1) (hd : h ∣ z*t) : h ∣ z := by
  obtain ⟨w,hw⟩ := hd
  refine ⟨x*z+y*w, ?_⟩
  calc
    z = (x*h+y*t)*z := by rw [bez, Int.one_mul]
    _ = h*(x*z) + y*(z*t) := by poly_int
    _ = _ := by rw [hw]; poly_int

theorem pole_factorization (a b c h p : Int) :
    (h*b-p)*(h*c-p) - (p^2+a*h) = h*(h*b*c-p*(b+c)-a) := by poly_int

theorem layer_budget (i step target : Int) :
    2*i*step+(target-i*step)+(target-(i-1)*step) = 2*target+step := by
  poly_int

theorem margin_identity (j d : Int) :
    1200000*(566819*d*(16*d-j)-300000*(5*d-j)*(6*d+j)) =
    (600000*j-266819*d)^2+11732421239*d^2 := by poly_int

theorem positive_margin (j d : Int) (hd : 0 < d) :
    300000*(5*d-j)*(6*d+j) < 566819*d*(16*d-j) := by
  have hp : 0 < d^2 := by
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
    exact Int.mul_pos hd hd
  have hn : 0 ≤ (600000*j-266819*d)^2 := by
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
    by_cases hx : 0 ≤ 600000*j-266819*d
    · exact Int.mul_nonneg hx hx
    · have hneg : 0 ≤ -(600000*j-266819*d) := by omega
      have hh := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hh
      exact hh
  have h := margin_identity j d
  omega

#print axioms common_edge_gap
#print axioms quotient_relations
#print axioms conic_elimination
#print axioms positive_margin
end C3GlobalGraph
