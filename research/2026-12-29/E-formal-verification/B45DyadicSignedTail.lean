import Std
import Lean

/-!
B45 signed divisor-integral tail, finite assembly after clearing denominators.

The input per divisor is a signed kernel value u (already multiplied by L),
physical distance z >= 0, and nonnegative weight w. The analytic input is
|u|<=Delta and z|u|<=2 Delta^2, *not* an assertion about the cos integral.
A is the coefficient in the near mass bound, h its additive width.
Integer scaling covers a finite rational instance with common denominators;
real integration and distribution of primes remain separate.
-/
namespace GoldbachEB45

structure Entry where
  weight : Int
  distance : Int
  kernel : Int

def absI (x : Int) : Int := max x (-x)

private theorem absNonneg (x : Int) : 0≤absI x := by unfold absI; omega
private theorem absTriangle (x y : Int) : absI (x+y)≤absI x+absI y := by unfold absI; omega

def sum (xs : List Entry) (f : Entry→Int) : Int :=
  match xs with
  | [] => 0
  | x::xs => f x+sum xs f

def mass (xs : List Entry) : Int := sum xs Entry.weight
def cost (xs : List Entry) : Int := sum xs (fun e=>e.weight*absI e.kernel)
def signed (xs : List Entry) : Int := sum xs (fun e=>e.weight*e.kernel)

def below (xs : List Entry) (s : Int) : List Entry :=
  xs.filter (fun e=>decide (e.distance≤s))

def shell (xs : List Entry) (a b : Int) : List Entry :=
  xs.filter (fun e=>decide (a<e.distance ∧ e.distance≤b))

def above (xs : List Entry) (s : Int) : List Entry :=
  xs.filter (fun e=>decide (s<e.distance))

private theorem sumAppend (xs ys : List Entry) (f : Entry→Int) :
    sum (xs++ys) f=sum xs f+sum ys f := by
  induction xs with
  | nil => simp [sum]
  | cons x xs ih => simp only [List.cons_append,sum,ih]; omega

private theorem filterMember {xs : List Entry} {p : Entry→Bool} {e : Entry}
    (he : e∈xs.filter p) : e∈xs := (List.mem_filter.mp he).1

private theorem belowMember {xs : List Entry} {s : Int} {e : Entry} (he : e∈below xs s) :
    e∈xs ∧ e.distance≤s := by
  have h := List.mem_filter.mp he
  exact ⟨h.1,of_decide_eq_true h.2⟩

private theorem shellMember {xs : List Entry} {a b : Int} {e : Entry} (he : e∈shell xs a b) :
    e∈xs ∧ a<e.distance ∧ e.distance≤b := by
  have h := List.mem_filter.mp he
  exact ⟨h.1,of_decide_eq_true h.2⟩

private theorem aboveMember {xs : List Entry} {s : Int} {e : Entry} (he : e∈above xs s) :
    e∈xs ∧ s<e.distance := by
  have h := List.mem_filter.mp he
  exact ⟨h.1,of_decide_eq_true h.2⟩

private theorem sumFilterLE (xs : List Entry) (p q : Entry→Bool) (f : Entry→Int)
    (h : ∀ e∈xs,0≤f e) (hpq : ∀ e∈xs,p e=true→q e=true) :
    sum (xs.filter p) f≤sum (xs.filter q) f := by
  induction xs with
  | nil => simp [sum]
  | cons e xs ih =>
    have hf := h e (by simp)
    have ht := ih (fun x hx=>h x (List.mem_cons_of_mem e hx))
      (fun x hx=>hpq x (List.mem_cons_of_mem e hx))
    simp only [List.filter_cons]
    by_cases hp : p e=true
    · have hq := hpq e (by simp) hp
      simp only [hp,hq,↓reduceIte,sum]
      omega
    · by_cases hq : q e=true
      · simp [hp,hq,sum]; omega
      · simp [hp,hq]; exact ht

private theorem massShellLE (xs : List Entry) (a b : Int) (h : ∀ e∈xs,0≤e.weight) :
    mass (shell xs a b)≤mass (below xs b) := by
  unfold mass shell below
  apply sumFilterLE xs _ _ _ h
  intro e he hp
  exact decide_eq_true ((of_decide_eq_true hp : a<e.distance ∧ e.distance≤b).2)

