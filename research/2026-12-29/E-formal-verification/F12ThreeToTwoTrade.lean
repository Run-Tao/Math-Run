import Std
import Lean

/-!
F12 exact three-to-two angular trade with arbitrary integer scaling.
All algebra applies to a finite rational configuration after clearing a common
denominator. No prime reweighting, angular integration, or sieve input is
asserted here. List positions (even with equal coordinate or threshold values)
are retained, so multiplicity is exact.
-/
namespace GoldbachEF12

structure Trade where
  L : Int
  cap : Int
  x : Int
  y : Int
  z : Int

def D (q : Trade) : Int := q.L-q.cap

structure Valid (q : Trade) : Prop where
  hx : 0≤q.x
  hy : 0≤q.y
  hz : 0≤q.z
  xcap : q.x≤q.cap
  ycap : q.y≤q.cap
  zcap : q.z≤q.cap
  half : 2*q.cap≤q.L
  total : q.x+q.y+q.z=q.L

def pos (x : Int) : Int := max 0 x

def ramp : List Int→Int→Int
  | [],s=>pos s
  | x::xs,s=>ramp xs s-ramp xs (s-x)

def U (q : Trade) (s : Int) : Int := ramp [q.L] s
def X (q : Trade) (s : Int) : Int := ramp [q.x,q.y,q.z] s
def Y1 (q : Trade) (s : Int) : Int := ramp [q.x,q.L-q.x] s
def Y2 (q : Trade) (s : Int) : Int := ramp [q.y,q.L-q.y] s
def Y3 (q : Trade) (s : Int) : Int := ramp [q.z,q.L-q.z] s

private theorem pairSums (q : Trade) (h : Valid q) :
    D q≤q.x+q.y ∧ D q≤q.x+q.z ∧ D q≤q.y+q.z := by
  unfold D
  have hx := h.xcap; have hy := h.ycap; have hz := h.zcap; have ht := h.total
  omega

/-- Exact short response formulas obtained from the original alternating
subset ramps, not an independently defined surrogate. -/
theorem shortRampForms (q : Trade) (h : Valid q) (s : Int) (hs : 0≤s) (hD : s≤D q) :
    U q s=s ∧
    Y1 q s=s-pos (s-q.x) ∧ Y2 q s=s-pos (s-q.y) ∧ Y3 q s=s-pos (s-q.z) ∧
    X q s=s-pos (s-q.x)-pos (s-q.y)-pos (s-q.z) := by
  have hx := h.hx; have hY := h.hy; have hz := h.hz
  have ha := h.xcap; have hb := h.ycap; have hc := h.zcap; have ht := h.total
  have hp := pairSums q h
  unfold D at hD hp
  simp [U,Y1,Y2,Y3,X,ramp,pos]
  omega

private def h1 (q : Trade) (s : Int) := pos (s-q.x)
private def h2 (q : Trade) (s : Int) := pos (s-q.y)
private def h3 (q : Trade) (s : Int) := pos (s-q.z)
private def f1 (q : Trade) (s : Int) := s-h1 q s
private def f2 (q : Trade) (s : Int) := s-h2 q s
private def f3 (q : Trade) (s : Int) := s-h3 q s
private def ft (q : Trade) (s : Int) := s-h1 q s-h2 q s-h3 q s

private def product (xs : List Int) (f : Int→Int) : Int :=
  match xs with
  | [] => 1
  | x::xs=>f x*product xs f

private theorem productCongr (xs : List Int) (f g : Int→Int)
    (he : ∀ x∈xs,f x=g x) : product xs f=product xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [product]
    rw [he x (by simp),ih (fun z hz=>he z (List.mem_cons_of_mem x hz))]

