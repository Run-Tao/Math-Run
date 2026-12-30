import Std

/- Finite exponent algebra for factorable-a two-stage subdivision.
   All exponents are scaled integers; no analytic, lattice, Pila or
   determinant-valuation lemma is claimed to be formalized. -/
namespace C3FactorableSubdivision

theorem subcube_count (t d b l u : Int) (hl : 3*l=4*d+3*b) :
    (12*t-2*d-3*b)+3*(l-u)=12*t+2*d-3*u := by omega

theorem high_degree_count (t d u : Int) :
    3*(12*t+2*d-3*u)+4*u=36*t+6*d-5*u := by omega

theorem high_degree_saving (t d u : Int) (h : 5*u>6*d) :
    3*(12*t+2*d-3*u)+4*u<36*t := by omega

theorem plane_count (t d u : Int) :
    (12*t+2*d-3*u)+u=12*t+2*d-2*u := by omega

theorem plane_saving (t d u : Int) (h : u>d) :
    (12*t+2*d-3*u)+u<12*t := by omega

theorem quadric_count (t d u v : Int) :
    (12*t+2*d-3*u)+2*(u-v)+v=12*t+2*d-u-v := by omega

theorem quadric_saving (t d u v : Int) (h : u+v>2*d) :
    (12*t+2*d-3*u)+2*(u-v)+v<12*t := by omega

theorem unbalanced_count (t d b e : Int)
    (hb : 9*b=2*d) (he : 3*e=36*t+2*d-12*b) :
    9*e=108*t-2*d := by omega

theorem d200_threshold (t d : Int) :
    (5*(4*t-d)*38715994 > 6*d*258845870+15*t*10933840) ↔
    (61031228*t > 174665519*d) := by omega

theorem plane10_threshold (t d : Int) :
    (5*(4*t-d)*92 > 6*d*486+15*t*33) ↔
    (1345*t > 3376*d) := by omega

theorem quadric100_d1_threshold (t d : Int) :
    (5*(4*t-d)*89225 > 4*d*746410+15*t*27270) ↔
    (275090*t > 686353*d) := by omega

theorem quadric100_d2_threshold (t d : Int) :
    (5*(4*t-d)*193109 > 4*d*811070+15*t*53720) ↔
    (611276*t > 841965*d) := by omega

theorem constant_plane_threshold (t d : Int) :
    (5*54*5*t>440*6*d) ↔ (45*t>88*d) := by omega

theorem d1000_threshold (t d : Int) :
    (5*(4*t-d)*24122586829 > 6*d*159017809350+15*t*6700013200) ↔
    (76390307716*t > 214943958049*d) := by omega

theorem d200_is_binding :
    (61031228 : Int)*3376 < 1345*174665519 ∧
    (61031228 : Int)*686353 < 275090*174665519 ∧
    (61031228 : Int)*841965 < 611276*174665519 ∧
    (61031228 : Int)*88 < 45*174665519 := by decide

theorem d1000_is_binding :
    (76390307716 : Int)*3376 < 1345*214943958049 ∧
    (76390307716 : Int)*686353 < 275090*214943958049 ∧
    (76390307716 : Int)*841965 < 611276*214943958049 ∧
    (76390307716 : Int)*88 < 45*214943958049 := by decide

theorem d1000_improves_d200 :
    (61031228 : Int)*214943958049 <
    76390307716*174665519 := by decide

theorem d200_perturbed_budget (t d u eta etaa : Int) :
    5*((4*t-d-eta)*38715994-u*258845870-(3*t+eta+6*etaa)*10933840) =
    61031228*10*t-174665519*10*d
      -5*(38715994+10933840)*eta-30*10933840*etaa
      -258845870*(5*u-6*d) := by omega

theorem q100d1_perturbed_budget (t d v eta etaa : Int) :
    5*((4*t-d-eta)*89225-v*746410-(3*t+eta+6*etaa)*27270) =
    275090*5*t-686353*5*d
      -5*(89225+27270)*eta-30*27270*etaa
      -746410*(5*v-4*d) := by omega

#print axioms d200_threshold
#print axioms quadric100_d1_threshold
#print axioms quadric_saving
#print axioms d1000_threshold
end C3FactorableSubdivision

