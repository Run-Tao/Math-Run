import Std

/-!
# Antigravity Round 4 — Consolidated Lean 4.19.0 Formal Certificate

Covers exact finite integer identities, polynomial/Hensel/divisibility identities,
bilinear matrix identities, and exact rational/piecewise-linear exponent inequalities
for both Round 4 tracks:
- `Antigravity-R4-TrackB-OrderGram.md` (Theorems 1–3, Corollaries 1A–1C, Barrier 3)
- `Antigravity-R4-TrackA-Bilinear.md`  (Theorems A1–A5)

Scope disclaimer: No analytic/asymptotic estimate (Poisson summation, Fejér/Vaaler
kernels, Minkowski, Weil/Bombieri–Weil, Brill–Gordan/Mahler, Bézout) is formalized
here, and no improvement below global `12/35` is claimed.
Standard axioms only (`propext`, `Quot.sound`, `Classical.choice`).
-/

namespace AntigravityR4Certs
set_option maxHeartbeats 2000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))

/-! ## Part I — Track B: Mod-a^2 Decoupling, Hensel, Fiber-Lift, Matrix M, Margins -/

namespace TrackB

-- Lemma 1.1(1), Eq. (1.1): exact mod-a^2 decoupling identity.
theorem mod_a2_decoupling_id (a b c : Int) :
    (b + c + a) * b ^ 2 * c ^ 2 -
      (b * c + a * (b + c)) * (b * c * (b + c) - a * (b ^ 2 + b * c + c ^ 2)) =
    a ^ 2 * (b + c) * (b ^ 2 + b * c + c ^ 2) := by poly_int

-- Lemma 1.1(2), Eq. (1.3): exact Hensel shift divisibility mod a^2 (zero m*r cross term).
theorem hensel_shift_mod_a2_div (a b0 c0 m r : Int) :
    let b1 := b0 + a * m
    let c1 := c0 + a * r
    let Q0 := b0 * c0 + a * (b0 + c0)
    let Q1 := b1 * c1 + a * (b1 + c1)
    a ^ 2 ∣ ((b1 + c1 + a) * Q0 - (b0 + c0 + a) * Q1) * b0 ^ 2 * c0 ^ 2 +
        a * (c0 ^ 2 * m + b0 ^ 2 * r) * Q0 * Q1 := by
  dsimp only
  refine ⟨a ^ 2 * b0 ^ 3 * m * r ^ 2 + a ^ 2 * b0 ^ 3 * m * r + a ^ 2 * b0 ^ 3 * r ^ 2 +
          a ^ 2 * b0 ^ 2 * c0 * m * r ^ 2 + a ^ 2 * b0 ^ 2 * c0 * m * r + a ^ 2 * b0 ^ 2 * c0 * r ^ 2 +
          a ^ 2 * b0 * c0 ^ 2 * m ^ 2 * r + a ^ 2 * b0 * c0 ^ 2 * m ^ 2 + a ^ 2 * b0 * c0 ^ 2 * m * r +
          a ^ 2 * c0 ^ 3 * m ^ 2 * r + a ^ 2 * c0 ^ 3 * m ^ 2 + a ^ 2 * c0 ^ 3 * m * r +
          a * b0 ^ 4 * r ^ 2 + a * b0 ^ 4 * r + a * b0 ^ 3 * c0 * m * r ^ 2 +
          2 * a * b0 ^ 3 * c0 * m * r + 2 * a * b0 ^ 3 * c0 * r ^ 2 + 2 * a * b0 ^ 3 * c0 * r +
          a * b0 ^ 2 * c0 ^ 2 * m * r + a * b0 * c0 ^ 3 * m ^ 2 * r +
          2 * a * b0 * c0 ^ 3 * m ^ 2 + 2 * a * b0 * c0 ^ 3 * m * r + 2 * a * b0 * c0 ^ 3 * m +
          a * c0 ^ 4 * m ^ 2 + a * c0 ^ 4 * m + b0 ^ 4 * c0 * r ^ 2 + 2 * b0 ^ 4 * c0 * r +
          b0 ^ 3 * c0 ^ 2 * r + b0 ^ 2 * c0 ^ 3 * m + b0 * c0 ^ 4 * m ^ 2 + 2 * b0 * c0 ^ 4 * m, ?_⟩
  poly_int

