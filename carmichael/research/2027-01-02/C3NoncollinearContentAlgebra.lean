/-! Lean 4.19.0. This checks the algebraic divisibility implication in C3-445; it does not formalize its construction from actual triples or asymptotic counts. Checked via lean --stdin: exit 0. #print axioms lists propext and Quot.sound (standard Lean axioms), no sorryAx. -/
import Lean

theorem content_sq_dvd_area_cube (D E a K : Int)
    (h1 : D ∣ E * a) (h2 : D ∣ E + (a*a)*K) :
    D * D ∣ E * E * E := by
  rcases h1 with ⟨u, hu⟩
  rcases h2 with ⟨v, hv⟩
  have hE2 : E * E = D * (E * v - u * a * K) := by
    calc
      E * E = E * (E + (a*a)*K) - (E*a)*a*K := by
        simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
        omega
      _ = E * (D * v) - (D * u) * a * K := by rw [hv, hu]
      _ = D * (E * v - u * a * K) := by
        simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  refine ⟨(E*v-u*a*K)*v-u*u*K, ?_⟩
  calc
    E * E * E = (E*E)*(E+(a*a)*K)-(E*a)*(E*a)*K := by
      simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
      omega
    _ = (D*(E*v-u*a*K))*(D*v)-(D*u)*(D*u)*K := by rw [hE2,hv,hu]
    _ = D*D*((E*v-u*a*K)*v-u*u*K) := by
      simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
#print axioms content_sq_dvd_area_cube
