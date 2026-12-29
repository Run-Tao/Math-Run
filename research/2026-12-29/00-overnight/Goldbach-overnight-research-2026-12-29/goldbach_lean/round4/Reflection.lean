import Mathlib.Data.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

open scoped BigOperators
open ComplexConjugate

/-! Exact algebra of reflecting a factor of a finitely supported
generating polynomial. The variable z is constrained to the unit circle.
No asymptotic major/minor arc estimate and no assertion about primes.
-/
namespace FourierMotif

/-- Squared modulus is blind to conjugation of one factor followed by
any unit-modulus phase. -/
theorem reflection_normSq (a b u : ℂ) (hu : Complex.normSq u = 1) :
    Complex.normSq (a*b) = Complex.normSq (a*(u*conj b)) := by
  simp [Complex.normSq_mul,hu]

/-- Exact finite reflection identity for a nonnegative integer exponent
b supported in [0,M]. -/
theorem reflect_power (z : ℂ) (M b : ℕ) (hb : b ≤ M) (hz : Complex.normSq z = 1) :
    z^(M-b) = z^M*conj (z^b) := by
  have hz' : z*conj z = 1 := by rw [Complex.mul_conj,hz]; norm_num
  have hprod : z^b*conj (z^b) = 1 := by
    rw [map_pow,← mul_pow,hz',one_pow]
  calc
    z^(M-b) = z^(M-b)*(z^b*conj (z^b)) := by rw [hprod,mul_one]
    _ = (z^(M-b)*z^b)*conj (z^b) := by ring
    _ = z^M*conj (z^b) := by rw [← pow_add,Nat.sub_add_cancel hb]

/-- If B's coefficients are real, reflection changes the evaluated
polynomial to its conjugate times z^M, even for signed coefficients. -/
theorem reflect_weighted_sum {ι : Type*} (s : Finset ι) (b : ι → ℕ) (w : ι → ℝ)
    (z : ℂ) (M : ℕ) (hb : ∀ i ∈ s, b i ≤ M) (hz : Complex.normSq z = 1) :
    (∑ i ∈ s, (w i : ℂ)*z^(M-b i)) =
      z^M * conj (∑ i ∈ s, (w i : ℂ)*z^(b i)) := by
  rw [map_sum,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [reflect_power z M (b i) (hb i hi) hz, map_mul, Complex.conj_ofReal]
  ring

/-- Complete finite phase-retrieval obstruction at the level of unit
circle evaluations of the two products. -/
theorem reflected_product_same_intensity {ι : Type*} (s : Finset ι) (b : ι → ℕ)
    (w : ι → ℝ) (z a : ℂ) (M : ℕ)
    (hb : ∀ i ∈ s, b i ≤ M) (hz : Complex.normSq z = 1) :
    Complex.normSq (a * (∑ i ∈ s, (w i : ℂ)*z^(b i))) =
    Complex.normSq (a * (∑ i ∈ s, (w i : ℂ)*z^(M-b i))) := by
  rw [reflect_weighted_sum s b w z M hb hz]
  apply reflection_normSq
  rw [map_pow,hz,one_pow]

/-- Sample-dependent common unit phases preserve every finite Gram entry;
this does not constrain the linear signed sums of the modes. -/
theorem gram_invariance {ι : Type*} (s : Finset ι) (F G u : ι → ℂ)
    (hu : ∀ i ∈ s, Complex.normSq (u i) = 1) :
    (∑ i ∈ s, (u i * F i)*conj (u i * G i)) =
      ∑ i ∈ s, F i * conj (G i) := by
  apply Finset.sum_congr rfl
  intro i hi
  rw [map_mul]
  calc
    _ = (u i * conj (u i))*(F i * conj (G i)) := by ring
    _ = _ := by rw [Complex.mul_conj, hu i hi]; simp

end FourierMotif
#print axioms FourierMotif.reflection_normSq
#print axioms FourierMotif.reflect_power
#print axioms FourierMotif.reflect_weighted_sum
#print axioms FourierMotif.reflected_product_same_intensity

#print axioms FourierMotif.gram_invariance
