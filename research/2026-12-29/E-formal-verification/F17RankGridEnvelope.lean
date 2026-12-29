import Std
import Lean
set_option maxHeartbeats 2000000
set_option maxRecDepth 4096

namespace F17RankGrid

/- Finite integer abstraction of the monotone cell upper bound in F17.
   Local inequalities are assumptions in this theorem; deriving them
   from the continuous Buchstab integral is not part of this Lean file. -/

def ceilDiv (a b : Nat) : Nat :=
  a/b + if a%b=0 then 0 else 1

private theorem ceil_cover (a b : Nat) (hb : 0 < b) :
    a ≤ b*ceilDiv a b := by
  have hd := Nat.div_add_mod a b
  have hr := Nat.mod_lt a hb
  unfold ceilDiv
  split
  · simp_all [Nat.mul_add]
  · simp [Nat.mul_add]
    omega


def row (M h : Nat) (prev : Nat→Nat) : Nat → Nat
  | 0 => 0
  | j+1 => if j+1≤h*M then 0
      else row M h prev j + ceilDiv (prev (j+1-M)) j

def grid (M Q : Nat) : Nat → Nat → Nat
  | 0 => fun _ => Q
  | h+1 => row M (h+1) (grid M Q h)

private theorem row_boundary (M h : Nat) (prev : Nat→Nat) (j : Nat)
    (hj : j≤h*M) : row M h prev j=0 := by
  cases j with
  | zero => rfl
  | succ j => simp [row,hj]

/-- The exact integer recurrence starts from the support wall j=hM.
    Each subsequent cell is rounded *upwards*, using right delayed
    numerator and left denominator (j-1). -/
theorem rank_grid_cell (M Q h j : Nat)
    (hactive : (h+1)*M<j+1) :
    grid M Q (h+1) (j+1)=grid M Q (h+1) j+
      ceilDiv (grid M Q h (j+1-M)) j := by
  change row M (h+1) (grid M Q h) (j+1)=_
  simp [row,show ¬ j+1≤(h+1)*M by omega,grid]

theorem rank_grid_boundary (M Q h j : Nat) (hj : j≤(h+1)*M) :
    grid M Q (h+1) j=0 := row_boundary M (h+1) (grid M Q h) j hj

private theorem row_step_nonnegative (M h : Nat) (prev : Nat→Nat) (j : Nat) :
    row M h prev j≤row M h prev (j+1) := by
  by_cases hb : j+1≤h*M
  · rw [row_boundary M h prev j (by omega),row_boundary M h prev (j+1) hb]
    omega
  · simp [row,hb]

/-- The grid rows are nondecreasing; their construction does not
    presume comparison of different real ranks. -/
theorem rank_grid_monotone (M Q h i j : Nat) (hij : i≤j) :
    grid M Q h i≤grid M Q h j := by
  induction j with
  | zero =>
    have hi : i=0 := by omega
    rw [hi]
    exact Nat.le_refl _
  | succ j ih =>
    by_cases hle : i≤j
    · have hh := ih hle
      cases h with
      | zero => exact Nat.le_refl _
      | succ h => exact Nat.le_trans hh (row_step_nonnegative M (h+1) (grid M Q h) j)
    · have he : i=j+1 := by omega
      rw [he]
      exact Nat.le_refl _

/-- General scaled-rational envelope theorem. With a common denominator
    D>0, a candidate truth table T satisfies the three exact conditions:
    initial upper row, zero support wall, and local cell inequality
    j*T[h+1,j+1] ≤ j*T[h+1,j]+T[h,j+1-M].
    The upward-rounded grid dominates every such table at every cell,
    and no approximated analytic rank monotonicity is silently assumed. -/
theorem rank_grid_upper (M Q D : Nat) (T : Nat→Nat→Nat) (hM : 0<M)
    (base : ∀ j, T 0 j ≤ D*Q)
    (wall : ∀ h j, j≤(h+1)*M → T (h+1) j=0)
    (cell : ∀ h j, (h+1)*M<j+1 →
      j*T (h+1) (j+1) ≤ j*T (h+1) j+T h (j+1-M)) :
    ∀ h j, T h j≤D*grid M Q h j := by
  intro h
  induction h with
  | zero => exact base
  | succ h ih =>
    intro j
    induction j with
    | zero =>
      rw [wall h 0 (Nat.zero_le _),rank_grid_boundary M Q h 0 (Nat.zero_le _)]
      simp
    | succ j ij =>
      by_cases hb : j+1≤(h+1)*M
      · rw [wall h (j+1) hb,rank_grid_boundary M Q h (j+1) hb]
        simp
      · have hM1 : M≤(h+1)*M := by
          rw [Nat.add_mul,Nat.one_mul]; omega
        have hjpos : 0<j := by omega
        have ha : (h+1)*M<j+1 := by omega
        have hcell := cell h j ha
        have h1 := Nat.mul_le_mul_left j ij
        have h2 := ih (j+1-M)
        have hup := Nat.add_le_add h1 h2
        have h3 := Nat.mul_le_mul_left D
          (ceil_cover (grid M Q h (j+1-M)) j hjpos)
        rw [rank_grid_cell M Q h j ha]
        apply Nat.le_of_mul_le_mul_left _ hjpos
        apply Nat.le_trans hcell
        apply Nat.le_trans hup
        rw [Nat.mul_add,Nat.mul_add]
        have heq : D*(j*ceilDiv (grid M Q h (j+1-M)) j)=
            j*(D*ceilDiv (grid M Q h (j+1-M)) j) := by ac_rfl
        rw [heq] at h3
        exact Nat.add_le_add (Nat.le_refl _) h3

