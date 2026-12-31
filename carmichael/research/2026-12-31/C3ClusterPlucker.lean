import Std
namespace C3PluckerCoordinates
def minor (p q : Int × Int) : Int := p.1*q.2 - q.1*p.2
theorem five_column_minors (a N h b c d v : Int)
    (heq : h*b*c=N*(b+c)+a)
    (hd : d=h*c-N) (hv : v=h*b-N) :
    let p1 : Int × Int := (1,0)
    let p2 : Int × Int := (0,1)
    let p3 := (-N,b)
    let p4 := (-d,c)
    let p5 := (-h,1)
    minor p1 p2=1 ∧ minor p2 p3=N ∧ minor p3 p4=a ∧ minor p4 p5=N ∧ minor p1 p5=1 ∧
    minor p1 p3=b ∧ minor p1 p4=c ∧ minor p2 p4=d ∧ minor p2 p5=h ∧ minor p3 p5=v := by
  dsimp [minor]
  rw [hd,hv]
  simp only [Int.neg_mul,Int.mul_neg,Int.sub_mul]
  simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm,Int.mul_add] at heq ⊢
  simp only [Int.mul_zero, Int.mul_one, Int.zero_mul, Int.one_mul, Int.sub_zero, Int.neg_zero]
  and_intros <;> first | trivial | omega
end C3PluckerCoordinates

