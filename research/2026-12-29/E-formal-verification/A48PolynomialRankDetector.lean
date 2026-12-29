import Std
import Lean
set_option maxHeartbeats 2000000
set_option maxRecDepth 4096

namespace A48PolynomialDetector

/- Reuse previous affine, quadratic and reflection lemmas as private
   standalone proof ingredients, not counted again. This new file
   combines the parity projections into exact rank-one and rank-two
   polynomial detectors, including arbitrary reflected times. -/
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
private theorem quadratic_mixed_rank (xs : List Int) (t : Int) (hk : 2≤xs.length) :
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


/-- Reflecting both first and squared truncated ramps at arbitrary t
    recovers the corresponding full polynomial mixed differences. -/
private theorem linear_reflected (xs : List Int) (t : Int) :
    F xs t-sg xs.length*F xs (total xs-t)=delta xs (fun z=>z) t := by
  have h := deltaSub xs pos (fun z=>pos (-z)) t
  have he : (fun z : Int => pos z-pos (-z))=(fun z=>z) := by
    funext z; unfold pos; omega
  rw [he,reflection] at h
  exact h.symm

private theorem deltaAdd (xs : List Int) (f g : Int→Int) (t : Int) :
    delta xs (fun z=>f z+g z) t=delta xs f t+delta xs g t := by
  induction xs generalizing t with
  | nil => rfl
  | cons a xs ih => simp only [delta,ih]; omega

private theorem square_reflected (xs : List Int) (t : Int) :
    B xs t+sg xs.length*B xs (total xs-t)=delta xs sq t := by
  have h := deltaAdd xs posSq (fun z=>posSq (-z)) t
  have he : (fun z : Int => posSq z+posSq (-z))=sq := by
    funext z
    unfold posSq sq pos
    by_cases hz : 0≤z
    · rw [Int.max_eq_left hz,Int.max_eq_right (show -z≤0 by omega)]
      simp
    · rw [Int.max_eq_right (show z≤0 by omega),Int.max_eq_left (show 0≤ -z by omega)]
      simp [Int.neg_mul,Int.mul_neg]
  rw [he,reflection] at h
  exact h.symm

def rankOneValue (xs : List Int) : Int :=
  match xs with
  | [a] => a*a
  | _ => 0

def rankTwoValue (xs : List Int) : Int := quadraticValue xs

def detectorValue (xs : List Int) : Int := rankOneValue xs+rankTwoValue xs

def primePart (xs : List Int) (t : Int) : Int :=
  total xs*(F xs t-sg xs.length*F xs (total xs-t))

def quadraticPart (xs : List Int) (t : Int) : Int :=
  B xs t+sg xs.length*B xs (total xs-t)

/-- A rank-one detector valid at ANY pair of reflected thresholds,
    not only the midpoint. If the cofactor is nonempty, this exact
    signed/unsigned combination equals B² for rank one and zero otherwise. -/
theorem prime_part_any_time (xs : List Int) (t : Int) (hne : xs≠[]) :
    primePart xs t=rankOneValue xs := by
  unfold primePart
  rw [linear_reflected]
  cases xs with
  | nil => exact False.elim (hne rfl)
  | cons a xs =>
    cases xs with
    | nil =>
      simp only [total,Int.add_zero,delta,rankOneValue]
      rw [show t-(t-a)=a by omega]
    | cons b xs =>
      rw [affineTwo]
      simp [rankOneValue]

private theorem square_single (a t : Int) :
    delta [a] sq t=2*a*t-a*a := by
  simp only [delta,sq,Int.sub_mul,Int.mul_sub]
  rw [Int.mul_comm t a,show 2*a*t=2*(a*t) by ac_rfl]
  omega

/-- Rank-two detector after compensating the exact rank-one affine
    slope: arbitrary reflected thresholds, not just at B/2.
    rank one contributes zero; rank two contributes 2ab; higher zero. -/
def correctedQuadraticPart (xs : List Int) (t : Int) : Int :=
  quadraticPart xs t+(total xs-2*t)*(F xs t-sg xs.length*F xs (total xs-t))

