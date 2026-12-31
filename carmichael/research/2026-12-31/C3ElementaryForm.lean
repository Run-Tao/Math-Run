import Std
namespace C3ElementaryForm

macro "poly" : tactic => `(tactic| simp only [
  show (2 : Int)=1+1 by decide, show (3 : Int)=1+1+1 by decide,
  show (4 : Int)=1+1+1+1 by decide,
  Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
  Int.mul_assoc, Int.mul_left_comm, Int.mul_comm, Int.one_mul, Int.mul_one] at *)

theorem Cnum_identity (a m k U V d j : Int)
    (huv : U*V=(m*m+k)*a*a+m*a+1)
    (hj : d*U-1=a*j) :
    U*(V+d*d*U-d*(m*a+2))=a*a*(m*m+k+j*j-m*j) := by
  have H := congrArg (fun x : Int => (d*U-1+a*j-m*a)*x) hj
  poly
  omega

theorem scaled_discriminant (a m k U V d B C : Int)
    (huv : U*V=(m*m+k)*a*a+m*a+1)
    (hB : a*B=m*a+2-2*d*U)
    (hC : a*a*C=V+d*d*U-d*(m*a+2)) :
    a*a*(4*U*C-B*B)=a*a*(3*m*m+4*k) := by
  have H1 := congrArg (fun x : Int => 4*x) huv
  have H2 := congrArg (fun x : Int => (a*B+m*a+2-2*d*U)*x) hB
  have H3 := congrArg (fun x : Int => 4*U*x) hC
  poly
  omega

theorem norm_w (a m U V d B C : Int)
    (hB : a*B=m*a+2-2*d*U)
    (hC : a*a*C=V+d*d*U-d*(m*a+2)) :
    U*d*d+B*d*a+C*a*a=V := by
  have H := congrArg (fun x : Int => d*x) hB
  poly
  omega

theorem pairing (a m U d B : Int)
    (hB : a*B=m*a+2-2*d*U) :
    2*U*d+(B-m)*a=2 := by
  poly
  omega

def Q (r B C x y : Int) : Int := r*x*x+B*x*y+C*y*y
def pair2 (r B C m x y z w : Int) : Int :=
  2*r*x*z+B*(x*w+y*z)+2*C*y*w-m*(x*w-y*z)
def pullR (r B C p s : Int) : Int := Q r B C p s
def pullB (r B C p q s t : Int) : Int :=
  2*r*p*q+B*(p*t+q*s)+2*C*s*t

theorem determinant_transform (p q s t x y z w : Int) :
    (p*x+q*y)*(s*z+t*w)-(s*x+t*y)*(p*z+q*w)=
    (p*t-q*s)*(x*w-y*z) := by
  poly
  omega

theorem norm_transform (r B C p q s t x y : Int) :
    Q r B C (p*x+q*y) (s*x+t*y) =
      Q (pullR r B C p s) (pullB r B C p q s t)
        (pullR r B C q t) x y := by
  simp only [Q,pullR,pullB]
  poly
  omega

theorem pair2_transform (r B C m p q s t x y z w : Int)
    (hdet : p*t-q*s=1) :
    pair2 r B C m (p*x+q*y) (s*x+t*y) (p*z+q*w) (s*z+t*w)=
      pair2 (pullR r B C p s) (pullB r B C p q s t)
        (pullR r B C q t) m x y z w := by
  have H := congrArg (fun k : Int => m*(x*w-y*z)*k) hdet
  simp only [pair2,pullR,pullB,Q]
  poly
  omega

theorem discr_transform (r B C p q s t : Int) :
    4*(pullR r B C p s)*(pullR r B C q t)-
      (pullB r B C p q s t)*(pullB r B C p q s t)=
    (4*r*C-B*B)*(p*t-q*s)*(p*t-q*s) := by
  simp only [pullR,pullB,Q]
  poly
  omega
end C3ElementaryForm
