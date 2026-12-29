import Std
import Lean
set_option maxHeartbeats 1000000

namespace F18RichertBudget

/- Scaled log-coordinate exact algebra. The normalized Richert function
   is W = Wnum/Jnum, with positive common denominator Jnum.
   No distribution or sieve statement is built into this file. -/

def gate (sigma v : Int) : Int := max 0 (sigma-v)
def penalty (sigma : Int) (vs : List Int) : Int := (vs.map (gate sigma)).sum
def jnum (H : Nat) (sigma T1 : Int) : Int := (H:Int)*sigma-T1
def Wnum (H : Nat) (sigma T1 : Int) (vs : List Int) : Int :=
  jnum H sigma T1-penalty sigma vs

private theorem penalty_nonnegative (sigma : Int) (vs : List Int) :
    0≤penalty sigma vs := by
  induction vs with
  | nil => simp [penalty]
  | cons x vs ih =>
    change 0≤gate sigma x+penalty sigma vs
    have hg : 0≤gate sigma x := Int.le_max_left _ _
    omega

/-- Exact finite lower bound on the sum of truncated linear penalties.
    No statistical statement about the factors is used. -/
theorem richert_penalty_lower (sigma : Int) (vs : List Int) :
    (vs.length:Int)*sigma-vs.sum ≤ penalty sigma vs := by
  induction vs with
  | nil => simp [penalty]
  | cons v vs ih =>
    have hv : sigma-v≤gate sigma v := Int.le_max_right _ _
    change ((vs.length+1:Nat):Int)*sigma-(v+vs.sum)≤gate sigma v+penalty sigma vs
    simp only [Int.natCast_succ,Int.add_mul,Int.one_mul]
    omega

/-- Pointwise high-rank cutoff: once at least H other factors fit
    below total log radius T1, the signed weight is nonpositive. -/
theorem richert_high_rank_nonpositive (H : Nat) (sigma T1 : Int) (vs : List Int)
    (hs : 0≤sigma) (ht : vs.sum≤T1) (hk : H≤vs.length) :
    Wnum H sigma T1 vs≤0 := by
  have hp := richert_penalty_lower sigma vs
  have hh : (H:Int)≤(vs.length:Int) := by omega
  have hm := Int.mul_le_mul_of_nonneg_right hh hs
  unfold Wnum jnum
  omega

/-- Sharp general positive-part cap before applying a true sieve:
    W_+ ≤ min(1, (H-h)/J) for h≤H, after clearing σ and J. -/
theorem richert_positive_cap (H : Nat) (sigma T1 : Int) (vs : List Int)
    (hj : 0≤jnum H sigma T1) (hs : 0≤sigma) (ht : vs.sum≤T1)
    (hk : vs.length≤H) :
    max 0 (Wnum H sigma T1 vs)≤
      min (jnum H sigma T1) (((H:Int)-(vs.length:Int))*sigma) := by
  have hp := richert_penalty_lower sigma vs
  have hn := penalty_nonnegative sigma vs
  have hm : 0≤((H:Int)-(vs.length:Int))*sigma :=
    Int.mul_nonneg (by omega) hs
  have hupper : Wnum H sigma T1 vs≤((H:Int)-(vs.length:Int))*sigma := by
    unfold Wnum jnum
    rw [Int.sub_mul]
    omega
  have hj' : Wnum H sigma T1 vs≤jnum H sigma T1 := by unfold Wnum; omega
  omega

structure Packet where
  marker : Int
  other : List Int
  weight : Int

def acceptable (D : Int) (p : Packet) : Bool :=
  decide (2≤p.other.length ∧ p.other.length≤4) &&
    p.other.any (fun v => decide (D<p.marker+v))

def signedValue (H : Nat) (sigma T1 : Int) (p : Packet) : Int :=
  p.weight*Wnum H sigma T1 p.other

