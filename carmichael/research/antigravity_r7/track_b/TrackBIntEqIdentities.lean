/-
  TrackBIntEqIdentities.lean
  Zero-sorry, pure core Lean 4.19 algebraic certificate for Round 7 Track B (Full Integer Equation):
  1. Exact k-shift s-identity: s*t12 = a1*a2*(k2 - k1) + a2*m1 - a1*m2
  2. Exact k-shift (q + a2*s)-identity: (q + a2*s)*t12 = a1*a2^2*(k2 - k1) + (a2 - a1)*(a2*m1 - 1)
  3. Shared-k strict positivity: k1 = k2, 1 <= a1 < a2, 1 <= m1, 0 < q + a2*s => t12 > 0
  4. Exact u_i-rational pair identity: (q+a1*s)*(q+a2*s)*t12 = a1*(q+a1*s)*u2 - a2*(q+a2*s)*u1 + a1*a2*(a1-a2)
  5. Exact e-syzygy factorization: (a3 - a1)*t12 = (a2 - a1)*t13 - a1*e
  6. Universal difference-GCD divisibilities: g | (a2-a1), g | (a3-a1) => g | (a1*e), and (dh*dp) | e
  7. Exact relaxed-vs-full equivalence identity: q*(m + h) = (m*q + s) + a*(m*s + 1)
  8. Exact dual certificate identity for K >= G_2: 5*V0 - 7*B1 - 6*R = 4*x + y + z - w
-/

namespace TrackBIntEqIdentities

/-- 1. Exact k-shift s-identity: s*t12 = a1*a2*(k2 - k1) + a2*m1 - a1*m2. -/
theorem k_shift_s_identity (q s a1 a2 m1 m2 k1 k2 h1 h2 t12 : Int)
    (hq : q ≠ 0)
    (hh1 : h1 = a1 * k1 - m1)
    (hh2 : h2 = a2 * k2 - m2)
    (heq1 : h1 * q = (a1 * m1 + 1) * s + a1)
    (heq2 : h2 * q = (a2 * m2 + 1) * s + a2)
    (ht : q * t12 = a1 * a2 * (m2 - m1) + a1 - a2) :
    s * t12 = a1 * a2 * (k2 - k1) + a2 * m1 - a1 * m2 := by
  -- First show s * t12 = a1 * h2 - a2 * h1 by multiplying by q ≠ 0
  have hst : s * t12 = a1 * h2 - a2 * h1 := by
    apply Int.eq_of_mul_eq_mul_left hq
    have hL : q * (s * t12) = s * (q * t12) := by
      calc q * (s * t12) = (q * s) * t12 := (Int.mul_assoc q s t12).symm
        _ = (s * q) * t12 := by rw [Int.mul_comm q s]
        _ = s * (q * t12) := Int.mul_assoc s q t12
    have hR : q * (a1 * h2 - a2 * h1) = a1 * (h2 * q) - a2 * (h1 * q) := by
      rw [Int.mul_sub]
      have c1 : q * (a1 * h2) = a1 * (h2 * q) := by
        calc q * (a1 * h2) = (q * a1) * h2 := (Int.mul_assoc _ _ _).symm
          _ = (a1 * q) * h2 := by rw [Int.mul_comm q a1]
          _ = a1 * (q * h2) := Int.mul_assoc _ _ _
          _ = a1 * (h2 * q) := by rw [Int.mul_comm q h2]
      have c2 : q * (a2 * h1) = a2 * (h1 * q) := by
        calc q * (a2 * h1) = (q * a2) * h1 := (Int.mul_assoc _ _ _).symm
          _ = (a2 * q) * h1 := by rw [Int.mul_comm q a2]
          _ = a2 * (q * h1) := Int.mul_assoc _ _ _
          _ = a2 * (h1 * q) := by rw [Int.mul_comm q h1]
      rw [c1, c2]
    rw [hL, ht, hR, heq1, heq2]
    have eL : s * (a1 * a2 * (m2 - m1) + a1 - a2) =
              a1 * a2 * m2 * s - a1 * a2 * m1 * s + a1 * s - a2 * s := by
      rw [Int.mul_sub, Int.mul_add, Int.mul_sub, Int.mul_sub]
      have p1 : s * (a1 * a2 * m2) = a1 * a2 * m2 * s := Int.mul_comm _ _
      have p2 : s * (a1 * a2 * m1) = a1 * a2 * m1 * s := Int.mul_comm _ _
      have p3 : s * a1 = a1 * s := Int.mul_comm _ _
      have p4 : s * a2 = a2 * s := Int.mul_comm _ _
      rw [p1, p2, p3, p4]
    have eR1 : a1 * ((a2 * m2 + 1) * s + a2) = a1 * a2 * m2 * s + a1 * s + a1 * a2 := by
      rw [Int.mul_add, Int.add_mul, Int.one_mul, Int.mul_add]
      have p1 : a1 * (a2 * m2 * s) = a1 * a2 * m2 * s := by
        rw [← Int.mul_assoc, ← Int.mul_assoc]
      rw [p1]
    have eR2 : a2 * ((a1 * m1 + 1) * s + a1) = a1 * a2 * m1 * s + a2 * s + a1 * a2 := by
      rw [Int.mul_add, Int.add_mul, Int.one_mul, Int.mul_add]
      have p1 : a2 * (a1 * m1 * s) = a1 * a2 * m1 * s := by
        rw [← Int.mul_assoc, ← Int.mul_assoc, Int.mul_comm a2 a1]
      have p2 : a2 * a1 = a1 * a2 := Int.mul_comm a2 a1
      rw [p1, p2]
    rw [eL, eR1, eR2]
    omega
  rw [hst, hh1, hh2]
  have e1 : a1 * (a2 * k2 - m2) = a1 * a2 * k2 - a1 * m2 := by
    rw [Int.mul_sub, Int.mul_assoc]
  have e2 : a2 * (a1 * k1 - m1) = a1 * a2 * k1 - a2 * m1 := by
    rw [Int.mul_sub, ← Int.mul_assoc, Int.mul_comm a2 a1]
  have e3 : a1 * a2 * (k2 - k1) = a1 * a2 * k2 - a1 * a2 * k1 := Int.mul_sub _ _ _
  rw [e1, e2, e3]
  omega

