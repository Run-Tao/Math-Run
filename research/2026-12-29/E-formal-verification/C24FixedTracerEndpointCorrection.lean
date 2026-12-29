import Std
import Lean
set_option maxHeartbeats 2000000
set_option maxRecDepth 4096

namespace C24FixedTracer

/- Exact finite endpoint correction for arbitrary kernel/degree,
   then specific C24 linear/quadratic polynomial trace. Original
   affine ramp lemmas are private to avoid recounting. -/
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

def sg : Nat → Int
  | 0 => 1
  | n+1 => -sg n

private theorem sgParity (n : Nat) : sg n = if n % 2 = 0 then 1 else -1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    by_cases h : n % 2 = 0
    · have hn : (n+1)%2 = 1 := by omega
      simp [sg, ih, h, hn]
    · have hn : (n+1)%2 = 0 := by omega
      simp [sg, ih, h, hn]


private theorem saturated_kernel_agree (xs : List Int) (f g : Int→Int) (t : Int)
    (hn : allNonneg xs) (ht : total xs≤t) (hfg : ∀ u≥0,f u=g u) :
    delta xs f t=delta xs g t := by
  induction xs generalizing t with
  | nil => exact hfg t ht
  | cons a xs ih =>
    have ha := headNonneg hn
    have hx := tailNonneg hn
    simp only [total] at ht
    simp only [delta]
    rw [ih t hx (by omega),ih (t-a) hx (by omega)]

/-- When every proper subset sum fits inside t, the difference between
    two kernels identical on nonnegative inputs comes entirely from the
    single full-subset term, with its exact Boolean parity sign.
    This covers EVERY list length and ANY pair of kernels. -/
theorem full_subset_endpoint_correction (xs : List Int) (f g : Int→Int) (t : Int)
    (hn : allNonneg xs) (ht : ∀ a∈xs,total xs-a≤t)
    (hfg : ∀ u≥0,f u=g u) :
    delta xs f t=delta xs g t+
      sg xs.length*(f (t-total xs)-g (t-total xs)) := by
  induction xs generalizing t with
  | nil => simp [delta,total,sg]; omega
  | cons a xs ih =>
    have hx := tailNonneg hn
    have h1 := ht a (by simp)
    simp only [total] at h1
    have hsat : total xs≤t := by omega
    have hp : ∀ b∈xs,total xs-b≤t-a := by
      intro b hb
      have H := ht b (by simp [hb])
      simp only [total] at H
      omega
    have h1 := saturated_kernel_agree xs f g t hx hsat hfg
    have h2 := ih (t-a) hx hp
    simp only [delta,total,List.length_cons,sg]
    rw [h1,h2,show t-(a+total xs)=t-a-total xs by omega,Int.neg_mul]
    omega

def sq (t : Int) : Int := t*t
def posSq (t : Int) : Int := pos t*pos t
def B (xs : List Int) (t : Int) : Int := delta xs posSq t

private theorem square_two (a b t : Int) :
    delta [a,b] sq t=2*a*b := by
  simp only [delta,sq,Int.sub_mul,Int.mul_sub,Int.mul_add,Int.add_mul,Int.mul_assoc]
  simp only [Int.mul_comm,Int.mul_left_comm,Int.mul_assoc]
  rw [show a*(b*2)=2*(a*b) by ac_rfl]
  omega

private theorem square_three_or_more (a b c : Int) (xs : List Int) (t : Int) :
    delta (a::b::c::xs) sq t=0 := by
  induction xs generalizing a b c t with
  | nil =>
    change delta [b,c] sq t-delta [b,c] sq (t-a)=0
    rw [square_two,square_two]
    omega
  | cons d xs ih =>
    change delta (b::c::d::xs) sq t-delta (b::c::d::xs) sq (t-a)=0
    rw [ih b c d t,ih b c d (t-a)]
    decide

def quadraticValue (xs : List Int) : Int :=
  match xs with
  | [a,b] => 2*a*b
  | _ => 0

/-- Full, UNtruncated quadratic has exact degree-two mixed difference,
    zero at every higher order. -/
