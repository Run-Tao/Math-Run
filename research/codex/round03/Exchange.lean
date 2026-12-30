import Std

/- The finite part of the reflected counting argument.  This file does not
   assume a conjecture about primes or purport to formalize the sieve. -/
namespace GoldbachCodex03

theorem exchange (kept dropped total raw cost : Int)
    (h : total = kept + dropped) (lo : raw ≤ total) (hi : dropped ≤ cost) :
    raw-cost ≤ kept := by omega

theorem rare_bad_set (mass count error : Int)
    (lo : 4*mass-error ≤ count) (bad : count ≤ 3*mass) :
    mass ≤ error := by omega

theorem rare_fixed (mass count error : Int)
    (lo : 28*mass-error ≤ count) (bad : count ≤ 20*mass) :
    8*mass ≤ error := by omega

theorem two_capacities (a b A B t : Int) (hp : a+b+2*t ≤ A+B) :
    a+t ≤ A ∨ b+t ≤ B := by omega

theorem short_source (S v b c : Int) (hs : 0 < S)
    (hv : 99000*S ≤ v) (hv' : v ≤ 151000*S)
    (hb : b ≤ 195110000*S) (hc : c ≤ 402286000*S) :
    S < v ∧ 2*v+b+2*c < 999990000*S ∧
    7*1000000000*S+32*(v+5*b+2*c) < 32*1999500000*S ∧
    46*v+146*b+78*c < 32*1900000000*S := by omega

theorem two_marks (S delta r D : Int) (hs : 0 < S)
    (hd : delta ≤ 100*S) (hr : r ≤ 202000*S) (hD : D ≤ 555345000*S) :
    2*D-111120000*S+2*r+2*delta < 999980000*S ∧
    D+r < 555560000*S := by omega

theorem prime_factor_selected (S r a b c : Int) (hs : 0 < S)
    (hr : 179000*S ≤ r) (ha : a ≤ b) (hb : b ≤ c)
    (h : r+a+b+c ≤ 1000000*S) :
    a < 333335*S := by omega

theorem fixed_mark (S : Int) (hs : 0 < S) :
    2*589480*S-1000000*S < 179000*S ∧
    2*179000*S < 410420*S ∧ 2*179050*S < 589470*S ∧
    7*1000000*S+32*(2*589480*S+3*179052*S) < 32*1999950*S ∧
    78*589480*S+68*179052*S < 32*1920000*S := by omega

theorem predictor (odd even b : Int) (ho : b ≤ odd) (he : b ≤ even)
    (guessOdd : Bool) : b ≤ if guessOdd then even else odd := by
  cases guessOdd <;> simp [ho, he]

#print axioms exchange
#print axioms rare_bad_set
#print axioms rare_fixed
#print axioms two_capacities
#print axioms short_source
#print axioms two_marks
#print axioms prime_factor_selected
#print axioms fixed_mark
#print axioms predictor
end GoldbachCodex03