/-- 2. Exact k-shift (q + a2*s)-identity. -/
theorem k_shift_q_plus_as_identity (q s a1 a2 m1 m2 k1 k2 t12 : Int)
    (ht : q * t12 = a1 * a2 * (m2 - m1) + a1 - a2)
    (hs : s * t12 = a1 * a2 * (k2 - k1) + a2 * m1 - a1 * m2) :
    (q + a2 * s) * t12 = a1 * a2 * a2 * (k2 - k1) + (a2 - a1) * (a2 * m1 - 1) := by
  have hL : (q + a2 * s) * t12 = q * t12 + a2 * (s * t12) := by
    rw [Int.add_mul, Int.mul_assoc]
  rw [hL, ht, hs]
  have e1 : a1 * a2 * (m2 - m1) = a1 * a2 * m2 - a1 * a2 * m1 := Int.mul_sub _ _ _
  have e2 : a2 * (a1 * a2 * (k2 - k1) + a2 * m1 - a1 * m2) =
            a1 * a2 * a2 * (k2 - k1) + a2 * a2 * m1 - a1 * a2 * m2 := by
    rw [Int.mul_sub, Int.mul_add]
    have c1 : a2 * (a1 * a2 * (k2 - k1)) = a1 * a2 * a2 * (k2 - k1) := by
      calc a2 * (a1 * a2 * (k2 - k1)) = (a2 * (a1 * a2)) * (k2 - k1) := (Int.mul_assoc _ _ _).symm
        _ = ((a1 * a2) * a2) * (k2 - k1) := by rw [Int.mul_comm a2 (a1 * a2)]
    have c2 : a2 * (a2 * m1) = a2 * a2 * m1 := (Int.mul_assoc _ _ _).symm
    have c3 : a2 * (a1 * m2) = a1 * a2 * m2 := by
      rw [← Int.mul_assoc, Int.mul_comm a2 a1]
    rw [c1, c2, c3]
  have e3 : (a2 - a1) * (a2 * m1 - 1) = a2 * a2 * m1 - a2 - (a1 * a2 * m1 - a1) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.mul_one]
    rw [← Int.mul_assoc, ← Int.mul_assoc]
  rw [e1, e2, e3]
  omega

