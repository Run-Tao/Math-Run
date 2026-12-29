import Std
import Lean
set_option maxHeartbeats 1000000

namespace C23GeneralShiftInverse

/- General exact finite difference inversion for any NUMBER of marker
   shifts. All functions are arbitrary integer kernels supported on
   positive thresholds. Repeated marker values are separately indexed. -/

def delta : List Int→(Int→Int)→Int→Int
  | [], f, t => f t
  | a::as, f, t => delta as f t-delta as f (t-a)

def nonneg (xs : List Int) : Prop := ∀ a∈xs,0≤a
def supported (f : Int→Int) : Prop := ∀ u≤0,f u=0

private theorem delta_supported (xs : List Int) (f : Int→Int)
    (hn : nonneg xs) (hf : supported f) : supported (delta xs f) := by
  induction xs with
  | nil => exact hf
  | cons a xs ih =>
    have ha := hn a (by simp)
    have hxs := ih (by intro x hx; exact hn x (by simp [hx]))
    intro u hu
    simp only [delta,hxs u hu,hxs (u-a) (by omega)]
    decide

private theorem no_shift (xs : List Int) (f : Int→Int) (t : Int)
    (hn : nonneg xs) (hf : supported f) (ht : ∀ a∈xs,t≤a) :
    delta xs f t=f t := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    have hx : nonneg xs := by intro x h; exact hn x (by simp [h])
    have h1 := ht a (by simp)
    have h2 := ih hx (by intro x h; exact ht x (by simp [h]))
    have h3 := delta_supported xs f hx hf (t-a) (by omega)
    simp [delta,h2,h3]

def shiftSum (xs : List Int) (f : Int→Int) (t : Int) : Int :=
  (xs.map (fun a => f (t-a))).sum

/-- Any number of marked factors can be removed by a linear short
    expansion if all second shifts (including same-coordinate twice)
    land at nonpositive thresholds. This strictly extends two-marker
    C23's short inversion. -/
theorem short_first_order_expansion (xs : List Int) (f : Int→Int) (t : Int)
    (hn : nonneg xs) (hf : supported f)
    (hh : ∀ a∈xs,∀ b∈xs,t≤a+b) :
    delta xs f t=f t-shiftSum xs f t := by
  induction xs with
  | nil => simp [delta,shiftSum]
  | cons a xs ih =>
    have hx : nonneg xs := by intro x h; exact hn x (by simp [h])
    have h1 := ih hx (by intro x h1 y h2; exact hh x (by simp [h1]) y (by simp [h2]))
    have h2 : ∀ x∈xs,t-a≤x := by
      intro x h
      have := hh a (by simp) x (by simp [h])
      omega
    have h3 := no_shift xs f (t-a) hx hf h2
    change delta xs f t-delta xs f (t-a)=f t-(f (t-a)+shiftSum xs f t)
    rw [h1,h3]
    omega

private theorem shift_sum_congr (xs : List Int) (f g : Int→Int) (t : Int)
    (h : ∀ a∈xs,f (t-a)=g (t-a)) :
    shiftSum xs f t=shiftSum xs g t := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    change f (t-a)+shiftSum xs f t=g (t-a)+shiftSum xs g t
    rw [h a (by simp),ih (by intro x hx; exact h x (by simp [hx]))]

/-- First-order inverse from the FULL marked ramp itself, without
    accessing the unmarked cofactor separately. Valid for every t
    in the short window and arbitrary finite number of marker slots. -/
theorem short_first_order_inverse (xs : List Int) (f : Int→Int) (t : Int)
    (hn : nonneg xs) (hf : supported f)
    (hh : ∀ a∈xs,∀ b∈xs,t≤a+b) :
    delta xs f t+shiftSum xs (delta xs f) t=f t := by
  have h := short_first_order_expansion xs f t hn hf hh
  have hs : shiftSum xs (delta xs f) t=shiftSum xs f t := by
    apply shift_sum_congr
    intro a ha
    apply no_shift xs f (t-a) hn hf
    intro b hb
    have := hh a ha b hb
    omega
  rw [h,hs]
  omega

/-- More generally use n terms of each geometric inverse. This exactly
    telescopes and can invert a longer finite observation window. -/