/-- If two different coordinates would both activate at two distinct
threshold positions, the sum of thresholds exceeds D. This is the
mechanism behind the all-orders mixed-product trade. -/
theorem crossActivationZero (q : Trade) (h : Valid q) (s t : Int) (hst : s+t≤D q) :
    h1 q s*h2 q t=0 ∧ h1 q s*h3 q t=0 ∧
    h2 q s*h1 q t=0 ∧ h2 q s*h3 q t=0 ∧
    h3 q s*h1 q t=0 ∧ h3 q s*h2 q t=0 := by
  have hp := pairSums q h
  have hz : ∀ a b : Int, D q≤a+b → pos (s-a)*pos (t-b)=0 := by
    intro a b hab
    by_cases hs : s≤a
    · have he : pos (s-a)=0 := by unfold pos; omega
      rw [he,Int.zero_mul]
    · have he : pos (t-b)=0 := by unfold pos; omega
      rw [he,Int.mul_zero]
  exact ⟨hz q.x q.y hp.1,hz q.x q.z hp.2.1,
    hz q.y q.x (by omega),hz q.y q.z hp.2.2,
    hz q.z q.x (by omega),hz q.z q.y (by omega)⟩

/-- Distinct threshold positions have the sum constraint; equal numerical
thresholds occupying distinct positions count twice, as required. -/
def ShortMixed (q : Trade) (ts : List Int) : Prop :=
  ts.Pairwise (fun s t=>s+t≤D q) ∧ ∀ s∈ts,0≤s ∧ s≤D q

private theorem mixedFormsTrade (q : Trade) (h : Valid q) (ts : List Int)
    (ht : ts.Pairwise (fun s t=>s+t≤D q)) :
    product ts (f1 q)+product ts (f2 q)+product ts (f3 q)-product ts (ft q)=
      2*product ts (fun s=>s) := by
  induction ts with
  | nil => simp [product]
  | cons s ts ih =>
    have hp := List.pairwise_cons.mp ht
    have H := ih hp.2
    have hA : h1 q s*(product ts (ft q)-product ts (f1 q))=0 := by
      by_cases ha : h1 q s=0
      · rw [ha,Int.zero_mul]
      · have he : product ts (ft q)=product ts (f1 q) := by
          apply productCongr
          intro t ht
          have hc := crossActivationZero q h s t (hp.1 t ht)
          have hk2 : h2 q t=0 := (Int.mul_eq_zero.mp hc.1).resolve_left ha
          have hk3 : h3 q t=0 := (Int.mul_eq_zero.mp hc.2.1).resolve_left ha
          simp [ft,f1,hk2,hk3]
        rw [he,Int.sub_self,Int.mul_zero]
    have hB : h2 q s*(product ts (ft q)-product ts (f2 q))=0 := by
      by_cases ha : h2 q s=0
      · rw [ha,Int.zero_mul]
      · have he : product ts (ft q)=product ts (f2 q) := by
          apply productCongr
          intro t ht
          have hc := crossActivationZero q h s t (hp.1 t ht)
          have hk1 : h1 q t=0 := (Int.mul_eq_zero.mp hc.2.2.1).resolve_left ha
          have hk3 : h3 q t=0 := (Int.mul_eq_zero.mp hc.2.2.2.1).resolve_left ha
          simp [ft,f2,hk1,hk3]
        rw [he,Int.sub_self,Int.mul_zero]
    have hC : h3 q s*(product ts (ft q)-product ts (f3 q))=0 := by
      by_cases ha : h3 q s=0
      · rw [ha,Int.zero_mul]
      · have he : product ts (ft q)=product ts (f3 q) := by
          apply productCongr
          intro t ht
          have hc := crossActivationZero q h s t (hp.1 t ht)
          have hk1 : h1 q t=0 := (Int.mul_eq_zero.mp hc.2.2.2.2.1).resolve_left ha
          have hk2 : h2 q t=0 := (Int.mul_eq_zero.mp hc.2.2.2.2.2).resolve_left ha
          simp [ft,f3,hk1,hk2]
        rw [he,Int.sub_self,Int.mul_zero]
    have hS : s*(product ts (f1 q)+product ts (f2 q)+product ts (f3 q)-product ts (ft q))=
        s*(2*product ts (fun s=>s)) := by rw [H]
    simp only [Int.mul_sub,Int.mul_add] at hA hB hC hS
    simp only [product,f1,f2,f3,ft,Int.sub_mul]
    have he : 2*(s*product ts (fun s=>s))=s*(2*product ts (fun s=>s)) := by ac_rfl
    rw [he]
    omega

