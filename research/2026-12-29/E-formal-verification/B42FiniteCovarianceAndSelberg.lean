import Std
import Lean

/-!
B42 finite Gram algebra: integer endpoint version of the min kernel and
the equal-width interval overlap kernel. The analytic covariance of the
actual von Mangoldt weights and the asymptotic estimates are not asserted.
-/
namespace GoldbachEB42

def increments (base : Int) : List Int → List Int
  | [] => []
  | t::ts => (t-base)::increments t ts

def timeAt (base : Int) : List Int → Nat → Int
  | [], _ => base
  | _::_, 0 => base
  | t::ts, i+1 => timeAt t ts i

def prefixSum : List Int → Nat → Int
  | [], _ => 0
  | _::_, 0 => 0
  | d::ds, i+1 => d+prefixSum ds i

def nonnegative (xs : List Int) : Prop := ∀ x ∈ xs, 0≤x

def gapAt : List Int → Nat → Int
  | [], _ => 0
  | d::_, 0 => d
  | _::ds, i+1 => gapAt ds i

/-- Indicator common-prefix sum: each gap contributes iff both endpoints
have reached its right endpoint. -/
def prefixCov : List Int → Nat → Nat → Int
  | [], _, _ => 0
  | _::_, 0, _ => 0
  | _::_, _, 0 => 0
  | d::ds, i+1, j+1 => d+prefixCov ds i j

/-- Ordered breakpoints give nonnegative increments. -/
theorem incrementsNonnegative (base : Int) (ts : List Int)
    (hs : (base::ts).Pairwise (· ≤ ·)) : nonnegative (increments base ts) := by
  induction ts generalizing base with
  | nil => simp [nonnegative,increments]
  | cons t ts ih =>
    have hs' := List.pairwise_cons.mp hs
    have h := hs'.1 t (by simp)
    have htail := ih t hs'.2
    intro x hx
    rw [increments] at hx
    rcases List.mem_cons.mp hx with rfl | hx
    · omega
    · exact htail x hx

/-- Exact telescoping of any prefix; at i beyond the last breakpoint the
endpoint is saturated, rather than assuming an out-of-range index exists. -/
theorem prefixTelescoping (base : Int) (ts : List Int) (i : Nat) :
    prefixSum (increments base ts) i = timeAt base ts i-base := by
  induction ts generalizing base i with
  | nil => simp [increments,prefixSum,timeAt]
  | cons t ts ih =>
    cases i with
    | zero => simp [increments,prefixSum,timeAt]
    | succ i => simp only [increments,prefixSum,timeAt,ih]; omega

theorem prefixNonnegative (ds : List Int) (h : nonnegative ds) (i : Nat) :
    0 ≤ prefixSum ds i := by
  induction ds generalizing i with
  | nil => simp [prefixSum]
  | cons d ds ih =>
    cases i with
    | zero => simp [prefixSum]
    | succ i =>
      have hd := h d (by simp)
      have ht := ih (fun x hx => h x (List.mem_cons_of_mem d hx)) i
      simp only [prefixSum]; omega

theorem prefixMonotone (ds : List Int) (h : nonnegative ds) (i j : Nat) (hij : i≤j) :
    prefixSum ds i ≤ prefixSum ds j := by
  induction ds generalizing i j with
  | nil => simp [prefixSum]
  | cons d ds ih =>
    cases i with
    | zero => simp only [prefixSum]; exact prefixNonnegative (d::ds) h j
    | succ i => cases j with
      | zero => omega
      | succ j =>
        have ht := ih (fun x hx => h x (List.mem_cons_of_mem d hx)) i j (by omega)
        simp only [prefixSum]; omega

theorem prefixZero (ds : List Int) : prefixSum ds 0=0 := by
  cases ds <;> rfl

theorem covZeroLeft (ds : List Int) (i : Nat) : prefixCov ds 0 i=0 := by
  cases ds <;> cases i <;> rfl

theorem covZeroRight (ds : List Int) (i : Nat) : prefixCov ds i 0=0 := by
  cases ds <;> cases i <;> rfl

