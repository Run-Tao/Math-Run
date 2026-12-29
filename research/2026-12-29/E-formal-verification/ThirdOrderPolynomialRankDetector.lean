import Std
import Lean
set_option maxHeartbeats 3000000
set_option maxRecDepth 8192

namespace ThirdOrderPolynomialRankDetector

/- IMPORTANT: C is the signed sum of cubic powers of each positive
   shifted divisor argument. C is NOT the cube of the signed ramp F.
   Existing linear/quadratic endpoint and reflection facts are private. -/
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

private theorem square_single (a t : Int) :
    delta [a] sq t=2*a*t-a*a := by
  simp only [delta,sq,Int.sub_mul,Int.mul_sub]
  rw [Int.mul_comm t a,show 2*a*t=2*(a*t) by ac_rfl]
  omega


def cube (z : Int) : Int := z*z*z
def posCube (z : Int) : Int := pos z*pos z*pos z
def C (xs : List Int) (t : Int) : Int := delta xs posCube t

private theorem pullConst3 (a b c d : Int) : a*(b*(c*d))=d*(a*(b*c)) := by ac_rfl
private theorem pullConst2 (a b c : Int) : a*(b*c)=c*(a*b) := by ac_rfl

private theorem cube_single (a t : Int) :
    delta [a] cube t=a*(3*t*t-3*a*t+a*a) := by
  simp only [delta,cube,Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_add,Int.mul_assoc]
  simp only [Int.mul_comm,Int.mul_left_comm,Int.mul_assoc]
  simp only [pullConst3 _ _ _ 3]
  omega

private theorem cube_pair (a b t : Int) :
    delta [a,b] cube t=3*a*b*(2*t-a-b) := by
  simp only [delta,cube,Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_add,Int.mul_assoc]
  simp only [Int.mul_comm,Int.mul_left_comm,Int.mul_assoc,Int.reduceMul]
  simp only [pullConst3 _ _ _ 2,pullConst3 _ _ _ 3,pullConst3 _ _ _ 6]
  omega

private theorem cube_triple (a b c t : Int) :
    delta [a,b,c] cube t=6*a*b*c := by
  change delta [b,c] cube t-delta [b,c] cube (t-a)=6*a*b*c
  rw [cube_pair,cube_pair]
  simp only [Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_add,Int.mul_assoc]
  simp only [Int.mul_comm,Int.mul_left_comm,Int.mul_assoc,Int.reduceMul]
  simp only [pullConst3 _ _ _ 3,pullConst3 _ _ _ 6]
  omega

private theorem cube_four_or_more (a b c d : Int) (xs : List Int) (t : Int) :
    delta (a::b::c::d::xs) cube t=0 := by
  induction xs generalizing a b c d t with
  | nil =>
    change delta [b,c,d] cube t-delta [b,c,d] cube (t-a)=0
    rw [cube_triple,cube_triple]
    omega
  | cons e xs ih =>
    change delta (b::c::d::e::xs) cube t-delta (b::c::d::e::xs) cube (t-a)=0
    rw [ih b c d e t,ih b c d e (t-a)]
    decide

/-- At arbitrary reflected times, signed truncated cubic antisymmetry
    recovers the UNTRUNCATED third-degree mixed difference. -/
theorem cubic_reflected_polynomial (xs : List Int) (t : Int) :
    C xs t-sg xs.length*C xs (total xs-t)=delta xs cube t := by
  have h := deltaSub xs posCube (fun z=>posCube (-z)) t
  have he : (fun z:Int=>posCube z-posCube (-z))=cube := by
    funext z
    unfold cube posCube pos
    by_cases hz : 0≤z
    · rw [Int.max_eq_left hz,Int.max_eq_right (show -z≤0 by omega)]
      simp
    · rw [Int.max_eq_right (show z≤0 by omega),Int.max_eq_left (show 0≤ -z by omega)]
      simp [Int.neg_mul,Int.mul_neg]
  rw [he,reflection] at h
  exact h.symm

def linearProjection (xs : List Int) (t : Int) : Int :=
  F xs t-sg xs.length*F xs (total xs-t)

def quadraticProjection (xs : List Int) (t : Int) : Int :=
  B xs t+sg xs.length*B xs (total xs-t)

def cubicProjection (xs : List Int) (t : Int) : Int :=
  C xs t-sg xs.length*C xs (total xs-t)

def thirdTarget (xs : List Int) : Int :=
  match xs with
  | [a,b,c] => 12*a*b*c
  | _ => 0