private theorem massAboveLE (xs : List Entry) (a : Int) (h : ∀ e∈xs,0≤e.weight) :
    mass (above xs a)≤mass xs := by
  have H := sumFilterLE xs (fun e=>decide (a<e.distance)) (fun _=>true) Entry.weight h (by simp)
  have hf : xs.filter (fun _=>true)=xs := by
    induction xs with
    | nil => rfl
    | cons e xs ih => simp [ih]
  rw [hf] at H
  exact H

private theorem weightedCrossBound (xs : List Entry) (d cap : Int)
    (hw : ∀ e∈xs,0≤e.weight) (hk : ∀ e∈xs,d*absI e.kernel≤cap) :
    d*cost xs≤cap*mass xs := by
  induction xs with
  | nil => simp [cost,mass,sum]
  | cons e xs ih =>
    have ht := ih (fun y hy=>hw y (List.mem_cons_of_mem e hy)) (fun y hy=>hk y (List.mem_cons_of_mem e hy))
    have he := Int.mul_le_mul_of_nonneg_left (hk e (by simp)) (hw e (by simp))
    change d*(e.weight*absI e.kernel+cost xs)≤cap*(e.weight+mass xs)
    rw [Int.mul_add,Int.mul_add]
    have h1 : d*(e.weight*absI e.kernel)=e.weight*(d*absI e.kernel) := by ac_rfl
    have h2 : cap*e.weight=e.weight*cap := by ac_rfl
    rw [h1,h2]; omega

