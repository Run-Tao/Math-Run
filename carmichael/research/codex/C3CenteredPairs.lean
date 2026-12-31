import Std

/- Finite list inequalities and logarithmic parameter identities for Codex 12.
   The Fourier and large-sieve estimates remain in the mathematical proof. -/
namespace C3CenteredPairs

-- Conditional mean square from an absolute mean bound and a supremum.
theorem squares_le (xs : List Nat) (D : Nat) (h : ∀ x ∈ xs, x ≤ D) :
    (xs.map fun x => x*x).sum ≤ D * xs.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht : ∀ y ∈ xs, y ≤ D := fun y hy => h y (by simp [hy])
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    exact Nat.add_le_add (Nat.mul_le_mul_right x hx) (ih ht)

-- One conditional factor can be bounded uniformly before averaging the other.
theorem conditional_sum (xs : List (Nat × Nat)) (D : Nat)
    (h : ∀ x ∈ xs, x.1 ≤ D) :
    (xs.map fun x => x.1*x.2).sum ≤ D * (xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht : ∀ y ∈ xs, y.1 ≤ D := fun y hy => h y (by simp [hy])
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    exact Nat.add_le_add (Nat.mul_le_mul_right x.2 hx) (ih ht)

-- Elementary quadratic absorption in (8).
theorem quadratic_absorption (f r s : Nat) (h : f*f ≤ r*r+s*(f+s)) :
    f ≤ r+2*s := by
  by_cases hfs : f ≤ r+2*s
  · exact hfs
  · have hr : r ≤ f := by omega
    have hs : s ≤ f := by omega
    have h₁ := Nat.mul_le_mul_left r hr
    have h₂ := Nat.mul_le_mul_left s hs
    have h₃ := Nat.mul_lt_mul_of_pos_right (Nat.lt_of_not_ge hfs) (show 0 < f by omega)
    rw [Nat.add_mul, Nat.mul_assoc] at h₃
    rw [Nat.mul_add] at h
    omega

-- The remaining parameters denote exponents in a common base.
theorem sieve_budget (b z j g l n c : Int)
    (hz : 0 ≤ z) (hc : l = n+c) (hn : n ≥ b+z)
    (h : l+n ≤ 2*b+2*z+min g j) :
    max (2*b) (2*n) + c + 2*j - min g j ≤ 2*b+2*z+2*j := by omega

theorem holder_transfer (q l w : Int) :
    3*(q+2*l)+(q+2*w-6*l) = 4*q+2*w := by omega

theorem original_cutoff (w l u : Int) (hu : 2*u = max 0 (2*l+w)) :
    2*(w-l-u) ≤ w-4*l := by omega

theorem endpoint_scale (a b m v w j : Int)
    (hv : 2*v = 2*b-m) (hw : w = a-v) (hj : j = w-v) :
    2*b+j = a+m ∧ 4*(2*b)+2*w = 2*a+6*b+m := by omega

#print axioms squares_le
#print axioms conditional_sum
#print axioms quadratic_absorption
#print axioms sieve_budget
#print axioms holder_transfer
#print axioms original_cutoff
#print axioms endpoint_scale
end C3CenteredPairs