/-- 3. Shared-k strict positivity: when k1 = k2 and 1 <= a1 < a2, 1 <= m1, 0 < q + a2*s, we have t12 > 0. -/
theorem shared_k_positivity (q s a1 a2 m1 m2 k t12 : Int)
    (ht : q * t12 = a1 * a2 * (m2 - m1) + a1 - a2)
    (hs : s * t12 = a1 * a2 * (k - k) + a2 * m1 - a1 * m2)
    (ha1 : 1 ≤ a1) (ha12 : a1 < a2) (hm1 : 1 ≤ m1) (hqs : 0 < q + a2 * s) :
    0 < t12 := by
  have hid := k_shift_q_plus_as_identity q s a1 a2 m1 m2 k k t12 ht hs
  have hkk : k - k = 0 := Int.sub_self k
  rw [hkk, Int.mul_zero, Int.zero_add] at hid
  have hprod_pos : 0 < (a2 - a1) * (a2 * m1 - 1) := by
    have hd1 : 0 < a2 - a1 := by omega
    have ha2 : 2 ≤ a2 := by omega
    have hm_mul : 2 ≤ a2 * m1 := by
      have : 2 * 1 ≤ a2 * m1 := Int.mul_le_mul ha2 hm1 (by omega) (by omega)
      omega
    have hd2 : 0 < a2 * m1 - 1 := by omega
    exact Int.mul_pos hd1 hd2
  have hmul_pos : 0 < (q + a2 * s) * t12 := by omega
  -- If t12 <= 0, then (q + a2*s) * t12 <= 0, contradiction
  by_cases hpos : 0 < t12
  · exact hpos
  · have hle : t12 ≤ 0 := by omega
    have hnonpos : (q + a2 * s) * t12 ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos (by omega) hle
    omega

