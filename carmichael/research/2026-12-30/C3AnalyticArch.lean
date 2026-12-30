import Std
/- Finite arithmetic only, for the analytic-archimedean
   determinant bound of C3-75. The convergent determinant
   expansion and geometric sieve are not formalized. -/
namespace C3AnalyticArch

theorem d200_threshold (t d : Int) :
    (750*((4*t-d)*38715994+2*d*31064121) >
       813*d*258845870+2250*t*10933840-187*d*(38715994+2*10933840)) ↔
    (3814451750*t >7564723303*d) := by omega

theorem d1000_threshold (t d : Int) :
    (750*((4*t-d)*24122586829+2*d*19438825050) >
       813*d*159017809350+2250*t*6700013200-187*d*(24122586829+2*6700013200)) ↔
    (19097576929000*t>37066150958159*d) := by omega

theorem optimized_gain :
    (171419008738385 : Int)+24614464210692=196033472949077 := by decide

theorem d10000_threshold (t d : Int) :
    (750*((4*t-d)*245168584424599+2*d*196033472949077) >
      813*d*1593588154984270+2250*t*70591231597393
        -187*d*(245168584424599+2*70591231597393)) ↔
    (38445032145310850*t>74211050199481351*d) := by omega

theorem optimized_binding :
    (38445032145310850 : Int)*77689 < 53800*74211050199481351 ∧
    (38445032145310850 : Int)*26038337 < 13754500*74211050199481351 ∧
    (38445032145310850 : Int)*65090791 < 61127600*74211050199481351 ∧
    (38445032145310850 : Int)*10087 < 6750*74211050199481351 ∧
    1000*(38445032145310850 : Int)>518*74211050199481351 ∧
    100*(38445032145310850 : Int)<52*74211050199481351 := by decide

theorem improved_over_taylor :
    (9619053187650850 : Int)*74211050199481351 <
    38445032145310850*19112134797518743 := by decide

theorem arch_margin_at_518 :
    (2611500*245168584424599+777000*196033472949077
      -813*518*1593588154984270-2250000*70591231597393
      +187*518*(245168584424599+2*70591231597393) : Int)
      =55622129692652730 := by decide

-- The remaining plane and quadric determinants retain the
-- previously audited integer Taylor shift with second-cube v=.917.
theorem plane_margin_at_518 :
    (3482000*92+1036000*54-917*518*486-(3000000-1249*518)*33 : Int)
       =67785490 := by decide

theorem quad1_margin_at_518 :
    (3482000*89225+1036000*109428-917*518*746410-(3000000-1249*518)*27270 : Int)
       =5332828680 := by decide

theorem quad2_margin_at_518 :
    (3482000*193109+1036000*109428-917*518*811070-(3000000-1249*518)*53720 : Int)
       =274105702620 := by decide

theorem constant_plane_margin_at_518 :
    (1000000*54*5-440*917*518 : Int)=60997360 := by decide

#print axioms d10000_threshold
#print axioms optimized_binding
#print axioms arch_margin_at_518
end C3AnalyticArch

