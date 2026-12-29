import Std.Tactic

/-! Exact finite example from the moment-matched Prouhet embedding.
Ordinary `decide` invokes kernel reduction for the concrete data.
All sums preserve ordered-pair multiplicities.
-/
namespace MidpointExample

def bPlus : List Nat := [0,3,5,6]
def bMinus : List Nat := [1,2,4,7]
def moduli : List Nat := [1,2,3,4,6,12]

/-- The actual embedding L=3,P=191,K=W=12,C={0,2,3}. -/
def embed (B : List Nat) : List Nat :=
  (List.range 3).flatMap (fun j => [0,2,3].flatMap (fun c =>
    B.map (fun b => 1 + 4*((3+j)*191+c+12*b))))

def plus := embed bPlus
def minus := embed bMinus
def N : Nat := 2+4*((3*3-1)*191+3)

def modMoment (S : List Nat) (q k r : Nat) : Nat :=
  ((S.filter (fun n => n%q == r)).map (fun n => n^k)).sum
def modGrid (S : List Nat) : List (List (List Nat)) :=
  moduli.map (fun q => (List.range 3).map (fun k =>
    (List.range q).map (modMoment S q k)))

def pairs (S : List Nat) : List (Nat × Nat) :=
  S.flatMap (fun a => S.map (fun b => (a,b)))
def diffPairs (S : List Nat) (d : Int) : List (Nat × Nat) :=
  (pairs S).filter (fun p => ((p.1 : Int)-(p.2 : Int)) == d)
def corr (S : List Nat) (d : Int) : Nat := (diffPairs S d).length
def midpoint (S : List Nat) (center : Nat) (d : Int) : Int :=
  ((diffPairs S d).map (fun p => (p.1 : Int)+(p.2 : Int)-(center : Int))).sum
def additiveCount (S : List Nat) (target : Nat) : Nat :=
  ((pairs S).filter (fun p => p.1+p.2 == target)).length

set_option maxRecDepth 20000 in
set_option maxHeartbeats 3000000 in
theorem valid_model :
    N=6126 ∧ plus.length=36 ∧ minus.length=36 ∧ plus.Nodup ∧ minus.Nodup := by decide

set_option maxRecDepth 20000 in
set_option maxHeartbeats 3000000 in
theorem full_mod_grid : modGrid plus = modGrid minus := by decide

/-- Every indicated residue and every moment k<3, not just a few
selected residues. 84 concrete moments are covered. -/
theorem each_residue_moment (q k r : Nat)
    (hq : q ∈ moduli) (hk : k < 3) (hr : r < q) :
    modMoment plus q k r = modMoment minus q k r := by
  have h := full_mod_grid
  unfold modGrid at h
  have hq' := List.map_inj_left.mp h q hq
  have hk' := List.map_inj_left.mp hq' k (List.mem_range.mpr hk)
  exact List.map_inj_left.mp hk' r (List.mem_range.mpr hr)

set_option maxRecDepth 20000 in
set_option maxHeartbeats 3000000 in
theorem target_pair_counts :
    additiveCount plus N=6 ∧ additiveCount minus N=0 := by decide

set_option maxRecDepth 20000 in
set_option maxHeartbeats 3000000 in
theorem differing_midpoint :
    corr plus 36=3 ∧ corr minus 36=3 ∧
    midpoint plus N 36=1584 ∧ midpoint minus N 36=432 := by decide

/-- Correct signed autocorrelation/middle-moment coefficient list for
f=(1,3,2) and N=1, ordered from difference −2 to +2. -/
def f (n : Nat) : Int := [1,3,2][n]?.getD 0
def coeffC (d : Int) : Int :=
  let S := diffPairs [0,1,2] d
  (S.map (fun p => f p.1 * f p.2)).sum
def coeffM (d : Int) : Int :=
  let S := diffPairs [0,1,2] d
  (S.map (fun p => ((p.1 : Int)+(p.2 : Int)-1)*f p.1 * f p.2)).sum

theorem removable_zero_coefficients :
    ([-2,-1,0,1,2] : List Int).map coeffC = [2,9,14,9,2] ∧
    ([-2,-1,0,1,2] : List Int).map coeffM = [2,12,20,12,2] := by decide

end MidpointExample
#print axioms MidpointExample.valid_model
#print axioms MidpointExample.full_mod_grid
#print axioms MidpointExample.each_residue_moment
#print axioms MidpointExample.target_pair_counts
#print axioms MidpointExample.differing_midpoint
#print axioms MidpointExample.removable_zero_coefficients
