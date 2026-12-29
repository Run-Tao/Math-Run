import Std

namespace ChenGrid
def entry (N u d v e i j : Int) : Int := N - (u+i*d)*(v+j*e)

theorem row_step (N u d v e i j : Int) :
    entry N u d v e i (j+1) - entry N u d v e i j = -((u+i*d)*e) := by
  simp only [entry, Int.add_mul, Int.one_mul, Int.mul_add]
  omega

theorem col_step (N u d v e i j : Int) :
    entry N u d v e (i+1) j - entry N u d v e i j = -(d*(v+j*e)) := by
  simp only [entry, Int.add_mul, Int.one_mul, Int.mul_add]
  omega

theorem mixed_step (N u d v e i j : Int) :
    (entry N u d v e (i+1) (j+1) - entry N u d v e (i+1) j)
      - (entry N u d v e i (j+1) - entry N u d v e i j) = -(d*e) := by
  rw [row_step, row_step]
  simp only [Int.add_mul, Int.one_mul]
  omega

#print axioms mixed_step
end ChenGrid
