import Std

/- Homogeneous forms. Exponents are integers in a common arbitrary unit.
   This checks the arithmetic used in the proof, not prime distribution. -/
namespace GoldbachCodex02

theorem fits_two (A B a b t : Int)
    (hs : a+b+2*t ≤ A+B) : a+t ≤ A ∨ b+t ≤ B := by
  omega

theorem lock_second (D V l a b c t : Int)
    (hp : a+b+c+2*t ≤ D)
    (ha : V < a+t) (hb : l < b+t) (hb' : b ≤ l) :
    l < b+t ∧ b+t ≤ l+t ∧ c < D-V-(b+t) := by
  omega

theorem pin_limits (D H d S V a b c : Int)
    (hd : D = H - 2*d) (hl : 2*H-S ≤ b)
    (ha : a ≤ V) (hc : c ≤ D-V-b) :
    2*V+b+2*c ≤ S-4*d ∧ V+a+5*b+2*c ≤ 2*D+3*b ∧
    46*V+32*a+146*b+78*c ≤ 78*D+68*b := by
  omega

theorem alternative_limits (D V B a b : Int)
    (hs : D-B < V) (ha : a ≤ V) (hb : b ≤ D-V) :
    2*V+b ≤ D+V ∧ V+a+5*b ≤ 2*D+3*B ∧
    46*V+32*a+146*b ≤ 78*D+68*B := by
  omega

theorem spare_exponent (S d e V B C : Int)
    (hd : 0 < d) (he : 1000*e ≤ d)
    (h : 2*V+B+2*C ≤ S-4*d) :
    100*(2*(V+d)+B+2*(C+2*e)) < 100*S-8*d := by
  omega

theorem mark_fits (S d r v : Int)
    (hd' : 10*d ≤ S)
    (hr : r ≤ 249985*S)
    (hv : v ≤ 194500*S ∨ 249990*S ≤ v) :
    r ≤ v-d ∨ r ≤ 1000000*S-555150*S-(v-d)-2*d := by
  omega

theorem long_cases (S : Int) (hS : 0 < S) :
    4*(249990*S)+12*S < 1000000*S ∧
    2*(444500*S)+194500*S > 1000000*S ∧
    444500*S+3*(194500*S) > 1000000*S ∧
    3*(444500*S) > 1000000*S := by
  omega

theorem two_smallest (S a b c d e : Int)
    (ha : 194500*S < a) (hab : a ≤ b) (hbc : b ≤ c)
    (hcd : c ≤ d) (hde : d ≤ e)
    (ht : a+b+c+d+e ≤ 1000000*S) :
    389000*S < a+b ∧ a+b ≤ 400000*S := by
  omega

theorem energy_exponent (S A B Q r : Int) (hS : 0 < S)
    (hA : A ≤ 250000*S) (hB : B ≤ 250000*S)
    (hQ : Q ≤ 555150*S) (hr : r ≤ 12*S) :
    9*Q+6*(A+B)+8*r ≤ 7996446*S ∧
    9*Q+6*(A+B)+8*r < 8*1000000*S := by
  omega

theorem isolate_primes (g c t : Int) (h : t < g+c) (l : c-g ≤ t) : 0 < g := by
  omega

#print axioms fits_two
#print axioms lock_second
#print axioms pin_limits
#print axioms alternative_limits
#print axioms spare_exponent
#print axioms mark_fits
#print axioms long_cases
#print axioms two_smallest
#print axioms energy_exponent
#print axioms isolate_primes
end GoldbachCodex02
