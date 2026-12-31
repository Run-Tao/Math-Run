import Std
namespace C3PositiveNormCompletion
theorem det_square (u1 u2 w1 w2 : Int) :
    (u1*w2+u2*w1)*(u1*w2+u2*w1)-
      (u1*w2-u2*w1)*(u1*w2-u2*w1) =
    4*u1*w1*u2*w2 := by
  simp only [show (4 : Int)=1+1+1+1 by decide,
    Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm,Int.one_mul,Int.mul_one]
  omega

theorem norm_completion (m k P r a Y : Int)
    (h : Y*Y=r*r*a*a+2*r*m*a*P+4*r*P-(3*m*m+4*k)*P*P) :
    (3*m*P-r*a)*(3*m*P-r*a)+3*Y*Y=4*r*r*a*a+12*r*P-12*k*P*P := by
  have H := congrArg (fun x : Int => (3:Int)*x) h
  simp only [show (2:Int)=1+1 by decide,show (3:Int)=1+1+1 by decide,show (4:Int)=1+1+1+1 by decide,
    show (12:Int)=1+1+1+1+1+1+1+1+1+1+1+1 by decide,
    Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm,Int.one_mul,Int.mul_one] at H ⊢
  omega
end C3PositiveNormCompletion
