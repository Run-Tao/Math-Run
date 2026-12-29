import Std

/- List-based finite kernel for the C7/C8 incidence arguments.
   No analytic theorem or primality assertion is imported. -/
namespace GoldbachC

def mass (xs : List α) (f : α → Nat) : Nat :=
  match xs with
  | [] => 0
  | a :: as => f a + mass as f

theorem mass_add (xs : List α) (f g : α → Nat) :
    mass xs (fun x => f x + g x) = mass xs f + mass xs g := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp only [mass, ih]; omega

theorem mass_zero (xs : List α) : mass xs (fun _ => 0) = 0 := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp [mass, ih]

theorem mass_mul_left (xs : List α) (k : Nat) (f : α → Nat) :
    mass xs (fun x => k * f x) = k * mass xs f := by
  induction xs with
  | nil => simp [mass]
  | cons a xs ih => simp [mass, ih, Nat.mul_add]

theorem mass_swap (xs : List α) (ys : List β) (f : α → β → Nat) :
    mass xs (fun x => mass ys (f x)) = mass ys (fun y => mass xs (fun x => f x y)) := by
  induction xs with
  | nil => simp [mass, mass_zero]
  | cons x xs ih =>
    simp only [mass]
    rw [ih, mass_add]

-- Double-count a star with two specified offset blocks at a common root.
-- Factors may be 0/1 incidence indicators or arbitrary natural multiplicities.
theorem two_leaf_incidence (rs : List ρ) (us : List α) (vs : List β)
    (l : ρ → α → Nat) (r : ρ → β → Nat) :
    mass rs (fun x => mass us (l x) * mass vs (r x)) =
      mass us (fun u => mass vs (fun v =>
        mass rs (fun x => l x u * r x v))) := by
  have factor (x : ρ) :
      mass us (l x) * mass vs (r x) =
      mass us (fun u => mass vs (fun v => l x u * r x v)) := by
    simp only [mass_mul_left]
    induction us with
    | nil => simp [mass]
    | cons u us ih => simp [mass, Nat.add_mul, ih]
  simp only [factor]
  rw [mass_swap]
  congr 1
  funext u
  exact mass_swap rs vs (fun x v => l x u * r x v)

theorem union_loss (xs : List α) (a b : α → Bool) (w : α → Nat) :
    mass xs (fun x => if a x || b x then w x else 0)
    ≤ mass xs (fun x => if a x then w x else 0)
        + mass xs (fun x => if b x then w x else 0) := by
  induction xs with
  | nil => simp [mass]
  | cons x xs ih =>
    cases ha : a x <;> cases hb : b x <;> simp only [mass, ha, hb] <;> simp at * <;> omega

def signedMass (xs : List α) (isPrimeRoot : α → Bool) (w : α → Nat) : Int :=
  (mass xs w : Int) - 2 * (mass xs (fun x => if isPrimeRoot x then w x else 0) : Int)

-- Signed mass is actually the sum of the Liouville signs on the supplied
-- prime-or-semiprime rows, including arbitrary integer multiplicities.
def dotSign (xs : List α) (prime : α → Bool) (w : α → Nat) : Int :=
  match xs with
  | [] => 0
  | x :: xr => (if prime x then -(w x : Int) else (w x : Int)) + dotSign xr prime w

theorem sign_eq (xs : List α) (prime : α → Bool) (w : α → Nat) :
    dotSign xs prime w = signedMass xs prime w := by
  induction xs with
  | nil => simp [dotSign, signedMass, mass]
  | cons x xs ih =>
    cases h : prime x <;> simp [dotSign, signedMass, mass, h, ih, Int.natCast_add] <;> omega

theorem parity_criterion (xs : List α) (prime : α → Bool) (w : α → Nat) :
    dotSign xs prime w < (mass xs w : Int) ↔
      0 < mass xs (fun x => if prime x then w x else 0) := by
  rw [sign_eq]
  unfold signedMass
  omega

-- Reconstruction of both genuine nearby prime sums is an identity of integers.
theorem near_diagonal (N p m u dp dm : Int) (h : N = p + m) :
    (p+u)+(m-u+dp) = N+dp ∧ (p-u)+(m+u+dm) = N+dm := by omega

-- Exact finite second-moment inequality used in C7/C8:
-- (sum - threshold * number of cells)^2 <= count_above_threshold * sum_of_squares.
def tot (xs : List Nat) : Nat := mass xs id
def energy (xs : List Nat) : Nat := mass xs (fun x => x*x)

theorem twoProduct (a b : Nat) : a*b + a*b ≤ a*a + b*b := by
  rcases Nat.le_total a b with h | h
  · obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm k a]; omega
  · obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm k b]; omega

theorem mixedBound (a : Nat) (xs : List Nat) :
    a * tot xs + a * tot xs ≤ xs.length * (a*a) + energy xs := by
  induction xs with
  | nil => simp [tot, energy, mass]
  | cons b xs ih =>
    have h := twoProduct a b
    change a*(b+tot xs) + a*(b+tot xs) ≤ (xs.length+1)*(a*a) + (b*b+energy xs)
    simp only [Nat.mul_add, Nat.add_mul, Nat.one_mul]; omega

theorem cauchyFinite (xs : List Nat) :
    tot xs * tot xs ≤ xs.length * energy xs := by
  induction xs with
  | nil => simp [tot,energy,mass]
  | cons a xs ih =>
    have h := mixedBound a xs
    change (a+tot xs)*(a+tot xs) ≤ (xs.length+1)*(a*a+energy xs)
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_comm (tot xs) a]; omega

def rich (xs : List Nat) (t : Nat) : List Nat := xs.filter (fun x => decide (t<x))

theorem truncatedSum (xs : List Nat) (t : Nat) :
    tot xs ≤ t*xs.length + tot (rich xs t) := by
  induction xs with
  | nil => simp [tot, rich, mass]
  | cons a xs ih =>
    by_cases h : t<a
    · simp [tot, rich, mass, h, Nat.mul_add] at ih ⊢; omega
    · simp [tot, rich, mass, h, Nat.mul_add] at ih ⊢; omega

theorem richEnergy (xs : List Nat) (t : Nat) :
    energy (rich xs t) ≤ energy xs := by
  induction xs with
  | nil => simp [energy,rich,mass]
  | cons a xs ih =>
    by_cases h : t<a <;> simp [energy, rich, mass, h] at * <;> omega

theorem finitePaleyZygmund (xs : List Nat) (t : Nat) :
    (tot xs - t*xs.length)^2 ≤ (rich xs t).length * energy xs := by
  have hs := truncatedSum xs t
  have hs' : tot xs - t*xs.length ≤ tot (rich xs t) := by omega
  calc
    _ ≤ (tot (rich xs t))^2 := Nat.pow_le_pow_left hs' 2
    _ ≤ (rich xs t).length * energy (rich xs t) := by simpa [Nat.pow_succ] using cauchyFinite (rich xs t)
    _ ≤ _ := Nat.mul_le_mul_left _ (richEnergy xs t)

end GoldbachC

#print axioms GoldbachC.finitePaleyZygmund
#print axioms GoldbachC.two_leaf_incidence
#print axioms GoldbachC.parity_criterion
