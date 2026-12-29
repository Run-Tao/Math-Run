import Std
import Lean
set_option maxHeartbeats 1000000

namespace E13ScalarRecurrence
/- Old ramp kernel/affine boundary results are imported here as private
   lemmas for a standalone compilation. No prior public result is counted. -/
def delta : List Int → (Int → Int) → Int → Int
  | [], f, t => f t
  | x :: xs, f, t => delta xs f t - delta xs f (t - x)

def pos (x : Int) : Int := max x 0
def F (xs : List Int) (t : Int) : Int := delta xs pos t
def total : List Int → Int
  | [] => 0
  | x :: xs => x + total xs

def allNonneg (xs : List Int) : Prop := ∀ x ∈ xs, 0 ≤ x

private theorem tailNonneg {a : Int} {xs : List Int} (h : allNonneg (a::xs)) :
    allNonneg xs := by
  intro x hx
  exact h x (List.mem_cons_of_mem a hx)

private theorem headNonneg {a : Int} {xs : List Int} (h : allNonneg (a::xs)) :
    0 ≤ a := h a (by simp)

private theorem zeroBelow (xs : List Int) (t : Int)
    (h : allNonneg xs) (ht : t ≤ 0) : F xs t = 0 := by
  induction xs generalizing t with
  | nil => simp [F, delta, pos]; omega
  | cons a xs ih =>
    change F xs t - F xs (t-a) = 0
    have ha := headNonneg h
    rw [ih t (tailNonneg h) ht, ih (t-a) (tailNonneg h) (by omega)]
    decide

private theorem upperAffine (xs : List Int) (t : Int)
    (h : allNonneg xs) (ht : total xs ≤ t) :
    F xs t = delta xs (fun v => v) t := by
  induction xs generalizing t with
  | nil => simp [total] at ht; simp [F, delta, pos]; omega
  | cons a xs ih =>
    have ha := headNonneg h
    simp only [total] at ht
    change F xs t - F xs (t-a) = _
    rw [ih t (tailNonneg h) (by omega), ih (t-a) (tailNonneg h) (by omega)]
    rfl

private theorem affineTwo (a b : Int) (xs : List Int) (t : Int) :
    delta (a :: b :: xs) (fun v => v) t = 0 := by
  induction xs generalizing a b t with
  | nil => simp [delta]; omega
  | cons c xs ih =>
    change delta (b::c::xs) (fun v => v) t - delta (b::c::xs) (fun v => v) (t-a) = 0
    rw [ih b c t, ih b c (t-a)]
    decide

def affineValue (xs : List Int) (t : Int) : Int :=
  match xs with
  | [] => t
  | [a] => a
  | _ :: _ :: _ => 0

private theorem affineClass (xs : List Int) (t : Int) (h : allNonneg xs)
    (ht : total xs ≤ t) : F xs t = affineValue xs t := by
  rw [upperAffine xs t h ht]
  cases xs with
  | nil => rfl
  | cons a xs =>
    cases xs with
    | nil => simp [delta, affineValue]; omega
    | cons b xs => exact affineTwo a b xs t


def heaviside (t : Int) : Int := if 0 ≤ t then 1 else 0
def spike (t : Int) : Int := if t = 0 then 1 else 0

def slope (xs : List Int) (t : Int) := delta xs heaviside t
def mass (xs : List Int) (t : Int) := delta xs spike t

private theorem delta_difference (xs : List Int) (f : Int → Int) (t h : Int) :
    delta xs f (t+h)-delta xs f t = delta xs (fun z => f (z+h)-f z) t := by
  induction xs generalizing t with
  | nil => rfl
  | cons a xs ih =>
    simp only [delta]
    have he : t+h-a = t-a+h := by omega
    rw [he, ← ih t, ← ih (t-a)]
    omega

private theorem pos_step (t : Int) : pos (t+1)-pos t=heaviside t := by
  unfold pos heaviside
  split <;> omega

private theorem step_spike (t : Int) : heaviside t-heaviside (t-1)=spike t := by
  unfold heaviside spike
  split <;> split <;> split <;> omega

/-- The discrete derivative of the signed truncated ramp is the
    signed subset-count cumulative step state, for any factor list. -/
