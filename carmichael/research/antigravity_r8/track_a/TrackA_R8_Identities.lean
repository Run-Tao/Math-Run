/-
  Round 8 Track A (`track-a-disp`): Core Lean 4.19 Algebraic Certificates.
  Zero Mathlib, zero sorry, zero Classical.choice, zero native_decide/trustCompiler.
  SCOPE: Exact integer algebraic identities and linear dual certificates ONLY.
  Analytic estimates (2D/1D Poisson, Deligne Kl_3, Cauchy-Schwarz asymptotics)
  are NOT formalized here.
-/

namespace TrackAR8Identities

/-- Exact conic discriminant identity (s - 2 b0)^2 = s^2 - 4 b0(s - b0). -/
theorem c3_452_discriminant_identity (s b0 : Int) :
    (s - 2 * b0) * (s - 2 * b0) = s * s - 4 * b0 * (s - b0) := by
  have h2 : (2 : Int) = 1 + 1 := rfl
  have h4 : (4 : Int) = 1 + 1 + 1 + 1 := rfl
  rw [h2, h4]
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.one_mul, Int.mul_one, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- Exact global quartic collapse identity from the quadratic conic q0^2 k^2 == n^2 t^2 (s^2 - 4 q0) (mod L)
    under the C3-452 relation q0 * t = (R - E) + L * u:
    t^2 * (q0^2 k^2 - n^2 t^2 (s^2 - 4 q0)) == (R - E)^2 k^2 - n^2 t^3 (s^2 t - 4(R - E)) (mod L). -/
theorem c3_452_quartic_conic_collapse
    (R E L u q0 t k n s : Int)
    (hqt : q0 * t = R - E + L * u) :
    ∃ m : Int,
      t * t * (q0 * q0 * k * k - n * n * t * t * (s * s - 4 * q0)) -
      ((R - E) * (R - E) * k * k - n * n * t * t * t * (s * s * t - 4 * (R - E))) =
      L * m := by
  have h1 : t * t * (q0 * q0 * k * k - n * n * t * t * (s * s - 4 * q0)) =
            (q0 * t) * (q0 * t) * k * k - n * n * t * t * t * (s * s * t - 4 * (q0 * t)) := by
    have h4 : (4 : Int) = 1 + 1 + 1 + 1 := rfl
    rw [h4]
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
               Int.one_mul, Int.mul_one, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  rw [h1, hqt]
  refine ⟨2 * (R - E) * u * k * k + L * u * u * k * k + 4 * n * n * t * t * t * u, ?_⟩
  have h2 : (2 : Int) = 1 + 1 := rfl
  have h4 : (4 : Int) = 1 + 1 + 1 + 1 := rfl
  rw [h2, h4]
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.one_mul, Int.mul_one, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- Exact dual certificate for P_26 n1=n2=0 clearance: 3(x+w) = V0 - (y-x) - (z-x). -/
theorem p26_dual_n0 (x y z w : Int) :
    3 * (x + w) = (x + y + z + 3 * w) - (y - x) - (z - x) := by
  omega

/-- Exact dual certificate for P_26 n1=n2!=0 subterm 1 (A*M <= X^(2/3)/Q):
    x + y + z + w = V0 - B2 - (y - x). -/
theorem p26_dual_subterm1 (x y z w : Int) :
    x + y + z + w = (x + y + z + 3 * w) - (x - y + 2 * w) - (y - x) := by
  omega

/-- Exact dual certificate for P_26 n1=n2!=0 subterm 3 (A^2*C*M/Q <= X^(2/3)/Q):
    2x + z + w = V0 - B2 - 2(y - x). -/
theorem p26_dual_subterm3 (x y z w : Int) :
    2 * x + z + w = (x + y + z + 3 * w) - (x - y + 2 * w) - 2 * (y - x) := by
  omega

/-- Constructive (zero Classical.choice) P_26 clearance: n1=n2=0 (3*(x+w) <= 3*D). -/
theorem p26_clear_n0
    (D x y z w : Int)
    (hxy : x ≤ y) (hyz : y ≤ z) (hV0 : x + y + z + 3 * w ≤ 3 * D) :
    3 * (x + w) ≤ 3 * D := by
  have hxz : x ≤ z := Int.le_trans hxy hyz
  have h1 : x + x + x + 3 * w ≤ x + y + z + 3 * w :=
    Int.add_le_add_right (Int.add_le_add (Int.add_le_add_left hxy x) hxz) (3 * w)
  have heq : 3 * (x + w) = x + x + x + 3 * w := by omega
  rw [heq]
  exact Int.le_trans h1 hV0

/-- Constructive (zero Classical.choice) P_26 clearance: subterm 1 (x+y+z+w <= 2*D). -/
theorem p26_clear_subterm1
    (D x y z w : Int)
    (hxy : x ≤ y) (hV0 : x + y + z + 3 * w ≤ 3 * D) (hB2 : D ≤ x - y + 2 * w) :
    x + y + z + w ≤ 2 * D := by
  have h1 : (x + y + z + w) + D + x ≤ (x + y + z + w) + (x - y + 2 * w) + y :=
    Int.add_le_add (Int.add_le_add_left hB2 (x + y + z + w)) hxy
  have hL : (x + y + z + w) + D + x = (x + y + z + w) + (D + x) := by omega
  have hR : (x + y + z + w) + (x - y + 2 * w) + y = (x + y + z + 3 * w) + x := by omega
  have h2 : (x + y + z + w) + D + x ≤ 3 * D + x := by
    rw [hR] at h1
    exact Int.le_trans h1 (Int.add_le_add_right hV0 x)
  have h3 : (x + y + z + w) + (D + x) ≤ 2 * D + (D + x) := by
    have hr : 3 * D + x = 2 * D + (D + x) := by omega
    rw [← hL, ← hr]
    exact h2
  exact Int.le_of_add_le_add_right h3

/-- Constructive (zero Classical.choice) P_26 clearance: subterm 3 (2x+z+w <= 2*D). -/
theorem p26_clear_subterm3
    (D x y z w : Int)
    (hxy : x ≤ y) (hV0 : x + y + z + 3 * w ≤ 3 * D) (hB2 : D ≤ x - y + 2 * w) :
    2 * x + z + w ≤ 2 * D := by
  have hs1 : x + y + z + w ≤ 2 * D := p26_clear_subterm1 D x y z w hxy hV0 hB2
  have hdiff : 2 * x + z + w ≤ x + y + z + w := by
    have h1 : (x + x) + (z + w) ≤ (x + y) + (z + w) :=
      Int.add_le_add_right (Int.add_le_add_left hxy x) (z + w)
    have hL : 2 * x + z + w = (x + x) + (z + w) := by omega
    have hR : x + y + z + w = (x + y) + (z + w) := by omega
    rw [hL, hR]
    exact h1
  exact Int.le_trans hdiff hs1

#print axioms c3_452_discriminant_identity
#print axioms c3_452_quartic_conic_collapse
#print axioms p26_dual_n0
#print axioms p26_dual_subterm1
#print axioms p26_dual_subterm3
#print axioms p26_clear_n0
#print axioms p26_clear_subterm1
#print axioms p26_clear_subterm3

end TrackAR8Identities