theorem quadratic_mixed_rank (xs : List Int) (t : Int) (hk : 2≤xs.length) :
    delta xs sq t=quadraticValue xs := by
  cases xs with
  | nil => simp at hk
  | cons a xs =>
    cases xs with
    | nil => simp at hk
    | cons b xs =>
      cases xs with
      | nil => exact square_two a b t
      | cons c xs => exact square_three_or_more a b c xs t

private theorem pos_linear_correction (u : Int) :
    pos u-u=max 0 (-u) := by unfold pos; omega

private theorem pos_square_correction (u : Int) :
    posSq u-sq u=-(max 0 (-u)*max 0 (-u)) := by
  unfold posSq sq pos
  by_cases hp : 0≤u
  · rw [Int.max_eq_left hp,Int.max_eq_left (show -u≤0 by omega)]
    simp
  · rw [Int.max_eq_right (show u≤0 by omega),Int.max_eq_right (show 0≤ -u by omega)]
    simp [Int.neg_mul,Int.mul_neg]

/-- Both endpoint formulas for ANY rank>=2 packet. No need to list
    individually all proper divisors. -/
theorem two_endpoint_moments (xs : List Int) (t : Int)
    (hn : allNonneg xs) (hk : 2≤xs.length)
    (ht : ∀ a∈xs,total xs-a≤t) :
    let x := max 0 (total xs-t)
    F xs t=sg xs.length*x ∧
    B xs t=quadraticValue xs-sg xs.length*(x*x) := by
  dsimp
  have hF := full_subset_endpoint_correction xs pos (fun u => u) t hn ht
    (by intro u hu; unfold pos; exact Int.max_eq_left hu)
  have hB := full_subset_endpoint_correction xs posSq sq t hn ht
    (by intro u hu; unfold posSq sq pos; rw [Int.max_eq_left hu])
  have hlin : delta xs (fun u=>u) t=0 := by
    cases xs with
    | nil => simp at hk
    | cons a xs =>
      cases xs with
      | nil => simp at hk
      | cons b xs => exact affineTwo a b xs t
  rw [hlin,pos_linear_correction,show -(t-total xs)=total xs-t by omega,Int.zero_add] at hF
  rw [quadratic_mixed_rank xs t hk,pos_square_correction,
    show -(t-total xs)=total xs-t by omega,Int.mul_neg] at hB
  exact ⟨hF,by unfold B; rw [Int.sub_eq_add_neg]; exact hB⟩

-- Normalize all exponents by common positive integer unit m.
-- tau=.225, sigma=.205, total T≤.240, min factor≥.037.
def bracket (m T : Int) : Int :=
  let x := max 0 (T-225*m)
  let y := max 0 (T-205*m)
  450*m*y-900*m*x-x*x

/-- Exact robust bracket margin in the nonzero endpoint regime;
    if it is saturated x=0, the bracket is merely nonnegative. -/
