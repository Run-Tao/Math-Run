import Std
namespace C3ClusterPentagon
theorem factor_identity (a N h b c : Int)
    (heq : h*b*c = N*(b+c)+a) :
    (h*c-N)*(h*b-N) = N*N+a*h := by
  have H := congrArg (fun x : Int => h*x) heq
  simp only [Int.mul_add] at H
  simp only [Int.sub_mul, Int.mul_sub]
  simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm] at H ⊢
  omega
theorem exchange_identity (A B C x y z : Int)
    (heq : x*y*z=A*x+B*y+C) :
    (y*z-A)*z*x=B*(y*z-A)+C*z+A*B := by
  have H := congrArg (fun v : Int => z*v) heq
  simp only [Int.mul_add] at H
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_add]
  simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm] at H ⊢
  omega
theorem pentagon (a N h b c d v : Int)
    (heq : h*b*c=N*(b+c)+a)
    (hd : d=h*c-N) (hv : v=h*b-N) :
    b*d=N*c+a ∧ c*h=d+N ∧ d*v=N*N+a*h ∧ h*b=v+N ∧ v*c=N*b+a := by
  constructor
  · rw [hd, Int.mul_sub]
    simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm, Int.mul_add] at heq ⊢
    omega
  constructor
  · rw [hd]
    simp only [Int.mul_comm]
    omega
  constructor
  · rw [hd,hv]
    exact factor_identity a N h b c heq
  constructor
  · rw [hv]
    omega
  · rw [hv,Int.sub_mul]
    simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm, Int.mul_add] at heq ⊢
    omega
end C3ClusterPentagon

