import Std

/- Finite identities in Codex 39–42. No divisor bound, asymptotic
   count or determinant-method theorem is asserted here. -/
namespace C3WeakJoint

theorem conicProduct (A B z C D E J : Int)
    (h : C + z*(D*A+E*B)+J*z*z*A*B = 0) :
    (J*z*A+E)*(J*z*B+D) = D*E-J*C := by
  have e := congrArg (fun w : Int => J*w) h
  simp only [Int.mul_zero, Int.add_mul, Int.mul_add, Int.mul_assoc,
    Int.mul_left_comm, Int.mul_comm] at e ⊢
  omega

theorem crossResultant (L L' d d' u v c t t' : Int)
    (h : L*u = d+c*t) (h' : L'*(u+v) = d'+c*t') :
    c ∣ d'*L-d*L'-v*L*L' := by
  refine ⟨t*L'-t'*L, ?_⟩
  have e := congrArg (fun w : Int => L'*w) h
  have e' := congrArg (fun w : Int => L*w) h'
  simp only [Int.add_mul, Int.mul_add, Int.mul_sub, Int.mul_assoc,
    Int.mul_left_comm, Int.mul_comm] at e e' ⊢
  omega

theorem stepEquation (t l Q R D e y N : Int)
    (h : (t*Q)*(l*R) = D*(e*(t*l)*y)+(t*l)*N)
    (hn : t*l ≠ 0) : Q*R = D*e*y+N := by
  apply Int.eq_of_mul_eq_mul_left hn
  simp only [Int.mul_add, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm] at h ⊢
  exact h

theorem recenteredVector (q w v k s r : Int) (h : q*w-v = s*r) :
    q*(w-k*v)-(1-q*k)*v = s*r := by
  simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_assoc] at h ⊢
  omega

theorem discriminant (h a r s : Int) :
    (a*r+h*s)*(a*r+h*s)-4*(h*r)*(a*s) = (a*r-h*s)*(a*r-h*s) := by
  have e : (4:Int) = 1+1+1+1 := by decide
  rw [e]
  simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add, Int.one_mul,
    Int.mul_one, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

theorem mixedInvariant (h a b r s t w : Int) :
    2*(h*r)*(a*w)-(a*r+h*s)*(h*w+a*t+b*s)+2*(a*s)*(b*r+h*t)
       = (a*r-h*s)*(h*w-a*t+b*s) := by
  have e : (2:Int) = 1+1 := by decide
  rw [e]
  simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add, Int.one_mul,
    Int.mul_one, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

def gap10 (db ds v w2 N : Int) : Int := 36*(db-v*N)-10*ds+5*w2*N

theorem hyperbolaGaps :
    5*49 > 18*13 ∧ gap10 100 310 0 0 100 = 500 ∧
    gap10 145 445 1 6 90 = 230 ∧ gap10 181 562 1 5 81 = 5 ∧
    44+2 = 46 ∧ 2*44+7+7-2*5 = 2*46 := by decide

#print axioms conicProduct
#print axioms crossResultant
#print axioms stepEquation
#print axioms recenteredVector
#print axioms discriminant
#print axioms mixedInvariant
#print axioms hyperbolaGaps
end C3WeakJoint
