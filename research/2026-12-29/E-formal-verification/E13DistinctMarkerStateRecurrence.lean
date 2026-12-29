import Std
import Lean
set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

namespace E13MarkedRecurrence

/- Arbitrary finite indexed log multiset plus two marker weights per slot.
   Neither the coordinates nor the marker weights need be distinct.
   The mixed moment explicitly counts only ordered DIFFERENT slots. -/
structure Coord where
  ell : Int
  r : Int
  q : Int

structure Quad where
  f : Int
  r : Int
  q : Int
  rq : Int

def zeroQ : Quad := ⟨0,0,0,0⟩
def addQ (v w : Quad) : Quad := ⟨v.f+w.f,v.r+w.r,v.q+w.q,v.rq+w.rq⟩
def negQ (v : Quad) : Quad := ⟨-v.f,-v.r,-v.q,-v.rq⟩
def subQ (v w : Quad) : Quad := ⟨v.f-w.f,v.r-w.r,v.q-w.q,v.rq-w.rq⟩
def scaleQ (c : Int) (v : Quad) : Quad := ⟨c*v.f,c*v.r,c*v.q,c*v.rq⟩

private theorem add_neg_eq_sub (v w : Quad) : addQ v (negQ w)=subQ v w := by
  cases v; cases w; simp [addQ,negQ,subQ,Int.sub_eq_add_neg]

private theorem neg_add (v w : Quad) : negQ (addQ v w)=addQ (negQ v) (negQ w) := by
  cases v; cases w; simp [negQ,addQ,Int.neg_add]

private theorem neg_scale (c : Int) (v : Quad) : scaleQ (-c) v=negQ (scaleQ c v) := by
  cases v; simp [scaleQ,negQ,Int.neg_mul]

/-- Appending one selected marked slot changes the distinct cross
    moment by r_a*Q + q_a*R, WITHOUT an r_a*q_a self term. -/
def mix (a : Coord) (v : Quad) : Quad :=
  ⟨v.f,v.r+a.r*v.f,v.q+a.q*v.f,v.rq+a.r*v.q+a.q*v.r⟩

private theorem mix_zero (a : Coord) : mix a zeroQ=zeroQ := by
  simp [mix,zeroQ]

private theorem mix_add (a : Coord) (v w : Quad) :
    mix a (addQ v w)=addQ (mix a v) (mix a w) := by
  cases v; cases w; simp [mix,addQ,Int.mul_add,Quad.mk.injEq]; omega

private theorem mix_sub (a : Coord) (v w : Quad) :
    mix a (subQ v w)=subQ (mix a v) (mix a w) := by
  cases v; cases w; simp [mix,subQ,Int.mul_sub,Quad.mk.injEq]; omega

private theorem mix_scale (a : Coord) (c : Int) (v : Quad) :
    mix a (scaleQ c v)=scaleQ c (mix a v) := by
  cases v
  simp only [mix,scaleQ,Quad.mk.injEq,Int.mul_add]
  simp [Int.mul_comm,Int.mul_left_comm,Int.mul_assoc] <;> omega

private theorem mix_commute (a b : Coord) (v : Quad) :
    mix a (mix b v)=mix b (mix a v) := by
  cases v
  simp only [mix,Quad.mk.injEq,Int.mul_add]
  simp [Int.mul_assoc,Int.mul_comm,Int.mul_left_comm] <;> omega

private theorem alternating_square (v w x y : Quad) :
    subQ (subQ v w) (subQ x y)=subQ (subQ v x) (subQ w y) := by
  cases v; cases w; cases x; cases y
  simp only [subQ,Quad.mk.injEq]
  omega

def State := Int → Quad

def initial (f : Int → Int) : State := fun t => ⟨f t,0,0,0⟩

def advance (a : Coord) (s : State) : State := fun t =>
  subQ (s t) (mix a (s (t-a.ell)))

/-- Four-state recurrence, simultaneously retaining ordinary, R-marked,
    Q-marked and distinct jointly-marked signed subset evaluations. -/
theorem distinct_joint_update (a : Coord) (s : State) (t : Int) :
    let v := s t; let w := s (t-a.ell);
    advance a s t =
      ⟨v.f-w.f, v.r-w.r-a.r*w.f, v.q-w.q-a.q*w.f,
        v.rq-w.rq-a.r*w.q-a.q*w.r⟩ := by
  simp [advance,mix,subQ,Quad.mk.injEq] <;> omega

