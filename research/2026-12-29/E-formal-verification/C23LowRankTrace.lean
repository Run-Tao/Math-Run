import Std
import Lean
set_option maxHeartbeats 2000000
set_option maxRecDepth 4096

namespace C23LowRankTrace

/- Reused E1 kernel and reflection facts are private, not counted.
   New general results concern arbitrary list permutation/order,
   Lipschitz drop, and finite signed mass balance. -/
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

private theorem reflection (xs : List Int) (f : Int → Int) (t : Int) :
    delta xs (fun x => f (-x)) t = sg xs.length * delta xs f (total xs - t) := by
  induction xs generalizing t with
  | nil => simp [delta, sg, total]
  | cons a xs ih =>
    simp only [delta, List.length_cons, sg, total, ih]
    have h₁ : total xs - (t - a) = a + total xs - t := by omega
    have h₂ : a + total xs - t - a = total xs - t := by omega
    rw [h₁,h₂]
    simp only [Int.neg_mul, Int.mul_sub]; omega

private theorem deltaSub (xs : List Int) (f g : Int → Int) (t : Int) :
    delta xs (fun x => f x-g x) t = delta xs f t - delta xs g t := by
  induction xs generalizing t with
  | nil => rfl
  | cons a xs ih => simp only [delta, ih]; omega

private theorem mirrorRamp (a b : Int) (xs : List Int) (t : Int) :
    F (a::b::xs) t = sg (a::b::xs).length * F (a::b::xs) (total (a::b::xs)-t) := by
  let ys := a::b::xs
  have hl : delta ys (fun x => x) t = 0 := affineTwo a b xs t
  have hf : (fun x : Int => pos x - pos (-x)) = (fun x : Int => x) := by
    funext x; unfold pos; omega
  have h := deltaSub ys pos (fun x => pos (-x)) t
  rw [hf, hl, reflection] at h
  change delta ys pos t = sg ys.length * delta ys pos (total ys-t)
  omega

private theorem lowerEdge (xs : List Int) (t : Int) (ht : 0 ≤ t)
    (h : ∀ x ∈ xs, t ≤ x) : F xs t = t := by
  induction xs with
  | nil => simp [F, delta, pos]; omega
  | cons a xs ih =>
    have ha := h a (by simp)
    have hxs : ∀ x ∈ xs, t ≤ x := fun x hx => h x (List.mem_cons_of_mem a hx)
    have hn : allNonneg xs := by
      intro x hx; have := hxs x hx; omega
    change F xs t - F xs (t-a) = t
    rw [ih hxs, zeroBelow xs (t-a) hn (by omega)]
    omega

/-- The two complementary thin-window terms appearing in B36, at both parities. -/

private theorem delta_pair_commute (a b : Int) (xs : List Int) (f : Int→Int) (t : Int) :
    delta (a::b::xs) f t=delta (b::a::xs) f t := by
  simp only [delta]
  rw [show t-a-b=t-b-a by omega]
  omega

private theorem delta_perm (xs ys : List Int) (hp : xs.Perm ys) (f : Int→Int) (t : Int) :
    delta xs f t=delta ys f t := by
  induction hp generalizing t with
  | nil => rfl
  | cons a _ ih => simp only [delta,ih]
  | swap a b xs => exact delta_pair_commute b a xs f t
  | trans _ _ h1 h2 => exact (h1 t).trans (h2 t)

private theorem total_perm (xs ys : List Int) (hp : xs.Perm ys) :
    total xs=total ys := by
  induction hp with
  | nil => rfl
  | cons a _ ih => simp [total,ih]
  | swap a b xs => simp [total,Int.add_comm,Int.add_left_comm]
  | trans _ _ h1 h2 => exact h1.trans h2

private theorem list_length_four (xs : List Int) (h : xs.length=4) :
    ∃ a b c d,xs=[a,b,c,d] := by
  cases xs with
  | nil => simp at h
  | cons a xs =>
    cases xs with
    | nil => simp at h
    | cons b xs =>
      cases xs with
      | nil => simp at h
      | cons c xs =>
        cases xs with
        | nil => simp at h
        | cons d xs =>
          have hl : xs.length=0 := by simp only [List.length_cons] at h; omega
          have hz := List.length_eq_zero_iff.mp hl
          subst xs
          exact ⟨a,b,c,d,rfl⟩

/-- Every four-slot list has ordered extremal coordinates and the
    sorting permutation retains membership and multiplicity. -/