theorem commonPrefix (ds : List Int) (i j : Nat) :
    prefixCov ds i j = prefixSum ds (min i j) := by
  induction ds generalizing i j with
  | nil => simp [prefixCov,prefixSum]
  | cons d ds ih =>
    cases i with
    | zero => simp [covZeroLeft,prefixZero]
    | succ i =>
      cases j with
      | zero => simp [covZeroRight,prefixZero]
      | succ j =>
        have h : min (i+1) (j+1)=min i j+1 := by omega
        rw [h]
        simp only [prefixCov,prefixSum,ih]

/-- The exact finite min covariance formula on ordered nonnegative
interval lengths. No stochastic assumption enters. -/
theorem minCovariance (ds : List Int) (h : nonnegative ds) (i j : Nat) :
    prefixCov ds i j = min (prefixSum ds i) (prefixSum ds j) := by
  rw [commonPrefix]
  by_cases hij : i≤j
  · rw [Nat.min_eq_left hij, Int.min_eq_left (prefixMonotone ds h i j hij)]
  · have hj : j≤i := by omega
    rw [Nat.min_eq_right hj, Int.min_eq_right (prefixMonotone ds h j i hj)]

theorem breakpointMinCovariance (ts : List Int) (h : ((0:Int)::ts).Pairwise (· ≤ ·))
    (i j : Nat) :
    prefixCov (increments 0 ts) i j = min (timeAt 0 ts i) (timeAt 0 ts j) := by
  rw [minCovariance _ (incrementsNonnegative 0 ts h),prefixTelescoping,prefixTelescoping]
  simp

/-- Double first differences of the common-prefix kernel are exactly
diagonal, with the corresponding gap on the diagonal. -/
theorem incrementDiagonal (ds : List Int) (i j : Nat) :
    prefixCov ds (i+1) (j+1)-prefixCov ds i (j+1)-
      prefixCov ds (i+1) j+prefixCov ds i j =
      if i=j then gapAt ds i else 0 := by
  induction ds generalizing i j with
  | nil =>
    simp [prefixCov,gapAt,covZeroLeft,covZeroRight]
  | cons d ds ih =>
    cases i with
    | zero => cases j with
      | zero => simp [prefixCov,gapAt,covZeroLeft,covZeroRight]
      | succ j => simp [prefixCov,gapAt,covZeroLeft,covZeroRight]
    | succ i => cases j with
      | zero => simp [prefixCov,gapAt,covZeroLeft,covZeroRight]
      | succ j =>
        simp only [prefixCov,gapAt,Nat.succ.injEq,Nat.succ_eq_add_one] at *
        have h := ih i j
        omega

theorem gapTelescoping (ds : List Int) (i : Nat) :
    prefixSum ds (i+1)-prefixSum ds i = gapAt ds i := by
  induction ds generalizing i with
  | nil => simp [prefixSum,gapAt,prefixZero]
  | cons d ds ih =>
    cases i with
    | zero => simp [prefixSum,gapAt,prefixZero]
    | succ i =>
      simp only [prefixSum,gapAt]
      have h := ih i
      omega

/-- The length on the diagonal is the actual next endpoint minus the
previous endpoint; off-diagonal increments vanish. -/
theorem breakpointIncrementOrthogonality (ts : List Int)
    (h : ((0:Int)::ts).Pairwise (· ≤ ·)) (i j : Nat) :
    min (timeAt 0 ts (i+1)) (timeAt 0 ts (j+1))-
    min (timeAt 0 ts i) (timeAt 0 ts (j+1))-
    min (timeAt 0 ts (i+1)) (timeAt 0 ts j)+
    min (timeAt 0 ts i) (timeAt 0 ts j) =
    if i=j then timeAt 0 ts (i+1)-timeAt 0 ts i else 0 := by
  simp only [←breakpointMinCovariance ts h, incrementDiagonal]
  rw [←gapTelescoping,prefixTelescoping,prefixTelescoping]
  simp

/-- Integer length of overlap of two left-open/right-closed intervals. -/
def overlap (a b c d : Int) : Int := max 0 (min b d-max a c)

def triangle (w t s : Int) : Int := max 0 (w-max (t-s) (s-t))

