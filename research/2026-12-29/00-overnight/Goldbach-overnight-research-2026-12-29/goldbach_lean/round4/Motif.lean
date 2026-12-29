import Std.Tactic

/-! A completely finite signed difference-multiset certificate. Lean's
ordinary `decide` tactic is used for closed list equality and counts;
no call to native_decide or external oracle.
The sets are finite models, not sets of primes. -/
namespace FourierMotif

def plus : List Nat := [0,2,3,8,10,11,32,34,35]
def minus : List Nat := [0,2,3,24,26,27,32,34,35]

def signedDiff (S : List Nat) : List Int :=
  S.flatMap (fun (a : Nat) => S.map (fun (b : Nat) => (a : Int) - (b : Int)))

def additiveCount (S : List Nat) (target : Nat) : Nat :=
  ((S.flatMap (fun a => S.map (fun b => a+b))).filter (· == target)).length

def insertInt (a : Int) : List Int → List Int
  | [] => [a]
  | b::bs => if a ≤ b then a::b::bs else b::insertInt a bs

def sortInt : List Int → List Int
  | [] => []
  | a::as' => insertInt a (sortInt as')

private theorem insert_perm (x : Int) (xs : List Int) :
    (insertInt x xs).Perm (x::xs) := by
  induction xs with
  | nil => exact List.Perm.refl _
  | cons y ys ih =>
    simp only [insertInt]
    split
    · exact List.Perm.refl _
    · exact (List.Perm.cons y ih).trans (List.Perm.swap x y ys)

private theorem sort_perm (l : List Int) : (sortInt l).Perm l := by
  induction l with
  | nil => exact List.Perm.refl _
  | cons a l ih =>
    exact (insert_perm a (sortInt l)).trans (List.Perm.cons a ih)

def sortedDiff (S : List Nat) : List Int := sortInt (signedDiff S)

set_option maxRecDepth 10000 in
set_option maxHeartbeats 3000000 in
theorem all_signed_differences : sortedDiff plus = sortedDiff minus := by decide

theorem signed_diff_perm : (signedDiff plus).Perm (signedDiff minus) := by
  have hp := sort_perm (signedDiff plus)
  have hm := sort_perm (signedDiff minus)
  change (sortedDiff plus).Perm (signedDiff plus) at hp
  change (sortedDiff minus).Perm (signedDiff minus) at hm
  rw [all_signed_differences] at hp
  exact hp.symm.trans hm

/-- Equality at ALL integer differences, including negative integers and
arbitrarily large integers, not just a tested frequency grid. -/
theorem autocorrelation_equal (d : Int) :
    (signedDiff plus).count d = (signedDiff minus).count d :=
  List.Perm.count_eq signed_diff_perm d

theorem valid_sets : plus.Nodup ∧ minus.Nodup := by decide

theorem additive_hole : additiveCount plus 19 = 2 ∧ additiveCount minus 19 = 0 := by decide

/-- Verifies the actual construction as a Minkowski sum of two motifs,
listing each element exactly once. -/
theorem factor_motifs :
    plus = ([0,1,4] : List Nat).flatMap (fun b => [0,2,3].map (fun c => 8*b+c)) ∧
    minus = ([0,3,4] : List Nat).flatMap (fun b => [0,2,3].map (fun c => 8*b+c)) := by decide

theorem not_same : plus ≠ minus := by decide

theorem not_total_reflection :
    (plus.map (fun a => 35-a)).reverse ≠ minus := by decide

/-- Actual repeated-block construction from the model, with a common
shift L*P and restriction to one residue class modulo four. -/
def repeatedBlock (L P : Nat) (S : List Nat) : List Nat :=
  (List.range L).flatMap (fun j => S.map (fun a => 1+4*((L+j)*P+a)))

def repeatedTarget (L P t : Nat) : Nat := 2 + 4*((3*L-1)*P+t)

set_option maxRecDepth 10000 in
set_option maxHeartbeats 3000000 in
theorem repeated_hole :
    additiveCount (repeatedBlock 3 73 plus) (repeatedTarget 3 73 19) = 6 ∧
    additiveCount (repeatedBlock 3 73 minus) (repeatedTarget 3 73 19) = 0 := by decide

set_option maxRecDepth 10000 in
theorem repeated_valid :
    (repeatedBlock 3 73 plus).Nodup ∧ (repeatedBlock 3 73 minus).Nodup := by decide

/-- A small Prouhet-Thue-Morse motif: even and odd binary digit sums
through 7 give equality of the first three ordinary moments. -/
def evenDigits : List Nat := [0,3,5,6]
def oddDigits : List Nat := [1,2,4,7]
def moments (S : List Nat) (d : Nat) : List Nat :=
  (List.range d).map (fun e => (S.map (fun a => a^e)).sum)

theorem moment_match :
    moments evenDigits 3 = [4,14,70] ∧ moments oddDigits 3 = [4,14,70] := by decide

theorem third_moment_diff :
    moments evenDigits 4 = [4,14,70,368] ∧
    moments oddDigits 4 = [4,14,70,416] := by decide

theorem moment_pair_hole :
    additiveCount evenDigits 0 = 1 ∧ additiveCount oddDigits 0 = 0 := by decide

end FourierMotif
#print axioms FourierMotif.all_signed_differences
#print axioms FourierMotif.valid_sets
#print axioms FourierMotif.additive_hole
#print axioms FourierMotif.factor_motifs

#print axioms FourierMotif.signed_diff_perm
#print axioms FourierMotif.autocorrelation_equal
#print axioms FourierMotif.not_same
#print axioms FourierMotif.not_total_reflection

#print axioms FourierMotif.repeated_hole
#print axioms FourierMotif.repeated_valid

#print axioms FourierMotif.moment_match
#print axioms FourierMotif.third_moment_diff
#print axioms FourierMotif.moment_pair_hole