theorem quartic_sorted_extrema (xs : List Int) (hl : xs.length=4) :
    ∃ a b c d, ([a,b,c,d]:List Int).Perm xs ∧ a≤b ∧ b≤c ∧ c≤d ∧
      ∀ x∈xs,a≤x ∧ x≤d := by
  let le : Int→Int→Bool := fun a b => decide (a≤b)
  let ys := xs.mergeSort le
  have hp : ys.Perm xs := List.mergeSort_perm xs le
  have hlen : ys.length=4 := hp.length_eq.trans hl
  have hs : List.Pairwise (fun a b => le a b=true) ys := by
    apply List.sorted_mergeSort _ _ xs
    · intro a b c h1 h2
      have hh1 : a≤b := by simpa [le] using h1
      have hh2 : b≤c := by simpa [le] using h2
      simp [le]; omega
    · intro a b
      simp [le]
      omega
  obtain ⟨a,b,c,d,he⟩ := list_length_four ys hlen
  rw [he] at hp hs
  have hsorted : List.Pairwise (fun a b : Int => a≤b) [a,b,c,d] := by simpa [le] using hs
  simp [List.pairwise_cons] at hsorted
  have hab : a≤b := by omega
  have hbc : b≤c := by omega
  have hcd : c≤d := by omega
  refine ⟨a,b,c,d,hp,hab,hbc,hcd,?_⟩
  intro x hx
  have hm := hp.mem_iff.mpr hx
  simp at hm
  rcases hm with h|h|h|h <;> omega

/- C23 independent agent exact ordered quartic calculation, here kept
   PRIVATE solely for extension to unsorted arbitrary lists. -/
private def ramp4 (a b c d t : Int) : Int :=
  pos t-pos (t-a)-pos (t-b)-pos (t-c)-pos (t-d)
  +pos (t-a-b)+pos (t-a-c)+pos (t-a-d)
  +pos (t-b-c)+pos (t-b-d)+pos (t-c-d)
  -pos (t-a-b-c)-pos (t-a-b-d)-pos (t-a-c-d)-pos (t-b-c-d)
  +pos (t-a-b-c-d)

private theorem centered_quartic (a b c d t : Int) (ha : 0 ≤ a) (hab : a ≤ b)
    (hbc : b ≤ c) (hcd : c ≤ d) (hs : 2*t = a+b+c+d) :
    ramp4 a b c d t = -2 * min a (max (t-d) 0) := by
  unfold ramp4 pos
  by_cases hd : d ≥ t
  · simp (disch := omega) only [Int.max_eq_left, Int.max_eq_right, Int.min_eq_left, Int.min_eq_right]
    omega
  · by_cases hp : a+d ≤ t <;>
      simp (disch := omega) only [Int.max_eq_left, Int.max_eq_right, Int.min_eq_left, Int.min_eq_right] <;>
      omega

private theorem quartic_bridge (a b c d t : Int) :
    F [a,b,c,d] t=ramp4 a b c d t := by
  simp only [F,delta,ramp4]
  omega

/-- Unsorted four-factor packets admit the exact extremal formula,
    with both extrema guaranteed to be actual members of the packet. -/
theorem quartic_any_order_extremal (xs : List Int) (t : Int)
    (hl : xs.length=4) (hn : allNonneg xs) (hc : 2*t=total xs) :
    ∃ a d,a∈xs ∧ d∈xs ∧ (∀ x∈xs,a≤x ∧ x≤d) ∧
      F xs t=-2*min a (max (t-d) 0) := by
  obtain ⟨a,b,c,d,hp,hab,hbc,hcd,hall⟩ := quartic_sorted_extrema xs hl
  have ha : a∈xs := hp.mem_iff.mp (by simp)
  have hd : d∈xs := hp.mem_iff.mp (by simp)
  have hs := total_perm [a,b,c,d] xs hp
  simp only [total,Int.add_zero] at hs
  have hf := delta_perm [a,b,c,d] xs hp pos t
  change F [a,b,c,d] t=F xs t at hf
  refine ⟨a,d,ha,hd,hall,?_⟩
  rw [←hf,quartic_bridge,centered_quartic a b c d t (hn a ha) hab hbc hcd (by omega)]

/-- A genuinely positive quartic minimum and a positive gap below
    half the true total force an explicit negative centered ramp. -/
theorem quartic_uniform_gap (xs : List Int) (t g d : Int)
    (hl : xs.length=4) (hg : 0≤g) (hd : 0≤d)
    (h : ∀ x∈xs,g≤x ∧ x≤t-d) (hc : 2*t=total xs) :
    F xs t≤-2*min g d := by
  have hn : allNonneg xs := by intro x hx; have := (h x hx).1; omega
  obtain ⟨a,b,ha,hb,_,hf⟩ := quartic_any_order_extremal xs t hl hn hc
  have h1 := (h a ha).1
  have h2 := (h b hb).2
  rw [hf]
  omega

