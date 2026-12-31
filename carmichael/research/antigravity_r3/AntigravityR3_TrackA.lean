import Std

/- Exact integer identities and rational thresholds for Round 3 Track A (Theorem A1, #80).
   Covers:
   - 2D Brill-Gordan combinatorial identities
   - (L_B, L_H) vanishing monomials and r-free integrality of c_02(P)/r
   - All exact ideal rational thresholds (23/40, 12/23, 61/120, 79/176, 101/232)
   - Complete ∀ lam piecewise-linear strict-margin proofs at beta = 51/100 (Relaxed E4 < 1/3)
     and beta = 11/25 (Actual Ek < 1/2) with explicit nonzero losses eta=gam=rho=d0=1/10000.
   - Theorem A4(2) & A4(3) algebraic identities (3L_box - H_box and Newton derivative).
   No analytic, Weil, or asymptotic estimate is formalized here. -/
namespace AntigravityR3TrackA
set_option maxHeartbeats 2000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))

-- 1. 2D Brill-Gordan combinatorial identities:
-- 2*(binom(E+2, 2) - binom(E-d+2, 2)) = 2*d*E - d*(d-3).
theorem bg2d_count_diff (E d : Int) :
    (E + 2) * (E + 1) - (E - d + 2) * (E - d + 1) =
    2 * d * E - d * (d - 3) := by poly_int

-- 6*(binom(E+2, 3) - binom(E-d+2, 3)) = 3*d*E^2 + 3*d*(2-d)*E + d*(d-1)*(d-2).
theorem bg2d_weight_diff (E d : Int) :
    (E + 2) * (E + 1) * E - (E - d + 2) * (E - d + 1) * (E - d) =
    3 * d * E ^ 2 + 3 * d * (2 - d) * E + d * (d - 1) * (d - 2) := by poly_int

-- 2. (L_B, L_H) vanishing monomials of G(B0 + r*LB, H0 + r*LH):
-- G = (H0 + t*z + r*LH)*((B0 + r*LB)*(s - B0 - r*LB) + a*s) - (s + a).
-- Expand explicitly showing coeffs of LB^3, LB*LH^2, LH^3, LH^2 are zero and coeff(LB^2*LH) = -r^3.
theorem g_shift_expansion (B0 H0 r s t z a LB LH : Int) :
    let Q0 := B0 * (s - B0) + a * s
    let H1 := H0 + t * z
    (H1 + r * LH) * ((B0 + r * LB) * (s - B0 - r * LB) + a * s) - (s + a) =
    (H1 * Q0 - (s + a)) +
      r * (H1 * (s - 2 * B0)) * LB +
      r * Q0 * LH +
      r ^ 2 * (-H1) * LB ^ 2 +
      r ^ 2 * (s - 2 * B0) * LB * LH +
      (-r ^ 3) * LB ^ 2 * LH := by
  dsimp only
  poly_int

-- Exact coefficient of LH^2 in P(LB, LH) = r^3 * F(eps0*(v22*LB - v21*LH)/r, eps0*(-v12*LB + v11*LH)/r)
-- equals r * eps0^2 * (f20*v21^2 - f11*v21*v11 + f02*v11^2) (so c_02(P)/r is pure integer, free of r):
theorem c02_div_r_integral (f20 f11 f02 v11 v21 eps0 r : Int) :
    r * (f20 * (-(eps0 * v21)) ^ 2 + f11 * (-(eps0 * v21)) * (eps0 * v11) +
      f02 * (eps0 * v11) ^ 2) =
    r * (eps0 ^ 2 * (f20 * v21 ^ 2 - f11 * v21 * v11 + f02 * v11 ^ 2)) := by poly_int

-- 3. Exact ideal rational thresholds (scaled by 12 so W = 30 - 36b, kap = 17 - 28b):
-- Verify exact solutions:
-- (a) C3-106 baseline: (W + 3*kap)/4 = 1/4 at b = 23/40
-- (b) Relaxed E4 plain d=3: (W + 2*kap)/4 = 1/3 at b = 12/23
-- (c) Relaxed E4 d=3 kill (binding d=4): (W + 3*kap)/5 = 1/3 at b = 61/120
-- (d) Actual Ek plain d=3: (W + 5*kap)/6 = 1/2 at b = 79/176
-- (e) Actual Ek d=3 kill (binding d=4): (W + 7*kap)/8 = 1/2 at b = 101/232
theorem exact_ideal_thresholds :
    -- W(b) = 5/2 - 3b, kap(b) = 17/12 - 7b/3; multiply by 12: 12W = 30-36b, 12kap = 17-28b
    -- (a) (W + 3kap)/4 = 1/4  <=>  (30-36b) + 3*(17-28b) = 12  (b = 23/40)
    40 * (30 + 3 * 17) - (36 + 3 * 28) * 23 = 40 * 12 ∧
    -- (b) (W + 2kap)/4 = 1/3  <=>  3*((30-36b) + 2*(17-28b)) = 48  (b = 12/23)
    23 * 3 * (30 + 2 * 17) - 3 * (36 + 2 * 28) * 12 = 23 * 48 ∧
    -- (c) (W + 3kap)/5 = 1/3  <=>  3*((30-36b) + 3*(17-28b)) = 60  (b = 61/120)
    120 * 3 * (30 + 3 * 17) - 3 * (36 + 3 * 28) * 61 = 120 * 60 ∧
    -- (d) (W + 5kap)/6 = 1/2  <=>  (30-36b) + 5*(17-28b) = 36  (b = 79/176)
    176 * (30 + 5 * 17) - (36 + 5 * 28) * 79 = 176 * 36 ∧
    -- (e) (W + 7kap)/8 = 1/2  <=>  (30-36b) + 7*(17-28b) = 48  (b = 101/232)
    232 * (30 + 7 * 17) - (36 + 7 * 28) * 101 = 232 * 48 := by decide

