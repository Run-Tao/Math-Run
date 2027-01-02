import Std

/- Codex 35–37. Selected arithmetic and finite equalities only.
   No determinant method, asymptotic height, or global theorem is formalized. -/
namespace C3Joint

theorem divisor (p v z m s L u w : Int)
    (hp : p+v*z = L*u) (hm : m+v*s = L*w) :
    L ∣ p*s-z*m := by
  refine ⟨u*s-z*w, ?_⟩
  have a := congrArg (fun t : Int => t*s) hp
  have b := congrArg (fun t : Int => z*t) hm
  simp only [Int.add_mul, Int.mul_add, Int.mul_sub, Int.mul_assoc,
    Int.mul_comm, Int.mul_left_comm] at a b ⊢
  omega

theorem nonzero (p z m n s t : Int)
    (hp : p ≠ 0) (hd : m*t-n*s ≠ 0) :
    p*s-z*m ≠ 0 ∨ p*t-z*n ≠ 0 := by
  have h : p*(m*t-n*s) ≠ 0 := Int.mul_ne_zero hp hd
  have eq : p*(m*t-n*s) = m*(p*t-z*n)-n*(p*s-z*m) := by
    simp only [Int.mul_sub, Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
    omega
  by_cases h₁ : p*s-z*m = 0
  · right
    intro h₂
    rw [eq,h₁,h₂,Int.mul_zero,Int.mul_zero] at h
    exact h (by decide)
  · exact Or.inl h₁

theorem capProgression (s q a k m R : Int)
    (full : k*a*q = m*(q+a*s)+a+s)
    (eq : a*R = q*m+s) (ha : a ≠ 0) :
    (q+s*a)*R = q*q*k+s*s-q := by
  apply Int.eq_of_mul_eq_mul_left ha
  have h := congrArg (fun t : Int => q*t) full
  have e := congrArg (fun t : Int => (q+s*a)*t) eq
  simp only [Int.add_mul, Int.mul_add, Int.mul_sub, Int.mul_assoc,
    Int.mul_left_comm, Int.mul_comm] at h e ⊢
  omega

theorem pin36 :
    let a : Int := 21895979199
    let b : Int := 23675528172
    let m : Int := 32160553887
    let u : Int := 14263336916
    let t : Int := 165728697204
    let z : Int := 55836082059
    let D := 2*(a+b)
    let K := m-a
    let J := D+K-2*b
    let W := b-u
    let L := b-K
    let g71 := 10*(2*a+b+W-9*(b-a)-3*L)
    let H142 := 142*9*u+355*L+2*g71
    let R := 14497*u+11450*J-8950*D
    let curve142 := 142*((34*12*4+5*23*23)*u+144*(9*J-4*D))-34*12*H142
    7*b=t ∧ a=b-3*z+t ∧ b+m=z ∧ a+2*b+3*m=t ∧
    55242899068*z=18612027353*t ∧ 279*z<94*t ∧ 3*z>t ∧
    147097888*z<49560377*t ∧
    0<g71 ∧ 2*g71≤355*L ∧ H142≤142*(5*D-8*(2*b-u)) ∧
    23447*(z-a-2*b+u)=2*R ∧
    23447*curve142=142*R*(4*12+5*23)^2 := by decide

theorem capWidth :
    let num : Int := 133*278+25*(110*37-85*64)
    13*25-47=278 ∧ 2*num*2725=2724*218*25 ∧ 0<2*num ∧
    2*num < 218*25 := by decide

#print axioms divisor
#print axioms nonzero
#print axioms capProgression
#print axioms pin36
#print axioms capWidth

end C3Joint