/-- F12 arbitrary-length mixed product theorem, including m=0,1,2, ...
No finite bound on the number of threshold positions. -/
theorem mixedProductTrade (q : Trade) (h : Valid q) (ts : List Int)
    (ht : ShortMixed q ts) :
    product ts (Y1 q)+product ts (Y2 q)+product ts (Y3 q)-product ts (X q)=2*product ts (U q) := by
  have hy1 : product ts (Y1 q)=product ts (f1 q) := productCongr _ _ _ (fun s hs =>
    (shortRampForms q h s (ht.2 s hs).1 (ht.2 s hs).2).2.1)
  have hy2 : product ts (Y2 q)=product ts (f2 q) := productCongr _ _ _ (fun s hs =>
    (shortRampForms q h s (ht.2 s hs).1 (ht.2 s hs).2).2.2.1)
  have hy3 : product ts (Y3 q)=product ts (f3 q) := productCongr _ _ _ (fun s hs =>
    (shortRampForms q h s (ht.2 s hs).1 (ht.2 s hs).2).2.2.2.1)
  have hx : product ts (X q)=product ts (ft q) := productCongr _ _ _ (fun s hs =>
    (shortRampForms q h s (ht.2 s hs).1 (ht.2 s hs).2).2.2.2.2)
  have hu : product ts (U q)=product ts (fun s=>s) := productCongr _ _ _ (fun s hs =>
    (shortRampForms q h s (ht.2 s hs).1 (ht.2 s hs).2).1)
  rw [hy1,hy2,hy3,hx,hu]
  exact mixedFormsTrade q h ts ht.1

/-- Full covariance triangle s+t<=D, including the seams and endpoints.
This is exact deterministic geometry, not a probability claim. -/
theorem covarianceTrade (q : Trade) (h : Valid q) (s t : Int)
    (hs : 0≤s) (ht : 0≤t) (hst : s+t≤D q) :
    Y1 q s*Y1 q t+Y2 q s*Y2 q t+Y3 q s*Y3 q t-X q s*X q t=2*(s*t) := by
  have hq : ShortMixed q [s,t] := by
    constructor
    · simp [List.pairwise_cons,hst]
    · intro z hz
      simp at hz
      rcases hz with rfl | rfl <;> omega
  have H := mixedProductTrade q h [s,t] hq
  simp [product] at H
  rw [(shortRampForms q h s hs (by omega)).1,(shortRampForms q h t ht (by omega)).1] at H
  exact H

/-- For a single marked factor, the response on its associated semiprime
equals the triple response for every admissible time. Equality at the
boundary m+s=D is permitted; activation there is zero. -/
theorem markedResponse (q : Trade) (h : Valid q) (m s : Int)
    (hm : m=q.x ∨ m=q.y ∨ m=q.z)
    (hs : 0≤s) (hD : s≤D q) (hms : m+s≤D q) :
    ramp [m,q.L-m] s=X q s := by
  have hp := pairSums q h
  have hf := shortRampForms q h s hs hD
  rcases hm with rfl | rfl | rfl
  · change Y1 q s=X q s
    have hy : pos (s-q.y)=0 := by unfold pos; omega
    have hz : pos (s-q.z)=0 := by unfold pos; omega
    rw [hf.2.1,hf.2.2.2.2,hy,hz]; omega
  · change Y2 q s=X q s
    have hx : pos (s-q.x)=0 := by unfold pos; omega
    have hz : pos (s-q.z)=0 := by unfold pos; omega
    rw [hf.2.2.1,hf.2.2.2.2,hx,hz]; omega
  · change Y3 q s=X q s
    have hx : pos (s-q.x)=0 := by unfold pos; omega
    have hy : pos (s-q.y)=0 := by unfold pos; omega
    rw [hf.2.2.2.1,hf.2.2.2.2,hx,hy]; omega

