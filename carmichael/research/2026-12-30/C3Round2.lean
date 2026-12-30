import Std
namespace C3Round2

/-- Gcd of D and an arbitrary finite list of numerator differences. -/
def periodGcd (D : Nat) : List Nat → Nat
  | [] => D
  | h :: t => Nat.gcd h (periodGcd D t)

theorem periodGcd_dvd_base (D : Nat) (s : List Nat) : periodGcd D s ∣ D := by
  induction s with
  | nil => exact Nat.dvd_refl D
  | cons h t ih => exact Nat.dvd_trans (Nat.gcd_dvd_right h _) ih

theorem periodGcd_mul_iff (D z : Nat) (s : List Nat) :
    D ∣ periodGcd D s * z ↔ ∀ n ∈ s, D ∣ n * z := by
  induction s with
  | nil => simp [periodGcd, Nat.dvd_mul_right]
  | cons h t ih => 
    simp only [periodGcd, ← Nat.gcd_mul_right, Nat.dvd_gcd_iff, List.mem_cons, ih]
    constructor
    · intro ⟨hh,ht⟩ n hn
      rcases hn with rfl | hn
      · exact hh
      · exact ht n hn
    · intro ha
      exact ⟨ha h (Or.inl rfl), fun n hn => ha n (Or.inr hn)⟩

/-- Exact common period of the rational numbers n/D, n in an arbitrary finite list.
    For the reciprocal-difference lattice use n = |D/a_i - D/a_1|. -/
theorem exact_period (D z : Nat) (hD : 0 < D) (s : List Nat) :
    (∀ n ∈ s, D ∣ n * z) ↔ D / periodGcd D s ∣ z := by
  let g := periodGcd D s
  have hg : g ∣ D := periodGcd_dvd_base D s
  have hp : 0 < g := Nat.pos_of_dvd_of_pos hg hD
  have hf : g * (D / g) = D := Nat.mul_div_cancel' hg
  rw [← periodGcd_mul_iff]
  change (D ∣ g * z) ↔ D / g ∣ z
  constructor
  · intro h
    exact Nat.dvd_of_mul_dvd_mul_left hp (hf.symm ▸ h)
  · intro h
    simpa only [hf] using Nat.mul_dvd_mul_left g h

theorem dual5a (a b c m : Int) :
    (b+m) + (2*m+a-b) + (b+c) = a+b+c+3*m := by omega

theorem dual5b (a b c m : Int) :
    18*(b+m) + 2*(2*m+a-b) + (6*a+2*m) =
    8*(a+b+c+3*m) + 8*(b-c) := by omega

theorem dual5c (a b c m : Int) :
    17*(b+m) + 3*(2*m+a-b) + (6*a+4*m+2*(b+c)) =
    9*(a+b+c+3*m) + 7*(b-c) := by omega

theorem exponent_order : 9*23 < 8*26 ∧ 8*20 < 7*23 := by decide

theorem omitted_modulus_example :
    (18*29 : Nat) ∣ 1566 ∧ ¬ (5*18*29 : Nat) ∣ 1566 := by decide


/-- Equal positive-denominator fractions have precisely the same integral periods. -/
theorem integral_period_congr (P Q r s z : Nat)
    (hP : 0 < P) (hQ : 0 < Q) (he : P*s = Q*r) :
    (P ∣ r*z) ↔ Q ∣ s*z := by
  constructor
  · rintro ⟨k,hk⟩
    refine ⟨k, Nat.eq_of_mul_eq_mul_left hP ?_⟩
    calc
      P*(s*z) = (P*s)*z := by ac_rfl
      _ = Q*(r*z) := by rw [he]; ac_rfl
      _ = P*(Q*k) := by rw [hk]; ac_rfl
  · rintro ⟨k,hk⟩
    refine ⟨k, Nat.eq_of_mul_eq_mul_left hQ ?_⟩
    calc
      Q*(r*z) = (Q*r)*z := by ac_rfl
      _ = P*(s*z) := by rw [← he]; ac_rfl
      _ = Q*(P*k) := by rw [hk]; ac_rfl

/-- A difference of reciprocals written using a common multiple D.
    Use a≤b so the numerator b-a gives the absolute difference. -/
theorem reciprocal_period (a b D x y z : Nat) (ha : 0 < a) (hb : 0 < b)
    (hD : 0 < D) (hx : a*x = D) (hy : b*y = D) :
    (a*b ∣ (b-a)*z) ↔ D ∣ (x-y)*z := by
  apply integral_period_congr (a*b) D (b-a) (x-y) z
          (Nat.mul_pos ha hb) hD
  calc
    (a*b)*(x-y) = b*(a*x) - a*(b*y) := by
      rw [Nat.mul_sub]; congr 1 <;> ac_rfl
    _ = D*(b-a) := by rw [hx,hy,Nat.mul_sub]; congr 1 <;> ac_rfl

