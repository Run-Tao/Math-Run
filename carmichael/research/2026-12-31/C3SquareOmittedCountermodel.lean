import Std
namespace C3SquareOmittedCountermodel
theorem determinant_identity (a l j t q : Int)
    (hj : j*q=(a*a*l+1)*t+1) :
    (a*j)*q-(a*a*l+1)*(a*t)=a := by
  have H := congrArg (fun z : Int => a*z) hj
  simp only [Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm, Int.mul_one, Int.one_mul] at H ⊢
  omega

theorem parameter_identity (a l j : Int) :
    a*(l+j)-a*l=a*j := by
  simp only [Int.mul_add]
  omega

theorem modular_inverse_identity (a l j t q : Int)
    (hj : j*q=(a*a*l+1)*t+1) :
    ((l+j)+(a*l)*(a*l))*q-1=(a*a*l+1)*(l*q+t) := by
  simp only [Int.mul_add,Int.add_mul,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm,Int.mul_one,Int.one_mul] at hj ⊢
  omega
end C3SquareOmittedCountermodel