theorem markedMixedProduct (q : Trade) (h : Valid q) (m : Int) (ts : List Int)
    (hm : m=q.x ∨ m=q.y ∨ m=q.z)
    (ht : ∀ s∈ts,0≤s ∧ s≤D q ∧ m+s≤D q) :
    product ts (ramp [m,q.L-m])=product ts (X q) := by
  apply productCongr
  intro s hs
  have h1 := ht s hs
  exact markedResponse q h m s hm h1.1 h1.2.1 h1.2.2

/-- Complementary factors on each new semiprime cannot be an eligible
marker with exponent strictly smaller than D. -/
theorem complementaryMarkerExcluded (q : Trade) (h : Valid q) (m : Int)
    (hm : m=q.x ∨ m=q.y ∨ m=q.z) : D q≤q.L-m := by
  have ha := h.xcap; have hb := h.ycap; have hc := h.zcap
  unfold D
  rcases hm with rfl | rfl | rfl <;> omega

/-- Entire short-path identity. One fixed indexed path is the triple path,
the other two are the prime path, simultaneously for every time 0<=2s<=D.
The disjunction does not select the index afresh at each time. -/
theorem entireShortPathTrade (q : Trade) (h : Valid q) :
    (∀ s, 0≤s→2*s≤D q→Y1 q s=X q s ∧ Y2 q s=U q s ∧ Y3 q s=U q s) ∨
    (∀ s, 0≤s→2*s≤D q→Y2 q s=X q s ∧ Y1 q s=U q s ∧ Y3 q s=U q s) ∨
    (∀ s, 0≤s→2*s≤D q→Y3 q s=X q s ∧ Y1 q s=U q s ∧ Y2 q s=U q s) := by
  have hp := pairSums q h
  by_cases hx : 2*q.x<D q
  · left; intro s hs hD
    have hf := shortRampForms q h s hs (by omega)
    have hY : pos (s-q.y)=0 := by unfold pos; omega
    have hz : pos (s-q.z)=0 := by unfold pos; omega
    rw [hf.1,hf.2.1,hf.2.2.1,hf.2.2.2.1,hf.2.2.2.2,hY,hz]
    omega
  · by_cases hy : 2*q.y<D q
    · right; left; intro s hs hD
      have hf := shortRampForms q h s hs (by omega)
      have hX : pos (s-q.x)=0 := by unfold pos; omega
      have hz : pos (s-q.z)=0 := by unfold pos; omega
      rw [hf.1,hf.2.1,hf.2.2.1,hf.2.2.2.1,hf.2.2.2.2,hX,hz]
      omega
    · right; right; intro s hs hD
      have hf := shortRampForms q h s hs (by omega)
      have hX : pos (s-q.x)=0 := by unfold pos; omega
      have hY : pos (s-q.y)=0 := by unfold pos; omega
      rw [hf.1,hf.2.1,hf.2.2.1,hf.2.2.2.1,hf.2.2.2.2,hX,hY]
      omega

private theorem mapCongr (ts : List Int) (f g : Int→Int) (h : ∀s∈ts,f s=g s) :
    ts.map f=ts.map g := by
  induction ts with
  | nil => rfl
  | cons s ts ih =>
    simp only [List.map_cons]
    rw [h s (by simp),ih (fun t ht=>h t (List.mem_cons_of_mem s ht))]

