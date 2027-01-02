/-
  TrackCIdentities.lean
  Exact algebraic identities for the birational cubic projection C1(x1, Z')
  closing the small second-root sector of C3-425 smooth bidegree (2,2) quartics.
  Self-contained core Lean 4.19.0 (zero Mathlib, zero sorry, zero native_decide).
  Check axioms: only [propext, Quot.sound] (or subset).
-/

private theorem mul_two_int (x : Int) : x * 2 = x + x := by omega
private theorem two_mul_int (x : Int) : 2 * x = x + x := by omega

-- 1. Exact second-root factorization identity (cleared of p^2):
theorem factor_diff_eq (P2 P1 P0 Q U k p q : Int)
    (hqp : q * q * P2 + p * q * P1 + p * p * P0 = Q * U) :
    p * p * (P2 * k * k + P1 * k + P0) - Q * U =
      (p * k - q) * (P2 * (p * k + q) + p * P1) := by
  rw [← hqp]
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub,
             Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

-- 2. Exact forward pullback identity for the cubic C(c, Z) = Q*Z^2 + d*(2q*P2 + p*P1)*Z + d^2*U*P2.
theorem cubic_forward_pullback (P2 P1 P0 Q U k p q d Z : Int)
    (hqp : q * q * P2 + p * q * P1 + p * p * P0 = Q * U)
    (hZ : Z * (p * k - q) = d * U) :
    (Q * Z * Z + d * (2 * q * P2 + p * P1) * Z + d * d * U * P2) * ((p * k - q) * (p * k - q)) =
      d * d * U * (p * p * (P2 * k * k + P1 * k + P0)) := by
  have h1 : Q * Z * Z * ((p * k - q) * (p * k - q)) = Q * (Z * (p * k - q)) * (Z * (p * k - q)) := by
    simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  have h2 : d * (2 * q * P2 + p * P1) * Z * ((p * k - q) * (p * k - q)) =
      d * (2 * q * P2 + p * P1) * (Z * (p * k - q)) * (p * k - q) := by
    simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  calc
    (Q * Z * Z + d * (2 * q * P2 + p * P1) * Z + d * d * U * P2) * ((p * k - q) * (p * k - q))
        = Q * Z * Z * ((p * k - q) * (p * k - q))
          + d * (2 * q * P2 + p * P1) * Z * ((p * k - q) * (p * k - q))
          + d * d * U * P2 * ((p * k - q) * (p * k - q)) := by
            simp only [Int.add_mul]
    _ = Q * (d * U) * (d * U)
          + d * (2 * q * P2 + p * P1) * (d * U) * (p * k - q)
          + d * d * U * P2 * ((p * k - q) * (p * k - q)) := by
            rw [h1, h2, hZ]
    _ = d * d * U * (Q * U + (2 * q * P2 + p * P1) * (p * k - q)
          + P2 * ((p * k - q) * (p * k - q))) := by
            simp only [Int.mul_add, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    _ = d * d * U * (p * p * (P2 * k * k + P1 * k + P0)) := by
            congr 1
            rw [← hqp]
            simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub,
                       Int.mul_assoc, Int.mul_left_comm, Int.mul_comm,
                       mul_two_int, two_mul_int]
            omega

-- 3. Exact inverse pullback identity:
theorem cubic_inverse_pullback (P2 P1 P0 Q U k p q d Z : Int)
    (hqp : q * q * P2 + p * q * P1 + p * p * P0 = Q * U)
    (hk : p * k * Z = q * Z + d * U) :
    p * p * (P2 * k * k + P1 * k + P0) * (Z * Z) =
      U * (Q * Z * Z + d * (2 * q * P2 + p * P1) * Z + d * d * U * P2) := by
  have ht2 : p * p * (P2 * k * k) * (Z * Z) = P2 * (p * k * Z) * (p * k * Z) := by
    simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  have ht1 : p * p * (P1 * k) * (Z * Z) = p * P1 * (p * k * Z) * Z := by
    simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  calc
    p * p * (P2 * k * k + P1 * k + P0) * (Z * Z)
        = p * p * (P2 * k * k) * (Z * Z) + p * p * (P1 * k) * (Z * Z) + p * p * P0 * (Z * Z) := by
            simp only [Int.mul_add, Int.add_mul]
    _ = P2 * (q * Z + d * U) * (q * Z + d * U) + p * P1 * (q * Z + d * U) * Z + p * p * P0 * (Z * Z) := by
            rw [ht2, ht1, hk]
    _ = (q * q * P2 + p * q * P1 + p * p * P0) * (Z * Z)
          + U * (d * (2 * q * P2 + p * P1) * Z + d * d * U * P2) := by
            simp only [Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm,
                       mul_two_int, two_mul_int]
            omega
    _ = U * (Q * Z * Z + d * (2 * q * P2 + p * P1) * Z + d * d * U * P2) := by
            rw [hqp]
            simp only [Int.mul_add, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
            omega

-- 4. Exact Taylor remainder identity for f(c) = c^2 / (A0*c + ab):
theorem f_taylor_exact (A0 ab c c0 : Int) :
    c * c * (A0 * c0 + ab) * (A0 * c0 + ab)
      - c0 * c0 * (A0 * c + ab) * (A0 * c0 + ab)
      - (c - c0) * (A0 * c0 * c0 + 2 * ab * c0) * (A0 * c + ab)
    = ab * ab * (c - c0) * (c - c0) := by
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub,
             Int.mul_assoc, Int.mul_left_comm, Int.mul_comm,
             mul_two_int, two_mul_int]
  omega

-- 5. Exact divisibility lemmas:
private theorem int_dvd_mul_left (d x m : Int) (h : d ∣ x) : d ∣ m * x := by
  obtain ⟨t, ht⟩ := h
  exact ⟨m * t, by rw [ht]; simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]⟩