/-- Multiplying the coefficient in a congruence by a unit preserves its annihilator. -/
theorem unit_period (P q t r z : Nat) (hq : Nat.gcd P q = 1)
    (ht : (t*q) % P = r % P) : (P ∣ t*z) ↔ P ∣ r*z := by
  have hgc : Nat.gcd P t = Nat.gcd P r := by
    calc
      Nat.gcd P t = Nat.gcd P (t*q) := (Nat.gcd_mul_left_right_of_gcd_eq_one hq).symm
      _ = Nat.gcd ((t*q) % P) P := Nat.gcd_rec P _
      _ = Nat.gcd P r := by rw [ht, ← Nat.gcd_rec]
  rw [← Nat.dvd_gcd_mul_iff_dvd_mul, hgc, Nat.dvd_gcd_mul_iff_dvd_mul]

theorem reciprocal_unit_period (a b D x y q t z : Nat) (ha : 0 < a)
    (hb : 0 < b) (hD : 0 < D) (hx : a*x = D) (hy : b*y = D)
    (hq : Nat.gcd (a*b) q = 1) (ht : (t*q)%(a*b) = (b-a)%(a*b)) :
    (a*b ∣ t*z) ↔ D ∣ (x-y)*z :=
  (unit_period _ _ _ _ _ hq ht).trans (reciprocal_period _ _ _ _ _ _ ha hb hD hx hy)


def gcd3 (x y z : Nat) := Nat.gcd (Nat.gcd x y) z

theorem dvd_gcd3 {t x y z : Nat} : t ∣ gcd3 x y z ↔ (t ∣ x ∧ t ∣ y) ∧ t ∣ z := by
  simp only [gcd3,Nat.dvd_gcd_iff]

theorem gcd3_divs (x y z : Nat) :
    (gcd3 x y z ∣ x ∧ gcd3 x y z ∣ y) ∧ gcd3 x y z ∣ z :=
  dvd_gcd3.mp (Nat.dvd_refl _)

theorem gcd3_scale (d x y z : Nat) : gcd3 (d*x) (d*y) (d*z) = d * gcd3 x y z := by
  simp only [gcd3,Nat.gcd_mul_left]

theorem primitive_normalize {d x y z : Nat} (hd : 0 < d)
    (h : gcd3 (d*x) (d*y) (d*z) = d) : gcd3 x y z = 1 := by
  apply Nat.eq_of_mul_eq_mul_left hd
  rw [Nat.mul_one, ← gcd3_scale, h]

theorem primitive_cofactors {a b c x y z D : Nat} (hD : 0 < D)
    (h1 : a*x=D) (h2 : b*y=D) (h3 : c*z=D)
    (hl : Nat.lcm (Nat.lcm a b) c = D) : gcd3 x y z = 1 := by
  let k := gcd3 x y z
  obtain ⟨⟨hkx,hky⟩,hkz⟩ := gcd3_divs x y z
  have divs (m v : Nat) (h : m*v=D) (hk : k ∣ v) : m ∣ D/k := by
    rw [← h, Nat.mul_div_assoc m hk]
    exact Nat.dvd_mul_right .. 
  have hv : Nat.lcm (Nat.lcm a b) c ∣ D/k := Nat.lcm_dvd (Nat.lcm_dvd (divs a x h1 hkx) (divs b y h2 hky)) (divs c z h3 hkz)
  rw [hl] at hv
  have hkD : k ∣ D := h1 ▸ Nat.dvd_mul_left_of_dvd hkx a
  have hkpos : 0 < k := Nat.pos_of_dvd_of_pos hkD hD
  have hpos : 0 < D/k := Nat.div_pos (Nat.le_of_dvd hD hkD) hkpos
  have hle : D ≤ D/k := Nat.le_of_dvd hpos hv
  change k=1
  by_cases hne : k=1
  · exact hne
  · have : 1 < k := by omega
    have := Nat.div_lt_self hD this
    omega

theorem unit_cancel {t a z : Nat} (h : Nat.gcd t a = 1) (hz : t ∣ a*z) : t ∣ z := by
  simpa [h] using Nat.dvd_gcd_mul_iff_dvd_mul.mpr hz

