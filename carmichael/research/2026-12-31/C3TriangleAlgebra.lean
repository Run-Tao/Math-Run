import Std
namespace C3TriangleAlgebra

macro "poly" : tactic => `(tactic| simp only [
  show (2 : Int)=1+1 by decide,
  show (3 : Int)=1+1+1 by decide,
  show (4 : Int)=1+1+1+1 by decide,
  Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
  Int.mul_assoc, Int.mul_left_comm, Int.mul_comm, Int.one_mul, Int.mul_one] at *)

theorem triangle_inertia (a b c m U V x y z R : Int)
    (ha : a ≠ 0)
    (hU : c*U=m*a*b+a+b)
    (hV : b*V=m*a*c+a+c)
    (hz : a*z=c*x-b*y)
    (hR : a*a*R=U*y*y+V*x*x-(m*a+2)*x*y) :
    2*a*b*c*R=(m*a*a+2*a)*z*z+(m*b*b+2*b)*y*y+
      (m*c*c+2*c)*x*x := by
  apply Int.eq_of_mul_eq_mul_left (Int.mul_ne_zero ha ha)
  have H1 := congrArg (fun w : Int => 2*a*b*c*w) hR
  have H2 := congrArg (fun w : Int => 2*a*b*y*y*w) hU
  have H3 := congrArg (fun w : Int => 2*a*c*x*x*w) hV
  have H4 := congrArg (fun w : Int => (m*a*a+2*a)*(a*z+c*x-b*y)*w) hz
  poly
  omega

def Q (a b c : Int) : Int := a*b+b*c+c*a

theorem sum_square (a b c : Int) :
    (a+b+c)*(a+b+c)-2*Q a b c=a*a+b*b+c*c := by
  simp only [Q]
  poly
  omega

theorem null_cone_sum (a b c : Int) :
    (a+b+c)*(a+b)-(a*a+a*b+b*b)=Q a b c := by
  simp only [Q]
  poly
  omega

theorem null_cone_ratio (a b c : Int) :
    (a*a+a*b+b*b)*a*b*c+a*a*b*b*(a+b+c)=
      a*b*(a+b)*Q a b c := by
  simp only [Q]
  poly
  omega

def B (a b c d e f : Int) : Int :=
  a*e+a*f+b*d+b*f+c*d+c*e

theorem plane_discriminant (a b c d e f : Int) :
    (B a b c d e f)*(B a b c d e f)-4*Q a b c*Q d e f =
      (b*f-c*e)*(b*f-c*e)+(c*d-a*f)*(c*d-a*f)+(a*e-b*d)*(a*e-b*d)-
      2*((b*f-c*e)*(c*d-a*f)+(b*f-c*e)*(a*e-b*d)+(c*d-a*f)*(a*e-b*d)) := by
  simp only [B,Q]
  poly
  omega

def lineF (a x y z S : Int) : Int :=
  x*y*S*S+(a*(x-y)*z+a*(x+y)*(x+y))*S-a*a*z*z

theorem line_polynomial (a x y z S : Int) :
    (x*S-a*z)*(y*S+a*z)+a*(x+y)*(x+y)*S=lineF a x y z S := by
  simp only [lineF]
  poly
  omega

theorem line_scaled_Q (a b c x y z S : Int)
    (hb : (x+y)*b=x*S-a*z)
    (hc : (x+y)*c=y*S+a*z)
    (hS : S=b+c) :
    (x+y)*(x+y)*Q a b c=lineF a x y z S := by
  have H1 := congrArg (fun w : Int => (x+y)*c*w) hb
  have H2 := congrArg (fun w : Int => (x*S-a*z)*w) hc
  have H3 := congrArg (fun w : Int => a*(x+y)*(x+y)*w) hS
  simp only [Q,lineF]
  poly
  omega

def linePole (a t x y z : Int) : Int :=
  x*y*a*a-a*t*(a*(x-y)*z+a*(x+y)*(x+y))-a*a*z*z*t*t

theorem line_resultant (a t x y z S : Int) :
    t*t*lineF a x y z S-linePole a t x y z =
      (t*S+a)*(x*y*(t*S-a)+t*(a*(x-y)*z+a*(x+y)*(x+y))) := by
  simp only [lineF,linePole]
  poly
  omega

end C3TriangleAlgebra