theorem fixed_bracket_positive (m T : Int) (hm : 0≤m) (hT : T≤240*m) :
    0≤bracket m T ∧
      (225*m<T → 2025*m*m≤bracket m T) := by
  unfold bracket
  dsimp
  by_cases h : T≤225*m
  · rw [Int.max_eq_left (show T-225*m≤0 by omega)]
    have hnonneg := Int.mul_nonneg (show 0≤450*m by omega) (Int.le_max_left 0 (T-205*m))
    simp only [Int.mul_zero,Int.sub_zero]
    exact ⟨hnonneg,by omega⟩
  · have hx : 0≤T-225*m := by omega
    have hy : 0≤T-205*m := by omega
    rw [Int.max_eq_right hx,Int.max_eq_right hy]
    let x := T-225*m
    have hx0 : 0≤x := hx
    have hx1 : x≤15*m := by dsimp [x]; omega
    have he : T-205*m=x+20*m := by dsimp [x]; omega
    rw [he]
    change 0≤450*m*(x+20*m)-900*m*x-x*x ∧
      (225*m<T→2025*m*m≤450*m*(x+20*m)-900*m*x-x*x)
    have hlin : 450*m*x≤6750*m*m := by
      have h := Int.mul_le_mul_of_nonneg_left hx1 (show 0≤450*m by omega)
      have heq : (450*m)*(15*m)=6750*m*m := by
        calc
          (450*m)*(15*m)=(450*15)*m*m := by ac_rfl
          _=6750*m*m := rfl
      rw [heq] at h
      exact h
    have hsq : x*x≤225*m*m := by
      have h1 := Int.mul_le_mul_of_nonneg_left hx1 hx0
      have h2 := Int.mul_le_mul_of_nonneg_right hx1 (show 0≤15*m by omega)
      have heq : (15*m)*(15*m)=225*m*m := by
        calc
          (15*m)*(15*m)=(15*15)*m*m := by ac_rfl
          _=225*m*m := rfl
      rw [heq] at h2
      exact Int.le_trans h1 h2
    rw [Int.mul_add]
    have heq : (450*m)*(20*m)=9000*m*m := by
      calc
        (450*m)*(20*m)=(450*20)*m*m := by ac_rfl
        _=9000*m*m := rfl
    rw [heq]
    have h2eq : 900*m*x=2*(450*m*x) := by
      calc
        900*m*x=(2*450)*m*x := rfl
        _=2*(450*m*x) := by ac_rfl
    rw [h2eq]
    have hm2 := Int.mul_nonneg hm (show 0≤2025*m by omega)
    rw [Int.mul_comm m (2025*m)] at hm2
    have hbase : 2025*m*m≤450*m*x+9000*m*m-2*(450*m*x)-x*x := by
      have h6750 : 6750*m*m=6750*(m*m) := by ac_rfl
      have h225 : 225*m*m=225*(m*m) := by ac_rfl
      have h9000 : 9000*m*m=9000*(m*m) := by ac_rfl
      have h2025 : 2025*m*m=2025*(m*m) := by ac_rfl
      rw [h6750] at hlin
      rw [h225] at hsq
      rw [h9000,h2025]
      omega
    exact ⟨by omega,fun _=>hbase⟩

def trace (m : Int) (xs : List Int) : Int :=
  B xs (225*m)-900*m*F xs (225*m)+450*m*F xs (205*m)

/-- General C24 fixed-statistic exact identity for every composite
    cofactor order, with full-subset correction for two cutoff times. -/
theorem fixed_tracer_formula (m : Int) (xs : List Int)
    (hm : 0≤m) (hk : 2≤xs.length)
    (ht : total xs≤240*m) (hr : ∀ a∈xs,37*m≤a) :
    trace m xs=quadraticValue xs+sg xs.length*bracket m (total xs) := by
  have hn : allNonneg xs := by intro x hx; have := hr x hx; omega
  have h225 := two_endpoint_moments xs (225*m) hn hk
    (by intro a ha; have := hr a ha; omega)
  have h205 := two_endpoint_moments xs (205*m) hn hk
    (by intro a ha; have := hr a ha; omega)
  dsimp at h225 h205
  unfold trace bracket
  dsimp
  rw [h225.1,h225.2,h205.1]
  simp only [Int.mul_add,Int.mul_sub,Int.mul_assoc]
  simp only [Int.mul_comm,Int.mul_left_comm,Int.mul_assoc]
  omega

/-- At every arbitrary odd composite order the fixed tracer is ≤0;
    at every even order it is ≥0, with no parity assumption on the
    actual number-theoretic mass. -/
theorem composite_tracer_sign (m : Int) (xs : List Int)
    (hm : 0≤m) (hk : 2≤xs.length) (ht : total xs≤240*m)
    (hr : ∀ a∈xs,37*m≤a) :
    (xs.length%2=0 → 0≤trace m xs) ∧
    (xs.length%2=1 → trace m xs≤0) := by
  rw [fixed_tracer_formula m xs hm hk ht hr,sgParity]
  have hp := (fixed_bracket_positive m (total xs) hm ht).1
  have hq : 0≤quadraticValue xs := by
    cases xs with
    | nil => simp [quadraticValue]
    | cons a xs =>
      cases xs with
      | nil => simp [quadraticValue]
      | cons b xs =>
        cases xs with
        | nil =>
          have ha := hr a (by simp)
          have hb := hr b (by simp)
          exact Int.mul_nonneg (by omega) (by omega)
        | cons c xs => simp [quadraticValue]
  constructor
  · intro he
    simp [he]
    omega
  · intro ho
    have hne : ¬xs.length%2=0 := by omega
    have hzero : quadraticValue xs=0 := by
      cases xs with
      | nil => rfl
      | cons a xs =>
        cases xs with
        | nil => rfl
        | cons b xs =>
          cases xs with
          | nil => simp at ho
          | cons c xs => rfl
    simp [hne,hzero]
    omega

