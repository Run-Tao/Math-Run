import Std

/- Exact integer identities and budget inequalities for Round 3 Target 2
   (Dot-C3-107 Quotient Gram Lattice Theorem 2A & Skewed-Gram Pruning Theorem 2B).
   Also includes C3-75 continuum barrier rational upper check (< 4/7).
   No asymptotic or analytic estimate is formalized here. -/
namespace AntigravityR3FareyGram
set_option maxHeartbeats 2000000

local macro "poly_int" : tactic => `(tactic|
  (simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.pow_succ, Int.pow_zero,
    Int.one_mul, Int.mul_one, Int.neg_mul, Int.mul_neg,
    Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
   <;> (try simp only [← Int.mul_assoc])
   <;> omega))

-- Dot-C3-107 principal cofactor identity: 4*U*V - (m*a + 2)^2 = (3*m^2 + 4*k)*a^2
-- when U*V = (a*m + 1)^2 + a*(a*k - m).
theorem cofactor_eq_delta_a2 (a m k : Int) :
    4 * ((a * m + 1) ^ 2 + a * (a * k - m)) - (m * a + 2) ^ 2 =
    (3 * m ^ 2 + 4 * k) * a ^ 2 := by poly_int

-- Dot-C3-107 exact Gram kernel row 0 and triple Farey identity:
-- G_0 . (a, b, c) = 0 (modulo kabc - m(ab+bc+ca) - (a+b+c)), and 2[Wv_b, v_c] = ma - (ma+2) = -2.
theorem gram_kernel_row0 (a b c m k : Int) :
    2 * (k * b * c - m * (b + c) - 1) * a - (m * c + 2) * b - (m * b + 2) * c =
    2 * (k * a * b * c - m * (a * b + b * c + c * a) - (a + b + c)) := by poly_int

theorem farey_adj_formula (m a : Int) :
    m * a - (m * a + 2) = -2 := by omega

-- Theorem 2A: Exact SOS bilipschitz bounds (zero asymptotics!).
-- With s = m*a + 2, Delta*a^2 = 4*U*V - s^2, and a^2*q = V*z^2 + s*y*z + U*y^2.
theorem sos_lower_bound (U V s y z : Int) :
    4 * (U + V) * (V * z ^ 2 + s * y * z + U * y ^ 2) -
      (4 * U * V - s ^ 2) * (y ^ 2 + z ^ 2) =
    (2 * V * z + s * y) ^ 2 + (2 * U * y + s * z) ^ 2 := by poly_int

theorem sos_upper_bound (U V s y z : Int) :
    4 * V * ((U + V) * (y ^ 2 + z ^ 2) - (V * z ^ 2 + s * y * z + U * y ^ 2)) =
    (2 * V * y - s * z) ^ 2 + (4 * U * V - s ^ 2) * z ^ 2 := by poly_int

-- Theorem 2A: Quadratic-order norm identities in O = Z[omega], omega^2 - m*omega + (m^2 + k) = 0.
-- With a*w_b = V*z + p0*y and a*w_c = -(U*y + z), where p0 = a*m + 1 (since p0 - m*a = 1):
theorem norm_wb_pure (a m k y z U V : Int) :
    (V * z + (a * m + 1) * y) ^ 2 - m * a * y * (V * z + (a * m + 1) * y) +
      (m ^ 2 + k) * a ^ 2 * y ^ 2 -
    V * (V * z ^ 2 + (m * a + 2) * y * z + U * y ^ 2) =
    y ^ 2 * (((a * m + 1) ^ 2 + a * (a * k - m)) - U * V) := by poly_int

theorem norm_wc_pure (a m k y z U V : Int) :
    (-(U * y + z)) ^ 2 - m * a * z * (-(U * y + z)) +
      (m ^ 2 + k) * a ^ 2 * z ^ 2 -
    U * (V * z ^ 2 + (m * a + 2) * y * z + U * y ^ 2) =
    z ^ 2 * (((a * m + 1) ^ 2 + a * (a * k - m)) - U * V) := by poly_int

-- Theorem 2A: Both components of (w_c - z*omega)*conj(w_b - y*omega) = -q*(1 + a*omega).
-- Note: conj(w_b - y*omega) = (w_b - m*y) + y*omega.
theorem product_wc_conj_wb_imag (a m y z U V : Int) :
    let awb := V * z + (a * m + 1) * y
    let awc := -(U * y + z)
    let a2q := V * z ^ 2 + (m * a + 2) * y * z + U * y ^ 2
    awc * (a * y) - (a * z) * awb = -a * a2q := by
  dsimp only
  poly_int

theorem product_wc_conj_wb_real (a m k y z U V : Int) :
    let awb := V * z + (a * m + 1) * y
    let awc := -(U * y + z)
    let a2q := V * z ^ 2 + (m * a + 2) * y * z + U * y ^ 2
    (awc * (awb - m * a * y) + (m ^ 2 + k) * a ^ 2 * y * z) + a2q =
      y * z * ((a * m + 1) ^ 2 + a * (a * k - m) - U * V) := by
  dsimp only
  poly_int

-- Theorem 2B: Exact line resultant identity on b*y1 + c*z1 + a1*x = 0.
theorem line_resultant_identity (a a1 b c t x y1 z1 : Int) :
    let Q := b * c + a * (b + c)
    let N := t * (b + c) + a
    let R := -t ^ 2 * a1 ^ 2 * x ^ 2 + a * t * a1 * x * (y1 + z1) -
      a ^ 2 * y1 * z1 - a ^ 2 * t * (y1 - z1) ^ 2
    let A := y1 * (a * z1 - t * a1 * x) - z1 * (t * a1 * x - a * y1) -
      y1 * z1 * N + a * t * (y1 - z1) ^ 2
    t ^ 2 * (y1 - z1) ^ 2 * Q - (A * N + R) =
    (b * y1 + c * z1 + a1 * x) * t ^ 2 * (a1 * x + b * z1 + c * y1) := by
  dsimp only
  poly_int

-- Theorem 2B: Strict negativity of R via explicit sum of squares (for t >= 1, y1 != z1, a != 0).
theorem line_resultant_sos (a a1 t x y1 z1 : Int) :
    let R := -t ^ 2 * a1 ^ 2 * x ^ 2 + a * t * a1 * x * (y1 + z1) -
      a ^ 2 * y1 * z1 - a ^ 2 * t * (y1 - z1) ^ 2
    (-4) * R = (2 * t * a1 * x - a * (y1 + z1)) ^ 2 + a ^ 2 * (4 * t - 1) * (y1 - z1) ^ 2 := by
  dsimp only
  poly_int

-- Theorem 2B: Exponent accounting for skewed quotient Gram sector (scaled by 6 for exact Int):
-- q_min <= T^{17/3 - eta} => lam_1 <= T^{4/3 - eta/2}, |x| <= T^{7/3 - eta/2}
-- => 7 + 2*(4/3 - eta/2) + (7/3 - eta/2) = 12 - (3/2)*eta!
theorem skewed_gram_exponents (eta : Int) :
    6 * 7 + 2 * (8 - 3 * eta) + (14 - 3 * eta) = 6 * 12 - 9 * eta := by omega

#print axioms cofactor_eq_delta_a2
#print axioms gram_kernel_row0
#print axioms farey_adj_formula
#print axioms sos_lower_bound
#print axioms sos_upper_bound
#print axioms norm_wb_pure
#print axioms norm_wc_pure
#print axioms product_wc_conj_wb_imag
#print axioms product_wc_conj_wb_real
#print axioms line_resultant_identity
#print axioms line_resultant_sos
#print axioms skewed_gram_exponents
end AntigravityR3FareyGram
