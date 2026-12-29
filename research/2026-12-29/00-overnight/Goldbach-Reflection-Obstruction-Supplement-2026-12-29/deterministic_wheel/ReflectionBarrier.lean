import Std

/-! Elementary algebra of reflection pairs, not a theorem about primes. -/
namespace ReflectionBarrier

def l (s : Bool) (q : Int) : Int := if s then q+q else 0
def r (s : Bool) (q : Int) : Int := if s then 0 else q+q
def u (s : Bool) (q : Int) : Int := if s then q else -q
def v (s : Bool) (q : Int) : Int := if s then -q else q

theorem nonnegative_orientation (s : Bool) (q : Int) (hq : 0 ≤ q) :
    0 ≤ l s q ∧ 0 ≤ r s q := by
  cases s <;> simp [l,r] <;> omega

theorem reconstruction (s : Bool) (q : Int) :
    q + u s q = l s q ∧ q + v s q = r s q := by
  cases s <;> simp [l,r,u,v] <;> omega

theorem mass_preserved (s : Bool) (q : Int) :
    l s q + r s q = q+q := by cases s <;> simp [l,r]

theorem reflection_odd (s : Bool) (q : Int) :
    v s q = -(u s q) := by cases s <;> simp [u,v]

theorem no_pair (s : Bool) (q : Int) :
    l s q * r s q = 0 := by cases s <;> simp [l,r]

theorem residual_cancels (s : Bool) (q : Int) :
    u s q * v s q = -(q*q) := by cases s <;> simp [u,v,Int.neg_mul,Int.mul_neg]

theorem mixed_terms_zero (s : Bool) (q : Int) :
    q * v s q + u s q * q = 0 := by
  cases s <;> simp [u,v,Int.mul_neg,Int.neg_mul] <;> omega

abbrev Row := Bool × Int

def total (f : Row → Int) : List Row → Int
  | [] => 0
  | x::xs => f x + total f xs

theorem finite_reflection_barrier (xs : List Row) :
    total (fun x => l x.1 x.2 + r x.1 x.2) xs = total (fun x => x.2+x.2) xs ∧
    total (fun x => l x.1 x.2 * r x.1 x.2) xs = 0 ∧
    total (fun x => u x.1 x.2 * v x.1 x.2) xs = -total (fun x => x.2*x.2) xs := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    rcases ih with ⟨hm,hz,he⟩
    refine ⟨?_, ?_, ?_⟩ <;> simp only [total, hm, hz, he] <;> simp only [mass_preserved, no_pair, residual_cancels]
    all_goals omega

/-- Product of the sample local correlation factors: independently generated
    short signed quadratic-character tables, indexed 0,...,p-1. -/
def cyc (a : List Int) (h : Nat) : Int :=
  ((List.range a.length).map (fun n => a[n]! * a[(n+h)%a.length]!)).sum
def ac (a : List Int) := (List.range a.length).map (cyc a)

theorem localTables :
  ac [0,1,-1] = [2,-1,-1] ∧
  ac [0,1,-1,-1,1] = [4,-1,-1,-1,-1] ∧
  ac [0,1,1,-1,1,-1,-1] = [6,-1,-1,-1,-1,-1,-1] ∧
  ac [0,1,-1,1,1,1,-1,-1,-1,1,-1] =
     [10,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1] := by decide

#print axioms nonnegative_orientation
#print axioms reconstruction
#print axioms mass_preserved
#print axioms reflection_odd
#print axioms no_pair
#print axioms residual_cancels
#print axioms mixed_terms_zero
#print axioms finite_reflection_barrier
#print axioms localTables
end ReflectionBarrier
