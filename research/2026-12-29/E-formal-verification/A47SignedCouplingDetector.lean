import Std
import Lean
set_option maxHeartbeats 2000000
set_option maxRecDepth 4096

namespace A47SignedCoupling

/- Old kernel/affine/complement lemmas private for standalone rebuild.
   New results concern the genuine simultaneous marker tuple identities. -/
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


def Vr (_a b u : Int) (xs : List Int) : Int :=
  sg (b::xs).length * F (b::xs) (u+b)

def Vs (a _b u : Int) (xs : List Int) : Int :=
  sg (a::xs).length * F (a::xs) (u+a)

def Vrs (u : Int) (xs : List Int) : Int := sg xs.length*F xs u
def Urs (u : Int) (xs : List Int) : Int := F xs u

/-- Both signed single-marker entries conditioned on the SAME two
    designated marker slots are exact translations of the residual ramp. -/
theorem simultaneous_mark_split (a b u : Int) (xs : List Int) :
    Vr a b u xs= -sg xs.length*(F xs (u+b)-F xs u) ∧
    Vs a b u xs= -sg xs.length*(F xs (u+a)-F xs u) := by
  unfold Vr Vs
  simp only [F,List.length_cons,sg,delta]
  rw [show u+b-b=u by omega,show u+a-a=u by omega]
  exact ⟨rfl,rfl⟩

/-- Keep the common normalization 150 to handle the mixture using
    only exact integer arithmetic. -/
def H150 (a b u : Int) (xs : List Int) : Int :=
  150*(Vr a b u xs+Vs a b u xs)+Vrs u xs

def K (a b u : Int) (xs : List Int) : Int :=
  Vr a b u xs+Vs a b u xs-Vrs u xs+Urs u xs

private theorem singleton_linear (q t : Int) (ht : 0≤t) (hq : t≤q) :
    F [q] t=t := by simp [F,delta,pos]; omega

private theorem prime_case_ramps (a b u q : Int) (ha : 0≤a) (hb : 0≤b)
    (hu : 0≤u) (hR : q=2*u+a+b) :
    Vr a b u [q]=b ∧ Vs a b u [q]=a ∧ Vrs u [q]= -u ∧ Urs u [q]=u := by
  have h1 := simultaneous_mark_split a b u [q]
  rw [singleton_linear q (u+b) (by omega) (by omega),
    singleton_linear q (u+a) (by omega) (by omega),
    singleton_linear q u (by omega) (by omega)] at h1
  unfold Vrs Urs
  rw [singleton_linear q u (by omega) (by omega)]
  simp [sg] at h1 ⊢
  omega

/-- Exact complete adjacent-rank detector K: prime exception retained,
    odd composite ALL annihilated, even composite remaining threshold
    difference, with true radial complement identity B=2u+a+b. -/
theorem residual_K_exact (a b u : Int) (xs : List Int)
    (ha : 0≤a) (hb : 0≤b) (hu : 0≤u)
    (hne : xs≠[]) (hc : total xs=2*u+a+b) :
    K a b u xs=
      if xs.length=1 then total xs
      else if xs.length%2=1 then 0
      else 2*(F xs u-F xs (u+a)) := by
  cases xs with
  | nil => exact False.elim (hne rfl)
  | cons q xs =>
    cases xs with
    | nil =>
      simp only [total,Int.add_zero] at hc
      have h := prime_case_ramps a b u q ha hb hu hc
      unfold K
      rw [h.1,h.2.1,h.2.2.1,h.2.2.2]
      simp [total]; omega
    | cons r rs =>
      let ys := q::r::rs
      have hp := simultaneous_mark_split a b u ys
      have hm := mirrorRamp q r rs (u+a)
      change F ys (u+a)=sg ys.length*F ys (total ys-(u+a)) at hm
      change total ys=2*u+a+b at hc
      rw [show total ys-(u+a)=u+b by omega] at hm
      change K a b u ys=
        if ys.length=1 then total ys
        else if ys.length%2=1 then 0
        else 2*(F ys u-F ys (u+a))
      unfold K Vrs Urs
      rw [hp.1,hp.2]
      have hlen : ys.length≠1 := by simp [ys]
      rw [sgParity] at *
      by_cases he : ys.length%2=1
      · have hnot : ¬ys.length%2=0 := by omega
        simp [hlen,he,hnot] at hm ⊢
        omega
      · have hzero : ys.length%2=0 := by omega
        simp [hlen,he,hzero] at hm ⊢
        omega

