import Std

/- Exact finite arithmetic for the additional weighted-module index
   and filtration gain. The determinant/module proof itself is separate
   mathematics and is not formalized here. -/
namespace C3WeightedModuleGain

theorem d200_gain :
    (26395360 : Int)+4668761=31064121 := by decide

theorem d1000_gain :
    (16633216800 : Int)+2805608250=19438825050 := by decide

theorem d200_threshold (t d : Int) :
    (250*((4*t-d)*38715994+2*d*31064121) >
       271*d*258845870+750*t*10933840) ↔
    (3051561400*t > 6429416877*d) := by omega

theorem d1000_threshold (t d : Int) :
    (250*((4*t-d)*24122586829+2*d*19438825050) >
       271*d*159017809350+750*t*6700013200) ↔
    (190975769290*t > 394050605161*d) := by omega

theorem d200_binding :
    (3051561400 : Int)*63853 < 33625*6429416877 ∧
    (3051561400 : Int)*6926007 < 3438625*6429416877 ∧
    (3051561400 : Int)*4482457 < 3820475*6429416877 ∧
    (3051561400 : Int)*5962 < 3375*6429416877 ∧
    2*(3051561400 : Int) < 6429416877 := by decide

theorem d1000_binding :
    (190975769290 : Int)*63853 < 33625*394050605161 ∧
    (190975769290 : Int)*6926007 < 3438625*394050605161 ∧
    (190975769290 : Int)*4482457 < 3820475*394050605161 ∧
    (190975769290 : Int)*5962 < 3375*394050605161 ∧
    2*(190975769290 : Int) < 394050605161 := by decide

theorem thresholds_improve :
    (3051561400 : Int)*6429416877 < 3051561400*6860540427 ∧
    (3051561400 : Int)*394050605161 < 190975769290*6429416877 := by decide

theorem d200_perturbed_budget (t d u eta etaa : Int) :
    250*((4*t-d-eta)*38715994+2*(d-3*etaa)*31064121
      -u*258845870-(3*t+eta+6*etaa)*10933840) =
    (250*(4*38715994-3*10933840))*t
      -(250*(38715994-2*31064121)+271*258845870)*d
      -250*(38715994+10933840)*eta
      -1500*(31064121+10933840)*etaa
      -258845870*(250*u-271*d) := by omega

#print axioms d200_threshold
#print axioms d1000_threshold
#print axioms d200_binding
end C3WeightedModuleGain

