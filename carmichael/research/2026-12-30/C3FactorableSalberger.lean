import Std

/- Finite arithmetic for the stronger factorable-a subdivision theorem.
   Uses rational u=271/250, limiting v=229/250. The arithmetic is
   conditional on the separately proved determinant and Salberger
   curve-cover estimates. No analytic or algebraic-geometric library
   theorem is formalized here. -/
namespace C3FactorableSalberger

theorem degree_three_radical_check :
    (3 * 313 * 313 : Int) > 4 * 271 * 271 := by decide

theorem limiting_u_v :
    (271 : Int) + 229 = 2 * 250 := by decide

theorem deleted_line_sector (t d : Int) (ht : t>0) (hd : 2*d<t) :
    9*t+2*d<12*t := by omega

theorem d200_threshold (t d : Int) :
    (250*((4*t-d)*38715994+2*d*22441650) >
       271*d*258845870+750*t*10933840) ↔
    (3051561400*t > 6860540427*d) := by omega

theorem plane10_threshold (t d : Int) :
    (250*((4*t-d)*92+2*d*54) > 271*d*486+750*t*33) ↔
    (33625*t > 63853*d) := by omega

theorem quadric100_d1_threshold (t d : Int) :
    (250*((4*t-d)*89225+2*d*109428) > 229*d*746410+750*t*27270) ↔
    (3438625*t > 6926007*d) := by omega

theorem quadric100_d2_threshold (t d : Int) :
    (250*((4*t-d)*193109+2*d*109428) > 229*d*811070+750*t*53720) ↔
    (3820475*t > 4482457*d) := by omega

theorem constant_plane_threshold (t d : Int) :
    (250*54*5*t > 440*271*d) ↔ (3375*t > 5962*d) := by omega

theorem binding_threshold :
    (3051561400 : Int)*63853 < 33625*6860540427 ∧
    (3051561400 : Int)*6926007 < 3438625*6860540427 ∧
    (3051561400 : Int)*4482457 < 3820475*6860540427 ∧
    (3051561400 : Int)*5962 < 3375*6860540427 ∧
    2*(3051561400 : Int) < 6860540427 := by decide

theorem improves_previous :
    (61031228 : Int)*6860540427 < 3051561400*174665519 ∧
    (488249824 : Int)*6860540427 < 3051561400*1319670391 := by decide

theorem d200_margin_budget (t d u eta etaa : Int) :
    250*((4*t-d-eta)*38715994+2*(d-3*etaa)*22441650
      -u*258845870-(3*t+eta+6*etaa)*10933840) =
    (250*(4*38715994-3*10933840))*t
      -(250*(38715994-2*22441650)+271*258845870)*d
      -250*(38715994+10933840)*eta
      -1500*(22441650+10933840)*etaa
      -258845870*(250*u-271*d) := by omega

theorem quadric100_d1_margin_budget (t d v eta etaa : Int) :
    250*((4*t-d-eta)*89225+2*(d-3*etaa)*109428
      -v*746410-(3*t+eta+6*etaa)*27270) =
    (250*(4*89225-3*27270))*t
      -(250*(89225-2*109428)+229*746410)*d
      -250*(89225+27270)*eta
      -1500*(109428+27270)*etaa
      -746410*(250*v-229*d) := by omega

theorem concrete_d200_margin :
    (8000*38715994 + 2000*22441650 - 1084*258845870 - 6750*10933840 : Int)
      = 218908920 := by decide

theorem concrete_plane_margin :
    (8000*92 + 2000*54 - 1084*486 - 6750*33 : Int)=94426 := by decide

theorem concrete_q1_margin :
    (32000*89225 + 8000*109428 - 3668*746410 - 27000*27270 : Int)
      =256502120 := by decide

theorem concrete_q2_margin :
    (32000*193109 + 8000*109428 - 3668*811070 - 27000*53720 : Int)
      =2629467240 := by decide

theorem concrete_const_plane_margin :
    (2250*54*5 - 440*1084 : Int) =130540 := by decide

#print axioms degree_three_radical_check
#print axioms d200_threshold
#print axioms binding_threshold
#print axioms quadric100_d1_margin_budget
end C3FactorableSalberger