/-- Explicit two-factor tent on its full support in ordered
    coordinates. Used privately as earlier F2 geometry. -/
private theorem tent (d e t : Int) (hd : 0≤d) (hde : d≤e)
    (ht : 0≤t) (hB : t≤d+e) :
    F [d,e] t=min t (min d (d+e-t)) := by
  simp [F,delta,pos]
  omega

/-- If the larger residual factor reaches the true full-product
    half, all three ramps are on the same d plateau. The mixed
    signed entries may individually be zero while H is positive. -/
theorem semi_large_factor_H (a b u d e : Int)
    (ha : 0≤a) (hb : 0≤b) (hu : 0≤u) (hd : 0≤d) (hde : d≤e)
    (hB : d+e=2*u+a+b) (hlarge : u+a+b≤e) :
    H150 a b u [d,e]=d := by
  have h1 := tent d e u hd hde hu (by omega)
  have h2 := tent d e (u+a) hd hde (by omega) (by omega)
  have h3 := tent d e (u+b) hd hde (by omega) (by omega)
  have h1' : F [d,e] u=d := by omega
  have h2' : F [d,e] (u+a)=d := by omega
  have h3' : F [d,e] (u+b)=d := by omega
  have h := simultaneous_mark_split a b u [d,e]
  rw [h1',h2',h3'] at h
  unfold H150 Vrs
  rw [h.1,h.2,h1']
  simp [sg]

/-- If the larger residual factor stays at or below the true half,
    all three tent values lie inside [u,u+a] when a≤b. Hence H150
    retains the exact lower wall u-300a. -/
theorem semi_small_factor_H (a b u d e : Int)
    (ha : 0≤a) (hab : a≤b) (hu : 0≤u) (hd : 0≤d) (hde : d≤e)
    (hB : d+e=2*u+a+b) (hsmall : e≤u+a+b) :
    u-300*a≤H150 a b u [d,e] := by
  have h1 := tent d e u hd hde hu (by omega)
  have h2 := tent d e (u+a) hd hde (by omega) (by omega)
  have h3 := tent d e (u+b) hd hde (by omega) (by omega)
  have hu' : F [d,e] u=u := by omega
  have ha' : u≤F [d,e] (u+a) ∧ F [d,e] (u+a)≤u+a := by omega
  have hb' : u≤F [d,e] (u+b) ∧ F [d,e] (u+b)≤u+a := by omega
  have h := simultaneous_mark_split a b u [d,e]
  rw [hu'] at h
  unfold H150 Vrs
  rw [h.1,h.2,hu']
  simp [sg]
  omega

theorem prime_remainder_H_exact (a b u q : Int)
    (ha : 0≤a) (hb : 0≤b) (hu : 0≤u) (hB : q=2*u+a+b) :
    H150 a b u [q]=150*(a+b)-u := by
  have h := prime_case_ramps a b u q ha hb hu hB
  unfold H150
  rw [h.1,h.2.1,h.2.2.1]
  omega

/-- Exact F19 selected rank-one margin after common integer scaling:
    100*H150 >9L means H >0.0006 L. -/
theorem F19_prime_signed_margin (L a b u q : Int)
    (hL : 0<L) (ha : 0≤a) (hb : 0≤b) (hu : 0≤u)
    (hB : q=2*u+a+b)
    (hmark : 10000*(a+b)≥40*L) (hrad : 2*u≤L) :
    100*H150 a b u [q]>9*L := by
  rw [prime_remainder_H_exact a b u q ha hb hu hB]
  omega

/-- Exact uniform F19 selected semiprime margin, with the conservative
    radial slack .495L (less than asymptotic .4958L). -/
theorem F19_semiprime_signed_margin (L a b u d e : Int)
    (hL : 0<L) (ha : 0≤a) (hab : a≤b) (hu : 0≤u)
    (hd : 0≤d) (hde : d≤e) (hB : d+e=2*u+a+b)
    (hra : 10000*a≤11*L) (hru : 10000*u≥4950*L)
    (hrd : 1000*d≥94*L) :
    100*H150 a b u [d,e]>9*L := by
  by_cases h : u+a+b≤e
  · rw [semi_large_factor_H a b u d e ha (by omega) hu hd hde hB h]
    omega
  · have hsmall := semi_small_factor_H a b u d e ha hab hu hd hde hB (by omega)
    omega

structure Packet where
  a : Int
  b : Int
  u : Int
  residual : List Int
  weight : Int

/- For rank-two selected lists the actual ordered first residual
   log is supplied by the true factorization. We use a joint valid
   predicate rather than silently distributing a positive lower mass. -/
def good (L : Int) (p : Packet) : Prop :=
  0≤p.a ∧ p.a≤p.b ∧ 0≤p.u ∧ 0≤p.weight ∧
    total p.residual=2*p.u+p.a+p.b ∧
    10000*(p.a+p.b)≥40*L ∧ 2*p.u≤L ∧
    10000*p.a≤11*L ∧ 10000*p.u≥4950*L ∧
    ((∃ q,p.residual=[q]) ∨ ∃ d e,p.residual=[d,e] ∧ 0≤d ∧ d≤e ∧ 1000*d≥94*L)

def signedWeight (p : Packet) : Int := p.weight*H150 p.a p.b p.u p.residual

/-- Any legitimate finite selected packet satisfies one common
    lower signed mixture margin. No decision of which rank appears. -/
theorem packet_margin (L : Int) (p : Packet) (hL : 0<L) (h : good L p) :
    100*signedWeight p≥9*L*p.weight := by
  obtain ⟨ha,hab,hu,hw,hB,hmark,hrad,hra,hru,hcases⟩ := h
  have h : 9*L≤100*H150 p.a p.b p.u p.residual := by
    cases hcases with
    | inl h =>
      obtain ⟨q,hq⟩ := h
      rw [hq] at hB ⊢
      simp [total] at hB
      have hm := F19_prime_signed_margin L p.a p.b p.u q hL ha (by omega) hu hB hmark hrad
      omega
    | inr h =>
      obtain ⟨d,e,hq,hd,hde,hrd⟩ := h
      rw [hq] at hB ⊢
      simp [total] at hB
      have hm := F19_semiprime_signed_margin L p.a p.b p.u d e hL ha hab hu hd hde hB hra hru hrd
      omega
  have hmul := Int.mul_le_mul_of_nonneg_left h hw
  unfold signedWeight
  have hl : p.weight*(9*L)=9*L*p.weight := by ac_rfl
  have hr : p.weight*(100*H150 p.a p.b p.u p.residual)=100*(p.weight*H150 p.a p.b p.u p.residual) := by ac_rfl
  rwa [hl,hr] at hmul

/-- Actual finite selected rank-window signed lower bookkeeping.
    The statement assumes the list consists of admissible selected
    packets; it is NOT a statement of the unrestricted signed sum. -/
theorem finite_selected_margin (L : Int) (ps : List Packet)
    (hL : 0<L) (hv : ∀ p∈ps,good L p) :
    100*(ps.map signedWeight).sum≥9*L*(ps.map Packet.weight).sum := by
  induction ps with
  | nil => simp
  | cons p ps ih =>
    have hp := packet_margin L p hL (hv p (by simp))
    have hh := ih (by intro z hz; exact hv z (by simp [hz]))
    simp only [List.map_cons,List.sum_cons,Int.mul_add]
    omega

/-- Exact arithmetic conversion of the F19 hypothetically supplied
    .007 X mass and pointwise .0006 L to the conservative 1e-7. -/
theorem F19_natural_scale_constant :
    (42:Nat)*10^7 > 10000*94*11*31 := by decide

end A47SignedCoupling