theorem quadratic_part_any_time (xs : List Int) (t : Int) (hne : xs≠[]) :
    correctedQuadraticPart xs t=rankTwoValue xs := by
  unfold correctedQuadraticPart quadraticPart rankTwoValue
  rw [square_reflected,linear_reflected]
  cases xs with
  | nil => exact False.elim (hne rfl)
  | cons a xs =>
    cases xs with
    | nil =>
      rw [square_single]
      simp only [total,Int.add_zero,delta,quadraticValue]
      rw [show t-(t-a)=a by omega,Int.sub_mul]
      have he : (2*t)*a=2*a*t := by ac_rfl
      rw [he]
      omega
    | cons b xs =>
      rw [quadratic_mixed_rank _ _ (by simp),affineTwo]
      simp

/-- General off-center detector. The coefficient 2(B-t) compensates
    the rank-one linear/quadratic interaction, so one may use ANY
    reflected pair of observation times. Off-center equality is exact. -/
def pairedDetector (xs : List Int) (t : Int) : Int :=
    2*(total xs-t)*(F xs t-sg xs.length*F xs (total xs-t))+
      B xs t+sg xs.length*B xs (total xs-t)

theorem paired_detector_exact (xs : List Int) (t : Int) (hne : xs≠[]) :
    pairedDetector xs t=detectorValue xs := by
  have h1 := prime_part_any_time xs t hne
  have h2 := quadratic_part_any_time xs t hne
  unfold pairedDetector detectorValue primePart correctedQuadraticPart quadraticPart at *
  simp only [Int.mul_sub,Int.sub_mul,Int.mul_add] at *
  have he : (2:Int)*total xs*F xs t=2*(total xs*F xs t) := by ac_rfl
  have he' : (2:Int)*total xs*(sg xs.length*F xs (total xs-t))=
    2*(total xs*(sg xs.length*F xs (total xs-t))) := by ac_rfl
  have ht1 : (2:Int)*t*F xs t=2*(t*F xs t) := by ac_rfl
  have ht2 : (2:Int)*t*(sg xs.length*F xs (total xs-t))=2*(t*(sg xs.length*F xs (total xs-t))) := by ac_rfl
  rw [he,he',ht1,ht2]
  simp only [Int.mul_assoc] at *
  omega

/-- Exact A48 detector at actual half the total log radius, no
    midpoint rounding or angular replacement. -/
def midpointDetector (xs : List Int) (t : Int) : Int :=
    total xs*(1-sg xs.length)*F xs t+(1+sg xs.length)*B xs t

theorem midpoint_detector_exact (xs : List Int) (t : Int)
    (hne : xs≠[]) (hc : 2*t=total xs) :
    midpointDetector xs t=detectorValue xs := by
  have h := paired_detector_exact xs t hne
  unfold pairedDetector midpointDetector at *
  rw [show 2*(total xs-t)=total xs by omega,show total xs-t=t by omega] at h
  simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul,Int.one_mul] at h ⊢
  simp only [Int.mul_assoc,Int.one_mul] at h ⊢
  omega

/-- The two separate midpoint components isolate exactly rank-one
    and rank-two residuals; no high-rank signed contamination. -/
theorem midpoint_detector_components (xs : List Int) (t : Int)
    (hne : xs≠[]) (hc : 2*t=total xs) :
    total xs*(1-sg xs.length)*F xs t=rankOneValue xs ∧
      (1+sg xs.length)*B xs t=rankTwoValue xs := by
  have h1 := prime_part_any_time xs t hne
  have h2 := quadratic_part_any_time xs t hne
  unfold primePart at h1
  unfold correctedQuadraticPart quadraticPart at h2
  rw [show total xs-t=t by omega] at h1 h2
  rw [←hc,Int.sub_self,Int.zero_mul,Int.add_zero] at h2
  simp only [Int.mul_sub,Int.sub_mul,Int.add_mul,Int.one_mul,Int.mul_assoc] at h1 ⊢
  exact ⟨h1,by simpa [Int.add_mul] using h2⟩