/-- Rank-two residual strict margin precisely 2γ²=2738*m² where
    gamma=37 scaled units. -/
theorem semiprime_tracer_margin (m a b : Int) (hm : 0≤m)
    (ha : 37*m≤a) (hb : 37*m≤b) (ht : a+b≤240*m) :
    2738*m*m≤trace m [a,b] := by
  rw [fixed_tracer_formula m [a,b] hm (by simp) (by simpa [total] using ht)
      (by intro v hv; simp at hv; rcases hv with h|h <;> omega)]
  simp only [quadraticValue,total,Int.add_zero,List.length_cons,List.length_nil,sg,Int.neg_neg,Int.one_mul]
  have hB := (fixed_bracket_positive m (a+b) hm ht).1
  have h1 := Int.mul_le_mul_of_nonneg_right ha (show 0≤b by omega)
  have h2 := Int.mul_le_mul_of_nonneg_left hb (show 0≤37*m by omega)
  have h3 := Int.mul_le_mul_of_nonneg_left (Int.le_trans h2 h1) (show 0≤(2:Int) by decide)
  have he1 : (2:Int)*((37*m)*(37*m))=2738*m*m := by
    calc
      (2:Int)*((37*m)*(37*m)) = (2*37*37)*m*m := by ac_rfl
      _ = 2738*m*m := rfl
  have he2 : 2*(a*b)=2*a*b := by ac_rfl
  rw [he1,he2] at h3
  omega

private theorem single_ramp_bounds (a t : Int) (ha : 0≤a) (ht : 0≤t) :
    F [a] t=min a t ∧ 0≤F [a] t := by simp [F,delta,pos]; omega

private theorem single_quadratic_bound (a t : Int) (ha : 0≤a) (ht : 0≤t) :
    B [a] t≤2*t*F [a] t := by
  simp only [B,F,delta,posSq,pos]
  by_cases h : a≤t
  · rw [Int.max_eq_left ht,Int.max_eq_left (show 0≤t-a by omega)]
    have hh := Int.mul_nonneg ha ha
    simp only [Int.mul_sub,Int.sub_mul,Int.mul_assoc,Int.mul_comm,Int.mul_left_comm]
    rw [show a*(t*2)=2*(a*t) by ac_rfl]
    omega
  · rw [Int.max_eq_left ht,Int.max_eq_right (show t-a≤0 by omega)]
    simp
    have hh := Int.mul_nonneg ht ht
    have he : 2*t*t=2*(t*t) := by ac_rfl
    rw [he]; omega

/-- Prime cofactor: fixed H≤0, including when its total lies below
    one or both of the fixed tracer times. -/