private theorem nearPartition (xs : List Entry) (cut : Int) :
    cost xs=cost (below xs cut)+cost (above xs cut) := by
  induction xs with
  | nil => simp [cost,below,above,sum]
  | cons e xs ih =>
    simp only [below,above,cost,sum,List.filter_cons] at *
    by_cases h : e.distance≤cut
    · have h' : ¬cut<e.distance := by omega
      simp [h,h',sum]; omega
    · have h' : cut<e.distance := by omega
      simp [h,h',sum]; omega

private theorem shellPartition (xs : List Entry) (lo hi : Int) (hle : lo≤hi) :
    cost (below xs hi)=cost (below xs lo)+cost (shell xs lo hi) := by
  induction xs with
  | nil => simp [cost,below,shell,sum]
  | cons e xs ih =>
    simp only [below,shell,cost,sum,List.filter_cons] at *
    by_cases h : e.distance≤lo
    · have h' : e.distance≤hi := by omega
      have h'' : ¬lo<e.distance := by omega
      simp [h,h',h'',sum] at ih ⊢; omega
    · by_cases h' : e.distance≤hi
      · have h'' : lo<e.distance := by omega
        simp [h,h',h'',sum] at ih ⊢; omega
      · simp [h,h',sum] at ih ⊢; omega

/-- Kernel assumptions after denominator clearing. -/
def admissible (xs : List Entry) (Delta : Int) : Prop :=
  ∀ e∈xs, 0≤e.weight ∧ 0≤e.distance ∧ absI e.kernel≤Delta ∧
    e.distance*absI e.kernel≤2*(Delta*Delta)

def massBound (xs : List Entry) (A h cutoff : Int) : Prop :=
  ∀ s, 0≤s → s≤cutoff → mass (below xs s)≤A*(s+h)

private theorem nearMinorant (xs : List Entry) (A h Delta C : Int)
    (hA : 0≤A) (hD : 0<Delta) (hh : h≤Delta) (hC : Delta≤C)
    (hn : admissible xs Delta) (hm : massBound xs A h C) :
    cost (below xs Delta)≤2*A*(Delta*Delta) := by
  have ht := weightedCrossBound (below xs Delta) 1 Delta
    (fun e he=>(hn e (belowMember he).1).1)
    (fun e he=>by rw [Int.one_mul]; exact (hn e (belowMember he).1).2.2.1)
  rw [Int.one_mul] at ht
  have hm1 := hm Delta (by omega) hC
  have hm2 := Int.mul_le_mul_of_nonneg_left hm1 (show 0≤Delta by omega)
  have hm3 := Int.mul_le_mul_of_nonneg_left (show Delta+h≤2*Delta by omega) hA
  have hm4 := Int.mul_le_mul_of_nonneg_left hm3 (show 0≤Delta by omega)
  have he : Delta*(A*(2*Delta))=2*A*(Delta*Delta) := by ac_rfl
  exact Int.le_trans ht (Int.le_trans hm2 (he ▸ hm4))

private theorem shellMinorant (xs : List Entry) (A h Delta C lo hi : Int)
    (hA : 0≤A) (hD : 0<Delta) (hh : h≤Delta) (hl : Delta≤lo) (hu : hi≤2*lo)
    (hle : lo≤hi) (hc : hi≤C) (hn : admissible xs Delta) (hm : massBound xs A h C) :
    cost (shell xs lo hi)≤6*A*(Delta*Delta) := by
  have hw : ∀ e∈xs,0≤e.weight := fun e he=>(hn e he).1
  have H := weightedCrossBound (shell xs lo hi) lo (2*(Delta*Delta))
    (fun e he=>hw e (shellMember he).1)
    (fun e he=>by
      have ht := shellMember he
      have hk := hn e ht.1
      exact Int.le_trans (Int.mul_le_mul_of_nonneg_right (show lo≤e.distance by omega) (absNonneg e.kernel))
        hk.2.2.2)
  have hm1 := Int.le_trans (massShellLE xs lo hi hw) (hm hi (by omega) hc)
  have hm2 := Int.mul_le_mul_of_nonneg_left (show hi+h≤3*lo by omega) hA
  have hm3 := Int.le_trans hm1 hm2
  have hd0 : 0≤Delta := by omega
  have hcap : 0≤2*(Delta*Delta) := Int.mul_nonneg (by decide) (Int.mul_nonneg hd0 hd0)
  have hm4 := Int.mul_le_mul_of_nonneg_left hm3 hcap
  have he : (2*(Delta*Delta))*(A*(3*lo))=lo*(6*A*(Delta*Delta)) := by
    calc
      2*(Delta*Delta)*(A*(3*lo))=(2*3)*(lo*(A*(Delta*Delta))) := by ac_rfl
      _=lo*(6*A*(Delta*Delta)) := by
        change 6*(lo*(A*(Delta*Delta)))=lo*(6*A*(Delta*Delta)); ac_rfl
  rw [he] at hm4
  exact Int.le_of_mul_le_mul_left (Int.le_trans H hm4) (by omega)

private theorem farMinorant (xs : List Entry) (A L Delta C : Int)
    (hL : 0<L) (hD : 0<Delta) (hc : 4*C=L)
    (hn : admissible xs Delta) (hm : mass xs≤A*L) :
    cost (above xs C)≤8*A*(Delta*Delta) := by
  have hw : ∀ e∈xs,0≤e.weight := fun e he=>(hn e he).1
  have H := weightedCrossBound (above xs C) L (8*(Delta*Delta))
    (fun e he=>hw e (aboveMember he).1)
    (fun e he=>by
      have ht := aboveMember he
      have hk := (hn e ht.1).2.2.2
      have h1 := Int.mul_le_mul_of_nonneg_right (show L≤4*e.distance by omega) (absNonneg e.kernel)
      have h2 := Int.mul_le_mul_of_nonneg_left hk (show (0:Int)≤4 by decide)
      rw [Int.mul_assoc] at h1
      have he : 4*(2*(Delta*Delta))=8*(Delta*Delta) := by
        rw [←Int.mul_assoc]; rfl
      rw [he] at h2
      exact Int.le_trans h1 h2)
  have hm1 := Int.le_trans (massAboveLE xs C hw) hm
  have hd0 : 0≤Delta := by omega
  have hcap : 0≤8*(Delta*Delta) := Int.mul_nonneg (by decide) (Int.mul_nonneg hd0 hd0)
  have hm2 := Int.mul_le_mul_of_nonneg_left hm1 hcap
  have he : 8*(Delta*Delta)*(A*L)=L*(8*A*(Delta*Delta)) := by ac_rfl
  rw [he] at hm2
  exact Int.le_of_mul_le_mul_left (Int.le_trans H hm2) hL

/-- A finite sequence of dyadic (possibly truncated) cuts reaching cutoff. -/
def CutChain (C : Int) : Int→List Int→Prop
  | lo, [] => lo=C
  | lo, hi::rest => lo≤hi ∧ hi≤2*lo ∧ hi≤C ∧ CutChain C hi rest

private theorem chainBudget (xs : List Entry) (A h Delta C lo : Int) (cuts : List Int)
    (hA : 0≤A) (hD : 0<Delta) (hh : h≤Delta) (hl : Delta≤lo)
    (hc : CutChain C lo cuts)
    (hn : admissible xs Delta) (hm : massBound xs A h C) :
    cost (below xs C)≤cost (below xs lo)+(cuts.length:Int)*(6*A*(Delta*Delta)) := by
  induction cuts generalizing lo with
  | nil => have he : lo=C := hc; simp [he]
  | cons hi cuts ih =>
    obtain ⟨hlo,hhi,hC,ht⟩ := hc
    have hb := ih hi (by omega) ht
    have hs := shellMinorant xs A h Delta C lo hi hA hD hh hl hhi hlo hC hn hm
    have he := shellPartition xs lo hi hlo
    simp only [List.length_cons,Int.natCast_succ,Int.add_mul,Int.one_mul]
    omega

/-- An arbitrary finite dyadic decomposition assembles B45's exact constants.
The proof gives the stronger sum of absolute *per-divisor* terms, before the
signed divisor sums are regrouped. -/
theorem signedTailAssembly (xs : List Entry) (A h Delta L C : Int) (cuts : List Int)
    (hA : 0≤A) (hD : 0<Delta) (hh : h≤Delta) (hDC : Delta≤C) (hc : 4*C=L)
    (hchain : CutChain C Delta cuts)
    (hn : admissible xs Delta) (hm : massBound xs A h C) (hfar : mass xs≤A*L) :
    cost xs≤(10+6*(cuts.length:Int))*A*(Delta*Delta) := by
  have hL : 0<L := by omega
  have h1 := nearMinorant xs A h Delta C hA hD hh hDC hn hm
  have h2 := chainBudget xs A h Delta C Delta cuts hA hD hh (by omega) hchain hn hm
  have h3 := farMinorant xs A L Delta C hL hD hc hn hfar
  have h4 := nearPartition xs C
  have he : (10+6*(cuts.length:Int))*A*(Delta*Delta) =
      2*A*(Delta*Delta)+(cuts.length:Int)*(6*A*(Delta*Delta))+8*A*(Delta*Delta) := by
    rw [Int.add_mul,Int.add_mul]
    have h1 : 10*A*(Delta*Delta)=2*A*(Delta*Delta)+8*A*(Delta*Delta) := by
      calc
        10*A*(Delta*Delta)=(2+8)*A*(Delta*Delta) := rfl
        _=_ := by rw [Int.add_mul,Int.add_mul]
    have h2 : 6*(cuts.length:Int)*A*(Delta*Delta)=(cuts.length:Int)*(6*A*(Delta*Delta)) := by ac_rfl
    rw [h1,h2]; omega
  rw [he]; omega

def dyadicCuts (C lo : Int) : Nat→List Int
  | 0 => []
  | k+1 => let hi:=min C (2*lo); hi::dyadicCuts C hi k

private theorem dyadicLength (C lo : Int) (k : Nat) :
    (dyadicCuts C lo k).length=k := by
  induction k generalizing lo with
  | zero => rfl
  | succ k ih => simp [dyadicCuts,ih]

private theorem powTwoGEOne (k : Nat) : (1:Int)≤2^k := by
  induction k with
  | zero => decide
  | succ k ih => rw [Int.pow_succ]; omega

/-- A supplied exponent k with 2^k Delta>=C certifies *constructively* that
k dyadic cuts suffice, including a last truncated cut. -/
theorem dyadicCoverage (C lo : Int) (k : Nat) (hlo : 0<lo) (hc : lo≤C)
    (hpow : C≤2^k*lo) : CutChain C lo (dyadicCuts C lo k) := by
  induction k generalizing lo with
  | zero =>
    simp [dyadicCuts,CutChain] at *
    omega
  | succ k ih =>
    let hi := min C (2*lo)
    change lo≤hi ∧ hi≤2*lo ∧ hi≤C ∧ CutChain C hi (dyadicCuts C hi k)
    have h1 : lo≤hi := by dsimp [hi]; omega
    have h2 : hi≤2*lo := by dsimp [hi]; omega
    have h3 : hi≤C := by dsimp [hi]; omega
    refine ⟨h1,h2,h3,ih hi (by omega) h3 ?_⟩
    by_cases h : C≤2*lo
    · have he : hi=C := by dsimp [hi]; omega
      rw [he]
      have hh := Int.mul_le_mul_of_nonneg_right (powTwoGEOne k) (show 0≤C by omega)
      simpa using hh
    · have he : hi=2*lo := by dsimp [hi]; omega
      rw [he]
      rw [Int.pow_succ] at hpow
      have hh : 2^k*2*lo=2^k*(2*lo) := by ac_rfl
      rw [hh] at hpow
      exact hpow

/-- End-to-end finite bound with a dyadic exponent certificate, not a list
of manually supplied shells. -/
theorem concreteDyadicTail (xs : List Entry) (A h Delta L C : Int) (k : Nat)
    (hA : 0≤A) (hD : 0<Delta) (hh : h≤Delta) (hDC : Delta≤C) (hc : 4*C=L)
    (hpow : C≤2^k*Delta)
    (hn : admissible xs Delta) (hm : massBound xs A h C) (hfar : mass xs≤A*L) :
    cost xs≤(10+6*(k:Int))*A*(Delta*Delta) := by
  have H := signedTailAssembly xs A h Delta L C (dyadicCuts C Delta k) hA hD hh hDC hc
    (dyadicCoverage C Delta k hD hDC hpow) hn hm hfar
  rw [dyadicLength] at H
  exact H


private theorem absWeight (w x : Int) (hw : 0≤w) : absI (w*x)=w*absI x := by
  unfold absI
  by_cases hx : 0≤x
  · have hp := Int.mul_nonneg hw hx
    rw [Int.max_eq_left (by omega),Int.max_eq_left (by omega)]
  · have hn : x≤0 := by omega
    have hprod := Int.mul_le_mul_of_nonneg_left hn hw
    rw [Int.mul_zero] at hprod
    rw [Int.max_eq_right (by omega),Int.max_eq_right (by omega),Int.mul_neg]

private theorem signedAbsLE (xs : List Entry) (hw : ∀ e∈xs,0≤e.weight) :
    absI (signed xs)≤cost xs := by
  induction xs with
  | nil => simp [signed,cost,sum,absI]
  | cons e xs ih =>
    have h1 := absTriangle (e.weight*e.kernel) (signed xs)
    have h2 := ih (fun y hy=>hw y (List.mem_cons_of_mem e hy))
    rw [absWeight e.weight e.kernel (hw e (by simp))] at h1
    change absI (e.weight*e.kernel+signed xs)≤e.weight*absI e.kernel+cost xs
    omega

def flattenPackets : List (List Entry)→List Entry
  | [] => []
  | xs::ps => xs++flattenPackets ps

/-- This sum retains the absolute value only after collecting all signed
divisor contributions of a packet (e.g. the same physical P). -/
def packetAbsolute : List (List Entry)→Int
  | [] => 0
  | xs::ps => absI (signed xs)+packetAbsolute ps

private theorem packetAbsLE (ps : List (List Entry))
    (hw : ∀ e∈flattenPackets ps,0≤e.weight) :
    packetAbsolute ps≤cost (flattenPackets ps) := by
  induction ps with
  | nil => simp [packetAbsolute,flattenPackets,cost,sum]
  | cons p ps ih =>
    have h1 := signedAbsLE p (fun e he=>hw e (List.mem_append_left _ he))
    have h2 := ih (fun e he=>hw e (List.mem_append_right p he))
    simp only [flattenPackets,packetAbsolute]
    unfold cost at *
    rw [sumAppend]
    omega

/-- B45 strongest finite packet-level formulation: sum_P |signed divisor
tail for P|, not only the absolute value of the sum over P. -/
theorem packetDyadicTail (ps : List (List Entry)) (A h Delta L C : Int) (k : Nat)
    (hA : 0≤A) (hD : 0<Delta) (hh : h≤Delta) (hDC : Delta≤C) (hc : 4*C=L)
    (hpow : C≤2^k*Delta)
    (hn : admissible (flattenPackets ps) Delta)
    (hm : massBound (flattenPackets ps) A h C) (hfar : mass (flattenPackets ps)≤A*L) :
    packetAbsolute ps≤(10+6*(k:Int))*A*(Delta*Delta) :=
  Int.le_trans (packetAbsLE ps (fun e he=>(hn e he).1))
    (concreteDyadicTail (flattenPackets ps) A h Delta L C k hA hD hh hDC hc hpow hn hm hfar)

private def scaleEntry (q : Int) (e : Entry) : Entry :=
  ⟨q*e.weight,e.distance,e.kernel⟩

private theorem massScale (xs : List Entry) (q : Int) :
    mass (xs.map (scaleEntry q))=q*mass xs := by
  induction xs with
  | nil => simp [mass,sum]
  | cons e xs ih =>
    change q*e.weight+mass (xs.map (scaleEntry q)) = q*(e.weight+mass xs)
    rw [ih,Int.mul_add]

private theorem costScale (xs : List Entry) (q : Int) :
    cost (xs.map (scaleEntry q))=q*cost xs := by
  induction xs with
  | nil => simp [cost,sum]
  | cons e xs ih =>
    change (q*e.weight)*absI e.kernel+cost (xs.map (scaleEntry q)) =
       q*(e.weight*absI e.kernel+cost xs)
    rw [ih,Int.mul_add,Int.mul_assoc]

private theorem belowScale (xs : List Entry) (q s : Int) :
    below (xs.map (scaleEntry q)) s=(below xs s).map (scaleEntry q) := by
  unfold below
  rw [List.filter_map]
  rfl

/-- Explicit rational coefficient version: A/q, q>0, in the local and
total mass assumptions. All other data may be rational after clearing
common denominators for distance, kernel, and weights. No division by a
possibly zero factor occurs. -/
theorem rationalCoefficientTail (xs : List Entry) (A q h Delta L C : Int) (k : Nat)
    (hq : 0<q) (hA : 0≤A) (hD : 0<Delta) (hh : h≤Delta) (hDC : Delta≤C)
    (hc : 4*C=L) (hpow : C≤2^k*Delta) (hn : admissible xs Delta)
    (hm : ∀ s,0≤s→s≤C→q*mass (below xs s)≤A*(s+h))
    (hfar : q*mass xs≤A*L) :
    q*cost xs≤(10+6*(k:Int))*A*(Delta*Delta) := by
  let ys := xs.map (scaleEntry q)
  have hn' : admissible ys Delta := by
    intro e he
    obtain ⟨x,hx,rfl⟩ := List.mem_map.mp he
    have h := hn x hx
    exact ⟨Int.mul_nonneg (by omega) h.1,h.2⟩
  have hm' : massBound ys A h C := by
    intro s hs hsc
    change mass (below (xs.map (scaleEntry q)) s)≤A*(s+h)
    rw [belowScale,massScale]
    exact hm s hs hsc
  have hf' : mass ys≤A*L := by
    dsimp [ys]
    rw [massScale]
    exact hfar
  have H := concreteDyadicTail ys A h Delta L C k hA hD hh hDC hc hpow hn' hm' hf'
  dsimp [ys] at H
  rw [costScale] at H
  exact H

/-- Exact cutoff margin with delta=249/1001 and b=77/100:
2-2delta-2b = -3754/100100 < -3/100, and delta > 23/100. -/
theorem b45ExponentCertificate :
    (249:Int)*100>23*1001 ∧
    2*100*1001-2*249*100-2*77*1001= -3754 ∧
    (-3754:Int)*100 < (-3)*100*1001 := by decide

end GoldbachEB45