/-- Equal widths give the marker triangular kernel, including all seams. -/
theorem triangleOverlap (w t s : Int) :
    triangle w t s=overlap (t-w) t (s-w) s := by
  unfold triangle overlap
  omega

theorem triangleDiagonal (w t : Int) (hw : 0≤w) : triangle w t t=w := by
  unfold triangle; omega

theorem triangleDisjoint (w t s : Int) (hd : w≤max (t-s) (s-t)) :
    triangle w t s=0 := by
  unfold triangle; omega

/-! General finite Gram machinery. All scalars are integers. -/

def isum {α : Type} : List α → (α → Int) → Int
  | [], _ => 0
  | x::xs, f => f x + isum xs f

theorem isumAdd {α : Type} (xs : List α) (f g : α→Int) :
    isum xs (fun x => f x+g x)=isum xs f+isum xs g := by
  induction xs with
  | nil => simp [isum]
  | cons x xs ih => simp only [isum,ih]; omega

theorem isumScale {α : Type} (xs : List α) (f : α→Int) (c : Int) :
    isum xs (fun x => c*f x)=c*isum xs f := by
  induction xs with
  | nil => simp [isum]
  | cons x xs ih => simp only [isum,ih,Int.mul_add]

theorem isumNonneg {α : Type} (xs : List α) (f : α→Int)
    (h : ∀ x ∈ xs, 0≤f x) : 0≤isum xs f := by
  induction xs with
  | nil => simp [isum]
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht := ih (fun y hy => h y (List.mem_cons_of_mem x hy))
    simp only [isum]; omega

/-- A weighted quadratic form, including arbitrary signed coefficients. -/
def quadratic {β : Type} (xs : List (β×Int)) (K : β→β→Int) : Int :=
  isum xs (fun x => isum xs (fun y => x.2*y.2*K x.1 y.1))

theorem quadraticAdd {β : Type} (xs : List (β×Int)) (K J : β→β→Int) :
    quadratic xs (fun x y => K x y+J x y) = quadratic xs K+quadratic xs J := by
  unfold quadratic
  simp only [Int.mul_add,isumAdd]