def reflectedThird (xs : List Int) (t : Int) : Int :=
  2*cubicProjection xs t-3*(2*t-total xs)*quadraticProjection xs t+
    (6*t*t-6*total xs*t+total xs*total xs)*linearProjection xs t

/-- Exact arbitrary-reflection third-order detector: rank one and
    rank two lower polynomial terms cancel, rank three contributes
    12abc, any rank >=4 cancels. NO positivity hypotheses are required
    for the algebra (nonemptiness avoids the vacuum rank-zero term). -/
theorem reflected_third_exact (xs : List Int) (t : Int) (hne : xs≠[]) :
    reflectedThird xs t=thirdTarget xs := by
  unfold reflectedThird cubicProjection quadraticProjection linearProjection
  rw [cubic_reflected_polynomial,square_reflected,linear_reflected]
  cases xs with
  | nil => exact False.elim (hne rfl)
  | cons a xs =>
    cases xs with
    | nil =>
      rw [cube_single,square_single]
      simp only [delta,total,Int.add_zero,thirdTarget]
      rw [show t-(t-a)=a by omega]
      simp only [Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_add,Int.mul_assoc]
      simp only [Int.mul_comm,Int.mul_left_comm,Int.mul_assoc,Int.reduceMul]
      simp only [pullConst3 _ _ _ 2,pullConst3 _ _ _ 3,pullConst3 _ _ _ 6,pullConst3 _ _ _ 12]
      omega
    | cons b xs =>
      cases xs with
      | nil =>
        rw [cube_pair,square_two,affineTwo]
        simp only [thirdTarget,total,Int.add_zero,Int.mul_zero,Int.add_zero]
        simp only [Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_add,Int.mul_assoc]
        simp only [Int.mul_comm,Int.mul_left_comm,Int.mul_assoc,Int.reduceMul]
        simp only [pullConst3 _ _ _ 2,pullConst3 _ _ _ 3,pullConst3 _ _ _ 6,pullConst3 _ _ _ 12]
        omega
      | cons c xs =>
        cases xs with
        | nil =>
          rw [cube_triple,square_three_or_more,affineTwo]
          simp only [thirdTarget,Int.mul_zero,Int.sub_zero,Int.add_zero]
          calc
            2*(6*a*b*c)=(2*6)*a*b*c := by ac_rfl
            _=12*a*b*c := rfl
        | cons d xs =>
          rw [cube_four_or_more,square_three_or_more,affineTwo]
          simp [thirdTarget]

def midpointThird (xs : List Int) (t : Int) : Int :=
  (1-sg xs.length)*(4*C xs t-total xs*total xs*F xs t)

def midpointTarget (xs : List Int) : Int :=
  match xs with
  | [a,b,c] => 24*a*b*c
  | _ => 0

private theorem midpoint_double_reflected (xs : List Int) (t : Int)
    (hc : 2*t=total xs) :
    midpointThird xs t=2*reflectedThird xs t := by
  have hcoef : 2*(6*t*t-6*total xs*t+total xs*total xs)=-(total xs*total xs) := by
    rw [←hc]
    have h1 : 6*t*t=6*(t*t) := by ac_rfl
    have h2 : 6*(2*t)*t=12*(t*t) := by
      calc
        6*(2*t)*t=(6*2)*(t*t) := by ac_rfl
        _=12*(t*t) := rfl
    have h3 : (2*t)*(2*t)=4*(t*t) := by
      calc
        (2*t)*(2*t)=(2*2)*(t*t) := by ac_rfl
        _=4*(t*t) := rfl
    rw [h1,h2,h3]
    omega
  unfold midpointThird reflectedThird cubicProjection quadraticProjection linearProjection
  rw [show total xs-t=t by omega,show 2*t-total xs=0 by omega]
  simp only [Int.mul_zero,Int.zero_mul,Int.sub_zero]
  rw [Int.mul_add,←Int.mul_assoc 2 2 _,←Int.mul_assoc 2 _ _,hcoef]
  rw [Int.neg_mul,←Int.sub_eq_add_neg,show (2:Int)*2=4 by decide]
  change (1-sg xs.length)*(4*C xs t-total xs*total xs*F xs t)=
    4*(C xs t-sg xs.length*C xs t)-(total xs*total xs)*(F xs t-sg xs.length*F xs t)
  simp only [Int.mul_sub,Int.sub_mul,Int.one_mul,Int.mul_assoc]
  simp only [Int.mul_comm,Int.mul_left_comm,Int.mul_assoc] <;> omega

