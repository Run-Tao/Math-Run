import Std

/- Core-only exact certificates. No floating point or external solver. -/
namespace EulerFingerprintFinite

-- a_k = 24^k m_k for P4=1-z²/2-z³/3-z⁴/8.
def state4 : Nat → Nat × Nat × Nat × Nat
  | 0 => (4,0,24^2,24^3)
  | n+1 =>
    let (a,b,c,d) := state4 n
    (b,c,d,288*c + 4608*b + 41472*a)

theorem pre_crossing :
    ((List.range 41).all (fun j =>
      decide (24^(j+2) < 2*(state4 (j+2)).1))) = true := by decide

theorem half_crossing : 2*(state4 43).1 ≤ 24^43 := by decide

-- P3=1-5z²/8-z³/4: if a_k=8^k m_k, a_k=40 a_(k-2)+128 a_(k-3).
def signed3 : Nat → Nat × Nat × Nat
  | 0 => (3,0,80)
  | n+1 =>
    let (a,b,c) := signed3 n
    (b,c,40*b + 128*a)

-- This witness has m2=5/4, m3=3/4, m4=25/32, so all errors ≤1/4;
-- it evades the non-amplifying threshold 1/2 by amplifying m2.
theorem signed_witness :
    4*(signed3 2).1=5*8^2 ∧ 4*(signed3 3).1=3*8^3 ∧
    32*(signed3 4).1=25*8^4 := by decide

#print axioms pre_crossing
#print axioms half_crossing
#print axioms signed_witness
end EulerFingerprintFinite