theorem d_divides_fixed_int (d p q k aN bN : Int)
    (h1 : d ∣ (p * k - q)) (h2 : d ∣ (aN * k + bN)) :
    d ∣ (aN * q + bN * p) := by
  have heq : aN * q + bN * p = p * (aN * k + bN) - aN * (p * k - q) := by
    simp only [Int.mul_add, Int.mul_sub, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    omega
  rw [heq]
  exact Int.dvd_sub (int_dvd_mul_left d _ p h2) (int_dvd_mul_left d _ aN h1)

private theorem nat_bezout (g a : Nat) : ∃ x y : Int, (Nat.gcd g a : Int) = x * g + y * a := by
  induction g using Nat.strongRecOn generalizing a with
  | ind g ih =>
    cases g with
    | zero =>
      refine ⟨0, 1, ?_⟩
      simp [Nat.gcd_zero_left]
    | succ k =>
      have hmod : a % (k + 1) < k + 1 := Nat.mod_lt a (Nat.succ_pos k)
      obtain ⟨x, y, hxy⟩ := ih (a % (k + 1)) hmod (k + 1)
      have hgcd : Nat.gcd (k + 1) a = Nat.gcd (a % (k + 1)) (k + 1) := by
        rw [Nat.gcd_rec]
      refine ⟨y - x * (a / (k + 1) : Nat), x, ?_⟩
      rw [hgcd, hxy]
      have hdiv : (a : Int) = (k + 1 : Nat) * (a / (k + 1) : Nat) + (a % (k + 1) : Nat) := by
        have := Nat.div_add_mod a (k + 1)
        omega
      have hrem : ((a % (k + 1) : Nat) : Int) = (a : Int) - ((k + 1 : Nat) : Int) * ((a / (k + 1) : Nat) : Int) := by
        omega
      rw [hrem]
      simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub,
                 Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
      omega

private theorem nat_dvd_of_gcd_one_dvd_mul (g a b : Nat)
    (hga : Nat.gcd g a = 1) (hdvd : g ∣ a * b) : g ∣ b := by
  obtain ⟨x, y, hbez⟩ := nat_bezout g a
  rw [hga] at hbez
  have hgb : (g : Int) ∣ (a * b : Int) := by
    obtain ⟨t, ht⟩ := hdvd
    exact ⟨t, by exact_mod_cast ht⟩
  have hb_int : (g : Int) ∣ (b : Int) := by
    have hbez' : (1 : Int) = x * g + y * a := by exact_mod_cast hbez
    have heq : (b : Int) = (g : Int) * (x * b) + (a * b : Int) * y := by
      have hb1 : (b : Int) = (1 : Int) * (b : Int) := by omega
      calc
        (b : Int) = (1 : Int) * (b : Int) := hb1
        _ = (x * g + y * a) * (b : Int) := by rw [hbez']
        _ = (g : Int) * (x * b) + (a * b : Int) * y := by
            simp only [Int.add_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    rw [heq]
    refine Int.dvd_add ⟨x * b, rfl⟩ ?_
    obtain ⟨t, ht⟩ := hgb
    exact ⟨t * y, by rw [ht]; simp only [Int.mul_assoc]⟩
  exact Int.ofNat_dvd.mp hb_int

private theorem nat_dvd_sub_add (g x y : Nat) (hx : g ∣ x) (hxy : g ∣ x + y) : g ∣ y := by
  obtain ⟨tx, htx⟩ := hx
  obtain ⟨txy, htxy⟩ := hxy
  refine ⟨txy - tx, ?_⟩
  have hsub : y = g * txy - g * tx := by omega
  rw [hsub, ← Nat.mul_sub_left_distrib]

private theorem nat_gcd_add_mul_eq_one (a b : Nat) (hcop : Nat.gcd a b = 1) :
    Nat.gcd (a + b) (a * b) = 1 := by
  have h1 : Nat.gcd (a + b) a = 1 := by
    have hstep : Nat.gcd a (b + a) = Nat.gcd a b := Nat.gcd_add_self_right a b
    rw [Nat.gcd_comm, Nat.add_comm a b, hstep, hcop]
  have h2 : Nat.gcd (a + b) b = 1 := by
    have hstep : Nat.gcd b (a + b) = Nat.gcd b a := Nat.gcd_add_self_right b a
    rw [Nat.gcd_comm, hstep, Nat.gcd_comm, hcop]
  have hg_s : Nat.gcd (a + b) (a * b) ∣ a + b := Nat.gcd_dvd_left _ _
  have hg_ab : Nat.gcd (a + b) (a * b) ∣ a * b := Nat.gcd_dvd_right _ _
  have hg_a : Nat.gcd (Nat.gcd (a + b) (a * b)) a = 1 := by
    apply Nat.eq_one_of_dvd_one
    have hgl : Nat.gcd (Nat.gcd (a + b) (a * b)) a ∣ a + b :=
      Nat.dvd_trans (Nat.gcd_dvd_left (Nat.gcd (a + b) (a * b)) a) hg_s
    have hgr : Nat.gcd (Nat.gcd (a + b) (a * b)) a ∣ a :=
      Nat.gcd_dvd_right (Nat.gcd (a + b) (a * b)) a
    have h := Nat.dvd_gcd hgl hgr
    rwa [h1] at h
  have hg_b : Nat.gcd (a + b) (a * b) ∣ b :=
    nat_dvd_of_gcd_one_dvd_mul _ a b hg_a hg_ab
  apply Nat.eq_one_of_dvd_one
  have h := Nat.dvd_gcd hg_s hg_b
  rwa [h2] at h

private theorem nat_dvd_mul_l (g m x : Nat) (h : g ∣ x) : g ∣ m * x := by
  obtain ⟨t, ht⟩ := h
  refine ⟨m * t, ?_⟩
  have hmx : m * x = m * (g * t) := by rw [ht]
  rw [hmx]
  simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]

theorem q1_primitive_nat (a b c0 d q1_0 : Nat)
    (hcop : Nat.gcd a b = 1)
    (hq : d * q1_0 = (a + b) * c0 + a * b) :
    Nat.gcd (a + b) q1_0 = 1 := by
  apply Nat.eq_one_of_dvd_one
  have hg1 : Nat.gcd (a + b) q1_0 ∣ a + b := Nat.gcd_dvd_left _ _
  have hg2 : Nat.gcd (a + b) q1_0 ∣ q1_0 := Nat.gcd_dvd_right _ _
  have hg_dq : Nat.gcd (a + b) q1_0 ∣ d * q1_0 := nat_dvd_mul_l _ d q1_0 hg2
  rw [hq] at hg_dq
  have hg_c0 : Nat.gcd (a + b) q1_0 ∣ (a + b) * c0 := by
    rw [Nat.mul_comm]; exact nat_dvd_mul_l _ c0 (a + b) hg1
  have hg_ab : Nat.gcd (a + b) q1_0 ∣ a * b := nat_dvd_sub_add _ _ _ hg_c0 hg_dq
  have hgd : Nat.gcd (a + b) q1_0 ∣ Nat.gcd (a + b) (a * b) := Nat.dvd_gcd hg1 hg_ab
  rwa [nat_gcd_add_mul_eq_one a b hcop] at hgd

theorem d_coprime_A0_nat (a b c0 d q1_0 : Nat)
    (hcop : Nat.gcd a b = 1)
    (hq : d * q1_0 = (a + b) * c0 + a * b) :
    Nat.gcd (a + b) d = 1 := by
  apply Nat.eq_one_of_dvd_one
  have hg1 : Nat.gcd (a + b) d ∣ a + b := Nat.gcd_dvd_left _ _
  have hg2 : Nat.gcd (a + b) d ∣ d := Nat.gcd_dvd_right _ _
  have hg_dq : Nat.gcd (a + b) d ∣ d * q1_0 := by
    rw [Nat.mul_comm]; exact nat_dvd_mul_l _ q1_0 d hg2
  rw [hq] at hg_dq
  have hg_c0 : Nat.gcd (a + b) d ∣ (a + b) * c0 := by
    rw [Nat.mul_comm]; exact nat_dvd_mul_l _ c0 (a + b) hg1
  have hg_ab : Nat.gcd (a + b) d ∣ a * b := nat_dvd_sub_add _ _ _ hg_c0 hg_dq
  have hgd : Nat.gcd (a + b) d ∣ Nat.gcd (a + b) (a * b) := Nat.dvd_gcd hg1 hg_ab
  rwa [nat_gcd_add_mul_eq_one a b hcop] at hgd

-- 6. Exact specialization non-vanishing identity ensuring U nmid C1 even when U | Q:
theorem lin_star_nonzero_id (aN bN p22 q0 p q : Int)
    (hred : p * q0 = p22 * q) :
    p * (2 * q * (aN * p22) + p * (bN * p22 - aN * q0)) =
      p * ((aN * q + bN * p) * p22) := by
  have h1 : p * (p * (aN * q0)) = p * aN * (p * q0) := by
    simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  calc
    p * (2 * q * (aN * p22) + p * (bN * p22 - aN * q0))
        = (2 * p * q * aN * p22 + p * p * bN * p22) - p * (p * (aN * q0)) := by
            simp only [Int.mul_add, Int.mul_sub, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
            omega
    _ = (2 * p * q * aN * p22 + p * p * bN * p22) - p * aN * (p22 * q) := by
            rw [h1, hred]
    _ = p * ((aN * q + bN * p) * p22) := by
            simp only [Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm,
                       mul_two_int, two_mul_int]
            omega

-- Print axioms check!
#print axioms factor_diff_eq
#print axioms cubic_forward_pullback
#print axioms cubic_inverse_pullback
#print axioms f_taylor_exact
#print axioms d_divides_fixed_int
#print axioms q1_primitive_nat
#print axioms d_coprime_A0_nat
#print axioms lin_star_nonzero_id