/-- 4. Exact u_i-rational pair identity. -/
theorem u_rational_pair_identity (q s a1 a2 h1 h2 p1 p2 u1 u2 t12 : Int)
    (hu1 : h1 * (q + a1 * s) = u1 * s + a1)
    (hu2 : h2 * (q + a2 * s) = u2 * s + a2)
    (hp1 : p1 * (q + a1 * s) = u1 * q - a1 * a1)
    (hp2 : p2 * (q + a2 * s) = u2 * q - a2 * a2)
    (ht : t12 = h1 * p2 - h2 * p1) :
    (q + a1 * s) * (q + a2 * s) * t12 =
      a1 * (q + a1 * s) * u2 - a2 * (q + a2 * s) * u1 + a1 * a2 * (a1 - a2) := by
  rw [ht]
  have hL : (q + a1 * s) * (q + a2 * s) * (h1 * p2 - h2 * p1) =
            (h1 * (q + a1 * s)) * (p2 * (q + a2 * s)) - (h2 * (q + a2 * s)) * (p1 * (q + a1 * s)) := by
    rw [Int.mul_sub]
    have c1 : (q + a1 * s) * (q + a2 * s) * (h1 * p2) =
              (h1 * (q + a1 * s)) * (p2 * (q + a2 * s)) := by
      calc (q + a1 * s) * (q + a2 * s) * (h1 * p2)
          = (q + a1 * s) * ((q + a2 * s) * (h1 * p2)) := Int.mul_assoc _ _ _
        _ = (q + a1 * s) * (h1 * ((q + a2 * s) * p2)) := by
            rw [← Int.mul_assoc (q + a2 * s) h1 p2, Int.mul_comm (q + a2 * s) h1, Int.mul_assoc]
        _ = ((q + a1 * s) * h1) * ((q + a2 * s) * p2) := (Int.mul_assoc _ _ _).symm
        _ = (h1 * (q + a1 * s)) * (p2 * (q + a2 * s)) := by
            rw [Int.mul_comm (q + a1 * s) h1, Int.mul_comm (q + a2 * s) p2]
    have c2 : (q + a1 * s) * (q + a2 * s) * (h2 * p1) =
              (h2 * (q + a2 * s)) * (p1 * (q + a1 * s)) := by
      calc (q + a1 * s) * (q + a2 * s) * (h2 * p1)
          = ((q + a2 * s) * (q + a1 * s)) * (h2 * p1) := by rw [Int.mul_comm (q + a1 * s) (q + a2 * s)]
        _ = (q + a2 * s) * ((q + a1 * s) * (h2 * p1)) := Int.mul_assoc _ _ _
        _ = (q + a2 * s) * (h2 * ((q + a1 * s) * p1)) := by
            rw [← Int.mul_assoc (q + a1 * s) h2 p1, Int.mul_comm (q + a1 * s) h2, Int.mul_assoc]
        _ = ((q + a2 * s) * h2) * ((q + a1 * s) * p1) := (Int.mul_assoc _ _ _).symm
        _ = (h2 * (q + a2 * s)) * (p1 * (q + a1 * s)) := by
            rw [Int.mul_comm (q + a2 * s) h2, Int.mul_comm (q + a1 * s) p1]
    rw [c1, c2]
  rw [hL, hu1, hu2, hp1, hp2]
  -- Expand both sides into monomials in u1, u2, q, s, a1, a2
  have e1 : (u1 * s + a1) * (u2 * q - a2 * a2) =
            u1 * u2 * q * s - u1 * s * a2 * a2 + a1 * u2 * q - a1 * a2 * a2 := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub]
    have m1 : u1 * s * (u2 * q) = u1 * u2 * q * s := by
      calc u1 * s * (u2 * q) = u1 * (s * (u2 * q)) := Int.mul_assoc _ _ _
        _ = u1 * ((u2 * q) * s) := by rw [Int.mul_comm s (u2 * q)]
        _ = (u1 * (u2 * q)) * s := (Int.mul_assoc _ _ _).symm
        _ = u1 * u2 * q * s := by rw [← Int.mul_assoc u1 u2 q]
    have m2 : u1 * s * (a2 * a2) = u1 * s * a2 * a2 := (Int.mul_assoc _ _ _).symm
    have m3 : a1 * (u2 * q) = a1 * u2 * q := (Int.mul_assoc _ _ _).symm
    have m4 : a1 * (a2 * a2) = a1 * a2 * a2 := (Int.mul_assoc _ _ _).symm
    rw [m1, m2, m3, m4]
    omega
  have e2 : (u2 * s + a2) * (u1 * q - a1 * a1) =
            u1 * u2 * q * s - u2 * s * a1 * a1 + a2 * u1 * q - a1 * a1 * a2 := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub]
    have m1 : u2 * s * (u1 * q) = u1 * u2 * q * s := by
      calc u2 * s * (u1 * q) = u2 * (s * (u1 * q)) := Int.mul_assoc _ _ _
        _ = u2 * ((u1 * q) * s) := by rw [Int.mul_comm s (u1 * q)]
        _ = (u2 * (u1 * q)) * s := (Int.mul_assoc _ _ _).symm
        _ = ((u2 * u1) * q) * s := by rw [← Int.mul_assoc u2 u1 q]
        _ = u1 * u2 * q * s := by rw [Int.mul_comm u2 u1]
    have m2 : u2 * s * (a1 * a1) = u2 * s * a1 * a1 := (Int.mul_assoc _ _ _).symm
    have m3 : a2 * (u1 * q) = a2 * u1 * q := (Int.mul_assoc _ _ _).symm
    have m4 : a2 * (a1 * a1) = a1 * a1 * a2 := Int.mul_comm _ _
    rw [m1, m2, m3, m4]
    omega
  have r1 : a1 * (q + a1 * s) * u2 = a1 * u2 * q + u2 * s * a1 * a1 := by
    rw [Int.mul_add, Int.add_mul]
    have c1 : a1 * q * u2 = a1 * u2 * q := by
      rw [Int.mul_assoc, Int.mul_comm q u2, ← Int.mul_assoc]
    have c2 : a1 * (a1 * s) * u2 = u2 * s * a1 * a1 := by
      calc a1 * (a1 * s) * u2 = (a1 * a1) * s * u2 := by rw [← Int.mul_assoc a1 a1 s]
        _ = (a1 * a1) * (s * u2) := Int.mul_assoc _ _ _
        _ = (s * u2) * (a1 * a1) := Int.mul_comm _ _
        _ = (u2 * s) * (a1 * a1) := by rw [Int.mul_comm s u2]
        _ = u2 * s * a1 * a1 := (Int.mul_assoc _ _ _).symm
    rw [c1, c2]
  have r2 : a2 * (q + a2 * s) * u1 = a2 * u1 * q + u1 * s * a2 * a2 := by
    rw [Int.mul_add, Int.add_mul]
    have c1 : a2 * q * u1 = a2 * u1 * q := by
      rw [Int.mul_assoc, Int.mul_comm q u1, ← Int.mul_assoc]
    have c2 : a2 * (a2 * s) * u1 = u1 * s * a2 * a2 := by
      calc a2 * (a2 * s) * u1 = (a2 * a2) * s * u1 := by rw [← Int.mul_assoc a2 a2 s]
        _ = (a2 * a2) * (s * u1) := Int.mul_assoc _ _ _
        _ = (s * u1) * (a2 * a2) := Int.mul_comm _ _
        _ = (u1 * s) * (a2 * a2) := by rw [Int.mul_comm s u1]
        _ = u1 * s * a2 * a2 := (Int.mul_assoc _ _ _).symm
    rw [c1, c2]
  have r3 : a1 * a2 * (a1 - a2) = a1 * a1 * a2 - a1 * a2 * a2 := by
    rw [Int.mul_sub]
    have c1 : a1 * a2 * a1 = a1 * a1 * a2 := by
      rw [Int.mul_assoc, Int.mul_comm a2 a1, ← Int.mul_assoc]
    rw [c1]
  rw [e1, e2, r1, r2, r3]
  omega

