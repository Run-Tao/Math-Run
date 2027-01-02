/-
  Round 7 Track A (`track-a-disp`): Core Lean 4.19 Algebraic Certificates.
  Zero Mathlib, zero sorry, zero native_decide/trustCompiler.
  SCOPE: Algebraic integer identities ONLY. Analytic estimates (2D Poisson,
  Deligne Kl_3, Weil bounds, Cauchy-Schwarz asymptotics) are NOT formalized here.
-/

namespace TrackAIdentities

/-- Exact integer identity behind Bezout reciprocity on lcm(a1, a2) = g * v1 * v2. -/
theorem reciprocity_lcm_identity
    (a1 a2 g v1 v2 M q u1 u2 w1 w2 : Int)
    (ha1 : a1 = g * v1) (ha2 : a2 = g * v2) (hM : M = g * v1 * v2)
    (hb1 : a1 * u1 + q * w1 = 1) (hb2 : a2 * u2 + q * w2 = 1) :
    g * M * (u1 - u2) + q * g * (v2 * w1 - v1 * w2) = a2 - a1 := by
  have h1 : a2 * (a1 * u1 + q * w1) - a1 * (a2 * u2 + q * w2) = a2 - a1 := by
    rw [hb1, hb2]; omega
  have h2 : a2 * (a1 * u1 + q * w1) - a1 * (a2 * u2 + q * w2) =
            g * M * (u1 - u2) + q * g * (v2 * w1 - v1 * w2) := by
    rw [ha1, ha2, hM]
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
               Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    omega
  rw [← h2, h1]

/-- Exact cube-difference identity underlying C3-420's cubic switch W*U^2 == a*Delta^3 (mod s*s'). -/
theorem c3_420_cube_diff (s sp : Int) :
    (sp - s) * (sp - s) * (sp - s) + 3 * s * sp * (sp - s) =
    sp * sp * sp - s * s * s := by
  have h3 : (3 : Int) = 1 + 1 + 1 := rfl
  rw [h3]
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul,
             Int.one_mul, Int.mul_one, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- Exact Simon-factoring identity for C3-420 integer equation W*U^2 - a*D^3 = m*s*s'. -/
theorem simon_cubic_factoring
    (a D s sp W U m : Int)
    (hsp : sp = s + a * D)
    (heq : W * U * U - a * D * D * D = m * s * sp) :
    (m * s + D * D) * (m * sp - D * D) = m * (W * U * U) - D * D * D * D := by
  have hW : W * U * U = m * s * sp + a * D * D * D := by omega
  rw [hW, hsp]
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- Exact CRT factorization of C3-420's W*U^2 modulo s (first factor). -/
theorem c3_420_crt_mod_s (a s sp y yp z zp U W : Int)
    (hU : U = y * sp - yp * s) (hW : W = z * sp - zp * s) :
    ∃ k : Int, a * a * W * U * U - a * a * z * y * y * sp * sp * sp = s * k := by
  refine ⟨a * a * (-zp * y * y * sp * sp - 2 * z * y * yp * sp * sp
          + 2 * zp * y * yp * s * sp + z * yp * yp * s * sp - zp * yp * yp * s * s), ?_⟩
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [hU, hW, h2]
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.mul_neg, Int.neg_mul, Int.one_mul, Int.mul_one,
             Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- Exact p-adic inverse lift identity for C_{p^e}(t; h1, h2) with 2*(e-m) >= e (all primes p >= 2). -/
theorem kl3_p_adic_inverse_lift
    (pe p_em r x0 x0inv x1 k : Int)
    (hinv : x0 * x0inv = 1 + pe * k)
    (hpow : p_em * p_em = pe * r) :
    (x0 + p_em * x1) * (x0inv - p_em * x1 * x0inv * x0inv) =
    1 + pe * (k - p_em * x1 * x0inv * k - r * x1 * x1 * x0inv * x0inv) := by
  have h0 : (x0 + p_em * x1) * (x0inv - p_em * x1 * x0inv * x0inv) =
            x0 * x0inv + p_em * x1 * x0inv * (1 - x0 * x0inv)
            - (p_em * p_em) * (x1 * x1 * x0inv * x0inv) := by
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
               Int.one_mul, Int.mul_one, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    omega
  rw [h0, hinv, hpow]
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.one_mul, Int.mul_one, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- Exact 2-adic square shift invariance: for h = 2*t (e.g. 2^{e-1}, e >= 2), 2*h | ((u+h)^2 - u^2). -/
theorem even_shift_square_mod_2e (u t : Int) :
    (u + 2 * t) * (u + 2 * t) - u * u = 4 * t * (u + t) := by
  have h2 : (2 : Int) = 1 + 1 := rfl
  have h4 : (4 : Int) = 1 + 1 + 1 + 1 := rfl
  rw [h2, h4]
  simp only [Int.mul_add, Int.add_mul, Int.one_mul, Int.mul_one,
             Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

#print axioms reciprocity_lcm_identity
#print axioms c3_420_cube_diff
#print axioms simon_cubic_factoring
#print axioms c3_420_crt_mod_s
#print axioms kl3_p_adic_inverse_lift
#print axioms even_shift_square_mod_2e

end TrackAIdentities