/-- Two arbitrary marker updates commute as WHOLE STATE OPERATORS,
    not merely ordinary ramp values at a single threshold. -/
theorem two_marked_advances_commute (a b : Coord) (s : State) :
    advance a (advance b s)=advance b (advance a s) := by
  funext t
  simp only [advance,mix_sub]
  rw [show t-a.ell-b.ell=t-b.ell-a.ell by omega, mix_commute a b]
  exact alternating_square _ _ _ _

def run (xs : List Coord) (s : State) : State :=
  match xs with
  | [] => s
  | a::as => advance a (run as s)

/-- Any two lists of marked slots concatenate by composing their
    entire state updates (finite arbitrary order, no fixed rank). -/
theorem append_marked_states (xs ys : List Coord) (s : State) :
    run (xs++ys) s=run xs (run ys s) := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp [run,ih]

theorem advance_through_list (a : Coord) (xs : List Coord) (s : State) :
    advance a (run xs s)=run xs (advance a s) := by
  induction xs with
  | nil => rfl
  | cons b xs ih =>
    simp only [run]
    rw [two_marked_advances_commute a b, ih]

/-- Processing factors online by a forward fold yields precisely the
    same complete state as the backward recursive definition. -/
theorem online_fold_exact (xs : List Coord) (s : State) :
    xs.foldl (fun v a => advance a v) s=run xs s := by
  induction xs generalizing s with
  | nil => rfl
  | cons a xs ih =>
    simp only [List.foldl_cons,run]
    rw [ih,advance_through_list]

/-- Arbitrary permutation of the entire factor list preserves ALL
    four states. Repeated coordinate values remain separately indexed. -/
theorem marked_state_permutation (xs ys : List Coord) (hp : xs.Perm ys) (s : State) :
    run xs s=run ys s := by
  induction hp with
  | nil => rfl
  | cons a _ ih => exact congrArg (advance a) ih
  | swap a b xs => exact two_marked_advances_commute b a (run xs s)
  | trans _ _ h1 h2 => exact h1.trans h2

private def isum {α : Type} (xs : List α) (f : α→Int) : Int :=
  (xs.map f).sum

private theorem isum_append {α : Type} (xs ys : List α) (f : α→Int) :
    isum (xs++ys) f=isum xs f+isum ys f := by
  induction xs with
  | nil => simp [isum]
  | cons a xs ih =>
    change f a+isum (xs++ys) f=(f a+isum xs f)+isum ys f
    rw [ih]; omega

private theorem isum_map {α β : Type} (xs : List α) (f : α→β) (g : β→Int) :
    isum (xs.map f) g=isum xs (fun a => g (f a)) := by
  simp [isum,List.map_map,Function.comp_def]

private theorem isum_left_scale {α : Type} (xs : List α) (f : α→Int) (c : Int) :
    isum xs (fun a => c*f a)=c*isum xs f := by
  induction xs with
  | nil => simp [isum]
  | cons a xs ih =>
    change c*f a+isum xs (fun a => c*f a)=c*(f a+isum xs f)
    rw [ih,Int.mul_add]

/-- Explicit list of ordered DISTINCT indexed pairs, containing both
    orderings of each positional pair even when the values coincide. -/
def distinctPairs : List Coord → List (Coord×Coord)
  | [] => []
  | a::as => as.map (fun b => (a,b)) ++ as.map (fun b => (b,a)) ++ distinctPairs as

def markerR (xs : List Coord) : Int := isum xs Coord.r
def markerQ (xs : List Coord) : Int := isum xs Coord.q
def markerRQ (xs : List Coord) : Int :=
  isum (distinctPairs xs) (fun p => p.1.r*p.2.q)

theorem distinct_pair_count (xs : List Coord) :
    (distinctPairs xs).length = xs.length*(xs.length-1) := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    simp only [distinctPairs,List.length_cons,List.length_append,List.length_map]
    rw [ih]
    cases h : xs.length with
    | zero => simp
    | succ n =>
      simp only [Nat.add_sub_cancel,Nat.add_mul,Nat.mul_add,Nat.one_mul,Nat.mul_one]
      omega