/-- Any functional of the entire fixed finite short trajectory, without
linearity or differentiability assumptions, respects the trade. -/
theorem shortPathFunctionalTrade (q : Trade) (h : Valid q) (ts : List Int)
    (ht : ∀s∈ts,0≤s ∧ 2*s≤D q) (F : List Int→Int) :
    F (ts.map (Y1 q))+F (ts.map (Y2 q))+F (ts.map (Y3 q)) =
      F (ts.map (X q))+2*F (ts.map (U q)) := by
  rcases entireShortPathTrade q h with h1 | h2 | h3
  · have hX := mapCongr ts (Y1 q) (X q) (fun s hs=>(h1 s (ht s hs).1 (ht s hs).2).1)
    have hU := mapCongr ts (Y2 q) (U q) (fun s hs=>(h1 s (ht s hs).1 (ht s hs).2).2.1)
    have hU' := mapCongr ts (Y3 q) (U q) (fun s hs=>(h1 s (ht s hs).1 (ht s hs).2).2.2)
    rw [hX,hU,hU']; omega
  · have hX := mapCongr ts (Y2 q) (X q) (fun s hs=>(h2 s (ht s hs).1 (ht s hs).2).1)
    have hU := mapCongr ts (Y1 q) (U q) (fun s hs=>(h2 s (ht s hs).1 (ht s hs).2).2.1)
    have hU' := mapCongr ts (Y3 q) (U q) (fun s hs=>(h2 s (ht s hs).1 (ht s hs).2).2.2)
    rw [hX,hU,hU']; omega
  · have hX := mapCongr ts (Y3 q) (X q) (fun s hs=>(h3 s (ht s hs).1 (ht s hs).2).1)
    have hU := mapCongr ts (Y1 q) (U q) (fun s hs=>(h3 s (ht s hs).1 (ht s hs).2).2.1)
    have hU' := mapCongr ts (Y2 q) (U q) (fun s hs=>(h3 s (ht s hs).1 (ht s hs).2).2.2)
    rw [hX,hU,hU']; omega

/-- Exact center, with 2c=L avoiding half-integer loss. No assumption on
a numerical quadrature grid. -/
theorem midpointTrade (q : Trade) (h : Valid q) (c : Int) (hc : 2*c=q.L) :
    U q c=c ∧ X q c=0 ∧ Y1 q c=q.x ∧ Y2 q c=q.y ∧ Y3 q c=q.z ∧
    Y1 q c+Y2 q c+Y3 q c-X q c=q.L := by
  have hp := pairSums q h
  have ht := h.total
  have h1 := h.xcap; have h2 := h.ycap; have h3 := h.zcap
  have h4 := h.half; have h5 := h.hx; have h6 := h.hy; have h7 := h.hz
  have H := shortRampForms q h c (by omega) (by unfold D; omega)
  have hx : pos (c-q.x)=c-q.x := by unfold pos; omega
  have hy : pos (c-q.y)=c-q.y := by unfold pos; omega
  have hz : pos (c-q.z)=c-q.z := by unfold pos; omega
  rw [hx,hy,hz] at H
  omega


/-- A low-level observation of a signed divisor functional, with an actual
subset evaluation (multiplicity retained). -/
private def subsetEval : List Int→Int→(Int→Int)→Int
  | [],a,f=>f a
  | x::xs,a,f=>subsetEval xs a f-subsetEval xs (a+x) f

def shortObs (xs : List Int) (t : Int) (f : Int→Int) : Int :=
  subsetEval xs 0 (fun u=>if u<t then f u else 0)

/-- Arbitrary signed low-divisor observation, including every i-degree
test f of a selected divisor. For t<=D all pair subsets vanish identically;
the formal statement holds for every f, not only polynomial test samples. -/
theorem shortDivisorObservationTrade (q : Trade) (h : Valid q) (t : Int) (ht : t≤D q)
    (f : Int→Int) :
    shortObs [q.x,q.L-q.x] t f+shortObs [q.y,q.L-q.y] t f+
    shortObs [q.z,q.L-q.z] t f-shortObs [q.x,q.y,q.z] t f =
      2*shortObs [q.L] t f := by
  have hpair := pairSums q h
  have ha := h.xcap; have hb := h.ycap; have hc := h.zcap; have htot := h.total
  have hx := h.hx; have hY := h.hy; have hz := h.hz
  have hT : t≤q.L := by unfold D at ht; omega
  have hX : t≤q.L-q.x := by unfold D at ht; omega
  have hY' : t≤q.L-q.y := by unfold D at ht; omega
  have hZ : t≤q.L-q.z := by unfold D at ht; omega
  have hxy : t≤q.x+q.y := by omega
  have hxz : t≤q.x+q.z := by omega
  have hyz : t≤q.y+q.z := by omega
  have gX : ¬q.L-q.x<t := by omega
  have gY : ¬q.L-q.y<t := by omega
  have gZ : ¬q.L-q.z<t := by omega
  have gL : ¬q.L<t := by omega
  have gxy : ¬q.x+q.y<t := by omega
  have gxz : ¬q.x+q.z<t := by omega
  have gyz : ¬q.y+q.z<t := by omega
  have gxL : q.x+(q.L-q.x)=q.L := by omega
  have gyL : q.y+(q.L-q.y)=q.L := by omega
  have gzL : q.z+(q.L-q.z)=q.L := by omega
  simp only [shortObs,subsetEval,Int.zero_add,gxL,gyL,gzL,htot,gX,gY,gZ,gL,gxy,gxz,gyz,↓reduceIte]
  omega

/-- For a union of distinct indexed factors, no two can be selected if
each pair costs at least D and total selected exponent is <D. This is the
finite combinatorial condition for all F12 low-union subset observations. -/
private def weights {α : Type} (xs : List α) (w : α→Int) : Int :=
  (xs.map w).sum

private theorem weightsNonneg {α : Type} (xs : List α) (w : α→Int)
    (hw : ∀ x∈xs,0≤w x) : 0≤weights xs w := by
  induction xs with
  | nil => simp [weights]
  | cons a xs ih =>
    have ha := hw a (by simp)
    have ht := ih (fun x hx=>hw x (List.mem_cons_of_mem a hx))
    change 0≤w a+weights xs w
    omega

theorem lowUnionSingleton {α : Type} (xs : List α) (w : α→Int) (D0 : Int)
    (hn : xs.Nodup) (hw : ∀x∈xs,0≤w x)
    (hpair : ∀x∈xs,∀y∈xs,x≠y→D0≤w x+w y)
    (ht : weights xs w<D0) : xs.length≤1 := by
  cases xs with
  | nil => simp
  | cons a xs =>
    cases xs with
    | nil => simp
    | cons b xs =>
      have ha : a≠b := by
        intro he
        subst b
        simp at hn
      have h1 := hpair a (by simp) b (by simp) ha
      have h2 := weightsNonneg xs w (fun z hz=>hw z (List.mem_cons_of_mem a (List.mem_cons_of_mem b hz)))
      change w a+(w b+weights xs w)<D0 at ht
      omega

/-- Collapsed low-union data: once the union is empty or one indexed factor,
an arbitrary collection of slot patterns reduces to an empty contribution
plus one term per eligible indexed singleton. Repeated equal factor values
still contribute with their multiplicities. -/
def singletonObs (xs : List Int) (D0 empty : Int) (f : Int→Int) : Int :=
  empty+weights xs (fun x=>if x<D0 then f x else 0)

/-- The exact literal low-union singleton/empty transaction for any
functional of the chosen factor and its slot pattern. Together with
lowUnionSingleton this validates the arithmetic of the multiplicities,
without identifying any prime residue classes. -/
theorem lowUnionObservationTrade (q : Trade) (h : Valid q) (empty : Int) (f : Int→Int) :
    singletonObs [q.x,q.L-q.x] (D q) empty f+
    singletonObs [q.y,q.L-q.y] (D q) empty f+
    singletonObs [q.z,q.L-q.z] (D q) empty f-
    singletonObs [q.x,q.y,q.z] (D q) empty f=
    2*singletonObs [q.L] (D q) empty f := by
  have hx := complementaryMarkerExcluded q h q.x (Or.inl rfl)
  have hy := complementaryMarkerExcluded q h q.y (Or.inr (Or.inl rfl))
  have hz := complementaryMarkerExcluded q h q.z (Or.inr (Or.inr rfl))
  have hl : D q≤q.L := by unfold D; have := h.xcap; have := h.hx; omega
  have hnx : ¬q.L-q.x<D q := by omega
  have hny : ¬q.L-q.y<D q := by omega
  have hnz : ¬q.L-q.z<D q := by omega
  have hnL : ¬q.L<D q := by omega
  simp only [singletonObs,weights,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,
    hnx,hny,hnz,hnL,↓reduceIte,Int.add_zero]
  omega

/-- F12 box-envelope arithmetic: x(1−x) is nondecreasing up to 1/2.
For arbitrary common-denominator a,b,T this is exact. -/
theorem halfCellDenominatorMonotone (a b T : Int) (hab : a≤b) (hb : 2*b≤T) :
    a*(T-a)≤b*(T-b) := by
  have h : 0≤(b-a)*(T-a-b) := Int.mul_nonneg (by omega) (by omega)
  have he : b*(T-b)-a*(T-a)=(b-a)*(T-a-b) := by
    simp only [Int.mul_sub,Int.sub_mul]
    rw [Int.mul_comm b a]
    omega
  omega

/-- For arbitrary rational x=y/d lying in [i/m,(i+1)/m] within [0,1/2],
the F12 Darboux denominator x(1−x) is bounded by its right endpoint
(checked by exact positive-denominator cross multiplication). -/
theorem rationalCellDenominator (m i d y : Int)
    (hd : 0<d) (_hl : i*d≤m*y) (hu : m*y≤(i+1)*d)
    (hh : 2*(i+1)≤m) :
    y*(d-y)*(m*m)≤(i+1)*(m-i-1)*(d*d) := by
  have hs := Int.mul_le_mul_of_nonneg_right hh (show 0≤d by omega)
  rw [Int.mul_assoc] at hs
  have h := halfCellDenominatorMonotone (m*y) ((i+1)*d) (m*d) hu hs
  have he1 : m*y*(m*d-m*y)=y*(d-y)*(m*m) := by
    rw [←Int.mul_sub]
    ac_rfl
  have he2 : (i+1)*d*(m*d-(i+1)*d)=(i+1)*(m-i-1)*(d*d) := by
    rw [←Int.sub_mul,show m-(i+1)=m-i-1 by omega]
    ac_rfl
  rw [he1,he2] at h
  exact h

/-- F12 log-ratio monotonicity on an arbitrary rational cell. This is a
cross-product bound on the argument of log, not a formal real log theorem:
A/(m-A-i) <= A*d/((m-A)*d - m*y), with both denominators positive. -/
theorem rationalCellLogRatio (A m i d y : Int)
    (hA : 0<A) (hd : 0<d) (hcap : 2*A<m)
    (hi : i+1≤A) (hl : i*d≤m*y) (hu : m*y≤(i+1)*d) :
    0<m-A-i ∧ 0<(m-A)*d-m*y ∧
    A*((m-A)*d-m*y)≤(A*d)*(m-A-i) := by
  have hd0 : 0≤d := by omega
  have h1 := Int.mul_le_mul_of_nonneg_right hi hd0
  have h2 := Int.mul_pos (show 0<m-2*A by omega) hd
  rw [Int.sub_mul] at h2
  have he : (2*A)*d=2*(A*d) := by ac_rfl
  rw [he] at h2
  rw [Int.sub_mul] at *
  have h3 : (m-A)*d-m*y≤(m-A-i)*d := by
    simp only [Int.sub_mul]
    omega
  have hc := Int.mul_le_mul_of_nonneg_left h3 (show 0≤A by omega)
  have h4 : A*((m-A-i)*d)=(A*d)*(m-A-i) := by ac_rfl
  rw [h4] at hc
  simp only [Int.sub_mul] at hc
  exact ⟨by omega,by omega,hc⟩

end GoldbachEF12
