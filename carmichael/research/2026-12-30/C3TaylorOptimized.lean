import Std
/- Optional larger fixed-degree Taylor-recentered determinant certificate.
   Purely finite exponent comparisons, not a formal analytic proof. -/
namespace C3TaylorOptimized

theorem gain_sum :
    (172128088410886 : Int)+24141649909225=196269738320111 := by decide

theorem optimized_threshold (t d : Int) :
    (250*((4*t-d)*245763047168114+2*d*196269738320111) >
       271*d*1595006314329272+(750*t-187*d)*71175977886796) ↔
    (9619053187650850*t > 19112134797518743*d) := by omega

theorem plane_second_threshold (t d : Int) :
    (1000*((4*t-d)*92+2*d*54) >
       917*d*486+(3000*t-1249*d)*33) ↔
    (53800*t > 77689*d) := by omega

theorem quad1_second_threshold (t d : Int) :
    (1000*((4*t-d)*89225+2*d*109428) >
       917*d*746410+(3000*t-1249*d)*27270) ↔
    (13754500*t > 26038337*d) := by omega

theorem quad2_second_threshold (t d : Int) :
    (1000*((4*t-d)*193109+2*d*109428) >
       917*d*811070+(3000*t-1249*d)*53720) ↔
    (61127600*t > 65090791*d) := by omega

theorem const_second_threshold (t d : Int) :
    (1000*54*5*t>440*917*d) ↔ (6750*t>10087*d) := by omega

theorem binding_and_over_503 :
    (9619053187650850 : Int)*77689 < 53800*19112134797518743 ∧
    (9619053187650850 : Int)*26038337 < 13754500*19112134797518743 ∧
    (9619053187650850 : Int)*65090791 < 61127600*19112134797518743 ∧
    (9619053187650850 : Int)*10087 < 6750*19112134797518743 ∧
    1000*(9619053187650850 : Int)>503*19112134797518743 ∧
    100*(9619053187650850 : Int)<51*19112134797518743 := by decide

theorem d10000_improves_d1000 :
    (190975769290 : Int)*19112134797518743 <
    9619053187650850*381521580477 := by decide

-- Exact margin numerator at Δ=503/1000, scaled denominator 250000.
theorem concrete_d10000_margin :
    (874250*245763047168114+251500*196269738320111
      -271*503*1595006314329272-(750000-187*503)*71175977886796 : Int)
      =112987689978445420 := by decide

-- Remaining margins use denominator 1000000, second cube.
theorem concrete_plane_margin :
    (3497000*92+1006000*54-917*503*486-(3000000-1249*503)*33 : Int)
      =73612165 := by decide

theorem concrete_q1_margin :
    (3497000*89225+1006000*109428-917*503*746410-(3000000-1249*503)*27270 : Int)
      =13144329780 := by decide

theorem concrete_q2_margin :
    (3497000*193109+1006000*109428-917*503*811070-(3000000-1249*503)*53720 : Int)
      =283869321270 := by decide

theorem concrete_const_plane_margin :
    (1000000*54*5-440*917*503 : Int)=67049560 := by decide

#print axioms optimized_threshold
#print axioms binding_and_over_503
#print axioms concrete_d10000_margin
end C3TaylorOptimized