def positiveValue (H : Nat) (sigma T1 : Int) (p : Packet) : Int :=
  p.weight*max 0 (Wnum H sigma T1 p.other)

def goodPositive (H : Nat) (sigma T1 D : Int) (p : Packet) : Int :=
  if acceptable D p then positiveValue H sigma T1 p else 0

def badPositive (H : Nat) (sigma T1 D : Int) (p : Packet) : Int :=
  if acceptable D p then 0 else positiveValue H sigma T1 p

/-- Acceptability is exactly the desired finite rank condition and
    existence of a distinct extra slot forming a large pair. -/
theorem acceptable_iff (D : Int) (p : Packet) :
    acceptable D p=true ↔
      2≤p.other.length ∧ p.other.length≤4 ∧ ∃ v∈p.other, D<p.marker+v := by
  simp [acceptable,List.any_eq_true,and_assoc]

/-- At true other-rank ≥7 no positive part remains, even if the
    signed value is negative and its unweighted mass is enormous. -/
theorem high_rank_positive_zero (H : Nat) (sigma T1 : Int) (p : Packet)
    (hs : 0≤sigma) (ht : p.other.sum≤T1) (hk : H≤p.other.length) :
    positiveValue H sigma T1 p=0 := by
  unfold positiveValue
  rw [Int.max_eq_left (richert_high_rank_nonpositive H sigma T1 p.other hs ht hk),Int.mul_zero]

/-- For every packet of other-rank 1..6, any positive bad packet is
    either unrestricted rank1, rank5/6, or a rank2..4 packet whose
    ALL possible extra marked slots fail the desired pair cutoff. -/
theorem bad_classes_exact (sigma T1 D : Int) (p : Packet)
    (hs : 0≤sigma) (ht : p.other.sum≤T1) (hne : p.other ≠ [])
    (hb : 0<badPositive 7 sigma T1 D p) :
    p.other.length=1 ∨ p.other.length=5 ∨ p.other.length=6 ∨
      (2≤p.other.length ∧ p.other.length≤4 ∧
        ∀ v∈p.other, p.marker+v≤D) := by
  have hlen : p.other.length≠0 := by
    intro h
    have he := List.length_eq_zero_iff.mp h
    exact hne he
  have hhi : p.other.length<7 := by
    by_cases hk : 7≤p.other.length
    · have hz := high_rank_positive_zero 7 sigma T1 p hs ht hk
      unfold badPositive at hb
      rw [hz] at hb
      split at hb <;> omega
    · omega
  by_cases h1 : p.other.length=1
  · exact Or.inl h1
  by_cases h5 : p.other.length=5
  · exact Or.inr (Or.inl h5)
  by_cases h6 : p.other.length=6
  · exact Or.inr (Or.inr (Or.inl h6))
  refine Or.inr (Or.inr (Or.inr ⟨by omega,by omega,?_⟩))
  intro v hv
  by_cases hg : D<p.marker+v
  · have hac : acceptable D p=true :=
      (acceptable_iff D p).mpr ⟨by omega,by omega,v,hv,hg⟩
    simp [badPositive,hac] at hb
  · omega

/-- For nonnegative packet weights, good and bad positive classes
    partition the positive weight and dominate the original signed one. -/
theorem packet_positive_split (H : Nat) (sigma T1 D : Int) (p : Packet)
    (hw : 0≤p.weight) :
    signedValue H sigma T1 p≤goodPositive H sigma T1 D p+badPositive H sigma T1 D p := by
  have hle := Int.mul_le_mul_of_nonneg_left (Int.le_max_right 0 (Wnum H sigma T1 p.other)) hw
  unfold signedValue goodPositive badPositive positiveValue
  split <;> simp_all

/-- Summing signed weight and subtracting only BAD POSITIVE mass
    is valid for arbitrary finite packets, including negative good
    and bad weights. -/
