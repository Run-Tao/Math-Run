import Std

/-!
# Finite arithmetic supporting polynomial-graph root-class spacing

These declarations prove only integer exponent arithmetic, list-sum bounds,
and multiplicative divisibility of the CRT progression modulus.
The p-adic interpolation argument, denominator valuations of Lagrange
coefficients, CRT injectivity and the complex-root estimate are not formalized.
-/
namespace C3PolynomialSpacing
set_option linter.unusedVariables false

/-- Positive-remainder description of ceil(e/m): e=m*q+r+1, 0≤r<m. -/
theorem ceil_spacing (m q r : Nat) (hr : r < m) :
    m*q < m*q+r+1 ∧ m*q+r+1 ≤ m*(q+1) := by
  rw [Nat.mul_succ]
  omega

/-- A sum of valuations, each at most q, is at most length*q. -/
theorem list_sum_bound (xs : List Nat) (q : Nat)
    (h : ∀ x ∈ xs, x ≤ q) : xs.sum ≤ xs.length * q := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx : x ≤ q := h x (by simp)
    have hxs : ∀ y ∈ xs, y ≤ q := by
      intro y hy
      exact h y (by simp [hy])
    have ht := ih hxs
    simp only [List.sum_cons, List.length_cons, Nat.succ_mul, Nat.add_mul]
    omega

/-- Arithmetic part of the Lagrange denominator argument: m factors,
    each valuation ≤ceil(e/m)-1, have total valuation strictly below e. -/
theorem lagrange_denominator_margin (xs : List Nat) (m q r : Nat)
    (hlen : xs.length = m) (h : ∀ x ∈ xs, x ≤ q) :
    xs.sum < m*q+r+1 := by
  have hs := list_sum_bound xs q h
  rw [hlen] at hs
  omega

private theorem pow_add_nat (p i j : Nat) : p^(i+j) = p^i*p^j := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Nat.add_succ, Nat.pow_succ, ih, Nat.pow_succ, Nat.mul_assoc]

private theorem pow_mul_nat (p i j : Nat) : p^(i*j) = (p^i)^j := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Nat.mul_succ, pow_add_nat, ih, Nat.pow_succ]

private theorem mul_pow_nat (a b k : Nat) : (a*b)^k = a^k*b^k := by
  induction k with
  | zero => simp
  | succ k ih =>
    simp only [Nat.pow_succ, ih]
    ac_rfl

/-- Local prime-power step: p^e divides (p^l)^m when e≤l*m. -/
theorem prime_power_divides (p e l m : Nat) (h : e ≤ l*m) :
    p^e ∣ (p^l)^m := by
  refine ⟨p^(l*m-e), ?_⟩
  rw [← pow_mul_nat, ← pow_add_nat, Nat.add_sub_of_le h]

/-- The particular ceil(e/m) local step, represented with positive remainder. -/
theorem ceil_prime_power_divides (p m q r : Nat) (hr : r < m) :
    p^(m*q+r+1) ∣ (p^(q+1))^m := by
  apply prime_power_divides
  rw [Nat.mul_comm (q+1) m]
  exact (ceil_spacing m q r hr).2

/-- Each data triple (p,e,l) records a prime-power modulus p^e
    and a progression step p^l. No primality assumption is needed
    for the multiplicative divisibility calculation. -/
def denominator : List (Nat × Nat × Nat) → Nat
  | [] => 1
  | t :: ts => t.1^t.2.1 * denominator ts

def step : List (Nat × Nat × Nat) → Nat
  | [] => 1
  | t :: ts => t.1^t.2.2 * step ts

/-- If all local exponent comparisons hold, D divides L^m.
    This is the arithmetic part only, not the CRT root-class count. -/
theorem product_step_divides (ts : List (Nat × Nat × Nat)) (m : Nat)
    (h : ∀ t ∈ ts, t.2.1 ≤ t.2.2*m) : denominator ts ∣ (step ts)^m := by
  induction ts with
  | nil => simp [denominator, step]
  | cons t ts ih =>
    have ht : t.2.1 ≤ t.2.2*m := h t (by simp)
    have hts : ∀ u ∈ ts, u.2.1 ≤ u.2.2*m := by
      intro u hu
      exact h u (by simp [hu])
    obtain ⟨u, hu⟩ := prime_power_divides t.1 t.2.1 t.2.2 m ht
    obtain ⟨v, hv⟩ := ih hts
    refine ⟨u*v, ?_⟩
    simp only [denominator, step]
    rw [mul_pow_nat, hu, hv]
    ac_rfl

end C3PolynomialSpacing
