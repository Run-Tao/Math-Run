import Std

/- Arithmetic assertions in the packing and the one-sided source argument.
   All homogeneous inequalities use one common denominator. -/
namespace GoldbachCodex04

theorem two_bins (x y a b t : Int) (h : x+y+2*t ≤ a+b) :
    x+t ≤ a ∨ y+t ≤ b := by omega

theorem single_crossing (x y U : Int) (h₁ : 2*x ≤ U) (h₂ : 2*y ≤ U) :
    x+y ≤ U := by omega

theorem third_or_later (s z l U : Int)
    (hz : 2*z ≤ s) (hs : s < l) (hw : 3*l ≤ 2*U) :
    s+z ≤ U := by omega

theorem lock_c (D V l U c : Int)
    (lo : D-V-U < c) (hi : c ≤ D-V-l) :
    l ≤ D-V-c ∧ D-V-c < U := by omega

theorem lock_b (D V U c b : Int)
    (h : c ≤ D-V-U) (hu : b ≤ U) :
    c ≤ D-V-b := by omega

theorem move_mark (D l t V : Int) (h : 2*t ≤ D-l) :
    t ≤ V ∨ t ≤ D-V-l := by omega

theorem costs (S H D V d B a c : Int)
    (hd : D = H-2*d) (hb : 2*H-S ≤ B)
    (ha : a ≤ V) (hc : c ≤ D-V-B) :
    2*V+B+2*c ≤ S-4*d ∧ V+a+5*B+2*c ≤ 2*D+3*B ∧
    46*V+32*a+146*B+78*c ≤ 78*D+68*B := by omega

theorem two_long_alone (S x y : Int)
    (hs : S > 0) (hx : x > 428900*S) (hy : y > 428900*S) :
    1000000*S-x-y < 190000*S := by omega

theorem three_middle_too_short (S x y z : Int)
    (h : 0 < S) (hx : x ≤ 264004*S) (hy : y ≤ 264004*S)
    (hz : z ≤ 264004*S) : x+y+z < 1000000*S := by omega

theorem three_and_long (S x y z w : Int)
    (ha : x > 190000*S) (hx : x ≤ y) (hy : y ≤ z)
    (hw : w > 428900*S) (ht : x+y+z+w ≤ 1000000*S) :
    380000*S < x+y ∧ x+y < 400000*S := by omega

theorem five_middle (S x y z u v : Int)
    (ha : x > 190000*S) (hx : x ≤ y) (hy : y ≤ z)
    (hz : z ≤ u) (hu : u ≤ v) (ht : x+y+z+u+v ≤ 1000000*S) :
    380000*S < x+y ∧ x+y ≤ 400000*S := by omega

theorem energy_margin (S H b : Int) (hs : S > 0)
    (hh : 9*(H+75*S)+12*b ≤ 8000000*S) :
    9*H+12*(b+4*S)+8*(6*S) < 8*999950*S := by omega

theorem four_deletion (raw four deleted : Int)
    (h : 0 ≤ deleted) (eq : four=4*raw+deleted) :
    4*raw ≤ four := by omega

#print axioms two_bins
#print axioms single_crossing
#print axioms third_or_later
#print axioms lock_c
#print axioms lock_b
#print axioms move_mark
#print axioms costs
#print axioms two_long_alone
#print axioms three_middle_too_short
#print axioms three_and_long
#print axioms five_middle
#print axioms energy_margin
#print axioms four_deletion
end GoldbachCodex04