theorem prime_tracer_nonpositive (m a : Int) (hm : 0≤m) (ha : 0≤a) :
    trace m [a]≤0 := by
  have hA := (single_ramp_bounds a (225*m) ha (by omega)).1
  have hS := (single_ramp_bounds a (205*m) ha (by omega)).1
  have hm1 : F [a] (205*m)≤F [a] (225*m) := by rw [hA,hS]; omega
  have h1 := Int.mul_le_mul_of_nonneg_left hm1 (show 0≤450*m by omega)
  have h2 := single_quadratic_bound a (225*m) ha (by omega)
  have he : 2*(225*m)=450*m := by omega
  rw [he] at h2
  have he' : 900*m*F [a] (225*m)=2*(450*m*F [a] (225*m)) := by
    calc
      900*m*F [a] (225*m)=(2*450)*m*F [a] (225*m) := rfl
      _=2*(450*m*F [a] (225*m)) := by ac_rfl
  unfold trace
  rw [he']
  omega

private theorem delta_zero_below (xs : List Int) (f : Int→Int) (t : Int)
    (hn : allNonneg xs) (hf : ∀ u≤0,f u=0) (ht : t≤0) :
    delta xs f t=0 := by
  induction xs generalizing t with
  | nil => exact hf t ht
  | cons a xs ih =>
    have ha := headNonneg hn
    have hx := tailNonneg hn
    simp only [delta,ih t hx ht,ih (t-a) hx (by omega)]
    decide

private theorem forget_marker_pair (a b t : Int) (xs : List Int) (f : Int→Int)
    (hn : allNonneg xs) (ha : 0≤a) (_hb : 0≤b) (h1 : t≤a) (h2 : t≤b)
    (hf : ∀ u≤0,f u=0) :
    delta (a::b::xs) f t=delta xs f t := by
  simp only [delta]
  rw [delta_zero_below xs f (t-b) hn hf (by omega),
    delta_zero_below xs f (t-a) hn hf (by omega),
    delta_zero_below xs f (t-a-b) hn hf (by omega)]
  omega

/-- The actual fixed tracer on a whole marked product equals its
    residual tracer whenever both markers exceed the larger cutoff;
    both linear AND quadratic kernel differences are exact. -/
theorem fixed_marked_tracer_invariant (m a b : Int) (xs : List Int)
    (hm : 0≤m) (ha : 225*m≤a) (hb : 225*m≤b) (hn : allNonneg xs) :
    trace m (a::b::xs)=trace m xs := by
  have hp : ∀u≤0,pos u=0 := by intro u hu; unfold pos; exact Int.max_eq_right hu
  have hq : ∀u≤0,posSq u=0 := by intro u hu; unfold posSq; rw [hp u hu]; decide
  unfold trace B F
  rw [forget_marker_pair a b (225*m) xs posSq hn (by omega) (by omega) ha hb hq,
    forget_marker_pair a b (225*m) xs pos hn (by omega) (by omega) ha hb hp,
    forget_marker_pair a b (205*m) xs pos hn (by omega) (by omega) (by omega) (by omega) hp]

/- A conditional finite reduction of a genuinely selected average:
   the required averaging measure must be the SAME marked branch. -/
structure Observation where
  odd : Bool
  weight : Int
  value : Int

def totalWeight (ps : List Observation) : Int := (ps.map Observation.weight).sum
def oddWeight (ps : List Observation) : Int :=
  (ps.map (fun p => if p.odd then p.weight else 0)).sum
def averagedTracer (ps : List Observation) : Int :=
  (ps.map (fun p => p.weight*p.value)).sum

/-- General two-class lower cap, using actual finite nonnegative
    weights and no inference across different sample restrictions. -/
theorem selected_average_lower_budget (ps : List Observation) (M C : Int)
    (hw : ∀ p∈ps,0≤p.weight)
    (hc : ∀ p∈ps, if p.odd then -C≤p.value else M≤p.value) :
    M*(totalWeight ps-oddWeight ps)-C*oddWeight ps≤averagedTracer ps := by
  induction ps with
  | nil => simp [totalWeight,oddWeight,averagedTracer]
  | cons p ps ih =>
    have hp := hc p (by simp)
    have hwp := hw p (by simp)
    have ht := ih (by intro z hz; exact hw z (by simp [hz]))
      (by intro z hz; exact hc z (by simp [hz]))
    unfold totalWeight oddWeight averagedTracer at ht ⊢
    simp only [List.map_cons,List.sum_cons]
    by_cases ho : p.odd=true
    · simp [ho] at hp ⊢
      have h := Int.mul_le_mul_of_nonneg_left hp hwp
      rw [Int.mul_neg,Int.mul_comm p.weight C] at h
      simp only [Int.mul_add,Int.mul_sub] at ht ⊢
      omega
    · simp [ho] at hp ⊢
      have h := Int.mul_le_mul_of_nonneg_left hp hwp
      rw [Int.mul_comm p.weight M] at h
      simp only [Int.mul_add,Int.mul_sub] at ht ⊢
      omega

/-- A deficit δ below the EVEN class margin forces genuine odd weight
    PROVIDED a true upper average on that SAME selected sample is
    supplied. This conditional finite implication does not turn the
    unconditioned single-marker BV average into a joint average. -/
theorem selected_average_odd_lower (ps : List Observation) (M C d : Int)
    (hw : ∀p∈ps,0≤p.weight)
    (hc : ∀p∈ps,if p.odd then -C≤p.value else M≤p.value)
    (havg : averagedTracer ps≤(M-d)*totalWeight ps) :
    d*totalWeight ps≤(M+C)*oddWeight ps := by
  have h := selected_average_lower_budget ps M C hw hc
  simp only [Int.mul_sub,Int.sub_mul] at h havg
  rw [Int.add_mul]
  omega

end C24FixedTracer
