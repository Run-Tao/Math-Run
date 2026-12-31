import Std
namespace C3GeneralizedEuclid
theorem step_c (A B N U V b c : Int)
    (hA : U*c-N*b=A) (hB : V*b-N*c=B) :
    U*(c-b)-(N-U)*b=A ∧
    (V+U-2*N)*b-(N-U)*(c-b)=B+A := by
  rw [show 2*N=N+N by omega]
  simp only [Int.mul_sub, Int.sub_mul, Int.add_mul, Int.mul_add, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm] at hA hB ⊢
  omega

theorem step_b (A B N U V b c : Int)
    (hA : U*c-N*b=A) (hB : V*b-N*c=B) :
    (U+V-2*N)*c-(N-V)*(b-c)=A+B ∧
    V*(b-c)-(N-V)*c=B := by
  have H := step_c B A N V U c b hB hA
  exact ⟨H.2,H.1⟩

theorem determinant_step (N U V : Int) :
    U*(V+U-2*N)-(N-U)*(N-U)=U*V-N*N := by
  rw [show 2*N=N+N by omega]
  simp only [Int.mul_add,Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  omega

theorem value_step (A B b c : Int) : (B+A)*b+A*(c-b)=B*b+A*c := by
  simp only [Int.add_mul,Int.mul_sub]
  omega

theorem terminal_determinant (a x y Nt : Int) :
    (Nt+a*x)*(Nt+a*y)-Nt*Nt=a*((x+y)*Nt+a*x*y) := by
  simp only [Int.add_mul,Int.mul_add,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  omega

theorem inverse_residue (r e t u : Int) :
    r*(r+e+t+u)-(r+t)*(r+e)=r*u-e*t := by
  simp only [Int.add_mul,Int.mul_add,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  omega

theorem L_identity (r e t u : Int) :
    (r+e)*(t+u)*(r+t)*(e+u) -
    (r+e+t+u)*((r+t)*u*e+(e+u)*t*r)=(r*u-e*t)*(r*u-e*t) := by
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  omega

theorem terminal_equation (a S b c x y Nt L : Int)
    (hL : S*L=b*c*x*y-1) :
    (S*Nt+a*x*y)*b*c=(b*c*Nt+a*L)*S+a := by
  have H := congrArg (fun z : Int => a*z) hL
  simp only [Int.add_mul,Int.mul_add,Int.mul_sub,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm,Int.mul_one] at H ⊢
  omega
end C3GeneralizedEuclid