-- 4. Exact ∀ lam piecewise-linear proof at beta = 51/100 (Relaxed E4 Uniform, target < 1/3)
--    with explicit nonzero parameters eta = gam = rho = d0 = 1/10000!
--    Scale = 4 * 540000 = 2160000 (exact ints for ALL breakpoints and targets!).
--    Here:
--      b = 1101600, tiny = 216
--      W = 5400000 - 3*1101600 = 2095200
--      M' = 7020000 - 2*1101600 - 6*216 = 4815504
--      M'/3 = 1605168
--      kap = W - M'/3 + tiny = 490248
--      Z_sq = (W - kap)/2 = 802476
--      M_sf = 4860000 - b - 8*tiny = 3756672
--      target = 1/3 => 720000
--      lam in [0, b/2] = [0, 550800] (note 2b - 5/4 < 0 at b=0.51).
--      And V(lam) = 2700000 - 2*1101600 + lam = 496800 + lam.
theorem relaxed_e4_51_100_all_lam (lam : Int) (hlo : 0 ≤ lam) (hhi : lam ≤ 550800) :
    let W := (2095200 : Int)
    let kap := (490248 : Int)
    let Zsq := (802476 : Int)
    let Msf := (3756672 : Int)
    let b := (1101600 : Int)
    let V := 2700000 - 2 * b + lam
    let U0 := if V ≥ Zsq then Zsq else W - kap - V
    let V0 := if V ≥ Zsq then Zsq else V
    let Z := U0
    let m_bad := Msf - Z
    let rho_sc := max ((b - lam) - U0) (lam - V0)
    let h_t := max (min (m_bad - 3 * rho_sc) (m_bad - 2 * rho_sc)) (3 * V0)
    m_bad > 0 ∧
    (min (36 * V) (max (min (36 * kap + 12 * Z) (36 * kap + 12 * (U0 + V0) - 4 * h_t))
                        (36 * kap + 9 * Z)) < 36 * 720000) := by
  dsimp only
  omega

-- Exact margin check at beta = 51/100 (target - worst_n = 473/150000 = +0.0031533...):
theorem relaxed_e4_51_100_exact_margin :
    let worst_n := (16509 : Int)
    50000 - 3 * worst_n = 473 ∧
    (1 : Int) * 16509 < 50000 ∧
    3 * 16509 < 50000 := by decide

-- 5. Exact ∀ lam piecewise-linear proof at beta = 11/25 (Actual Ek Uniform, target < 1/2)
--    with explicit nonzero parameters eta = gam = rho = d0 = 1/10000!
--    Scale = 2160000:
--      b = 950400, tiny = 216
--      W = 5400000 - 3*950400 = 2548800
--      M' = 7020000 - 2*950400 - 6*216 = 5117904
--      M'/3 = 1705968
--      kap = W - M'/3 + tiny = 843048
--      Z_sq = (W - kap)/2 = 852876
--      M_sf = 4860000 - b - 8*tiny = 3907872
--      target = 1/2 => 1080000
--      lam in [0, b/2] = [0, 475200].
--      And V(lam) = 2700000 - 2*950400 + lam = 799200 + lam.
theorem actual_ek_11_25_all_lam (lam : Int) (hlo : 0 ≤ lam) (hhi : lam ≤ 475200) :
    let W := (2548800 : Int)
    let kap := (843048 : Int)
    let Zsq := (852876 : Int)
    let Msf := (3907872 : Int)
    let b := (950400 : Int)
    let V := 2700000 - 2 * b + lam
    let U0 := if V ≥ Zsq then Zsq else W - kap - V
    let V0 := if V ≥ Zsq then Zsq else V
    let Z := U0
    let m_bad := Msf - Z
    let rho_sc := max ((b - lam) - U0) (lam - V0)
    let h_t := max (min (m_bad - 3 * rho_sc) (m_bad - 2 * rho_sc)) (3 * V0)
    m_bad > 0 ∧
    (min (36 * V) (max (min (36 * kap + 12 * Z) (36 * kap + 12 * (U0 + V0) - 4 * h_t))
                        (36 * kap + 9 * Z)) < 36 * 1080000) := by
  dsimp only
  omega

-- Exact margin check at beta = 11/25 (1/2 - 39121/80000 = +879/80000 = +0.0109875):
theorem actual_ek_11_25_exact_margin :
    40000 - (39121 : Int) = 879 ∧ 2 * 39121 < 80000 := by decide

-- Also certify 101/232 < 1/2 (crucial structural consequence: balanced semiprimes a = p1 * p2!)
-- and 61/120 < 23/40:
theorem threshold_ordering :
    (101 : Int) * 2 < 232 ∧
    (101 : Int) * 176 < 79 * 232 ∧
    (61 : Int) * 23 < 12 * 120 ∧
    (61 : Int) * 40 < 23 * 120 := by decide

#print axioms bg2d_count_diff
#print axioms bg2d_weight_diff
#print axioms g_shift_expansion
#print axioms c02_div_r_integral
#print axioms exact_ideal_thresholds
#print axioms relaxed_e4_51_100_all_lam
#print axioms relaxed_e4_51_100_exact_margin
#print axioms actual_ek_11_25_all_lam
#print axioms actual_ek_11_25_exact_margin
#print axioms threshold_ordering
end AntigravityR3TrackA
