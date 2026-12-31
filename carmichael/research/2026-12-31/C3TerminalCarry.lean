import Std
namespace C3TerminalCarry
theorem Q_expansion (a S b0 j : Int) :
  (b0+a*j)*(S-b0-a*j)+a*S =
  b0*(S-b0)+a*(S+j*(S-2*b0))-a*a*j*j := by
  rw [show 2*b0=b0+b0 by omega]
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  omega

theorem carry_identity (a S r ρ q0 C L j : Int)
    (hC : r*q0-1=a*C) :
    (S*r+a*ρ)*(q0+a*L-a*a*j*j)-(S+a) =
    a*(S*C+S*r*L+ρ*q0-1)+a*a*(ρ*L-S*r*j*j-a*ρ*j*j) := by
  have H := congrArg (fun z : Int => S*z) hC
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm,Int.mul_one] at H ⊢
  omega
end C3TerminalCarry
