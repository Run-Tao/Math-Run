import Std
namespace C3NormTorus
abbrev QPair := Int × Int
def mul (m D : Int) (a b : QPair) : QPair :=
  (a.1*b.1-D*a.2*b.2, a.1*b.2+a.2*b.1+m*a.2*b.2)
def A (x : Int) : QPair := (1,x)
theorem product_expansion (a b c m k : Int) :
    mul m (m*m+k) (mul m (m*m+k) (A a) (A b)) (A c)
    = (1-(m*m+k)*(a*b+b*c+c*a+m*a*b*c),
       a+b+c+m*(a*b+b*c+c*a)-k*a*b*c) := by
  simp only [mul,A,Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm,Int.one_mul,Int.mul_one]
  congr 1 <;> omega

theorem pair_norm_factor (a b c m k : Int)
    (h : k*a*b*c=m*(a*b+b*c+c*a)+a+b+c) :
    let U := a*b*k-m*(a+b)-1
    U*c=m*a*b+a+b ∧ U*(1+m*c)=(m*m+k)*a*b-1 := by
  dsimp
  simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm,Int.one_mul,Int.mul_one] at h ⊢
  constructor
  · omega
  · have H := congrArg (fun x : Int => m*x) h
    simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm,Int.one_mul,Int.mul_one] at H
    omega
end C3NormTorus