theorem equal_cofactor_transfer {u v x y t : Nat} (h : u*x=v*y)
    (hu : Nat.gcd t u = 1) (ht : t ∣ v-u) : t ∣ x-y := by
  apply unit_cancel hu
  have ht' : t ∣ (v-u)*y := Nat.dvd_mul_right_of_dvd ht y
  simpa only [Nat.mul_sub,Nat.sub_mul,h] using ht'

theorem gcd_diff_of_unit_primitive_up {t u v w : Nat}
    (huv : u ≤ v) (huw : u ≤ w) (h : gcd3 u v w = 1)
    (htv : t ∣ v-u) (htw : t ∣ w-u) : Nat.gcd t u = 1 := by
  apply Nat.gcd_eq_one_iff.mpr
  intro k hkt hku
  have hkv := (Nat.dvd_sub_iff_left huv hku).mp (Nat.dvd_trans hkt htv)
  have hkw := (Nat.dvd_sub_iff_left huw hku).mp (Nat.dvd_trans hkt htw)
  exact Nat.eq_one_of_dvd_one (h ▸ dvd_gcd3.mpr ⟨⟨hku,hkv⟩,hkw⟩)

theorem gcd_diff_of_unit_primitive_down {t x y z : Nat}
    (hyx : y ≤ x) (hzx : z ≤ x) (h : gcd3 x y z = 1)
    (hty : t ∣ x-y) (htz : t ∣ x-z) : Nat.gcd t x = 1 := by
  apply Nat.gcd_eq_one_iff.mpr
  intro k hkt hkx
  have hky := (Nat.dvd_sub_iff_right hyx hkx).mp (Nat.dvd_trans hkt hty)
  have hkz := (Nat.dvd_sub_iff_right hzx hkx).mp (Nat.dvd_trans hkt htz)
  exact Nat.eq_one_of_dvd_one (h ▸ dvd_gcd3.mpr ⟨⟨hkx,hky⟩,hkz⟩)

theorem gcd_eq_of_dvd_diff {t x y : Nat} (hyx : y ≤ x) (ht : t ∣ x-y) :
    Nat.gcd t x = Nat.gcd t y := by
  apply Nat.gcd_right_eq_iff.mpr
  intro k hkt
  have hd := Nat.dvd_trans hkt ht
  exact ⟨fun hx => (Nat.dvd_sub_iff_right hyx hx).mp hd,
         fun hy => (Nat.dvd_sub_iff_left hyx hy).mp hd⟩

/-- Reciprocal cofactor duality for normalized ordered triples.  D is the lcm,
    d the gcd, a=d*u, etc.; x=D/a, etc. -/
