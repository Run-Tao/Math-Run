/-
INDEPENDENTLY REPAIRED AND COMPILED — Lean 4.19.0, commit 6caaee842e94, exit 0.
Original PR10 draft was uncompiled; only tactic simp negation normalization was added. The six theorem statements are unchanged.
Follows the exact tactic conventions of carmichael/research/2026-12-31/C3TriangleAlgebra.lean.

Formalizes the 6 universal integer polynomial identities of Theorem 2.1 in
Antigravity-R5-Unit-Form-Discriminant-Sectors.md.
Does NOT formalize the Pell norm/unit counting, dyadic summation, or analytic C3 bounds.
-/
import Std
namespace AntigravityR5UnitDiscriminant

macro "poly" : tactic => `(tactic| simp only [
  show (2 : Int)=1+1 by decide,
  show (3 : Int)=1+1+1 by decide,
  show (4 : Int)=1+1+1+1 by decide,
  show (6 : Int)=1+1+1+1+1+1 by decide,
  show (9 : Int)=1+1+1+1+1+1+1+1+1 by decide,
  Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
  Int.neg_mul, Int.mul_neg, Int.neg_neg,
  Int.mul_assoc, Int.mul_left_comm, Int.mul_comm, Int.one_mul, Int.mul_one] at *)

def W (x y z : Int) : Int :=
  (x + z) * (x + z) + (x + z) * (y - z) + (y - z) * (y - z)

def A0 (x y z : Int) : Int :=
  -x + y + z

def DeltaQ (x y z : Int) : Int :=
  (x - y + z) * (x - y + z) + 4 * x * y

def DeltaF (x y z r k : Int) : Int :=
  DeltaQ x y z * r * r + 2 * A0 x y z * k * x * y * z * r - 3 * (k * x * y * z) * (k * x * y * z)

/-- Identity 1: 3 * DeltaQ + A0^2 = 4 * W -/
theorem three_DeltaQ_add_A0_sq (x y z : Int) :
    3 * DeltaQ x y z + A0 x y z * A0 x y z = 4 * W x y z := by
  simp only [DeltaQ, A0, W]
  poly
  omega

/-- Identity 2: Explicit (b,c)-plane discriminant of z*(r*Q - k*C1) equals DeltaF -/
theorem scaled_pencil_discriminant (x y z r k : Int) :
    (r * (x - y + z) + k * x * y * z) * (r * (x - y + z) + k * x * y * z)
      - 4 * (-r * y - k * z * y * y) * (r * x - k * z * x * x)
    = DeltaF x y z r k := by
  simp only [DeltaF, DeltaQ, A0]
  poly
  omega

/-- Identity 3: 3 * DeltaF = 4 * W * r^2 - (A0 * r - 3 * k * x * y * z)^2 -/
theorem three_DeltaF_identity (x y z r k : Int) :
    3 * DeltaF x y z r k =
      4 * W x y z * r * r - (A0 x y z * r - 3 * k * x * y * z) * (A0 x y z * r - 3 * k * x * y * z) := by
  simp only [DeltaF, DeltaQ, A0, W]
  poly
  omega

/-- Identity 4 (Pell-form identity): (DeltaQ * r + A0 * kxyz)^2 - DeltaQ * DeltaF = 4 * W * (kxyz)^2 -/
theorem pell_discriminant_identity (x y z r k : Int) :
    (DeltaQ x y z * r + A0 x y z * k * x * y * z) * (DeltaQ x y z * r + A0 x y z * k * x * y * z)
      - DeltaQ x y z * DeltaF x y z r k
    = 4 * W x y z * (k * x * y * z) * (k * x * y * z) := by
  simp only [DeltaF, DeltaQ, A0, W]
  poly
  omega

/-- Identity 5: Sum-of-squares algebraic core for the sharp row-norm bound 3*(p*u+q*v)^2 <= 4*(p^2-p*q+q^2)*W -/
theorem eisenstein_cauchy_schwarz_identity (p q u v : Int) :
    4 * (p * p - p * q + q * q) * (u * u + u * v + v * v) - 3 * (p * u + q * v) * (p * u + q * v)
    = ((p - 2 * q) * u + (2 * p - q) * v) * ((p - 2 * q) * u + (2 * p - q) * v) := by
  poly
  omega

/-- Identity 6: Exact W-syzygy on the plane a*z = c*x - b*y: C0*Q - S*C1 = W*a*b*c (scaled by a) -/
theorem plane_syzygy_C0_C1 (a b c x y z : Int)
    (hz : a * z = c * x - b * y) :
    (a * z * z + b * y * y + c * x * x) * (a * b + b * c + c * a)
      - (a + b + c) * (b * b * y * y + c * c * x * x - b * c * x * y)
    = W x y z * a * b * c := by
  have H := congrArg (fun t : Int => ((b + c) * (a * z + c * x - b * y) + b * c * (y - x)) * t) hz
  simp only [W]
  poly
  omega

end AntigravityR5UnitDiscriminant