theorem quadraticRankOne {β : Type} (xs : List (β×Int)) (f : β→Int) (w : Int) :
    quadratic xs (fun x y => w*f x*f y) =
    w*(isum xs (fun x => x.2*f x.1))*(isum xs (fun x => x.2*f x.1)) := by
  unfold quadratic
  have h : ∀ x y : β×Int, x.2*y.2*(w*f x.1*f y.1) =
      (w*(x.2*f x.1))*(y.2*f y.1) := by intros; ac_rfl
  simp only [h,isumScale]
  have h' : ∀ x : β×Int,
      (w*(x.2*f x.1))*isum xs (fun y => y.2*f y.1) =
      (w*isum xs (fun y => y.2*f y.1))*(x.2*f x.1) := by intros; ac_rfl
  simp only [h',isumScale]

def gram {β α : Type} (rs : List α) (w : α→Int) (f : α→β→Int) (x y : β) : Int :=
  isum rs (fun r => w r*f r x*f r y)

theorem quadraticZero {β : Type} (xs : List (β×Int)) :
    quadratic xs (fun _ _ => 0)=0 := by
  have h : ∀ ys : List (β×Int), isum ys (fun _ => 0)=0 := by
    intro ys; induction ys with
    | nil => rfl
    | cons y ys ih => simp [isum,ih]
  simp [quadratic,h]

/-- Exact finite sum-of-squares factorization for any family of features. -/
theorem gramQuadratic {α β : Type} (xs : List (β×Int)) (rs : List α)
    (w : α→Int) (f : α→β→Int) :
    quadratic xs (gram rs w f) =
    isum rs (fun r => w r*(isum xs (fun x => x.2*f r x.1))*(isum xs (fun x => x.2*f r x.1))) := by
  induction rs with
  | nil => exact quadraticZero xs
  | cons r rs ih =>
    change quadratic xs (fun x y => w r*f r x*f r y+gram rs w f x y) = _
    rw [quadraticAdd,quadraticRankOne,ih]
    rfl

theorem gramPositive {α β : Type} (xs : List (β×Int)) (rs : List α)
    (w : α→Int) (f : α→β→Int) (hw : ∀ r ∈ rs,0≤w r) :
    0≤quadratic xs (gram rs w f) := by
  rw [gramQuadratic]
  apply isumNonneg
  intro r hr
  have h := hw r hr
  rw [Int.mul_assoc]
  apply Int.mul_nonneg h
  by_cases h0 : 0≤isum xs (fun x => x.2*f r x.1)
  · exact Int.mul_nonneg h0 h0
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

/-- Integer cells, right endpoints base+1,...,base+n. -/
def cells (base : Int) : Nat→List Int
  | 0 => []
  | n+1 => (base+1)::cells (base+1) n

def inWindow (lo hi x : Int) : Int := if lo<x ∧ x≤hi then 1 else 0

/-- Exact counting inside a finite grid using arbitrary integer endpoints. -/
theorem countCells (base : Int) (n : Nat) (lo hi : Int) :
    isum (cells base n) (inWindow lo hi) =
    max 0 (min hi (base+(n:Int))-max lo base) := by
  induction n generalizing base with
  | zero => simp [cells,isum]; omega
  | succ n ih =>
    simp only [cells,isum,ih,Int.natCast_succ]
    unfold inWindow
    split <;> omega

theorem intervalIndicatorProduct (a b c d x : Int) :
    inWindow a b x * inWindow c d x = inWindow (max a c) (min b d) x := by
  unfold inWindow
  by_cases h1 : a<x ∧ x≤b
  · by_cases h2 : c<x ∧ x≤d
    · have h : max a c<x ∧ x≤min b d := by omega
      simp [h1,h2,h]
    · have h : ¬(max a c<x ∧ x≤min b d) := by omega
      simp [h1,h2,h]
  · have h : ¬(max a c<x ∧ x≤min b d) := by omega
    simp [h1,h]

theorem gridIntervalOverlap (base : Int) (n : Nat) (a b c d : Int)
    (ha : base≤a) (hb : b≤base+(n:Int)) (hc : base≤c) (hd : d≤base+(n:Int)) :
    gram (cells base n) (fun _=>1) (fun (r : Int) (ab : Int×Int) => inWindow ab.1 ab.2 r) (a,b) (c,d) =
    overlap a b c d := by
  unfold gram
  simp only [Int.one_mul,intervalIndicatorProduct,countCells]
  unfold overlap; omega

/-- Exact positivity of the overlap kernel for any finite coefficient list
whose intervals lie inside the specified grid. -/
theorem intervalGramPositive (base : Int) (n : Nat) (xs : List ((Int×Int)×Int))
    (H : ∀ x ∈ xs, base≤x.1.1 ∧ x.1.2≤base+(n:Int)) :
    0≤quadratic xs (fun ab cd => overlap ab.1 ab.2 cd.1 cd.2) := by
  have hp := gramPositive xs (cells base n) (fun _=>1)
    (fun (r : Int) (ab : Int×Int) => inWindow ab.1 ab.2 r) (by intros; simp)
  have he : ∀ x ∈ xs, ∀ y ∈ xs,
    gram (cells base n) (fun _=>1) (fun (r : Int) (ab : Int×Int) => inWindow ab.1 ab.2 r) x.1 y.1 =
    overlap x.1.1 x.1.2 y.1.1 y.1.2 := by
      intro x hx y hy
      cases x with
      | mk x c => cases x with
        | mk a b => cases y with
          | mk y k => cases y with
            | mk a' b' =>
              exact gridIntervalOverlap base n a b a' b' (H _ hx).1 (H _ hx).2 (H _ hy).1 (H _ hy).2
  have congr : ∀ {α : Type} (zs : List α) (f g : α→Int),
      (∀ z ∈ zs, f z=g z) → isum zs f=isum zs g := by
    intro α zs; induction zs with
    | nil => intros; rfl
    | cons z zs ih =>
      intro f g h
      simp only [isum]
      rw [h z (by simp),ih f g (fun y hy => h y (List.mem_cons_of_mem z hy))]
  have heq : quadratic xs (gram (cells base n) (fun _=>1)
    (fun (r : Int) (ab : Int×Int) => inWindow ab.1 ab.2 r)) =
       quadratic xs (fun ab cd => overlap ab.1 ab.2 cd.1 cd.2) := by
    unfold quadratic
    apply congr
    intro x hx
    apply congr
    intro y hy
    rw [he x hx y hy]
  rw [heq] at hp
  exact hp


theorem isumMap {α β : Type} (xs : List α) (f : α→β) (g : β→Int) :
    isum (xs.map f) g=isum xs (fun x => g (f x)) := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [isum,ih]

theorem isumAppend {α : Type} (xs ys : List α) (f : α→Int) :
    isum (xs++ys) f=isum xs f+isum ys f := by
  induction xs with
  | nil => simp [isum]
  | cons x xs ih => simp only [List.cons_append,isum,ih]; omega

theorem finiteTimeBounds (ts : List Int) :
    ∃ lo hi : Int, lo≤hi ∧ ∀ t ∈ ts, lo≤t ∧ t≤hi := by
  induction ts with
  | nil => exact ⟨0,0,by decide,by simp⟩
  | cons t ts ih =>
    obtain ⟨lo,hi,hle,h⟩ := ih
    refine ⟨min lo t,max hi t,by omega,?_⟩
    intro x hx
    rcases List.mem_cons.mp hx with rfl | hx
    · omega
    · have := h x hx; omega

/-- Every finite coefficient vector has nonnegative marker quadratic form;
grid containing all of its equal-width intervals is constructed, not assumed. -/
theorem markerKernelPositive (xs : List (Int×Int)) (w : Int) (hw : 0≤w) :
    0≤quadratic xs (triangle w) := by
  obtain ⟨lo,hi,hlo,hbounds⟩ := finiteTimeBounds (xs.map Prod.fst)
  let base := lo-w
  let n := (hi-base).toNat
  have hn : (n:Int)=hi-base := Int.toNat_of_nonneg (by dsimp [base]; omega)
  let ys := xs.map (fun x => ((x.1-w,x.1),x.2))
  have hys : ∀ y ∈ ys, base≤y.1.1 ∧ y.1.2≤base+(n:Int) := by
    intro y hy
    obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hy
    have ht := hbounds x.1 (List.mem_map.mpr ⟨x,hx,rfl⟩)
    dsimp [base]; dsimp [base] at hn
    omega
  have hp := intervalGramPositive base n ys hys
  dsimp [ys] at hp
  simp only [quadratic,isumMap,←triangleOverlap] at hp
  exact hp

/-- The ordinary min kernel is also PSD on arbitrary nonnegative finite times. -/
theorem minKernelPositive (xs : List (Int×Int)) (hx : ∀ x ∈ xs, 0≤x.1) :
    0≤quadratic xs (fun t s => min t s) := by
  obtain ⟨lo,hi,hlo,hbounds⟩ := finiteTimeBounds (xs.map Prod.fst)
  let n := hi.toNat
  let ys := xs.map (fun x => (((0:Int),x.1),x.2))
  have hys : ∀ y ∈ ys, (0:Int)≤y.1.1 ∧ y.1.2≤0+(n:Int) := by
    intro y hy
    obtain ⟨x,hx',rfl⟩ := List.mem_map.mp hy
    have ht := hbounds x.1 (List.mem_map.mpr ⟨x,hx',rfl⟩)
    have h0 := hx x hx'
    have hn : (n:Int)=hi := Int.toNat_of_nonneg (by omega)
    simp only [Int.le_refl,Int.zero_add,true_and]
    omega
  have hp := intervalGramPositive 0 n ys hys
  dsimp [ys] at hp
  simp only [quadratic,isumMap] at hp
  have hf : ∀ (ys : List (Int×Int)), (∀ y∈ys,0≤y.1) →
      ∀ f g : Int×Int→Int, (∀ y∈ys,f y=g y) → isum ys f=isum ys g := by
    intro ys; induction ys with
    | nil => intros; rfl
    | cons y ys ih =>
      intro hy f g hf
      simp only [isum]
      rw [hf y (by simp),ih (fun z hz => hy z (List.mem_cons_of_mem y hz)) f g
        (fun z hz => hf z (List.mem_cons_of_mem y hz))]
  have he : quadratic xs (fun t s => min t s) =
      quadratic xs (fun t s => overlap 0 t 0 s) := by
    unfold quadratic
    apply hf xs hx
    intro x hx'
    apply hf xs hx
    intro y hy'
    have h1 := hx x hx'
    have h2 := hx y hy'
    have hh : overlap 0 x.1 0 y.1=min x.1 y.1 := by unfold overlap; omega
    change x.2*y.2*min x.1 y.1 = x.2*y.2*overlap 0 x.1 0 y.1
    rw [hh]
  rw [he]
  exact hp

/-! Finite abstract Selberg bilinear identity after common denominator
clearing. A local factor a_p = n_p/d_p (0<n_p≤d_p), with all denominators
positive. Each row represents a subset R of the finite factor list.
Distinct keys give the squarefree-divisor interpretation. -/

structure LocalFactor (α : Type) where
  key : α
  n : Int
  d : Int

def baseValue {α : Type} (p : LocalFactor α) (x : α→Bool) : Int :=
  if x p.key then p.n else p.d

def markValue {α : Type} (p : LocalFactor α) (x : α→Bool) : Int :=
  if x p.key then 1 else 0

def unionLocal {α : Type} (p : LocalFactor α) (x y : α→Bool) : Int :=
  if x p.key || y p.key then p.n*p.d else p.d*p.d

/-- The scaled one-coordinate union kernel is a sum of two rank-one forms:
n_p²+n_p(d_p-n_p)=n_p d_p on the common selected coordinate. -/
theorem localSelbergSplit {α : Type} (p : LocalFactor α) (x y : α→Bool) :
    unionLocal p x y =
      baseValue p x*baseValue p y+
        p.n*(p.d-p.n)*markValue p x*markValue p y := by
  unfold unionLocal baseValue markValue
  cases hx : x p.key <;> cases hy : y p.key <;>
    simp [hx,hy,Int.mul_comm,Int.mul_sub]
  omega

def selbergKernel {α : Type} : List (LocalFactor α) → (α→Bool) → (α→Bool) → Int
  | [], _, _ => 1
  | p::ps, x, y => unionLocal p x y*selbergKernel ps x y

abbrev Row (β : Type) := Int×(β→Int)

def selbergRows {α : Type} : List (LocalFactor α) → List (Row (α→Bool))
  | [] => [(1,fun _ => 1)]
  | p::ps =>
    (selbergRows ps).map (fun r => (r.1,fun x => baseValue p x*r.2 x)) ++
    (selbergRows ps).map (fun r => (p.n*(p.d-p.n)*r.1,fun x => markValue p x*r.2 x))

/-- Exact finite product kernel expansion. The two branches correspond to
r not divisible/divisible by the current prime. -/
theorem selbergFeatureExpansion {α : Type} (ps : List (LocalFactor α)) (x y : α→Bool) :
    selbergKernel ps x y=gram (selbergRows ps) Prod.fst Prod.snd x y := by
  induction ps with
  | nil => simp [selbergKernel,selbergRows,gram,isum]
  | cons p ps ih =>
    rw [selbergKernel,localSelbergSplit,ih]
    unfold gram
    simp only [selbergRows,isumAppend,isumMap]
    have h1 : ∀ (r : Row (α→Bool)),
      r.1*(baseValue p x*r.2 x)*(baseValue p y*r.2 y) =
        (baseValue p x*baseValue p y)*(r.1*r.2 x*r.2 y) := by intros; ac_rfl
    have h2 : ∀ (r : Row (α→Bool)),
      (p.n*(p.d-p.n)*r.1)*(markValue p x*r.2 x)*(markValue p y*r.2 y) =
        (p.n*(p.d-p.n)*markValue p x*markValue p y)*(r.1*r.2 x*r.2 y) := by intros; ac_rfl
    simp only [h1,h2,isumScale,Int.add_mul]

theorem selbergRowsNonnegative {α : Type} (ps : List (LocalFactor α))
    (hp : ∀ p ∈ ps,0≤p.n ∧ p.n≤p.d) : ∀ r ∈ selbergRows ps,0≤r.1 := by
  induction ps with
  | nil => simp [selbergRows]
  | cons p ps ih =>
    have h := hp p (by simp)
    have ht := ih (fun q hq => hp q (List.mem_cons_of_mem p hq))
    intro r hr
    simp only [selbergRows,List.mem_append] at hr
    rcases hr with hr | hr
    · obtain ⟨z,hz,he⟩ := List.mem_map.mp hr
      rw [←he]
      exact ht z hz
    · obtain ⟨z,hz,he⟩ := List.mem_map.mp hr
      rw [←he]
      exact Int.mul_nonneg (Int.mul_nonneg h.1 (by omega)) (ht z hz)

/-- This is the finite, denominator-cleared Selberg square identity, valid
for arbitrary signed coefficients and arbitrary lists of local factors. -/
theorem selbergSquares {α : Type} (ps : List (LocalFactor α)) (xs : List ((α→Bool)×Int)) :
    quadratic xs (selbergKernel ps) =
      isum (selbergRows ps) (fun r => r.1*(isum xs (fun x=>x.2*r.2 x.1))*
                                                (isum xs (fun x=>x.2*r.2 x.1))) := by
  have hf : selbergKernel ps = gram (selbergRows ps) Prod.fst Prod.snd := by
    funext x y
    exact selbergFeatureExpansion ps x y
  rw [hf,gramQuadratic]

theorem selbergPositive {α : Type} (ps : List (LocalFactor α)) (xs : List ((α→Bool)×Int))
    (hp : ∀ p ∈ ps,0≤p.n ∧ p.n≤p.d) : 0≤quadratic xs (selbergKernel ps) := by
  have hf : selbergKernel ps = gram (selbergRows ps) Prod.fst Prod.snd := by
    funext x y
    exact selbergFeatureExpansion ps x y
  rw [hf]
  exact gramPositive xs (selbergRows ps) Prod.fst Prod.snd (selbergRowsNonnegative ps hp)


/-- Number gaps by their left endpoint index, starting at start. -/
def numberedGaps (start : Nat) : List Int→List (Nat×Int)
  | [] => []
  | d::ds => (start,d)::numberedGaps (start+1) ds

theorem numberedLower (start : Nat) (ds : List Int) (z : Nat×Int)
    (hz : z∈numberedGaps start ds) : start≤z.1 := by
  induction ds generalizing start with
  | nil => simp [numberedGaps] at hz
  | cons d ds ih =>
    rw [numberedGaps] at hz
    rcases List.mem_cons.mp hz with rfl | hz
    · simp
    · have ht := ih (start+1) hz
      omega

theorem isumZeroWhen {α : Type} (xs : List α) (f : α→Int)
    (h : ∀ z ∈ xs, f z=0) : isum xs f=0 := by
  induction xs with
  | nil => rfl
  | cons z xs ih => simp [isum,h z (by simp),ih (fun y hy => h y (List.mem_cons_of_mem z hy))]

/-- Explicit indicator sum over every indexed gap, not just a recursively
named common-prefix kernel. The zero-based inequalities k<i,j correspond
to one-based k≤i,j. -/
theorem intervalIndicatorSum (start : Nat) (ds : List Int) (i j : Nat) :
    isum (numberedGaps start ds) (fun z => if z.1<start+i ∧ z.1<start+j then z.2 else 0) =
    prefixCov ds i j := by
  induction ds generalizing start i j with
  | nil => simp [numberedGaps,isum,prefixCov]
  | cons d ds ih =>
    cases i with
    | zero =>
      rw [covZeroLeft]
      apply isumZeroWhen
      intro z hz
      have h := numberedLower start (d::ds) z hz
      have hn : ¬(z.1<start+0 ∧ z.1<start+j) := by omega
      exact if_neg hn
    | succ i =>
      cases j with
      | zero =>
        rw [covZeroRight]
        apply isumZeroWhen
        intro z hz
        have h := numberedLower start (d::ds) z hz
        have hn : ¬(z.1<start+(i+1) ∧ z.1<start+0) := by omega
        exact if_neg hn
      | succ j =>
        have ht : start<start+(i+1) ∧ start<start+(j+1) := by omega
        simp only [numberedGaps,isum,ht,↓reduceIte,prefixCov]
        rw [show start+(i+1)=start+1+i by omega,
          show start+(j+1)=start+1+j by omega, ih (start+1) i j]
        simp

theorem breakpointIndicatorFormula (ts : List Int) (h : ((0:Int)::ts).Pairwise (· ≤ ·))
    (i j : Nat) :
    min (timeAt 0 ts i) (timeAt 0 ts j) =
      isum (numberedGaps 0 (increments 0 ts)) (fun z => if z.1<i ∧ z.1<j then z.2 else 0) := by
  rw [←breakpointMinCovariance ts h]
  have he := intervalIndicatorSum 0 (increments 0 ts) i j
  simpa using he.symm

/-- Numerator/denominator of product of the local a_p on the union of two
selected-factor sets. Unselected factors contribute 1/1. -/
def rawUnion {α : Type} : List (LocalFactor α) → (α→Bool) → (α→Bool) → Int×Int
  | [], _, _ => (1,1)
  | p::ps, x, y =>
    let tail := rawUnion ps x y
    if x p.key || y p.key then (p.n*tail.1,p.d*tail.2) else tail

def commonDenominator {α : Type} : List (LocalFactor α)→Int
  | [] => 1
  | p::ps => (p.d*p.d)*commonDenominator ps

/-- The scaled kernel really is a(A union B) multiplied by ∏p d_p²:
exact numerator/denominator cross product, not merely an analogous kernel. -/
theorem scaledSelbergDenominator {α : Type} (ps : List (LocalFactor α)) (x y : α→Bool) :
    selbergKernel ps x y*(rawUnion ps x y).2 =
      commonDenominator ps*(rawUnion ps x y).1 := by
  induction ps with
  | nil => simp [selbergKernel,rawUnion,commonDenominator]
  | cons p ps ih =>
    by_cases hp : (x p.key || y p.key)=true
    · simp only [selbergKernel,unionLocal,rawUnion,hp,↓reduceIte,commonDenominator]
      calc
        p.n*p.d*selbergKernel ps x y*(p.d*(rawUnion ps x y).2) =
            (p.n*(p.d*p.d))*(selbergKernel ps x y*(rawUnion ps x y).2) := by ac_rfl
        _ = (p.n*(p.d*p.d))*(commonDenominator ps*(rawUnion ps x y).1) := by rw [ih]
        _ = p.d*p.d*commonDenominator ps*(p.n*(rawUnion ps x y).1) := by ac_rfl
    · simp only [selbergKernel,unionLocal,rawUnion,hp,Bool.false_eq_true,↓reduceIte,commonDenominator]
      rw [Int.mul_assoc,ih,←Int.mul_assoc]

theorem denominatorClearingPositive {α : Type} (ps : List (LocalFactor α))
    (hp : ∀ p ∈ ps, 0<p.d) (x y : α→Bool) :
    0<(rawUnion ps x y).2 ∧ 0<commonDenominator ps := by
  induction ps with
  | nil => simp [rawUnion,commonDenominator]
  | cons p ps ih =>
    have hd := hp p (by simp)
    have ht := ih (fun q hq => hp q (List.mem_cons_of_mem p hq))
    constructor
    · rw [rawUnion]
      split
      · exact Int.mul_pos hd ht.1
      · exact ht.1
    · rw [commonDenominator]
      exact Int.mul_pos (Int.mul_pos hd hd) ht.2

/-- Specialization to B42 a(p)=(p−1)/(p²−p−1). -/
def b42Local (p : Int) : LocalFactor Int := ⟨p,p-1,p*p-p-1⟩

theorem b42LocalH (p : Int) :
    (b42Local p).d-(b42Local p).n=p*(p-2) := by
  change p*p-p-1-(p-1)=p*(p-2)
  rw [Int.mul_sub]
  omega

theorem b42LocalAllowed (p : Int) (hp : 3≤p) :
    0<(b42Local p).n ∧ (b42Local p).n<(b42Local p).d := by
  have h := b42LocalH p
  have ht := Int.mul_pos (show 0<p by omega) (show 0<p-2 by omega)
  have hn : 0<(b42Local p).n := by change 0<p-1; omega
  omega

end GoldbachEB42
