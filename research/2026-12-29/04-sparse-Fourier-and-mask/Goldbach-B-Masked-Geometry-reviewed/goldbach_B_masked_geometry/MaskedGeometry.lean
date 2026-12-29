import Std
namespace MaskedGeometry

inductive Orbit where
  | pair (a b : Bool)
  | center (a : Bool)

-- true means that endpoint is composite.
def bad : Orbit → Nat
  | .pair a b => a.toNat + b.toNat
  | .center a => a.toNat
def size : Orbit → Nat
  | .pair _ _ => 2
  | .center _ => 1
def good : Orbit → Nat
  | .pair a b => (!a && !b).toNat
  | .center a => (!a).toNat
def primeOriented : Orbit → Nat
  | .pair a b => 2 * (!a && !b).toNat
  | .center a => (!a).toNat
def bothComposite : Orbit → Nat
  | .pair a b => 2 * (a && b).toNat
  | .center a => a.toNat

theorem orbit_bound (o : Orbit) : 1 ≤ bad o + good o := by
  cases o with
  | pair a b => cases a <;> cases b <;> decide
  | center a => cases a <;> decide

theorem oriented_identity (o : Orbit) :
    primeOriented o + 2 * bad o = size o + bothComposite o := by
  cases o with
  | pair a b => cases a <;> cases b <;> decide
  | center a => cases a <;> decide

def counts (l : List Orbit) (f : Orbit → Nat) : Nat :=
  match l with
  | [] => 0
  | a :: t => f a + counts t f

theorem total_bound (l : List Orbit) :
    l.length ≤ counts l bad + counts l good := by
  induction l with
  | nil => simp [counts]
  | cons a t ih =>
    simp only [List.length_cons, counts]
    have h := orbit_bound a
    omega

theorem geometric_certificate (l : List Orbit)
    (h : counts l bad < l.length) : 0 < counts l good := by
  have hh := total_bound l
  omega

theorem total_oriented_identity (l : List Orbit) :
    counts l primeOriented + 2 * counts l bad =
      counts l size + counts l bothComposite := by
  induction l with
  | nil => simp [counts]
  | cons a t ih =>
    simp only [counts]
    have h := oriented_identity a
    omega

-- Additive logs are abstract integer quantities here.  Anchor calibration
-- cancels the true factor weights in a composite divisor row.
theorem distinct_anchors (gp gq gn lp lq : Int)
    (hp : gp = lp) (hq : gq = lq) :
    gp + gq + gn - (lp + lq) = gn := by omega
theorem square_anchor (gp gn lp : Int) (hp : gp = lp) :
    (gp + gn - 2 * lp) + lp = gn := by omega

#print axioms orbit_bound
#print axioms oriented_identity
#print axioms total_bound
#print axioms geometric_certificate
#print axioms total_oriented_identity
#print axioms distinct_anchors
#print axioms square_anchor
end MaskedGeometry