/-- 5. Exact e-syzygy factorization: (a3 - a1)*t12 = (a2 - a1)*t13 - a1*e. -/
theorem e_syzygy_factorization (a1 a2 a3 t12 t13 t23 e : Int)
    (hsyz : a3 * t12 = a2 * t13 - a1 * t23)
    (he : e = t12 + t23 - t13) :
    (a3 - a1) * t12 = (a2 - a1) * t13 - a1 * e := by
  have h1 : (a3 - a1) * t12 = a3 * t12 - a1 * t12 := Int.sub_mul a3 a1 t12
  have h2 : (a2 - a1) * t13 = a2 * t13 - a1 * t13 := Int.sub_mul a2 a1 t13
  have h3 : a1 * e = a1 * t12 + a1 * t23 - a1 * t13 := by
    rw [he, Int.mul_sub, Int.mul_add]
  rw [h1, hsyz, h2, h3]
  omega

/-- 6a. Difference-GCD divisibility from e-syzygy: g | (a2 - a1) and g | (a3 - a1) => g | (a1 * e). -/
theorem diff_gcd_divides_a1_e (g a1 a2 a3 t12 t13 t23 e : Int)
    (hsyz : a3 * t12 = a2 * t13 - a1 * t23)
    (he : e = t12 + t23 - t13)
    (h12 : g ∣ (a2 - a1))
    (h13 : g ∣ (a3 - a1)) :
    g ∣ (a1 * e) := by
  rcases h12 with ⟨u, hu⟩
  rcases h13 with ⟨v, hv⟩
  have hfac := e_syzygy_factorization a1 a2 a3 t12 t13 t23 e hsyz he
  refine ⟨u * t13 - v * t12, ?_⟩
  have h1 : g * (u * t13 - v * t12) = (g * u) * t13 - (g * v) * t12 := by
    rw [Int.mul_sub, Int.mul_assoc, Int.mul_assoc]
  rw [h1, ← hu, ← hv]
  omega

