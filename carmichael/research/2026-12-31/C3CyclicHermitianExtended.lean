/-
Universal integer polynomial identities for the cyclic Hermitian determinant bridge.
Pair (u,v) represents u+vω with ω²=mω−D, D=m²+k.
No analytic counting assertion is formalized here.
-/
import Std
namespace C3CyclicHermitian

abbrev Z := Int × Int
def add (x y : Z) : Z := (x.1+y.1,x.2+y.2)
def sub (x y : Z) : Z := (x.1-y.1,x.2-y.2)
def mul (m D : Int) (x y : Z) : Z :=
  (x.1*y.1-D*x.2*y.2, x.1*y.2+x.2*y.1+m*x.2*y.2)
def conj (m:Int) (x:Z) : Z := (x.1+m*x.2,-x.2)
def scalar (a : Int) : Z := (a,0)
def scale (a : Int) (x : Z) : Z := (a*x.1,a*x.2)
def w : Z := (0,1)
def wb (m : Int) : Z := conj m w

macro "poly" : tactic => `(tactic| simp only [
  show (2 : Int)=1+1 by decide,
  show (3 : Int)=1+1+1 by decide,
  show (4 : Int)=1+1+1+1 by decide,
  show (8 : Int)=1+1+1+1+1+1+1+1 by decide,
  Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
  Int.neg_mul, Int.mul_neg, Int.neg_neg,
  Int.mul_assoc, Int.mul_left_comm, Int.mul_comm, Int.one_mul, Int.mul_one] at *)
theorem conj_mul (m D a b c d : Int) :
  conj m (mul m D (a,b) (c,d)) = mul m D (conj m (a,b)) (conj m (c,d)) := by
  apply Prod.ext <;> simp only [mul, conj] <;> poly <;> omega
theorem mul_assoc (m D a b c d e f : Int) :
  mul m D (mul m D (a,b) (c,d)) (e,f) = mul m D (a,b) (mul m D (c,d) (e,f)) := by
  apply Prod.ext <;> simp only [mul] <;> poly <;> omega
theorem omega_relation (m D : Int) :
  mul m D w w = sub (scale m w) (scalar D) := by
  apply Prod.ext <;> simp only [mul, w, sub, scale, scalar] <;> omega
theorem omega_norm (m D : Int) :
  mul m D w (wb m) = scalar D := by
  apply Prod.ext <;> simp only [mul, w, wb, conj, scalar] <;> poly <;> omega

def det3 (m D : Int) (A B C E F G H I J : Z) : Z :=
  add (sub (mul m D A (sub (mul m D F J) (mul m D G I)))
           (mul m D B (sub (mul m D E J) (mul m D G H))))
      (mul m D C (sub (mul m D E I) (mul m D F H)))

/-- Oriented entries H12=H23=H31=ω, reverse conjugates. -/
def cyclicDet (a b c m k : Int) : Z :=
  det3 m (m*m+k)
    (scalar (k*a-m)) w (wb m)
    (wb m) (scalar (k*b-m)) w
    w (wb m) (scalar (k*c-m))

/-- Exact cyclic determinant equals k² times the Korselt residual. -/
theorem cyclic_det (a b c m k : Int) :
    cyclicDet a b c m k =
      scalar (k*k*(k*a*b*c-m*(a*b+b*c+c*a)-(a+b+c))) := by
  apply Prod.ext <;> simp only [cyclicDet, det3, mul, add, sub, scalar, w, wb, conj] <;> poly <;> omega

/-- Diagonal adjugate minors: put (b,c), (c,a), (a,b). -/
theorem adj_diag (b c m k : Int) :
    sub (mul m (m*m+k) (scalar (k*b-m)) (scalar (k*c-m)))
        (mul m (m*m+k) w (wb m))
    = scale k (scalar (k*b*c-m*(b+c)-1)) := by
  apply Prod.ext <;> simp only [mul, sub, scale, scalar, w, wb, conj] <;> poly <;> omega

/-- Oriented off-diagonal minors adj12, adj23, adj31: put c,a,b. -/
theorem adj_forward (c m k : Int) :
    sub (mul m (m*m+k) (wb m) (wb m))
        (mul m (m*m+k) (scalar (k*c-m)) w)
    = scale k (-1,-c) := by
  apply Prod.ext <;> simp only [mul, sub, scale, scalar, w, wb, conj] <;> poly <;> omega

/-- Reverse off-diagonal minors are conjugates; put c,a,b. -/
theorem adj_reverse (c m k : Int) :
    sub (mul m (m*m+k) w w)
        (mul m (m*m+k) (scalar (k*c-m)) (wb m))
    = scale k (conj m (-1,-c)) := by
  apply Prod.ext <;> simp only [mul, sub, scale, scalar, w, wb, conj] <;> poly <;> omega


def residual (a b c m k : Int) : Int :=
  k*a*b*c-m*(a*b+b*c+c*a)-(a+b+c)
def h (a m k : Int) : Int := k*a-m
def d (a b m k : Int) : Int := k*a*b-m*(a+b)-1
def fwd (a : Int) : Z := (-1,-a)
def rev (m a : Int) : Z := conj m (fwd a)

theorem row_sum_T (a m k : Int) :
    add (add (scalar (h a m k)) w) (wb m)=scalar (k*a) := by
  apply Prod.ext <;> simp only [h, add, scalar, w, wb, conj]
  all_goals (try poly)
  all_goals omega

/-- V*(a,b,c)^T=e*1, first row, others by cyclic replacement. -/
theorem V_times_a (a b c m k : Int) :
    add (add (scale a (scalar (d b c m k))) (scale b (fwd c)))
      (scale c (rev m b))=scalar (residual a b c m k) := by
  apply Prod.ext <;> simp only [add, scale, scalar, d, fwd, rev, conj, residual] <;> poly <;> omega

/-- T*V=k*e*I, cyclic diagonal. -/
theorem TV_diag (a b c m k : Int) :
    add (add (mul m (m*m+k) (scalar (h a m k)) (scalar (d b c m k)))
             (mul m (m*m+k) w (rev m c)))
        (mul m (m*m+k) (wb m) (fwd b))
    =scalar (k*residual a b c m k) := by
  apply Prod.ext <;> simp only [add, mul, scalar, h, d, w, wb, rev, fwd, conj, residual] <;> poly <;> omega

theorem TV_forward (a c m k : Int) :
    add (add (mul m (m*m+k) (scalar (h a m k)) (fwd c))
             (mul m (m*m+k) w (scalar (d a c m k))))
        (mul m (m*m+k) (wb m) (rev m a))
    =scalar 0 := by
  apply Prod.ext <;> simp only [add, mul, scalar, h, d, w, wb, rev, fwd, conj] <;> poly <;> omega

theorem TV_reverse (a b m k : Int) :
    add (add (mul m (m*m+k) (scalar (h a m k)) (rev m b))
             (mul m (m*m+k) w (fwd a)))
        (mul m (m*m+k) (wb m) (scalar (d a b m k)))
    =scalar 0 := by
  apply Prod.ext <;> simp only [add, mul, scalar, h, d, w, wb, rev, fwd, conj] <;> poly <;> omega

def Vdet (a b c m k : Int) : Z :=
  det3 m (m*m+k)
    (scalar (d b c m k)) (fwd c) (rev m b)
    (rev m c) (scalar (d a c m k)) (fwd a)
    (fwd b) (rev m a) (scalar (d a b m k))

set_option maxHeartbeats 0 in
theorem det_V (a b c m k : Int) :
    Vdet a b c m k=scalar (k*residual a b c m k*residual a b c m k) := by
  apply Prod.ext <;> simp only [Vdet, det3, add, mul, sub, scalar, d, fwd, rev, conj, residual] <;> poly <;> omega

/-- adj(V)=e*T, diagonal; also gives the deformed norm identity. -/
theorem adjV_diag (a b c m k : Int) :
    sub (mul m (m*m+k) (scalar (d a c m k)) (scalar (d a b m k)))
        (mul m (m*m+k) (fwd a) (rev m a))
    =scale (residual a b c m k) (scalar (h a m k)) := by
  apply Prod.ext <;> simp only [sub, mul, scale, scalar, d, h, fwd, rev, conj, residual] <;> poly <;> omega

theorem adjV_forward (a b c m k : Int) :
    sub (mul m (m*m+k) (rev m b) (rev m a))
        (mul m (m*m+k) (fwd c) (scalar (d a b m k)))
    =scale (residual a b c m k) w := by
  apply Prod.ext <;> simp only [sub, mul, scale, scalar, d, w, fwd, rev, conj, residual] <;> poly <;> omega

theorem adjV_reverse (a b c m k : Int) :
    sub (mul m (m*m+k) (fwd c) (fwd a))
        (mul m (m*m+k) (rev m b) (scalar (d a c m k)))
    =scale (residual a b c m k) (wb m) := by
  apply Prod.ext <;> simp only [sub, mul, scale, scalar, d, w, wb, fwd, rev, conj, residual] <;> poly <;> omega

theorem angular_product (a b c m k : Int) :
    mul m (m*m+k) (mul m (m*m+k) (1,a) (1,b)) (1,c)
    =(1-(m*m+k)*(a*b+b*c+c*a)-m*(m*m+k)*a*b*c,-residual a b c m k) := by
  apply Prod.ext <;> simp only [mul, residual] <;> poly <;> omega


def detInt3 (A B C E F G H I J : Int) : Int :=
  A*(F*J-G*I)-B*(E*J-G*H)+C*(E*I-F*H)

def dlt (m k : Int) : Int := 3*m*m+4*k
def offG2 (a m : Int) : Int := -2-m*a

set_option maxHeartbeats 0 in
/-- The determinant of the doubled integral real Gram matrix is 8 det G. -/
theorem doubled_real_gram_det (a b c m k : Int) :
    detInt3 (2*d b c m k) (offG2 c m) (offG2 b m)
            (offG2 c m) (2*d a c m k) (offG2 a m)
            (offG2 b m) (offG2 a m) (2*d a b m k)
    =8*k*residual a b c m k*residual a b c m k+
       2*dlt m k*residual a b c m k*(a+b+c) := by
  simp only [detInt3, d, offG2, dlt, residual]
  poly
  omega

def R11 (a b c m k : Int) : Int :=
  k*b*(a+c)-m*(a+b+c)
def R22 (a b c m k : Int) : Int :=
  k*a*(b+c)-m*(a+b+c)
def R12twice (a b c m k : Int) : Int :=
  2*k*a*b-m*(a+b+c)

/-- Determinant of the doubled real form on the sum-zero sublattice. -/
theorem doubled_sumzero_det (a b c m k : Int) :
    (2*R11 a b c m k)*(2*R22 a b c m k)-
      R12twice a b c m k*R12twice a b c m k
    =dlt m k*(a+b+c)*(a+b+c)+4*residual a b c m k*k*(a+b+c) := by
  simp only [R11,R22,R12twice,dlt,residual]
  poly
  omega

/-- Integer polynomial version of the rank-one congruence modulo a+b+c. -/
theorem sumzero_rankone (a b c m k x y : Int) :
    R11 a b c m k*x*x+R12twice a b c m k*x*y+R22 a b c m k*y*y
    =-k*(b*x-a*y)*(b*x-a*y)+(a+b+c)*((k*b-m)*x*x+(k*a-m)*y*y-m*x*y) := by
  simp only [R11,R22,R12twice]
  poly
  omega

/-- Quadratic field norm polynomial of the real cyclic comparison determinant. -/
theorem real_comparison_norm (m k e : Int) :
    (k*k*e+2*m*m*m+3*m*k)*(k*k*e+2*m*m*m+3*m*k)-
      4*(m*m+k)*(m*m+k)*(m*m+k)
    =k*k*(k*k*e*e+2*m*(2*m*m+3*k)*e-dlt m k) := by
  simp only [dlt]
  poly
  omega

end C3CyclicHermitian