-- Lemma 1.1(3): k-free edge identities (b+c)*U - (h*b^2+a) = h*Q - N and symmetric V.
theorem kfree_U_identity (a b c h k : Int) :
    (b + c) * (h * (a + b) - (1 + a ^ 2 * k)) - (h * b ^ 2 + a) =
    h * (b * c + a * (b + c)) - (1 + a ^ 2 * k) * (b + c) - a := by poly_int

theorem kfree_V_identity (a b c h k : Int) :
    (b + c) * (h * (a + c) - (1 + a ^ 2 * k)) - (h * c ^ 2 + a) =
    h * (b * c + a * (b + c)) - (1 + a ^ 2 * k) * (b + c) - a := by poly_int

-- Lemma 1.1(3), Eq. (1.5): exact identity witnessing gcd(a, G) | 3 (G = gcd(2mb+1, 2mc+1)).
theorem gcd_a_G_six_mb (a b c m k : Int) :
    let R := k * a * b * c - m * (a * b + b * c + c * a) - (a + b + c)
    let g1 := 2 * m * b + 1
    let g2 := 2 * m * c + 1
    2 * m * (2 * (a * (k * b * c - m * (b + c) - 1) - R) - c * g1) - (g2 - g1) =
    6 * m * b := by
  dsimp only
  poly_int

theorem gcd_a_G_dvd_3 (a b c m k d : Int)
    (hR : k * a * b * c - m * (a * b + b * c + c * a) - (a + b + c) = 0)
    (ha : d ∣ a) (hg1 : d ∣ 2 * m * b + 1) (hg2 : d ∣ 2 * m * c + 1) :
    d ∣ 3 := by
  have h6mb : d ∣ 6 * m * b := by
    have hid := gcd_a_G_six_mb a b c m k
    dsimp only at hid
    rw [hR] at hid
    rw [← hid]
    have hA : d ∣ 2 * (a * (k * b * c - m * (b + c) - 1) - 0) := by
      rcases ha with ⟨u, hu⟩
      refine ⟨2 * u * (k * b * c - m * (b + c) - 1), ?_⟩
      rw [hu]; poly_int
    have hB : d ∣ c * (2 * m * b + 1) := by
      rcases hg1 with ⟨v, hv⟩
      refine ⟨c * v, ?_⟩
      rw [hv]; poly_int
    have hAB : d ∣ 2 * (a * (k * b * c - m * (b + c) - 1) - 0) - c * (2 * m * b + 1) :=
      Int.dvd_sub hA hB
    have h2mAB : d ∣ 2 * m * (2 * (a * (k * b * c - m * (b + c) - 1) - 0) - c * (2 * m * b + 1)) := by
      rcases hAB with ⟨w, hw⟩
      refine ⟨2 * m * w, ?_⟩
      rw [hw]; poly_int
    exact Int.dvd_sub h2mAB (Int.dvd_sub hg2 hg1)
  have h3 : (3 : Int) = 3 * (2 * m * b + 1) - 6 * m * b := by
    have : 3 * (2 * m * b + 1) = 6 * m * b + 3 := by poly_int
    omega
  rw [h3]
  have h3g1 : d ∣ 3 * (2 * m * b + 1) := by
    rcases hg1 with ⟨v, hv⟩
    refine ⟨3 * v, ?_⟩
    rw [hv]; poly_int
  exact Int.dvd_sub h3g1 h6mb