theorem reciprocal_gcd_duality {D d a b c u v w x y z : Nat}
    (hD : 0 < D) (hd : 0 < d)
    (hdg : gcd3 a b c = d) (hDl : Nat.lcm (Nat.lcm a b) c=D)
    (ha : d*u=a) (hb : d*v=b) (hc : d*w=c)
    (hx : a*x=D) (hy : b*y=D) (hz : c*z=D)
    (huv : u≤v) (huw : u≤w) (hyx : y≤x) (hzx : z≤x) :
    gcd3 d (v-u) (w-u) = gcd3 D (x-y) (x-z) := by
  let g := gcd3 d (v-u) (w-u)
  let G := gcd3 D (x-y) (x-z)
  obtain ⟨⟨hgd,hgv⟩,hgw⟩ := gcd3_divs d (v-u) (w-u)
  obtain ⟨⟨hGD,hGy⟩,hGz⟩ := gcd3_divs D (x-y) (x-z)
  have hprim : gcd3 u v w = 1 := primitive_normalize hd (by simpa only [ha,hb,hc] using hdg)
  have hcprim := primitive_cofactors hD hx hy hz hDl
  have hu : Nat.gcd g u=1 := gcd_diff_of_unit_primitive_up huv huw hprim hgv hgw
  have hX : Nat.gcd G x=1 := gcd_diff_of_unit_primitive_down hyx hzx hcprim hGy hGz
  have hY : Nat.gcd G y=1 := (gcd_eq_of_dvd_diff hyx hGy) ▸ hX
  have hZ : Nat.gcd G z=1 := (gcd_eq_of_dvd_diff hzx hGz) ▸ hX
  have hxy : u*x=v*y := by
    apply Nat.eq_of_mul_eq_mul_left hd
    simp only [← Nat.mul_assoc,ha,hb,hx,hy] 
  have hxz : u*x=w*z := by
    apply Nat.eq_of_mul_eq_mul_left hd
    simp only [← Nat.mul_assoc,ha,hc,hx,hz]
  apply Nat.dvd_antisymm
  · apply dvd_gcd3.mpr
    refine ⟨⟨?_, equal_cofactor_transfer hxy hu hgv⟩,equal_cofactor_transfer hxz hu hgw⟩
    exact Nat.dvd_trans hgd (Nat.dvd_trans (ha ▸ Nat.dvd_mul_right d u) (hx ▸ Nat.dvd_mul_right a x))
  · apply dvd_gcd3.mpr
    have hGA : G ∣ a := unit_cancel hX (by simpa only [Nat.mul_comm x a,hx] using hGD)
    have hGB : G ∣ b := unit_cancel hY (by simpa only [Nat.mul_comm y b,hy] using hGD)
    have hGC : G ∣ c := unit_cancel hZ (by simpa only [Nat.mul_comm z c,hz] using hGD)
    have hGd : G ∣ d := hdg ▸ dvd_gcd3.mpr ⟨⟨hGA,hGB⟩,hGC⟩
    have inv (v' y' : Nat) (h' : u*x=v'*y') (hG : G ∣ x-y') : G ∣ v'-u := by
      apply unit_cancel hX
      have hmul : G ∣ (x-y')*v' := Nat.dvd_mul_right_of_dvd hG v'
      have he : x*(v'-u)=(x-y')*v' := by
        rw [Nat.mul_sub,Nat.sub_mul,Nat.mul_comm x u,h',Nat.mul_comm y' v']
      exact he ▸ hmul
    exact ⟨⟨hGd,inv v y hxy hGy⟩,inv w z hxz hGz⟩


/-- Exact period of all three pair congruences. z is the absolute shift.
    Coefficients are oriented so that t_ij*q = a_j-a_i mod a_i*a_j.
    For the manuscript's opposite orientation negate t_ij first. -/
theorem triple_exact_modulus {D d a b c u v w x y z q t12 t13 t23 shift : Nat}
    (hD : 0 < D) (hd : 0 < d) (ha0 : 0<a) (hb0 : 0<b) (hc0 : 0<c)
    (hdg : gcd3 a b c = d) (hDl : Nat.lcm (Nat.lcm a b) c=D)
    (ha : d*u=a) (hb : d*v=b) (hc : d*w=c)
    (hx : a*x=D) (hy : b*y=D) (hz : c*z=D)
    (huv : u≤v) (hvw : v≤w) (hyx : y≤x) (hzy : z≤y)
    (hq12 : Nat.gcd (a*b) q = 1) (hq13 : Nat.gcd (a*c) q = 1)
    (hq23 : Nat.gcd (b*c) q = 1)
    (ht12 : (t12*q)%(a*b)=(b-a)%(a*b))
    (ht13 : (t13*q)%(a*c)=(c-a)%(a*c))
    (ht23 : (t23*q)%(b*c)=(c-b)%(b*c)) :
    (a*b ∣ t12*shift ∧ a*c ∣ t13*shift ∧ b*c ∣ t23*shift) ↔
    D / gcd3 d (v-u) (w-u) ∣ shift := by
  have hdual := reciprocal_gcd_duality hD hd hdg hDl ha hb hc hx hy hz huv
        (Nat.le_trans huv hvw) hyx (Nat.le_trans hzy hyx)
  have he := exact_period D shift hD [x-y,x-z]
  have hg : periodGcd D [x-y,x-z] = gcd3 D (x-y) (x-z) := by
    simp only [periodGcd,gcd3]
    rw [Nat.gcd_comm (x-z) D,←Nat.gcd_assoc,Nat.gcd_comm (x-y) D]
  rw [hg,←hdual] at he
  rw [reciprocal_unit_period a b D x y q t12 shift ha0 hb0 hD hx hy hq12 ht12,
      reciprocal_unit_period a c D x z q t13 shift ha0 hc0 hD hx hz hq13 ht13,
      reciprocal_unit_period b c D y z q t23 shift hb0 hc0 hD hy hz hq23 ht23]
  simp only [List.mem_cons,List.not_mem_nil,or_false] at he
  rw [←he]
  constructor
  · rintro ⟨h1,h2,_⟩ n (rfl|rfl)
    · exact h1
    · exact h2
  · intro hall
    have h1 := hall (x-y) (Or.inl rfl)
    have h2 := hall (x-z) (Or.inr rfl)
    refine ⟨h1,h2,(Nat.dvd_add_iff_right h1).mpr ?_⟩
    rw [←Nat.add_mul]
    have hsum : (x-y)+(y-z)=x-z := by omega
    rwa [hsum]

end C3Round2
