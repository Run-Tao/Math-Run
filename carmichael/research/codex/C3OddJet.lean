import Std
/- Codex 34. Eliminate the shared next coefficient of the two evaluations.
   The inputs are integer equalities after choosing its residue and lifts.
   No asymptotic height estimate is formalized. -/
namespace C3OddJet

theorem cancel (L v z x p h a b n : Int)
    (value : v*z+p=L*h+L*L*a)
    (deriv : x-n*p= -(n-1)*(L*h)+L*L*b) :
    L*L ∣ x+(n-1)*(v*z)-p := by
  refine ⟨b+(n-1)*a, ?_⟩
  rw [Int.neg_mul] at deriv
  have q := congrArg (fun t : Int => (n-1)*t) value
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
    Int.neg_mul, Int.one_mul, Int.mul_one, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm] at q deriv ⊢
  omega

theorem newPin :
    let a : Int := 1566161428
    let b : Int := 1696096481
    let m : Int := 2304773659
    let u : Int := 146650350*7
    let z : Int := 4000870140
    let t : Int := 11872675367
    let D := 2*(a+b)
    let J := D+m-a-2*b
    let H := 7*u+2*b-7*(b-a)
    let R := 14497*u+11450*J-8950*D
    let curve := (73*25*3+4*49*49)*u + 625*(7*J-3*D)-73*25*H
    3*z>t ∧ 822*z<277*t ∧ 613688768*z<206842485*t ∧
    7*b=t ∧ b+m=z ∧ a+2*b+3*m=t ∧
    H>4*D-7*(2*b-u) ∧ H≤4*D-6*(2*b-u) ∧
    23447*(z-a-2*b+u)=2*R ∧
    23447*curve=R*(3*25+4*49)^2 := by decide

#print axioms cancel
#print axioms newPin
end C3OddJet
