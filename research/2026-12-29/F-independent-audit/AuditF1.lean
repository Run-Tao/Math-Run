import Std

namespace GoldbachAuditF

/-- A modulus unit can be canceled from a divisibility relation. -/
theorem cancel_unit {d p t : Nat} (h : Nat.gcd d p = 1)
    (hd : d ∣ p * t) : d ∣ t := by
  have hh : d ∣ Nat.gcd d p * t := Nat.dvd_gcd_mul_iff_dvd_mul.mpr hd
  simpa [h] using hh

/-- Ordered slopes; the opposite ordering follows by exchanging v and w. -/
theorem same_prime_difference {d p V v w : Nat}
    (hu : Nat.gcd d p = 1) (hd : 2 * V < d) (hv : v ≤ V)
    (hwv : w ≤ v) (hc : d ∣ p * (v - w)) : v = w := by
  have hh := cancel_unit hu hc
  by_cases heq : v = w
  · exact heq
  · have hp : 0 < v - w := by omega
    have hle := Nat.le_of_dvd hp hh
    omega

theorem same_prime_sum_impossible {d p V v w : Nat}
    (hu : Nat.gcd d p = 1) (hd : 2 * V < d) (hv : v ≤ V)
    (hw : w ≤ V) (hpos : 0 < v + w) : ¬ d ∣ p * (v + w) := by
  intro h
  have hle := Nat.le_of_dvd hpos (cancel_unit hu h)
  omega

/-- Abstract zero-moment repair. The hypotheses only assert linearity on
this correction, normalization, and the two elementary scalar identities.
This does not formalize GRH, integration, or the analytic error bounds. -/
theorem repair_moment {K E : Type} [Mul K] [Sub K] [OfNat K 0] [OfNat K 1]
    (I : E → K) (repair : E → K → E → E) (w psi : E)
    (hlin : I (repair w (I w) psi) = I w - I w * I psi)
    (hpsi : I psi = 1) (hone : ∀ t : K, t * 1 = t)
    (hsub : ∀ t : K, t - t = 0) : I (repair w (I w) psi) = 0 := by
  rw [hlin, hpsi, hone, hsub]

#print axioms cancel_unit
#print axioms same_prime_difference
#print axioms same_prime_sum_impossible
#print axioms repair_moment

end GoldbachAuditF
