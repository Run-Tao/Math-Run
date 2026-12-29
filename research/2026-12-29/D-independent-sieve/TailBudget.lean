import Std
namespace DTen
-- Two arithmetic margins after the analytic bound 228*(100/111)^j.
theorem sevenPerThousand (n : Nat) :
    228000 * 100^(100+n) < 7 * 111^(100+n) := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [show 100+(n+1) = (100+n)+1 by omega, Nat.pow_succ, Nat.pow_succ]
    omega
theorem onePerThousand (n : Nat) :
    228000 * 100^(120+n) < 111^(120+n) := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [show 120+(n+1) = (120+n)+1 by omega, Nat.pow_succ, Nat.pow_succ]
    omega
theorem const57 : 600 * 12321 < 57^2 * (12321 - 10000) := by decide
theorem witness164 : 81*54*111^82+285*10000*100^82 < 5000*111^82 := by decide
#print axioms witness164
#print axioms sevenPerThousand
#print axioms onePerThousand
#print axioms const57
end DTen
