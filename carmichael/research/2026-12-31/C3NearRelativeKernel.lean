/-
Algebraic certificates used by the relative-discriminant kernel sector.
The Pell norm counting and divisor/positivity estimates are not formalized.
-/
import Std
namespace C3NearRelativeKernel
macro "poly" : tactic => `(tactic| simp only [
  show (2 : Int)=1+1 by decide,
  show (4 : Int)=1+1+1+1 by decide,
  Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
  Int.neg_mul, Int.mul_neg, Int.neg_neg,
  Int.mul_assoc, Int.mul_left_comm, Int.mul_comm, Int.one_mul, Int.mul_one] at *)

theorem relative_pell_identity (Delta S e k : Int) :
    (Delta*S+2*e*k)*(Delta*S+2*e*k)-
      Delta*(Delta*S*S+4*e*k*S)
    = (2*e*k)*(2*e*k) := by
  poly
  omega

theorem h_resultant_identity (a S m k e : Int) :
    k*k*(m*a*(S-a)+S+e)
    = k*(m*m+k)*S-m*m*m+k*k*e+
      (k*a-m)*m*(k*(S-a)-m) := by
  poly
  omega

theorem same_kernel_remainder (D f S z e k : Int)
    (H : D*z*z-D*f*f*S*S=4*e*k*S) :
    D*(z-f*S)*(z-f*S)=S*(4*e*k-2*D*f*(z-f*S)) := by
  poly
  omega

end C3NearRelativeKernel
