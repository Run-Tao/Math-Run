import Std
namespace C3SymmetricCubic
theorem symmetric_chart (a b c m k : Int)
    (h : k*a*b*c=m*(a*b+b*c+c*a)+a+b+c) :
    (a*k-m)*(b*k-m)*(c*k-m) =
      (m*m+k)*((a*k-m)+(b*k-m)+(c*k-m))+2*m*m*m+3*m*k := by
  have H := congrArg (fun w : Int => k*k*w) h
  rw [show 2*m=m+m by omega, show 3*m=m+m+m by omega]
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm] at H ⊢
  omega

theorem factor_identity (x y z D E : Int)
    (h : x*y*z=D*(x+y+z)+E) :
    (x*y-D)*(x*z-D)=D*x*x+E*x+D*D := by
  have H := congrArg (fun w : Int => x*w) h
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm] at H ⊢
  omega

theorem exchange (x y z D E : Int)
    (h : x*y*z=D*(x+y+z)+E) :
    x*(y*z-D)=D*(y+z)+E := by
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm] at h ⊢
  omega

theorem example_561 : (1 : Int)*13*22=7*(1+13+22)+34 ∧ (1 : Int)*13-7=6 ∧ 1*6*13=78 ∧
    20*(1*1+1)+2*1*1*1+3*1=45 ∧ 20*(2*2+1)+2*2*2*2+3*2=122 := by decide
end C3SymmetricCubic