theorem ramp_forward_difference (xs : List Int) (t : Int) :
    F xs (t+1)-F xs t=slope xs t := by
  unfold F slope
  rw [delta_difference]
  have hf : (fun z : Int => pos (z+1)-pos z)=heaviside := by
    funext z; exact pos_step z
  rw [hf]

/-- The backward difference of the signed cumulative state is the
    signed subset-sum mass at that exact integer log coordinate. -/
theorem slope_backward_difference (xs : List Int) (t : Int) :
    slope xs t-slope xs (t-1)=mass xs t := by
  unfold slope mass
  induction xs generalizing t with
  | nil => exact step_spike t
  | cons a xs ih =>
    simp only [delta]
    rw [show t-1-a=t-a-1 by omega]
    have h1 := ih t
    have h2 := ih (t-a)
    omega

private theorem delta_vanish_below (xs : List Int) (f : Int → Int) (t : Int)
    (hn : allNonneg xs) (ht : t < 0) (hf : ∀ u : Int, u < 0 → f u=0) :
    delta xs f t=0 := by
  induction xs generalizing t with
  | nil => exact hf t ht
  | cons a xs ih =>
    have ha := headNonneg hn
    have hx := tailNonneg hn
    simp only [delta]
    rw [ih t hx ht, ih (t-a) hx (by omega)]
    decide

private theorem slope_negative_zero (xs : List Int) (hn : allNonneg xs) (t : Int) (ht : t < 0) :
    slope xs t=0 := by
  unfold slope
  apply delta_vanish_below xs heaviside t hn ht
  intro u hu
  unfold heaviside
  split <;> omega

