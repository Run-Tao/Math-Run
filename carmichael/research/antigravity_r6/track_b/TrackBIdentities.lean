/-
  TrackBIdentities.lean
  Zero-sorry, pure core Lean 4.19 algebraic certificate for Round 6 Track B:
  1. Wave 54 exact factorization: (a*u - k*b - 1)*(b + c) = a - k*b^2
  2. Relaxed-model mod-a congruence: a ∣ (k*b*c + b + c) from a*(b+c)*u - (a+b+c) = k*b*c
  3. Strategy (b2) fixed-(b,k) congruence: a ∣ ((k*b + 1)*(b + c) - k*b*b)
  4. Dirichlet pointwise bound syzygy: a2*k1 - a1*k2 = r*t12
  5. Strategy (b2) triple syzygy: a2*K1 - a1*K2 = s*t12
  6. Front 1 Jensen convexity helper: n*(n-1)*(n-2) ≥ (n-2)^3 for all n : Nat
-/

namespace TrackBIdentities

/-- 1. Exact Wave 54 factorization on the relaxed majorant Σ. -/
theorem wave54_factorization (a b c u k : Int)
    (h : a * (b + c) * u - (a + b + c) = k * b * c) :
    (a * u - k * b - 1) * (b + c) = a - k * b * b := by
  have e1 : (a * u - k * b - 1) * (b + c) =
            (a * u) * (b + c) - (k * b) * (b + c) - 1 * (b + c) := by
    rw [Int.sub_mul, Int.sub_mul]
  have e2 : (a * u) * (b + c) = a * (b + c) * u := by
    calc (a * u) * (b + c) = a * (u * (b + c)) := Int.mul_assoc a u (b + c)
      _ = a * ((b + c) * u) := by rw [Int.mul_comm u (b + c)]
      _ = a * (b + c) * u := (Int.mul_assoc a (b + c) u).symm
  have e3 : (k * b) * (b + c) = k * b * b + k * b * c := Int.mul_add (k * b) b c
  have e4 : 1 * (b + c) = b + c := Int.one_mul (b + c)
  rw [e1, e2, e3, e4]
  omega

/-- 2. Relaxed-model congruence k*b*c + (b+c) ≡ 0 (mod a) holds WITHOUT Codex 24. -/
theorem relaxed_mod_a_congruence (a b c u k : Int)
    (h : a * (b + c) * u - (a + b + c) = k * b * c) :
    a ∣ (k * (b * c) + (b + c)) := by
  refine ⟨(b + c) * u - 1, ?_⟩
  have h1 : a * ((b + c) * u - 1) = a * (b + c) * u - a := by
    have : a * ((b + c) * u - 1) = a * ((b + c) * u) - a * 1 := Int.mul_sub a ((b + c) * u) 1
    rw [this, Int.mul_one, Int.mul_assoc]
  have h2 : k * (b * c) + (b + c) = a * (b + c) * u - a := by
    have : k * (b * c) = k * b * c := (Int.mul_assoc k b c).symm
    omega
  omega

/-- 3. Strategy (b2) fixed-(b,k) congruence: a ∣ ((k*b + 1)*(b + c) - k*b*b). -/
theorem strategy_b2_mod_a (a b c u k : Int)
    (h : a * (b + c) * u - (a + b + c) = k * b * c) :
    a ∣ ((k * b + 1) * (b + c) - k * b * b) := by
  have hrel := relaxed_mod_a_congruence a b c u k h
  have hid : (k * b + 1) * (b + c) - k * b * b = k * (b * c) + (b + c) := by
    have hmul : (k * b + 1) * (b + c) = (k * b) * (b + c) + 1 * (b + c) :=
      Int.add_mul (k * b) 1 (b + c)
    have hmul2 : (k * b) * (b + c) = k * b * b + k * b * c := Int.mul_add (k * b) b c
    have hmul3 : k * (b * c) = k * b * c := (Int.mul_assoc k b c).symm
    omega
  rw [hid]
  exact hrel