/-- Exact weighted cross moment of the explicit distinct-pair list. -/
theorem distinct_pair_weight (a : Coord) (xs : List Coord) :
    markerRQ (a::xs)=markerRQ xs+a.r*markerQ xs+a.q*markerR xs := by
  unfold markerRQ markerQ markerR
  simp only [distinctPairs,isum_append,isum_map]
  rw [isum_left_scale xs Coord.q a.r]
  have h : (fun x : Coord => x.r*a.q)=(fun x : Coord => a.q*x.r) := by
    funext x; exact Int.mul_comm _ _
  rw [h,isum_left_scale xs Coord.r a.q]
  omega

def features (xs : List Coord) : Quad :=
  ⟨1,markerR xs,markerQ xs,markerRQ xs⟩

private theorem features_cons (a : Coord) (xs : List Coord) :
    features (a::xs)=mix a (features xs) := by
  simp only [features,mix,distinct_pair_weight,Int.mul_one,Quad.mk.injEq]
  have hr : markerR (a::xs)=a.r+markerR xs := rfl
  have hq : markerQ (a::xs)=a.q+markerQ xs := rfl
  rw [hr,hq]
  simp [Int.add_comm]

structure Choice where
  offset : Int
  sign : Int
  picked : List Coord

def selectSlot (a : Coord) (c : Choice) : Choice :=
  ⟨c.offset+a.ell,-c.sign,a::c.picked⟩

def choices : List Coord → List Choice
  | [] => [⟨0,1,[]⟩]
  | a::as => choices as ++ (choices as).map (selectSlot a)

def evalChoice (f : Int→Int) (t : Int) (c : Choice) : Quad :=
  scaleQ (c.sign*f (t-c.offset)) (features c.picked)

def sumChoices (f : Int→Int) (t : Int) : List Choice → Quad
  | [] => zeroQ
  | c::cs => addQ (evalChoice f t c) (sumChoices f t cs)

private theorem add_assoc (x y z : Quad) :
    addQ (addQ x y) z=addQ x (addQ y z) := by
  cases x; cases y; cases z; simp [addQ,Int.add_assoc]

private theorem zero_add (x : Quad) : addQ zeroQ x=x := by cases x; simp [zeroQ,addQ]

private theorem sum_append (f : Int→Int) (t : Int) (xs ys : List Choice) :
    sumChoices f t (xs++ys)=addQ (sumChoices f t xs) (sumChoices f t ys) := by
  induction xs with
  | nil => simp [sumChoices,zero_add]
  | cons x xs ih => simp only [List.cons_append,sumChoices,ih,add_assoc]

private theorem eval_include (a : Coord) (f : Int→Int) (t : Int) (c : Choice) :
    evalChoice f t (selectSlot a c)=negQ (mix a (evalChoice f (t-a.ell) c)) := by
  unfold evalChoice selectSlot
  simp only [features_cons,Int.neg_mul]
  rw [show t-(c.offset+a.ell)=t-a.ell-c.offset by omega]
  rw [mix_scale,neg_scale]

private theorem sum_include (a : Coord) (f : Int→Int) (t : Int) (xs : List Choice) :
    sumChoices f t (xs.map (selectSlot a))=
      negQ (mix a (sumChoices f (t-a.ell) xs)) := by
  induction xs with
  | nil => simp [sumChoices,mix,negQ,zeroQ]
  | cons c xs ih =>
    simp only [List.map_cons,sumChoices,ih,eval_include,mix_add,neg_add]

/-- Main theorem: the four-state recurrence exactly evaluates the
    indexed Boolean subset sum of an ARBITRARY kernel, including its
    two marker weights and explicit distinct-pair cross moment. -/
theorem marked_recurrence_exact (xs : List Coord) (f : Int→Int) (t : Int) :
    run xs (initial f) t=sumChoices f t (choices xs) := by
  induction xs generalizing t with
  | nil =>
    simp [run,initial,choices,sumChoices,evalChoice,features,markerR,markerQ,
      markerRQ,distinctPairs,isum,scaleQ,addQ,zeroQ]
  | cons a xs ih =>
    simp only [run,advance,choices,sum_append,sum_include,ih,add_neg_eq_sub]

/-- One selected physical slot cannot become two distinct marked
    factors, even when both of its marker weights are nonzero. -/
theorem singleton_cross_zero (a : Coord) (f : Int→Int) (t : Int) :
    (run [a] (initial f) t).rq=0 := by
  simp [run,initial,advance,mix,subQ]

end E13MarkedRecurrence