/-- 6b. Bilinear determinant divisibility: (dh * dp) | e from e = (h2-h1)*(p3-p1) - (h3-h1)*(p2-p1). -/
theorem det_diff_gcd_divides_e (dh dp h1 h2 h3 p1 p2 p3 e : Int)
    (hdet : e = (h2 - h1) * (p3 - p1) - (h3 - h1) * (p2 - p1))
    (hh12 : dh ∣ (h2 - h1)) (hh13 : dh ∣ (h3 - h1))
    (hp12 : dp ∣ (p2 - p1)) (hp13 : dp ∣ (p3 - p1)) :
    (dh * dp) ∣ e := by
  rcases hh12 with ⟨u1, hu1⟩
  rcases hh13 with ⟨u2, hu2⟩
  rcases hp12 with ⟨v1, hv1⟩
  rcases hp13 with ⟨v2, hv2⟩
  refine ⟨u1 * v2 - u2 * v1, ?_⟩
  rw [hdet, hu1, hu2, hv1, hv2, Int.mul_sub]
  have c1 : dh * u1 * (dp * v2) = dh * dp * (u1 * v2) := by
    calc dh * u1 * (dp * v2) = dh * (u1 * (dp * v2)) := Int.mul_assoc _ _ _
      _ = dh * ((u1 * dp) * v2) := by rw [← Int.mul_assoc u1 dp v2]
      _ = dh * ((dp * u1) * v2) := by rw [Int.mul_comm u1 dp]
      _ = dh * (dp * (u1 * v2)) := by rw [Int.mul_assoc dp u1 v2]
      _ = dh * dp * (u1 * v2) := (Int.mul_assoc _ _ _).symm
  have c2 : dh * u2 * (dp * v1) = dh * dp * (u2 * v1) := by
    calc dh * u2 * (dp * v1) = dh * (u2 * (dp * v1)) := Int.mul_assoc _ _ _
      _ = dh * ((u2 * dp) * v1) := by rw [← Int.mul_assoc u2 dp v1]
      _ = dh * ((dp * u2) * v1) := by rw [Int.mul_comm u2 dp]
      _ = dh * (dp * (u2 * v1)) := by rw [Int.mul_assoc dp u2 v1]
      _ = dh * dp * (u2 * v1) := (Int.mul_assoc _ _ _).symm
  rw [c1, c2]

/-- 7. Exact relaxed-vs-full equivalence identity: q*(m + h) = (m*q + s) + a*(m*s + 1). -/
theorem relaxed_vs_full_equiv_id (q s a m h : Int)
    (hrel : h * q = (a * m + 1) * s + a) :
    q * (m + h) = (m * q + s) + a * (m * s + 1) := by
  have eL : q * (m + h) = m * q + h * q := by
    rw [Int.mul_add, Int.mul_comm q m, Int.mul_comm q h]
  have e1 : (a * m + 1) * s = a * (m * s) + s := by
    rw [Int.add_mul, Int.one_mul, Int.mul_assoc]
  have e2 : a * (m * s + 1) = a * (m * s) + a := by
    rw [Int.mul_add, Int.mul_one]
  rw [eL, hrel, e1, e2]
  omega

