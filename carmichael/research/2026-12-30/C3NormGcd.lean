/- C3-95/C3-96: exact integer identities and exponent comparisons only.
   No divisor-count asymptotics, lattice estimates, root-class counting,
   Carmichael reduction, or global theorem are formalized here. -/
import Std

namespace C3NormGcd

theorem coprime_product_sqdiff (u v : Nat) (h : u ≤ v)
    (hc : Nat.gcd u v = 1) :
    Nat.gcd (u*v) ((v-u)^2) = 1 := by
  have h1 : Nat.gcd u (v-u)=1 := (Nat.gcd_sub_self_right h).trans hc
  have h2 : Nat.gcd v (v-u)=1 := (Nat.gcd_self_sub_right h).trans
    ((Nat.gcd_comm v u).trans hc)
  have h3 : Nat.gcd (v-u) (u*v)=1 := by
    rw [Nat.gcd_mul_right_right_of_gcd_eq_one ((Nat.gcd_comm _ _).trans h1)]
    exact (Nat.gcd_comm _ _).trans h2
  exact Nat.gcd_pow_right_of_gcd_eq_one ((Nat.gcd_comm _ _).trans h3)

theorem scaled_edge_gap_gcd (g u v : Nat)
    (h : u ≤ v) (hc : Nat.gcd u v=1) :
    Nat.gcd ((g*u)*(g*v)) ((g*v-g*u)^2) = g^2 := by
  have hprod : (g*u)*(g*v)=g^2*(u*v) := by
    simp only [Nat.pow_two]
    ac_rfl
  rw [hprod, ← Nat.mul_sub_left_distrib, Nat.mul_pow, Nat.gcd_mul_left,
      coprime_product_sqdiff u v h hc, Nat.mul_one]

theorem physical_gap_gcd (g u v h d : Nat)
    (hv : u ≤ v) (hc : Nat.gcd u v=1)
    (hh : Nat.gcd ((g*u)*(g*v)) h=1)
    (hd : g*v-g*u = h*d) :
    Nat.gcd ((g*u)*(g*v)) (d^2)=g^2 := by
  have hsq : Nat.gcd ((g*u)*(g*v)) (h^2)=1 :=
    Nat.gcd_pow_right_of_gcd_eq_one hh
  have H := scaled_edge_gap_gcd g u v hv hc
  rw [hd, Nat.mul_pow, Nat.gcd_mul_right_right_of_gcd_eq_one hsq] at H
  exact H

theorem coprime_product_sqsum (u v : Nat) (hc : Nat.gcd u v=1) :
    Nat.gcd (u*v) ((u+v)^2)=1 := by
  have h1 : Nat.gcd u (u+v)=1 := (Nat.gcd_self_add_right u v).trans hc
  have h2 : Nat.gcd v (u+v)=1 := (Nat.gcd_add_self_right v u).trans
    ((Nat.gcd_comm v u).trans hc)
  have h3 : Nat.gcd (u+v) (u*v)=1 := by
    rw [Nat.gcd_mul_right_right_of_gcd_eq_one ((Nat.gcd_comm _ _).trans h1)]
    exact (Nat.gcd_comm _ _).trans h2
  exact Nat.gcd_pow_right_of_gcd_eq_one ((Nat.gcd_comm _ _).trans h3)

theorem scaled_edge_sum_gcd (g u v : Nat) (hc : Nat.gcd u v=1) :
    Nat.gcd ((g*u)*(g*v)) ((g*u+g*v)^2)=g^2 := by
  have hprod : (g*u)*(g*v)=g^2*(u*v) := by
    simp only [Nat.pow_two]
    ac_rfl
  rw [hprod, ← Nat.mul_add, Nat.mul_pow, Nat.gcd_mul_left,
      coprime_product_sqsum u v hc, Nat.mul_one]