/-- 4. Dirichlet-approximation syzygy: a2*k1 - a1*k2 = r*t12. -/
theorem dirichlet_syzygy (q r eta a1 a2 u1 u2 k1 k2 t12 : Int)
    (hq : q ≠ 0)
    (h1 : k1 * q = a1 * (r * u1 - eta) - r)
    (h2 : k2 * q = a2 * (r * u2 - eta) - r)
    (ht : t12 * q = a1 * a2 * (u1 - u2) + a1 - a2) :
    a2 * k1 - a1 * k2 = r * t12 := by
  apply Int.eq_of_mul_eq_mul_right hq
  have hL : (a2 * k1 - a1 * k2) * q = a2 * (k1 * q) - a1 * (k2 * q) := by
    rw [Int.sub_mul, Int.mul_assoc, Int.mul_assoc]
  rw [hL, h1, h2]
  have hR : (r * t12) * q = r * (t12 * q) := Int.mul_assoc r t12 q
  rw [hR, ht]
  -- Expand both sides via ring-like identities in Int
  have e1 : a2 * (a1 * (r * u1 - eta) - r) = a2 * (a1 * (r * u1)) - a2 * (a1 * eta) - a2 * r := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_sub]
  have e2 : a1 * (a2 * (r * u2 - eta) - r) = a1 * (a2 * (r * u2)) - a1 * (a2 * eta) - a1 * r := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_sub]
  have e3 : r * (a1 * a2 * (u1 - u2) + a1 - a2) =
            r * (a1 * a2 * u1) - r * (a1 * a2 * u2) + r * a1 - r * a2 := by
    rw [Int.mul_sub, Int.mul_add, Int.mul_sub, Int.mul_sub]
  have c1 : a2 * (a1 * (r * u1)) = r * (a1 * a2 * u1) := by
    calc a2 * (a1 * (r * u1)) = (a2 * a1) * (r * u1) := (Int.mul_assoc _ _ _).symm
      _ = (a1 * a2) * (r * u1) := by rw [Int.mul_comm a2 a1]
      _ = ((a1 * a2) * r) * u1 := (Int.mul_assoc _ _ _).symm
      _ = (r * (a1 * a2)) * u1 := by rw [Int.mul_comm (a1 * a2) r]
      _ = r * ((a1 * a2) * u1) := Int.mul_assoc _ _ _
  have c2 : a1 * (a2 * (r * u2)) = r * (a1 * a2 * u2) := by
    calc a1 * (a2 * (r * u2)) = (a1 * a2) * (r * u2) := (Int.mul_assoc _ _ _).symm
      _ = ((a1 * a2) * r) * u2 := (Int.mul_assoc _ _ _).symm
      _ = (r * (a1 * a2)) * u2 := by rw [Int.mul_comm (a1 * a2) r]
      _ = r * ((a1 * a2) * u2) := Int.mul_assoc _ _ _
  have c3 : a2 * (a1 * eta) = a1 * (a2 * eta) := by
    rw [← Int.mul_assoc, Int.mul_comm a2 a1, Int.mul_assoc]
  have c4 : a2 * r = r * a2 := Int.mul_comm a2 r
  have c5 : a1 * r = r * a1 := Int.mul_comm a1 r
  rw [e1, e2, e3, c1, c2, c3, c4, c5]
  omega

/-- 5. Strategy (b2) triple syzygy: a2*K1 - a1*K2 = s*t12. -/
theorem strategy_b2_syzygy (q s a1 a2 u1 u2 K1 K2 t12 : Int)
    (hq : q ≠ 0)
    (h1 : K1 * q = a1 * s * u1 - (a1 + s))
    (h2 : K2 * q = a2 * s * u2 - (a2 + s))
    (ht : t12 * q = a1 * a2 * (u1 - u2) + a1 - a2) :
    a2 * K1 - a1 * K2 = s * t12 := by
  have h1' : K1 * q = a1 * (s * u1 - 1) - s := by
    have : a1 * (s * u1 - 1) = a1 * s * u1 - a1 := by
      rw [Int.mul_sub, Int.mul_one, Int.mul_assoc]
    omega
  have h2' : K2 * q = a2 * (s * u2 - 1) - s := by
    have : a2 * (s * u2 - 1) = a2 * s * u2 - a2 := by
      rw [Int.mul_sub, Int.mul_one, Int.mul_assoc]
    omega
  exact dirichlet_syzygy q s 1 a1 a2 u1 u2 K1 K2 t12 hq h1' h2' ht

/-- 6. Exact integer inequality for Front 1 Jensen barrier: n*(n-1)*(n-2) ≥ (n-2)^3 in Nat. -/
theorem jensen_cube_floor (n : Nat) :
    (n - 2) * (n - 2) * (n - 2) ≤ n * (n - 1) * (n - 2) := by
  have h1 : n - 2 ≤ n := Nat.sub_le n 2
  have h2 : n - 2 ≤ n - 1 := Nat.sub_le_sub_left (by decide : 1 ≤ 2) n
  have h12 : (n - 2) * (n - 2) ≤ n * (n - 1) := Nat.mul_le_mul h1 h2
  exact Nat.mul_le_mul_right (n - 2) h12

end TrackBIdentities

#print axioms TrackBIdentities.wave54_factorization
#print axioms TrackBIdentities.relaxed_mod_a_congruence
#print axioms TrackBIdentities.strategy_b2_mod_a
#print axioms TrackBIdentities.dirichlet_syzygy
#print axioms TrackBIdentities.strategy_b2_syzygy
#print axioms TrackBIdentities.jensen_cube_floor