/- Same proof, summed over arbitrary indexed unwanted ranks.
   A cutoff set may be chosen after observing certified table values. -/
theorem rank_tail_upper (M Q D : Nat) (T : Nat→Nat→Nat) (hM : 0<M)
    (base : ∀ j, T 0 j ≤ D*Q)
    (wall : ∀ h j, j≤(h+1)*M → T (h+1) j=0)
    (cell : ∀ h j, (h+1)*M<j+1 →
      j*T (h+1) (j+1) ≤ j*T (h+1) j+T h (j+1-M))
    (ranks : List Nat) (j : Nat) :
    (ranks.map (fun h => T h j)).sum ≤ D*(ranks.map (fun h => grid M Q h j)).sum := by
  induction ranks with
  | nil => simp
  | cons h ranks ih =>
    simp only [List.map_cons,List.sum_cons,Nat.mul_add]
    exact Nat.add_le_add (rank_grid_upper M Q D T hM base wall cell h j) ih

/- Exact rational strip-budget arithmetic, retaining denominators.
   These constants are not a claim that analytic sieve premises hold. -/
structure Frac where
  n : Int
  d : Int

def fr (n : Int) (d : Int := 1) : Frac := ⟨n,d⟩
def fadd (a b : Frac) : Frac := ⟨a.n*b.d+b.n*a.d,a.d*b.d⟩
def fneg (a : Frac) : Frac := ⟨-a.n,a.d⟩
def fsub (a b : Frac) : Frac := fadd a (fneg b)
def fmul (a b : Frac) : Frac := ⟨a.n*b.n,a.d*b.d⟩
def flt (a b : Frac) : Bool := a.n*b.d < b.n*a.d
def fmax (a b : Frac) : Frac := if flt a b then b else a
def fmin (a b : Frac) : Frac := if flt a b then a else b
def feq (a b : Frac) : Prop := a.n*b.d=b.n*a.d
instance (a b : Frac) : Decidable (feq a b) := inferInstanceAs (Decidable (_ = _))

def g : Frac := fr 1 60
def a : Frac := fr 19 100
def b : Frac := fr 192 1000
def targetD : Frac := fr 53 100
def lam : Frac := fr 307 1000
def vBound (k : Nat) : Frac := fsub lam (fmul (fr (k:Int) 4) g)
def vMax : Frac := fsub targetD a

def fu (k : Nat) : Frac :=
  if k≤12 then fr 8 (k:Int)
  else fmin (fr 2 3) (fr 92 (10*(k:Int)))

def strip (k : Nat) : Frac :=
  let v0 := if k=16 then g else fmax g (vBound (k+1))
  let v1 := fmin vMax (vBound k)
  fmul (fmax (fr 0) (fsub v1 v0)) (if k=16 then fr 575 1000 else fu k)

def middleBudget : Frac :=
  (List.range 13).foldl (fun acc j => fadd acc (strip (j+4)))
    (fmul (fmax (fr 0) (fsub vMax (vBound 4))) (fr 2284 1000))

def gross : Frac :=
  fsub (fsub (fmul (fsub (fr 1) b) (fr 549 1000)) middleBudget)
    (fmul (fr 4) g)

def net : Frac :=
  fsub gross (fmul (fmul (fr 4) g) (fr 1123 1000))

/-- Exact equality for the full thirteen-strip allocation, semiprime
    subtraction, and final conservative high-rank deletion. -/
theorem strip_budget_exact :
    feq gross (fr 5017973 59400000) ∧
    feq net (fr 570893 59400000) ∧ 0<gross.d ∧ 0<net.d := by decide

theorem tail_margin_exact :
    flt (fr 9 1000) net=true ∧ flt (fr 8 1000) net=true ∧
    flt (fmul (fr 4 60) (fr 291 1000)) (fr 12407 600000)=true := by decide

/-- Independently rerun BigInt certificate outputs below the required
    unit rational caps; these numerators are pinned finite checker values,
    not assumed exact continuous integrals. -/
theorem pinned_tail_num_caps :
    1000*(29057568814167877:Nat) < 291*10^17 ∧
    1000*(112194170178468470:Nat) < 1123*10^17 := by decide

/- Independent exact Lean computation (all numbers are Nat).
   This efficient array evaluation is a runtime cross-check of the
   separately proved generic row recurrence, not the real integral. -/
def buildRow (M h stop : Nat) (prev : Array Nat) : Array Nat :=
  (List.range (stop+1)).foldl (fun cells j =>
    cells.push (if j≤h*M then 0 else
      cells[j-1]! + ceilDiv prev[j-M]! (j-1))) #[]

def endpointRows (M Q stop : Nat) : Array Nat :=
  ((List.range (stop/M)).foldl (fun (st : Array Nat × Array Nat) h =>
    let cells := buildRow M (h+1) stop st.1
    (cells,st.2.push cells[stop]!)) (Array.replicate (stop+1) Q,#[Q])).2

def runtimeCaps (M Q stop : Nat) : Nat×Nat :=
  let ep := (endpointRows M Q stop).toList
  ((ep.drop 6).sum,(ep.drop 5).sum)

#eval runtimeCaps 500 (10^17) (141*500/5)

end F17RankGrid
