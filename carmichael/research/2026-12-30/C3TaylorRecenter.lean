import Std
/- Finite exact exponent and threshold arithmetic for integer
   quadratic Taylor recentering in fractional lattice subboxes.
   Taylor's theorem, lattice geometry and analytic determinant
   proofs are not formalized. -/
namespace C3TaylorRecenter

theorem rounding_first (t d b z : Int)
    (hd : 100*d ≤ 51*t) (ht : t>0)
    (hb : 9*b ≤ 2*d) (hz : 750*z=1000*d+750*b-813*d) :
    2*271*d + 750*z < 750*t := by omega

-- The scaled statement is: (2u+3ζ/Δ)*Δ < 3.
theorem rounding_first_exact (t d b : Int)
    (hd : 100*d ≤ 51*t) (ht : t>0) (hb : 9*b≤2*d) :
    542*d + (1000*d+750*b-813*d) < 750*t := by omega

theorem rounding_second_exact (t d b : Int)
    (hd : 100*d ≤ 51*t) (ht : t>0) (hb : 9*b≤2*d) :
    2*229*d + (1000*d+750*b-687*d) < 750*t := by omega

theorem d200_threshold (t d : Int) :
    (250*((4*t-d)*38715994+2*d*31064121) >
       271*d*258845870+(750*t-187*d)*10933840) ↔
    (3051561400*t > 6224954069*d) := by omega

theorem d1000_threshold (t d : Int) :
    (250*((4*t-d)*24122586829+2*d*19438825050) >
       271*d*159017809350+(750*t-187*d)*6700013200) ↔
    (190975769290*t > 381521580477*d) := by omega

theorem plane_threshold (t d : Int) :
    (250*((4*t-d)*92+2*d*54) >
       271*d*486+(750*t-187*d)*33) ↔
    (13450*t > 24307*d) := by omega

theorem quadric1_first_threshold (t d : Int) :
    (250*((4*t-d)*89225+2*d*109428) >
       229*d*746410+(750*t-187*d)*27270) ↔
    (1375450*t > 2668413*d) := by omega

theorem quadric2_first_threshold (t d : Int) :
    (250*((4*t-d)*193109+2*d*109428) >
       229*d*811070+(750*t-187*d)*53720) ↔
    (3820475*t > 4231316*d) := by omega

theorem quadric1_second_threshold (t d : Int) :
    (250*((4*t-d)*89225+2*d*109428) >
       229*d*746410+(750*t-313*d)*27270) ↔
    (6877250*t > 12998463*d) := by omega

theorem quadric2_second_threshold (t d : Int) :
    (250*((4*t-d)*193109+2*d*109428) >
       229*d*811070+(750*t-313*d)*53720) ↔
    (3820475*t > 4062098*d) := by omega

theorem d1000_binding_above_half :
    (190975769290 : Int)*24307 < 13450*381521580477 ∧
    (190975769290 : Int)*2668413 < 1375450*381521580477 ∧
    (190975769290 : Int)*4231316 < 3820475*381521580477 ∧
    (190975769290 : Int)*5962 < 3375*381521580477 ∧
    2*(190975769290 : Int) > 381521580477 ∧
    10000*(190975769290 : Int) > 5001*381521580477 := by decide

-- Ratios deliberately cleared using t=2,d=1 at Δ=1/2.
theorem concrete_half_D1000 :
    (250*((8-1)*24122586829+2*19438825050)
     -271*159017809350-(1500-187)*6700013200 : Int)
      =42995810300 := by decide

theorem concrete_half_plane :
    (250*((8-1)*92+2*54)-271*486-(1500-187)*33 : Int)
      =12965 := by decide

theorem concrete_half_q1 :
    (1000*((8-1)*89225+2*109428)-917*746410-(6000-748)*27270 : Int)
      =15750990 := by decide

theorem concrete_half_q2 :
    (1000*((8-1)*193109+2*109428)-917*811070-(6000-748)*53720 : Int)
      =544730370 := by decide

theorem concrete_half_const_plane :
    (250*54*10-440*271 : Int)=15760 := by decide

#print axioms d1000_threshold
#print axioms d1000_binding_above_half
#print axioms rounding_first_exact
end C3TaylorRecenter