/-- 8. Exact integer-scaled dual certificate identity for G_2 <= K (5*V0 - 7*B1 - 6*R = 4*x + y + z - w). -/
theorem dual_cert_K_ge_G2 (x y z w : Int) :
    5 * (x + y + z + 3 * w) - 7 * (y + w) - (x - 3 * y + 4 * z + 9 * w) =
      4 * x + y + z - w := by
  omega

/-- 9. Exact integer-scaled dual certificate for g_b <= 2/31 (without R, M < AC):
    4*(y-z) + 16*V0 - 11*B2 - 7*(BM^2/(AD)) - 24*P_ac = 31*g (in scaled coordinates). -/
theorem dual_cert_gb_noR (x y z w g : Int) :
    4 * (y - z) + 16 * (x + y + z + 3 * w) - 11 * (x - y + 2 * w)
      - 7 * (-x + y + 2 * w - g) - 12 * (x + 2 * y + z + w - 2 * g) =
      31 * g := by
  omega

/-- 10. Exact integer-scaled dual certificate for g_b <= 6/97 (with R, M < AC):
    56*V0 - 29*B2 - 17*(BM^2/(AD)) - 4*(6R) - 40*(2*P_ac) = 97*g. -/
theorem dual_cert_gb_withR (x y z w g : Int) :
    56 * (x + y + z + 3 * w) - 29 * (x - y + 2 * w) - 17 * (-x + y + 2 * w - g)
      - 4 * (x - 3 * y + 4 * z + 9 * w) - 40 * (x + 2 * y + z + w - 2 * g) =
      97 * g := by
  omega

/-- 11. Exact integer-scaled dual certificate for g_c <= 1/13 (without R, M < AB):
    13*V0 - 15*B1 - 8*B2 - (CM^2/(AD)) - 6*(2*P_ab) = 13*g. -/
theorem dual_cert_gc_noR (x y z w g : Int) :
    13 * (x + y + z + 3 * w) - 15 * (y + w) - 8 * (x - y + 2 * w)
      - (-x + z + 2 * w - g) - 6 * (x + y + 2 * z + w - 2 * g) =
      13 * g := by
  omega

/-- 12. Exact integer-scaled dual certificate for G_2 <= 2/39 (with R, no U/V):
    33*V0 - 37*B1 - 2*B2 - 5*(6R) = 26*(x + (y+z+w)/2) = 13*(2x + y + z + w). -/
theorem dual_cert_G2_cap (x y z w : Int) :
    33 * (x + y + z + 3 * w) - 37 * (y + w) - 2 * (x - y + 2 * w)
      - 5 * (x - 3 * y + 4 * z + 9 * w) =
      13 * (2 * x + y + z + w) := by
  omega

end TrackBIntEqIdentities

#print axioms TrackBIntEqIdentities.k_shift_s_identity
#print axioms TrackBIntEqIdentities.k_shift_q_plus_as_identity
#print axioms TrackBIntEqIdentities.shared_k_positivity
#print axioms TrackBIntEqIdentities.u_rational_pair_identity
#print axioms TrackBIntEqIdentities.e_syzygy_factorization
#print axioms TrackBIntEqIdentities.diff_gcd_divides_a1_e
#print axioms TrackBIntEqIdentities.det_diff_gcd_divides_e
#print axioms TrackBIntEqIdentities.relaxed_vs_full_equiv_id
#print axioms TrackBIntEqIdentities.dual_cert_K_ge_G2
#print axioms TrackBIntEqIdentities.dual_cert_gb_noR
#print axioms TrackBIntEqIdentities.dual_cert_gb_withR
#print axioms TrackBIntEqIdentities.dual_cert_gc_noR
#print axioms TrackBIntEqIdentities.dual_cert_G2_cap