theorem finite_positive_subtraction (H : Nat) (sigma T1 D : Int)
    (ps : List Packet) (hw : ∀ p∈ps,0≤p.weight) (A B : Int)
    (hA : A≤(ps.map (signedValue H sigma T1)).sum)
    (hB : (ps.map (badPositive H sigma T1 D)).sum≤B) :
    A-B≤(ps.map (goodPositive H sigma T1 D)).sum := by
  have hsum : (ps.map (signedValue H sigma T1)).sum ≤
      (ps.map (goodPositive H sigma T1 D)).sum+
      (ps.map (badPositive H sigma T1 D)).sum := by
    clear hA hB
    induction ps with
    | nil => simp
    | cons p ps ih =>
      have hh := packet_positive_split H sigma T1 D p (hw p (by simp))
      have ht := ih (by intro z hz; exact hw z (by simp [hz]))
      simp only [List.map_cons,List.sum_cons]
      omega
  omega

/-- Every surviving mark has at most full unit Richert weight
    after clearing the common positive normalization Jnum. -/
theorem good_weight_cap (H : Nat) (sigma T1 D : Int) (p : Packet)
    (hj : 0≤jnum H sigma T1) (hw : 0≤p.weight) :
    goodPositive H sigma T1 D p≤p.weight*jnum H sigma T1 := by
  have hp := penalty_nonnegative sigma p.other
  have hW : Wnum H sigma T1 p.other≤jnum H sigma T1 := by unfold Wnum; omega
  have hmax : max 0 (Wnum H sigma T1 p.other)≤jnum H sigma T1 := by omega
  have hmul := Int.mul_le_mul_of_nonneg_left hmax hw
  unfold goodPositive positiveValue
  split
  · exact hmul
  · exact Int.mul_nonneg hw hj

/-- Each first prime can be counted at most m marks, each with log
    weight ≤L. This finite deduction of distinct first-prime mass
    does not count each valid q again. -/
theorem per_record_mark_cap (H : Nat) (sigma T1 D L : Int)
    (ps : List Packet) (m : Nat)
    (hj : 0≤jnum H sigma T1) (hL : 0≤L) (hm : ps.length≤m)
    (hw : ∀ p∈ps,0≤p.weight ∧ p.weight≤L) :
    (ps.map (goodPositive H sigma T1 D)).sum≤(m:Int)*(L*jnum H sigma T1) := by
  have h1 : (ps.map (goodPositive H sigma T1 D)).sum≤(ps.length:Int)*(L*jnum H sigma T1) := by
    clear hm
    induction ps with
    | nil => simp
    | cons p ps ih =>
      have hp := hw p (by simp)
      have hx := good_weight_cap H sigma T1 D p hj hp.1
      have hy := Int.mul_le_mul_of_nonneg_right hp.2 hj
      have ht := ih (by intro z hz; exact hw z (by simp [hz]))
      simp only [List.map_cons,List.sum_cons,List.length_cons,Int.natCast_succ,Int.add_mul,Int.one_mul]
      omega
  have hm' : (ps.length:Int)≤(m:Int) := by omega
  exact Int.le_trans h1 (Int.mul_le_mul_of_nonneg_right hm' (Int.mul_nonneg hL hj))

/-- True F18 marker interval (.270,.272] cannot fit four
    distinct such factors below total scaled log budget 1000. -/
theorem marker_count_three (rs : List Int) (hs : rs.sum≤1000)
    (hr : ∀ r∈rs,270<r) : rs.length≤3 := by
  have hb : (rs.length:Int)*270≤rs.sum := by
    induction rs with
    | nil => simp
    | cons r rs ih =>
      have h1 := hr r (by simp)
      have h2 := ih (by
        have : 0≤r := by omega
        simp only [List.sum_cons] at hs
        omega) (by intro z hz; exact hr z (by simp [hz]))
      simp only [List.sum_cons,List.length_cons,Int.natCast_succ,Int.add_mul,Int.one_mul]
      omega
  omega

end F18RichertBudget
