import Std

/- Integer homogeneous forms of the angular support inequalities.
   S is the common scale, D is the level multiplied by S.
   No analytic statement about primes or measures is formalized here. -/
namespace GoldbachCodex01

theorem five_support (S D a b c d e : Int)
    (hS : 0 < S) (hd : 5243*S ≤ 10000*D)
    (ht : a+b+c+d+e = S)
    (hcd : c ≤ d) (hde : d ≤ e) (hb : D+d+e ≤ S) :
    D < 2*(a+b) ∧ 2*d < D := by
  omega

theorem seven_support (S D a b c d e f g : Int)
    (hS : 0 < S) (hd : 5243*S ≤ 10000*D)
    (ht : a+b+c+d+e+f+g = S)
    (hcd : c ≤ d) (hde : d ≤ e) (hef : e ≤ f) (hfg : f ≤ g)
    (hb : D+e+f+g ≤ S) :
    18*S < 100*(a+b) ∧ 100*d < 18*S ∧ D < 2*(a+b+c) := by
  omega

theorem seven_pair_region (S D a b c d e f g : Int)
    (ht : a+b+c+d+e+f+g = S) (hab : a ≤ b) (hbc : b ≤ c)
    (hcd : c ≤ d) (hde : d ≤ e) (hef : e ≤ f) (hfg : f ≤ g)
    (hp : D ≤ 2*(a+b)) :
    D+e+f+g ≤ S ∧ 3*D-S ≤ 5*a ∧ 2*g ≤ 2*S-3*D := by
  omega

theorem gap_simplex (S D a b c d e f g : Int)
    (ht : a+b+c+d+e+f+g = S) :
    D ≤ 2*(a+b) ↔
      10*(b-a)+20*(c-b)+16*(d-c)+12*(e-d)+8*(f-e)+4*(g-f) ≤ 4*S-7*D := by
  omega

theorem old_pair_misses (S D q : Int) (hS : 0 < S)
    (hd : 5243*S ≤ 10000*D) (hq : D+q ≤ S) : 1000*q < 490*S := by
  omega

theorem new_pair_inside (S D r q : Int) (hS : 0 < S)
    (hd : 10000*D ≤ 5245*S)
    (hr : 275*S ≤ 1000*r) (hr' : 1000*r ≤ 286*S)
    (hq : 452*S ≤ 1000*q) (hq' : 1000*q ≤ 473*S) :
    let t := S-r-q
    240*S < 1000*t ∧ 1000*t ≤ 273*S ∧ t < r ∧ r < q ∧ q+D < S ∧
    1000*r+213*S < 500*S := by
  dsimp
  omega

#print axioms five_support
#print axioms seven_support
#print axioms seven_pair_region
#print axioms gap_simplex
#print axioms old_pair_misses
#print axioms new_pair_inside

end GoldbachCodex01