def prefixSum (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => prefixSum f n + f n

/-- Exact cumulative reconstruction (no assumed sign cancellation):
    one prefix sum of signed masses gives the step, two give the ramp. -/
theorem slope_from_mass (xs : List Int) (hn : allNonneg xs) (n : Nat) :
    slope xs (n:Int) = prefixSum (fun j => mass xs (j:Int)) (n+1) := by
  induction n with
  | zero =>
    have h := slope_backward_difference xs 0
    have hh := slope_negative_zero xs hn (0-1) (by decide)
    rw [hh, Int.sub_zero] at h
    simpa [prefixSum] using h
  | succ n ih =>
    have h := slope_backward_difference xs ((n:Int)+1)
    rw [show (n:Int)+1-1=(n:Int) by omega] at h
    have h' : slope xs ((n:Int)+1)=slope xs (n:Int)+mass xs ((n:Int)+1) := by omega
    calc
      slope xs (Int.ofNat (n+1)) = slope xs (n:Int)+mass xs ((n:Int)+1) := h'
      _ = prefixSum (fun j => mass xs (j:Int)) (n+1)+mass xs ((n:Int)+1) := by rw [ih]
      _ = _ := rfl

theorem ramp_from_slope (xs : List Int) (hn : allNonneg xs) (n : Nat) :
    F xs (n:Int)=prefixSum (fun j => slope xs (j:Int)) n := by
  induction n with
  | zero => exact zeroBelow xs 0 hn (by decide)
  | succ n ih =>
    have h := ramp_forward_difference xs (n:Int)
    simp only [prefixSum, Int.natCast_succ]
    omega

theorem ramp_double_prefix (xs : List Int) (hn : allNonneg xs) (n : Nat) :
    F xs (n:Int)=prefixSum (fun j => prefixSum (fun k => mass xs (k:Int)) (j+1)) n := by
  rw [ramp_from_slope xs hn n]
  have hf : (fun j : Nat => slope xs (j:Int))=
      (fun j => prefixSum (fun k => mass xs (k:Int)) (j+1)) := by
    funext j; exact slope_from_mass xs hn j
  rw [hf]

/-- All three recurrence states can be updated by a common difference
    step, including the exact mass instead of just the final ramp. -/
theorem triple_state_update (a : Int) (xs : List Int) (t : Int) :
    (F (a::xs) t, slope (a::xs) t, mass (a::xs) t)=
    (F xs t-F xs (t-a), slope xs t-slope xs (t-a), mass xs t-mass xs (t-a)) := rfl

/-- A macro pair exceeding half the total exposes a complementary
    saturated ramp. This is a selector for a SINGLE residual factor
    (rank three in the full packet), not a positive lower bound. -/
theorem high_pair_selector (a b t : Int) (hs : List Int)
    (hn : allNonneg hs) (hne : hs ≠ [])
    (hc : 2*t=a+b+total hs) (hpair : t < a+b) :
    F hs t = if hs.length=1 then total hs else 0 := by
  rw [affineClass hs t hn (by omega)]
  cases hs with
  | nil => exact False.elim (hne rfl)
  | cons x hs =>
    cases hs with
    | nil => simp [affineValue,total]
    | cons y ys => simp [affineValue]

/-- With strictly positive log factors, nonzero selected mass is
    equivalent to rank-one residual (thus rank-three entire product). -/
theorem high_pair_exact_rank (a b t : Int) (hs : List Int)
    (hp : ∀ x ∈ hs, 0 < x) (hne : hs ≠ [])
    (hc : 2*t=a+b+total hs) (hpair : t < a+b) :
    (0 < F hs t) ↔ hs.length=1 := by
  have hn : allNonneg hs := by intro x hx; have := hp x hx; omega
  rw [high_pair_selector a b t hs hn hne hc hpair]
  cases hs with
  | nil => exact False.elim (hne rfl)
  | cons x hs =>
    cases hs with
    | nil =>
      have h := hp x (by simp)
      simp [total, h]
    | cons y ys => simp

structure PairPacket where
  a : Int
  b : Int
  t : Int
  residual : List Int
  weight : Int

def valid (p : PairPacket) : Prop :=
  allNonneg p.residual ∧ p.residual ≠ [] ∧
  2*p.t=p.a+p.b+total p.residual ∧ p.t<p.a+p.b

def rankThreeMass (p : PairPacket) : Int :=
  if p.residual.length=1 then p.weight*total p.residual else 0

def selectedMass (p : PairPacket) : Int := p.weight*F p.residual p.t

/-- Over arbitrary true finite marked packets, the exact selector
    sum deletes all orders other than rank three without approximation.
    The packet weights can have either sign. -/
theorem finite_high_pair_selector (ps : List PairPacket)
    (h : ∀ p ∈ ps, valid p) :
    (ps.map selectedMass).sum = (ps.map rankThreeMass).sum := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    obtain ⟨hn,hne,hc,hpair⟩ := h p (by simp)
    have ht := ih (by intro x hx; exact h x (by simp [hx]))
    simp only [List.map_cons,List.sum_cons,ht]
    unfold selectedMass rankThreeMass
    rw [high_pair_selector p.a p.b p.t p.residual hn hne hc hpair]
    split <;> simp

/-- Exact obstruction: at the same true high-pair geometry, any
    positive split of a cofactor replaces a positive selector by 0.
    Hence a guaranteed nonempty-cofactor pair mass is not enough. -/
theorem high_pair_split_obstruction (a b t x y : Int)
    (hx : 0 < x) (hy : 0 < y) (hc : 2*t=a+b+x+y) (hpair : t<a+b) :
    F [x+y] t = x+y ∧ F [x,y] t=0 := by
  have h1 := high_pair_selector a b t [x+y]
    (by simp [allNonneg]; omega) (by simp) (by simp [total]; omega) hpair
  have h2 := high_pair_selector a b t [x,y]
    (by simp [allNonneg]; omega) (by simp) (by simp [total]; omega) hpair
  simp [total] at h1 h2
  exact ⟨h1,h2⟩

/-- One pair-window example with polynomial rough exponents,
    positive residual sums, but either selector outcome (all scaled by 1000).
    This is a geometric counterexample to an implication, NOT actual primes. -/
theorem f16_pair_window_not_rank_three :
    let a : Int := 191
    let b : Int := 350
    let t : Int := 500
    190<a ∧ a≤192 ∧ 530<a+b ∧ a+b≤983 ∧ 338<b ∧
      (∀ x ∈ ([230,229] : List Int), 60*x>1000) ∧
      2*t=a+b+total [230,229] ∧ F [459] t=459 ∧ F [230,229] t=0 := by decide

end E13ScalarRecurrence