/-- Strictly positive quartic logs: zero centered value is equivalent
    to existence of an actual factor at least half the total. -/
theorem quartic_zero_iff_large_factor (xs : List Int) (t : Int)
    (hl : xs.length=4) (hp : ∀ x∈xs,0<x) (hc : 2*t=total xs) :
    (F xs t=0) ↔ ∃ x∈xs,t≤x := by
  have hn : allNonneg xs := by intro x hx; have := hp x hx; omega
  obtain ⟨a,d,ha,hd,hall,hf⟩ := quartic_any_order_extremal xs t hl hn hc
  have hapos := hp a ha
  rw [hf]
  constructor
  · intro h
    have hh : t≤d := by omega
    exact ⟨d,hd,hh⟩
  · rintro ⟨x,hx,hlarge⟩
    have hdx := (hall x hx).2
    omega

private theorem centered_odd_zero (xs : List Int) (t : Int)
    (hl : 2≤xs.length) (ho : xs.length%2=1) (hc : 2*t=total xs) :
    F xs t=0 := by
  cases xs with
  | nil => simp at hl
  | cons a xs =>
    cases xs with
    | nil => simp at hl
    | cons b xs =>
      have h := mirrorRamp a b xs t
      rw [sgParity] at h
      have he : ¬(a::b::xs).length%2=0 := by omega
      simp only [he,if_false,Int.neg_mul,Int.one_mul] at h
      rw [show total (a::b::xs)-t=t by omega] at h
      omega

/-- Arbitrary packets of ranks three, four or five have nonpositive
    centered signed ramp, so the mixed trace does not assume odd parity. -/
theorem center_rank_3_to_5_nonpositive (xs : List Int) (t : Int)
    (hl : 3≤xs.length ∧ xs.length≤5) (hn : allNonneg xs)
    (hc : 2*t=total xs) :
    F xs t≤0 := by
  by_cases h4 : xs.length=4
  · obtain ⟨a,d,ha,_,_,hf⟩ := quartic_any_order_extremal xs t h4 hn hc
    have hp := hn a ha
    rw [hf]
    omega
  · rw [centered_odd_zero xs t (by omega) (by omega) hc]
    omega

/-- Uniform sharp Lipschitz constant 2^k from the 2^k signed subset
    translates, for arbitrary list, regardless of rank or signs. -/
theorem ramp_lipschitz_one_sided (xs : List Int) (t s : Int) (hs : s≤t) :
    -(2:Int)^xs.length*(t-s)≤F xs t-F xs s ∧
      F xs t-F xs s≤(2:Int)^xs.length*(t-s) := by
  induction xs generalizing t s with
  | nil =>
    simp [F,delta,pos]
    omega
  | cons a xs ih =>
    have h1 := ih t s hs
    have h2 := ih (t-a) (s-a) (by omega)
    rw [show t-a-(s-a)=t-s by omega] at h2
    simp only [F,delta] at h1 h2 ⊢
    simp only [List.length_cons,Int.pow_succ,Int.neg_mul,Int.mul_assoc]
    simp only [Int.neg_mul] at h1 h2
    simp only [show (2:Int)^xs.length*(2*(t-s))=2*((2:Int)^xs.length*(t-s)) by ac_rfl]
    omega

/-- Absolute Lipschitz envelope expressed by inequalities without
    dividing or assuming a grid sample. -/
theorem ramp_lipschitz_window (xs : List Int) (t s d : Int)
    (_hd : 0≤d) (h : -d≤t-s ∧ t-s≤d) :
    -((2:Int)^xs.length*d)≤F xs t-F xs s ∧
      F xs t-F xs s≤(2:Int)^xs.length*d := by
  have hpow : 0≤(2:Int)^xs.length := Int.pow_nonneg (by decide)
  by_cases hst : s≤t
  · have h1 := ramp_lipschitz_one_sided xs t s hst
    have h2 := Int.mul_le_mul_of_nonneg_left h.2 hpow
    simp only [Int.neg_mul] at h1
    omega
  · have hts : t≤s := by omega
    have h1 := ramp_lipschitz_one_sided xs s t hts
    have h2 := Int.mul_le_mul_of_nonneg_left (show s-t≤d by omega) hpow
    simp only [Int.neg_mul] at h1
    omega

def shortTrace (xs : List Int) (e g u : Int) : Int :=
  F xs e*(F xs u-F xs g)