def inverseOne (a : Int) : Nat→(Int→Int)→Int→Int
  | 0,_,_ => 0
  | n+1,f,t => f t+inverseOne a n f (t-a)

theorem finite_geometric_telescoping (a : Int) (n : Nat) (f : Int→Int) (t : Int) :
    inverseOne a n (fun u => f u-f (u-a)) t=f t-f (t-(n:Int)*a) := by
  induction n generalizing t with
  | zero => simp [inverseOne]
  | succ n ih =>
    simp only [inverseOne,ih,Int.natCast_succ,Int.add_mul,Int.one_mul]
    have h : t-a-(n:Int)*a=t-((n:Int)*a+a) := by omega
    rw [h]
    omega

theorem one_inverse_exact (a : Int) (n : Nat) (f : Int→Int) (t : Int)
    (hf : supported f) (ht : t≤(n:Int)*a) :
    inverseOne a n (fun u => f u-f (u-a)) t=f t := by
  rw [finite_geometric_telescoping,hf (t-(n:Int)*a) (by omega),Int.sub_zero]

private theorem inverse_one_local (a : Int) (n : Nat) (f g : Int→Int) (t : Int)
    (ha : 0≤a) (hh : ∀ u≤t,f u=g u) :
    inverseOne a n f t=inverseOne a n g t := by
  induction n generalizing t with
  | zero => rfl
  | succ n ih =>
    simp only [inverseOne]
    rw [hh t (by omega),ih (t-a) (by intro u hu; exact hh u (by omega))]

/-- Successive inverse operators acting in reverse of the forward
    mixed differences. -/
def inverseList (xs : List Int) (n : Nat) (f : Int→Int) (t : Int) : Int :=
  match xs with
  | [] => f t
  | a::as => inverseList as n (inverseOne a n f) t

private theorem inverse_list_local (xs : List Int) (n : Nat) (f g : Int→Int)
    (t : Int) (hn : nonneg xs) (hh : ∀ u≤t,f u=g u) :
    inverseList xs n f t=inverseList xs n g t := by
  induction xs generalizing f g with
  | nil => exact hh t (by omega)
  | cons a xs ih =>
    have ha := hn a (by simp)
    have hx : nonneg xs := by intro x h; exact hn x (by simp [h])
    simp only [inverseList]
    apply ih (inverseOne a n f) (inverseOne a n g) hx
    intro u hu
    exact inverse_one_local a n f g u ha (by intro v hv; exact hh v (by omega))

/-- Arbitrary finite multishift inverse: a uniform truncation n
    is enough if n*a reaches the entire observation threshold for
    every removed factor. Exact identity for any support-one-sided
    function and any nonnegative marker list. -/
theorem finite_multishift_inverse (xs : List Int) (n : Nat) (f : Int→Int) (t : Int)
    (hn : nonneg xs) (hf : supported f)
    (ht : ∀ a∈xs,t≤(n:Int)*a) :
    inverseList xs n (delta xs f) t=f t := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    have ha := hn a (by simp)
    have hx : nonneg xs := by intro x h; exact hn x (by simp [h])
    have hbound := ht a (by simp)
    simp only [inverseList]
    have hlocal : ∀ u≤t, inverseOne a n (delta (a::xs) f) u=delta xs f u := by
      intro u hu
      change inverseOne a n (fun v => delta xs f v-delta xs f (v-a)) u=delta xs f u
      apply one_inverse_exact a n (delta xs f) u (delta_supported xs f hx hf)
      omega
    rw [inverse_list_local xs n _ _ t hx hlocal]
    exact ih hx (by intro x h; exact ht x (by simp [h]))

/-- Uniform inversion over a whole interval of short thresholds,
    not one value selected after examining the packet. -/
theorem finite_inverse_uniform (xs : List Int) (n : Nat) (f : Int→Int) (T : Int)
    (hn : nonneg xs) (hf : supported f)
    (ht : ∀ a∈xs,T≤(n:Int)*a) :
    ∀ t≤T,inverseList xs n (delta xs f) t=f t := by
  intro t h
  apply finite_multishift_inverse xs n f t hn hf
  intro a ha
  have := ht a ha
  omega

end C23GeneralShiftInverse