private theorem value_nonnegative (xs : List Int) (hn : allNonneg xs) :
    0≤detectorValue xs := by
  cases xs with
  | nil => simp [detectorValue,rankOneValue,rankTwoValue,quadraticValue]
  | cons a xs =>
    have ha := hn a (by simp)
    cases xs with
    | nil =>
      simpa [detectorValue,rankOneValue,rankTwoValue,quadraticValue] using Int.mul_nonneg ha ha
    | cons b xs =>
      have hb := hn b (by simp)
      cases xs with
      | nil =>
        have h := Int.mul_nonneg (show 0≤2*a by omega) hb
        simpa [detectorValue,rankOneValue,rankTwoValue,quadraticValue] using h
      | cons c xs => simp [detectorValue,rankOneValue,rankTwoValue,quadraticValue]

/-- The parity-polynomial combination is NONNEGATIVE on every true
    nonempty nonnegative log list, despite its signed definition. -/
theorem midpoint_detector_nonnegative (xs : List Int) (t : Int)
    (hne : xs≠[]) (hc : 2*t=total xs) (hn : allNonneg xs) :
    0≤midpointDetector xs t := by
  rw [midpoint_detector_exact xs t hne hc]
  exact value_nonnegative xs hn

/-- For strictly positive log coordinates, zero detector iff at least
    three residual factors. Thus a positive actual detector average
    would imply genuine mass in rank one OR two, not rank one alone. -/
theorem midpoint_zero_iff_rank_ge_three (xs : List Int) (t : Int)
    (hne : xs≠[]) (hc : 2*t=total xs) (hp : ∀ a∈xs,0<a) :
    midpointDetector xs t=0 ↔ 3≤xs.length := by
  rw [midpoint_detector_exact xs t hne hc]
  cases xs with
  | nil => exact False.elim (hne rfl)
  | cons a xs =>
    have ha := hp a (by simp)
    cases xs with
    | nil =>
      have h := Int.mul_pos ha ha
      simp [detectorValue,rankOneValue,rankTwoValue,quadraticValue]
      omega
    | cons b xs =>
      have hb := hp b (by simp)
      cases xs with
      | nil =>
        have h := Int.mul_pos (show 0<2*a by omega) hb
        simp [detectorValue,rankOneValue,rankTwoValue,quadraticValue]
        omega
      | cons c xs => simp [detectorValue,rankOneValue,rankTwoValue,quadraticValue]

structure CofactorPacket where
  factors : List Int
  center : Int
  weight : Int

def valid (p : CofactorPacket) : Prop :=
  p.factors≠[] ∧ 2*p.center=total p.factors ∧ allNonneg p.factors ∧ 0≤p.weight

def observed (p : CofactorPacket) : Int := p.weight*midpointDetector p.factors p.center
def primeMass (p : CofactorPacket) : Int := p.weight*rankOneValue p.factors
def twoMass (p : CofactorPacket) : Int := p.weight*rankTwoValue p.factors

/-- Exact splitting of arbitrary finite weighted real packet
    bookkeeping into the two target ranks only. This is not a
    theorem that any true arithmetic sample has positive total. -/
theorem finite_detector_mass (ps : List CofactorPacket)
    (hv : ∀ p∈ps,valid p) :
    (ps.map observed).sum=(ps.map primeMass).sum+(ps.map twoMass).sum ∧
      0≤(ps.map observed).sum := by
  induction ps with
  | nil => simp
  | cons p ps ih =>
    obtain ⟨hne,hc,hn,hw⟩ := hv p (by simp)
    have ht := ih (by intro z hz; exact hv z (by simp [hz]))
    have hf := midpoint_detector_exact p.factors p.center hne hc
    have hp := midpoint_detector_nonnegative p.factors p.center hne hc hn
    have hEq : observed p=primeMass p+twoMass p := by
      unfold observed primeMass twoMass
      rw [hf,detectorValue,Int.mul_add]
    have hNon : 0≤observed p := by unfold observed; exact Int.mul_nonneg hw hp
    simp only [List.map_cons,List.sum_cons]
    omega

end A48PolynomialDetector