/-- Exact negative increment margin for any rank 3–5 packet, whenever
    all coordinates reach gamma and the comparison point is within
    d of true center with 64*d≤gamma. No probability is introduced. -/
theorem low_rank_drop (xs : List Int) (c u g d : Int)
    (hr : 3≤xs.length ∧ xs.length≤5) (hg : 0≤g) (hd : 0≤d)
    (hmin : ∀ x∈xs,g≤x) (hc : 2*c=total xs)
    (hclose : -d≤u-c ∧ u-c≤d) (hmargin : 64*d≤g) :
    2*(F xs u-F xs g)≤-g := by
  have hn : allNonneg xs := by intro x hx; have := hmin x hx; omega
  have hcent := center_rank_3_to_5_nonpositive xs c hr hn hc
  have hbase := lowerEdge xs g hg hmin
  have hlip := ramp_lipschitz_window xs u c d hd hclose
  have hp : (2:Int)^xs.length≤32 := by
    have h : xs.length=3 ∨ xs.length=4 ∨ xs.length=5 := by omega
    rcases h with h|h|h <;> rw [h] <;> decide
  have hprod := Int.mul_le_mul_of_nonneg_right hp hd
  rw [hbase]
  omega

/-- The two fixed short thresholds have exact ramp values. Multiply
    the negative increment by F_e=e, giving the genuine trace margin. -/
theorem rank_drop_trace (xs : List Int) (c u g d e : Int)
    (hr : 3≤xs.length ∧ xs.length≤5) (hg : 0≤g) (hd : 0≤d)
    (he : 0≤e ∧ e≤g) (hmin : ∀ x∈xs,g≤x)
    (hc : 2*c=total xs) (hclose : -d≤u-c ∧ u-c≤d)
    (hmargin : 64*d≤g) :
    2*shortTrace xs e g u≤-e*g := by
  have h1 := low_rank_drop xs c u g d hr hg hd hmin hc hclose hmargin
  have h2 := lowerEdge xs e he.1 (by intro x hx; have := hmin x hx; omega)
  have hm := Int.mul_le_mul_of_nonneg_left h1 he.1
  unfold shortTrace
  rw [h2]
  rw [←Int.mul_assoc,Int.mul_comm e 2,Int.mul_assoc,Int.mul_neg] at hm
  rw [Int.neg_mul]
  exact hm

/-- Quartic trichotomy branch: if other slots lie safely below
    half-minus-gap, either the selected q lies there as well and the
    centered ramp is <=-2δ, or q is near/larger than half and the
    remaining two factors have small product-log sum. -/
theorem quartic_marker_gap_or_large (a b v w t g d : Int)
    (hd : 0≤d) (hg : d≤g)
    (ha : g≤a ∧ a≤t-d) (hb : g≤b)
    (hv : g≤v ∧ v≤t-d) (hw : g≤w ∧ w≤t-d)
    (hc : 2*t=a+b+v+w) :
    (b≤t-d ∧ F [a,b,v,w] t≤-2*d) ∨
      (t-d<b ∧ v+w<t+d-a) := by
  by_cases h : b≤t-d
  · have hgap := quartic_uniform_gap [a,b,v,w] t g d (by rfl) (by omega) hd
      (by
        intro x hx
        simp at hx
        rcases hx with h|h|h|h <;> omega)
      (by simp [total]; omega)
    rw [Int.min_eq_right hg] at hgap
    exact Or.inl ⟨h,hgap⟩
  · exact Or.inr ⟨by omega,by omega⟩

/-- An unmarked signed trace sum can have a negative certificate
    subset while the full true sum is small. The complementary
    POSITIVE mass must compensate, without inferring its parity. -/
theorem complementary_positive_balance (certificate outside : List Int)
    (C E : Int)
    (hcert : certificate.sum≤-C)
    (htotal : -E≤(certificate++outside).sum) :
    C-E≤(outside.map (fun x => max 0 x)).sum := by
  have hsum : (certificate++outside).sum=certificate.sum+outside.sum := by
    clear hcert htotal
    induction certificate with
    | nil => simp
    | cons x xs ih =>
      simp only [List.cons_append,List.sum_cons]
      rw [ih]
      omega
  have hpos : outside.sum≤(outside.map (fun x => max 0 x)).sum := by
    clear htotal hsum hcert
    induction outside with
    | nil => simp
    | cons x xs ih =>
      have hh := Int.le_max_right 0 x
      simp only [List.sum_cons,List.map_cons]
      omega
  omega

end C23LowRankTrace