-- Theorem 2, Eq. (2.5): exact fiber-lift identity d*gcd(d,g0)*(g0/gcd(g0,d))^2*(a/lcm(g0,d)) = g0*a.
theorem thm2_fiber_lift_id (a g0 d : Nat) (hg0 : g0 > 0) (hlcm : Nat.lcm g0 d ∣ a) :
    d * Nat.gcd d g0 * (g0 / Nat.gcd g0 d) ^ 2 * (a / Nat.lcm g0 d) = g0 * a := by
  have hg_pos : Nat.gcd g0 d > 0 := Nat.gcd_pos_of_pos_left d hg0
  rw [Nat.gcd_comm d g0]
  have hq : Nat.gcd g0 d * (g0 / Nat.gcd g0 d) = g0 :=
    Nat.mul_div_cancel' (Nat.gcd_dvd_left g0 d)
  have ha : Nat.lcm g0 d * (a / Nat.lcm g0 d) = a := Nat.mul_div_cancel' hlcm
  have hgl : Nat.gcd g0 d * Nat.lcm g0 d = g0 * d := Nat.gcd_mul_lcm g0 d
  have hstep : d * Nat.gcd g0 d * (g0 / Nat.gcd g0 d) ^ 2 = g0 * Nat.lcm g0 d := by
    have h1 : Nat.gcd g0 d * (d * Nat.gcd g0 d * (g0 / Nat.gcd g0 d) ^ 2) =
              Nat.gcd g0 d * (g0 * Nat.lcm g0 d) := by
      calc Nat.gcd g0 d * (d * Nat.gcd g0 d * (g0 / Nat.gcd g0 d) ^ 2)
          = d * (Nat.gcd g0 d * (g0 / Nat.gcd g0 d)) ^ 2 := by
              simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.mul_one,
                Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
        _ = d * g0 ^ 2 := by rw [hq]
        _ = g0 * (g0 * d) := by
              simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.mul_one,
                Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
        _ = g0 * (Nat.gcd g0 d * Nat.lcm g0 d) := by rw [← hgl]
        _ = Nat.gcd g0 d * (g0 * Nat.lcm g0 d) := by
              simp only [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
    exact Nat.eq_of_mul_eq_mul_left hg_pos h1
  calc d * Nat.gcd g0 d * (g0 / Nat.gcd g0 d) ^ 2 * (a / Nat.lcm g0 d)
      = g0 * Nat.lcm g0 d * (a / Nat.lcm g0 d) := by rw [hstep]
    _ = g0 * (Nat.lcm g0 d * (a / Nat.lcm g0 d)) := Nat.mul_assoc _ _ _
    _ = g0 * a := by rw [ha]

-- Theorem 3: exact two-vector bilinear matrix M = [[q2, r], [-p, q1]] identities.
theorem thm3_det_M_eq_D (q1 q2 B m k p r : Int)
    (hDelta : 4 * q1 * q2 - B ^ 2 = 3 * m ^ 2 + 4 * k)
    (hp : 2 * p = m + B) (hr : 2 * r = m - B) :
    q1 * q2 + p * r = m ^ 2 + k := by
  have h4 : 4 * (q1 * q2 + p * r) = 4 * (m ^ 2 + k) := by
    calc 4 * (q1 * q2 + p * r)
        = 4 * q1 * q2 + (2 * p) * (2 * r) := by poly_int
      _ = 4 * q1 * q2 + (m + B) * (m - B) := by rw [hp, hr]
      _ = (4 * q1 * q2 - B ^ 2) + m ^ 2 := by poly_int
      _ = (3 * m ^ 2 + 4 * k) + m ^ 2 := by rw [hDelta]
      _ = 4 * (m ^ 2 + k) := by poly_int
  omega

theorem thm3_W_char_poly (q1 q2 p r m D : Int)
    (hpr : p + r = m) (hdet : q1 * q2 + p * r = D) :
    (p * p - q2 * q1 - m * p + D = 0) ∧
    (p * q2 + q2 * r - m * q2 = 0) ∧
    (-q1 * p - r * q1 + m * q1 = 0) ∧
    (-q1 * q2 + r * r - m * r + D = 0) := by
  refine ⟨by subst hpr; subst hdet; poly_int,
          by subst hpr; poly_int,
          by subst hpr; poly_int,
          by subst hpr; subst hdet; poly_int⟩

theorem thm3_cyclic_pairings (q1 q2 B m a p r y1 y2 z1 z2 : Int)
    (hp : 2 * p = m + B) (hr : 2 * r = m - B)
    (hdet : y1 * z2 - y2 * z1 = a)
    (hsym : 2 * q2 * y1 * z1 - B * (y1 * z2 + y2 * z1) + 2 * q1 * y2 * z2 = -(m * a + 2)) :
    (q2 * y1 * z1 + r * y1 * z2 - p * y2 * z1 + q1 * y2 * z2 = -1) ∧
    (q2 * z1 * y1 + r * z1 * y2 - p * z2 * y1 + q1 * z2 * y2 = -(m * a + 1)) := by
  have hma_eq : m * y1 * z2 - m * y2 * z1 = m * a := by
    rw [← hdet, Int.mul_sub, Int.mul_assoc, Int.mul_assoc]
  have hM1 : 2 * (q2 * y1 * z1 + r * y1 * z2 - p * y2 * z1 + q1 * y2 * z2) =
      (2 * q2 * y1 * z1 - B * (y1 * z2 + y2 * z1) + 2 * q1 * y2 * z2) + m * a := by
    calc 2 * (q2 * y1 * z1 + r * y1 * z2 - p * y2 * z1 + q1 * y2 * z2)
        = 2 * q2 * y1 * z1 + (2 * r) * y1 * z2 - (2 * p) * y2 * z1 + 2 * q1 * y2 * z2 := by poly_int
      _ = 2 * q2 * y1 * z1 + (m - B) * y1 * z2 - (m + B) * y2 * z1 + 2 * q1 * y2 * z2 := by rw [hp, hr]
      _ = (2 * q2 * y1 * z1 - B * (y1 * z2 + y2 * z1) + 2 * q1 * y2 * z2) +
          (m * y1 * z2 - m * y2 * z1) := by poly_int
      _ = (2 * q2 * y1 * z1 - B * (y1 * z2 + y2 * z1) + 2 * q1 * y2 * z2) + m * a := by rw [hma_eq]
  have hM2 : 2 * (q2 * z1 * y1 + r * z1 * y2 - p * z2 * y1 + q1 * z2 * y2) =
      (2 * q2 * y1 * z1 - B * (y1 * z2 + y2 * z1) + 2 * q1 * y2 * z2) - m * a := by
    calc 2 * (q2 * z1 * y1 + r * z1 * y2 - p * z2 * y1 + q1 * z2 * y2)
        = 2 * q2 * y1 * z1 + (2 * r) * z1 * y2 - (2 * p) * z2 * y1 + 2 * q1 * y2 * z2 := by poly_int
      _ = 2 * q2 * y1 * z1 + (m - B) * z1 * y2 - (m + B) * z2 * y1 + 2 * q1 * y2 * z2 := by rw [hp, hr]
      _ = (2 * q2 * y1 * z1 - B * (y1 * z2 + y2 * z1) + 2 * q1 * y2 * z2) -
          (m * y1 * z2 - m * y2 * z1) := by poly_int
      _ = (2 * q2 * y1 * z1 - B * (y1 * z2 + y2 * z1) + 2 * q1 * y2 * z2) - m * a := by rw [hma_eq]
  rw [hsym] at hM1 hM2
  refine ⟨by omega, by omega⟩

-- Exact rational exponent inequalities (∀ alpha, ∀ eta).
theorem thm1_budget_all_alpha_rat (D alphaN etaN : Int)
    (h1 : etaN ≤ alphaN) (h2 : alphaN ≤ D - etaN) :
    (12 * D - alphaN ≤ 12 * D - etaN) ∧ (11 * D + alphaN ≤ 12 * D - etaN) ∧
    (8 * D - alphaN ≤ 8 * D - etaN) ∧ (7 * D + alphaN ≤ 8 * D - etaN) := by omega

theorem thm1_open_nbhd_rat (D alphaN etaN : Int) (heta : etaN > 0)
    (h1 : etaN ≤ alphaN) (h2 : alphaN ≤ D - etaN) :
    let s := etaN -- 20 * sigma0 = etaN, units of 1 / (20 * D)
    (alphaN * 20 - 20 * D + 2 * s < 0) ∧
    (alphaN * 20 - 40 * D + 6 * s < 0) ∧
    (240 * D + 10 * s - 20 * alphaN ≤ 240 * D - 10 * etaN) ∧
    (440 * D + 5 * s + 40 * alphaN ≤ 480 * D - 20 * etaN) := by
  dsimp only; omega

theorem cor1a_pigeonhole_margins (D etaN : Int) (heta : etaN > 0) (heta_le : 10 * etaN ≤ D) :
    let one := 200 * D
    let eta := 200 * etaN
    let tau := 2 * etaN
    let etap := 50 * etaN
    let del0 := 25 * etaN
    (4 * del0 < one + eta - 2 * tau) ∧
    (one + etap + 3 * del0 < one + eta - 2 * tau) ∧
    (63 * (4 * D) < 2 * one - 2 * del0) ∧
    (2 * one < 43 * (10 * D)) := by
  dsimp only; omega

theorem thm2_all_cases_all_eta (D etaN : Int) (heta : etaN > 0) (heta_le : etaN ≤ D) :
    let beta := 2 * D - etaN
    (8 * D + 2 * beta ≤ 12 * D - 2 * etaN) ∧
    (7 * D + 2 * beta ≤ 12 * D - 2 * etaN) ∧
    (9 * D + beta ≤ 12 * D - 2 * etaN) ∧
    (6 * D + 2 * beta ≤ 12 * D - 2 * etaN) := by
  dsimp only; omega

theorem barrier3_prism_bound :
    (921954 ^ 2 < 85 * 100000 ^ 2) ∧
    (4 * (85 * 921954 - 478 * 100000) * 100 ^ 2 > 108 * 336 ^ 2 * 100000) := by
  decide

end TrackB

/-! ## Part II — Track A: Reciprocity, d=4 Quartic Dichotomy, (m,k_v) Hensel, Margins -/

namespace TrackA

-- Theorem A1(1): exact polynomial identities underlying tri-chart reciprocity.
theorem tri_chart_reciprocity_id1 (a b s : Int) :
    b ^ 2 * (s + a) - s * (b ^ 2 + a * b + a ^ 2) = -a * (b * (s - b) + a * s) := by
  poly_int

theorem tri_chart_reciprocity_id2 (a b c : Int) :
    a ^ 2 * (b + c) * (b ^ 2 + b * c + c ^ 2) - (b + c + a) * b ^ 2 * c ^ 2 =
    -(b * c + a * (b + c)) * (b * c * (b + c) - a * (b ^ 2 + b * c + c ^ 2)) := by
  poly_int

-- Theorem A3, Subcase 4(b): (al*d + be*e + ga)*(-r^3*d^2*e) has zero d^4, d*e^3, e^4, e^3 terms;
-- and c*(-v12*d + v11*e)^4 has d^4 coeff c*v12^4 and e^4 coeff c*v11^4.
theorem d4_quartic_vanishing_expansion (al be ga r d e : Int) :
    (al * d + be * e + ga) * (-r ^ 3 * d ^ 2 * e) =
    (-al * r ^ 3) * d ^ 3 * e + (-be * r ^ 3) * d ^ 2 * e ^ 2 + (-ga * r ^ 3) * d ^ 2 * e := by
  poly_int

theorem d4_cy4_expansion (c v11 v12 d e : Int) :
    c * (-v12 * d + v11 * e) ^ 4 =
    (c * v12 ^ 4) * d ^ 4 + (-4 * c * v12 ^ 3 * v11) * d ^ 3 * e +
    (6 * c * v12 ^ 2 * v11 ^ 2) * d ^ 2 * e ^ 2 + (-4 * c * v12 * v11 ^ 3) * d * e ^ 3 +
    (c * v11 ^ 4) * e ^ 4 := by
  poly_int

-- Theorem A4: exact (b0 + a*m, c0 + a*(m + kv)) Hensel shift mod a^2 (derived from TrackB.hensel_shift_mod_a2_div).
theorem thmA4_hensel_mk_div (a b0 c0 m kv : Int) :
    let b1 := b0 + a * m
    let c1 := c0 + a * (m + kv)
    let Q0 := b0 * c0 + a * (b0 + c0)
    let Q1 := b1 * c1 + a * (b1 + c1)
    a ^ 2 ∣ ((b1 + c1 + a) * Q0 - (b0 + c0 + a) * Q1) * b0 ^ 2 * c0 ^ 2 +
        a * ((b0 ^ 2 + c0 ^ 2) * m + b0 ^ 2 * kv) * Q0 * Q1 := by
  dsimp only
  have h := TrackB.hensel_shift_mod_a2_div a b0 c0 m (m + kv)
  dsimp only at h
  have heq : c0 ^ 2 * m + b0 ^ 2 * (m + kv) = (b0 ^ 2 + c0 ^ 2) * m + b0 ^ 2 * kv := by poly_int
  rwa [heq] at h

-- Theorem A1 & A2 exact rational exponent thresholds and bulk barrier gaps (unit = 16).
theorem thmA1_resonant_and_sawtooth_margins :
    -- E_2^{TRUE}: 13/8 + 11/8 = 3, 13/8 + 5/4 = 23/8 < 3
    (26 + 22 = 48) ∧ (26 + 20 < 48) ∧
    -- N_{actual}(a) low-freq: 11/16 + 21/16 = 2, 11/16 + 5/4 = 31/16 < 2
    (11 + 21 = 32) ∧ (11 + 20 < 32) ∧
    -- N_{actual}(a) high-gcd theta = 3/8: 39/16 - (5/4)*(3/8) = 63/32 < 2, and 19/8 - 3/8 = 2
    (39 * 2 - 5 * 3 < 2 * 32) ∧ (19 - 3 = 2 * 8) ∧
    -- E_{2,cross}(a|u) factorable s: 7/2 < 15/4
    (14 < 15) ∧
    -- Barriers B1 (25/8 > 3), B2 (9/4 > 2), B3 (7/2 > 3, 19/8 > 2, 9/4 > 2)
    (25 > 24) ∧ (9 > 8) ∧ (7 > 6) ∧ (19 > 16) := by
  decide

-- Theorem A3: continuum comparison vs Round 3 thresholds (unit = 10^6).
theorem thmA3_beats_r3_and_walls :
    -- Relaxed E4: 0.488546 < 1/2 < 61/120
    (488546 * 2 < 1000000) ∧ (120 * 488546 < 61 * 1000000) ∧ (61 * 2 > 120) ∧
    -- Actual E_k: 0.386245 < 11/28 < 101/232
    (386245 * 28 < 11 * 1000000) ∧ (386245 * 232 < 101 * 1000000) := by
  decide

-- Theorem A4: E_{same-a}^{actual} threshold margins (per-a baseline 11, global baseline 15).
theorem thmA4_exponent_margins (D delN : Int) (hdel : delN > 0) (hdel_le : delN ≤ D) :
    -- Uniform per-a (d >= T^{1+del}): 12 - (1+del) <= 11 - del, 11 - (1+del)/2 < 11, 10 <= 11 - del
    (12 * D - (D + delN) ≤ 11 * D - delN) ∧
    (22 * D - (D + delN) < 22 * D) ∧
    (10 * D ≤ 11 * D - delN) ∧
    -- Uniform global (sum_{a, d|a} T^4/d * ... = T^16/d^2 + T^15/d^{3/2} + T^14/d):
    -- Wait: with sum_{d ~ D} (T^4/D)*(T^{12}/D) = T^{16}/D -> <= T^{15-del} for D >= T^{1+del}!
    (16 * D - (D + delN) ≤ 15 * D - delN) ∧
    (30 * D - (D + delN) < 30 * D) := by
  omega

-- Theorem A5: s = b+c roughness margins (eta/2 <= alpha <= 1 - eta, per-a A=T^4: 8-eta/2 = 4*(2-eta/8)).
theorem thmA5_s_roughness_margins (D alphaN etaN : Int) (heta : etaN > 0)
    (h1 : etaN ≤ 2 * alphaN) (h2 : alphaN ≤ D - etaN) :
    (16 * D - 2 * alphaN ≤ 16 * D - etaN) ∧
    (14 * D + 2 * alphaN ≤ 16 * D - etaN) ∧
    (8 * D - etaN / 2 = 4 * (2 * D) - etaN / 2) := by
  omega

end TrackA

end AntigravityR4Certs

#print axioms AntigravityR4Certs.TrackB.mod_a2_decoupling_id
#print axioms AntigravityR4Certs.TrackB.hensel_shift_mod_a2_div
#print axioms AntigravityR4Certs.TrackB.kfree_U_identity
#print axioms AntigravityR4Certs.TrackB.kfree_V_identity
#print axioms AntigravityR4Certs.TrackB.gcd_a_G_six_mb
#print axioms AntigravityR4Certs.TrackB.gcd_a_G_dvd_3
#print axioms AntigravityR4Certs.TrackB.thm2_fiber_lift_id
#print axioms AntigravityR4Certs.TrackB.thm3_det_M_eq_D
#print axioms AntigravityR4Certs.TrackB.thm3_W_char_poly
#print axioms AntigravityR4Certs.TrackB.thm3_cyclic_pairings
#print axioms AntigravityR4Certs.TrackB.thm1_budget_all_alpha_rat
#print axioms AntigravityR4Certs.TrackB.thm1_open_nbhd_rat
#print axioms AntigravityR4Certs.TrackB.cor1a_pigeonhole_margins
#print axioms AntigravityR4Certs.TrackB.thm2_all_cases_all_eta
#print axioms AntigravityR4Certs.TrackB.barrier3_prism_bound
#print axioms AntigravityR4Certs.TrackA.tri_chart_reciprocity_id1
#print axioms AntigravityR4Certs.TrackA.tri_chart_reciprocity_id2
#print axioms AntigravityR4Certs.TrackA.d4_quartic_vanishing_expansion
#print axioms AntigravityR4Certs.TrackA.d4_cy4_expansion
#print axioms AntigravityR4Certs.TrackA.thmA4_hensel_mk_div
#print axioms AntigravityR4Certs.TrackA.thmA1_resonant_and_sawtooth_margins
#print axioms AntigravityR4Certs.TrackA.thmA3_beats_r3_and_walls
#print axioms AntigravityR4Certs.TrackA.thmA4_exponent_margins
#print axioms AntigravityR4Certs.TrackA.thmA5_s_roughness_margins