theorem common_linear_divisor_determinant
  (r b c l1 m1 l2 m2 : Int)
  (hbc : Nat.gcd b.natAbs c.natAbs = 1)
  (hr1 : r ∣ l1*b+m1*c) (hr2 : r ∣ l2*b+m2*c) :
  r ∣ l1*m2-l2*m1 := by
  have h1 : r ∣ (l1*m2-l2*m1)*b := by
    have H := Int.dvd_sub
      (Int.dvd_trans hr1 (Int.dvd_mul_right _ m2))
      (Int.dvd_trans hr2 (Int.dvd_mul_right _ m1))
    have E : (l1*b+m1*c)*m2-(l2*b+m2*c)*m1 = (l1*m2-l2*m1)*b := by
      simp only [Int.add_mul, Int.sub_mul]
      simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
      omega
    exact E ▸ H
  have h2 : r ∣ (l1*m2-l2*m1)*c := by
    have H := Int.dvd_sub
      (Int.dvd_trans hr2 (Int.dvd_mul_right _ l1))
      (Int.dvd_trans hr1 (Int.dvd_mul_right _ l2))
    have E : (l2*b+m2*c)*l1-(l1*b+m1*c)*l2 = (l1*m2-l2*m1)*c := by
      simp only [Int.add_mul, Int.sub_mul]
      simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
      omega
    exact E ▸ H
  have u := Int.natAbs_dvd_natAbs.mpr h1
  have v := Int.natAbs_dvd_natAbs.mpr h2
  rw [Int.natAbs_mul] at u v
  have H := Nat.dvd_gcd u v
  rw [Nat.gcd_mul_left, hbc, Nat.mul_one] at H
  exact Int.natAbs_dvd_natAbs.mp H
theorem common_gap_linear_divisor
  (r b c l m : Int) (hbc : Nat.gcd b.natAbs c.natAbs = 1)
  (hr1 : r ∣ l*b+m*c) (hr2 : r ∣ c-b) :
  r ∣ l+m := by
  have h' : r ∣ (-1)*b+1*c := by
    simpa [Int.sub_eq_add_neg, Int.add_comm] using hr2
  simpa using common_linear_divisor_determinant r b c l m (-1) 1 hbc hr1 h'
/- The following are exact exponent comparisons in an arbitrary integer
   scaling: t>0 is one unit of log_T, not a variable tending to infinity. -/

theorem fixed_primal_pruning_exponents
    (t w delta : Int) (hd : delta>0)
    (hw : 3*t+delta≤w) (hcap : w≤10*t) :
    min (2*t) delta > 0 ∧ w ≤ 12*t-min (2*t) delta ∧
    10*t ≤ 12*t-min (2*t) delta ∧
    15*t-w≤12*t-min (2*t) delta := by omega

theorem growing_primal_form_exponents
    (t theta r delta : Int)
    (hθ' : theta<t) (hr : 3*t+3*theta+delta≤r) :
    10*t+2*theta < 12*t ∧
    15*t+3*theta-r ≤ 12*t-delta := by omega

theorem growing_dual_form_exponents
    (t theta r delta : Int)
    (ht : t>0) (hθ' : 3*theta<t) (hr : 3*t+2*theta+delta≤r) :
    10*t+2*theta < 12*t ∧
    11*t+3*theta < 12*t ∧
    15*t+2*theta-r ≤ 12*t-delta := by omega

theorem mixed_lcm_pruning_exponents
    (t w delta delta0 : Int)
    (ht : t>0) (hcap : delta+delta0<t)
    (hw : 3*t+delta≤w) (hW : w≤6*t+delta+delta0) :
    10*t < 12*t ∧ 5*t+w < 12*t ∧ 15*t-w ≤ 12*t-delta := by omega

theorem affine_line_divisor (a h q s u v J : Int)
  (ha : a ∣ h*q-s) (hJ : J=u*h-v*a) :
  a ∣ q*J-u*s := by
  have h1 : a ∣ (h*q-s)*u := Int.dvd_trans ha (Int.dvd_mul_right _ u)
  have h2 : a ∣ (q*v)*a := Int.dvd_mul_left _ _
  have H := Int.dvd_sub h1 h2
  have E : (h*q-s)*u-(q*v)*a = q*J-u*s := by
    rw [hJ]
    simp only [Int.sub_mul, Int.mul_sub]
    simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    omega
  exact E ▸ H

theorem affine_line_divisor_nonzero (q s u J : Int)
  (hqs : Nat.gcd q.natAbs s.natAbs=1)
  (hu : 0<u.natAbs) (hq : u.natAbs<q.natAbs) :
  q*J-u*s ≠ 0 := by
  intro hf
  have E : u*s=q*J := by omega
  have H : q ∣ u*s := by rw [E]; exact Int.dvd_mul_right _ _
  have H1 := Int.natAbs_dvd_natAbs.mpr H
  rw [Int.natAbs_mul] at H1
  have H2 : q.natAbs ∣ u.natAbs*q.natAbs := Nat.dvd_mul_left _ _
  have H3 := Nat.dvd_gcd H2 H1
  rw [Nat.gcd_mul_left, hqs, Nat.mul_one] at H3
  have hle := Nat.le_of_dvd hu H3
  omega

#print axioms affine_line_divisor
#print axioms affine_line_divisor_nonzero
#print axioms common_linear_divisor_determinant
#print axioms physical_gap_gcd
#print axioms scaled_edge_sum_gcd
end C3NormGcd