/-- Exact center detector (1-mu)*(4C-B²F), annihilating rank one
    and all ranks other than three. Rank-three true positive log
    coordinates contribute precisely 24abc. -/
theorem midpoint_third_exact (xs : List Int) (t : Int) (hc : 2*t=total xs)
    (hne : xs≠[]) :
    midpointThird xs t=midpointTarget xs := by
  rw [midpoint_double_reflected xs t hc,reflected_third_exact xs t hne]
  cases xs with
  | nil => rfl
  | cons a xs =>
    cases xs with
    | nil => rfl
    | cons b xs =>
      cases xs with
      | nil => rfl
      | cons c xs =>
        cases xs with
        | nil =>
          change 2*(12*a*b*c)=24*a*b*c
          calc
            2*(12*a*b*c)=(2*12)*a*b*c := by ac_rfl
            _=24*a*b*c := rfl
        | cons d xs => rfl

theorem midpoint_third_nonnegative (xs : List Int) (t : Int)
    (hc : 2*t=total xs) (hne : xs≠[]) (hn : allNonneg xs) :
    0≤midpointThird xs t := by
  rw [midpoint_third_exact xs t hc hne]
  cases xs with
  | nil => simp [midpointTarget]
  | cons a xs =>
    have ha := hn a (by simp)
    cases xs with
    | nil => simp [midpointTarget]
    | cons b xs =>
      have hb := hn b (by simp)
      cases xs with
      | nil => simp [midpointTarget]
      | cons c xs =>
        have hcpos := hn c (by simp)
        cases xs with
        | nil =>
          exact Int.mul_nonneg (Int.mul_nonneg (show 0≤24*a by omega) hb) hcpos
        | cons d xs => simp [midpointTarget]

/-- Strict positive detector exactly identifies rank THREE on
    positive coordinates, even when parity alone cannot distinguish
    the many odd ranks. -/
theorem midpoint_third_positive_iff (xs : List Int) (t : Int)
    (hc : 2*t=total xs) (hne : xs≠[]) (hp : ∀ a∈xs,0<a) :
    (0<midpointThird xs t) ↔ xs.length=3 := by
  rw [midpoint_third_exact xs t hc hne]
  cases xs with
  | nil => simp [midpointTarget]
  | cons a xs =>
    have ha := hp a (by simp)
    cases xs with
    | nil => simp [midpointTarget]
    | cons b xs =>
      have hb := hp b (by simp)
      cases xs with
      | nil => simp [midpointTarget]
      | cons c xs =>
        have hcpos := hp c (by simp)
        cases xs with
        | nil =>
          have hh := Int.mul_pos (Int.mul_pos (show 0<24*a by omega) hb) hcpos
          simpa [midpointTarget] using hh
        | cons d xs => simp [midpointTarget]

structure Packet where
  factors : List Int
  midpoint : Int
  weight : Int

def valid (p : Packet) : Prop :=
  p.factors≠[] ∧ 2*p.midpoint=total p.factors ∧ allNonneg p.factors ∧ 0≤p.weight

def observed (p : Packet) : Int := p.weight*midpointThird p.factors p.midpoint
def rankThreeMass (p : Packet) : Int := p.weight*midpointTarget p.factors

/-- Exact arbitrary finite actual-packet aggregate. Only rank THREE
    contributes and every term is nonnegative, but positivity of this
    total on a true arithmetic sample is a separate missing estimate. -/
theorem finite_rank_three_detector (ps : List Packet) (hv : ∀p∈ps,valid p) :
    (ps.map observed).sum=(ps.map rankThreeMass).sum ∧ 0≤(ps.map observed).sum := by
  induction ps with
  | nil => simp
  | cons p ps ih =>
    obtain ⟨hne,hc,hn,hw⟩ := hv p (by simp)
    have h := ih (by intro z hz; exact hv z (by simp [hz]))
    have he : observed p=rankThreeMass p := by
      unfold observed rankThreeMass
      rw [midpoint_third_exact p.factors p.midpoint hc hne]
    have hn' : 0≤observed p := by
      unfold observed
      exact Int.mul_nonneg hw (midpoint_third_nonnegative p.factors p.midpoint hc hne hn)
    simp only [List.map_cons,List.sum_cons]
    omega

end ThirdOrderPolynomialRankDetector
