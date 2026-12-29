import Std
set_option autoImplicit false

namespace GoldbachDeletion

/-- Delete the larger entry of every representation (including a midpoint). -/
def LargeMember (S : Nat → Prop) (N p : Nat) : Prop :=
  S p ∧ ∃ q : Nat, S q ∧ q ≤ p ∧ p + q = N

def Retained (S : Nat → Prop) (targets : Nat → Nat) (p : Nat) : Prop :=
  S p ∧ ∀ j : Nat, ¬ LargeMember S (targets j) p

theorem retained_subset (S : Nat → Prop) (targets : Nat → Nat) (p : Nat)
    (hp : Retained S targets p) : S p := hp.1

/-- All chosen targets, simultaneously, are excluded from the retained sumset. -/
theorem absent (S : Nat → Prop) (targets : Nat → Nat) (j : Nat) :
    ¬ ∃ p q : Nat, Retained S targets p ∧ Retained S targets q ∧ p + q = targets j := by
  intro h
  obtain ⟨p, q, hp, hq, he⟩ := h
  rcases Nat.le_total p q with hpq | hqp
  · exact (hq.2 j) ⟨hq.1, p, hp.1, hpq, (Nat.add_comm q p).trans he⟩
  · exact (hp.2 j) ⟨hp.1, q, hq.1, hqp, he⟩

/-- Deletion cannot propagate to arguments above the target or below its half. -/
theorem support (S : Nat → Prop) (N p : Nat) (h : LargeMember S N p) :
    p ≤ N ∧ N ≤ 2 * p := by
  obtain ⟨_, q, _, hqp, hpq⟩ := h
  omega

#print axioms absent
#print axioms support
end GoldbachDeletion


namespace GoldbachDeletion

/-- At a fixed target, two unordered representations sharing an endpoint
are identical once both are put in increasing order. This is the matching
fact behind the sharp lower bound on the number of deleted primes. -/
theorem noSharedEndpoint {a b c d N : Nat}
    (hab : a ≤ b) (hcd : c ≤ d) (hs : a+b=N) (ht : c+d=N)
    (common : a=c ∨ a=d ∨ b=c ∨ b=d) : a=c ∧ b=d := by
  rcases common with h | h | h | h <;> omega

#print axioms noSharedEndpoint

end GoldbachDeletion
