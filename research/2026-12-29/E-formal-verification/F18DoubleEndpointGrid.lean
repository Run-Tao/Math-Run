import Std
import Lean
set_option maxHeartbeats 2000000
set_option maxRecDepth 4096

namespace F18TwoEndpointGrid

/- This standalone finite algebra certifies the direction of both
   cumulative rounding envelopes. Analytic cell inequalities supplied
   by the delayed Buchstab density are hypotheses, not proved here. -/

def ceilDiv (a b : Nat) : Nat := a/b + if a%b=0 then 0 else 1

private theorem ceil_cover (a b : Nat) (hb : 0<b) : a≤b*ceilDiv a b := by
  have hd := Nat.div_add_mod a b
  have hr := Nat.mod_lt a hb
  unfold ceilDiv
  split
  · simp_all [Nat.mul_add]
  · simp [Nat.mul_add]
    omega

/-- Delayed cumulative is zero on negative arguments. -/
def delayed (f : Nat→Nat) (j shift : Nat) : Nat := if shift≤j then f (j-shift) else 0

private theorem delayed_lower (C : Nat) (lo T : Nat→Nat) (j s : Nat)
    (h : ∀ u, C*lo u≤T u) :
    C*delayed lo j s≤delayed T j s := by
  by_cases hs : s≤j
  · simpa [delayed,hs] using h (j-s)
  · simp [delayed,hs]

private theorem delayed_upper (C : Nat) (hi T : Nat→Nat) (j s : Nat)
    (h : ∀ u, T u≤C*hi u) :
    delayed T j s≤C*delayed hi j s := by
  by_cases hs : s≤j
  · simpa [delayed,hs] using h (j-s)
  · simp [delayed,hs]

/-- Needed cross-direction subtraction: subtracting upper from lower
    rounds DOWN, with clipping at zero even if their order reverses. -/
theorem clipped_difference_lower (C a b lo hi : Nat)
    (ha : C*lo≤a) (hb : b≤C*hi) :
    C*(lo-hi)≤a-b := by
  rw [Nat.mul_sub_left_distrib]
  exact Nat.le_trans (Nat.sub_le_sub_right ha (C*hi)) (Nat.sub_le_sub_left hb a)

/-- Subtracting LOWER from upper rounds UP, regardless of signs. -/
theorem clipped_difference_upper (C a b lo hi : Nat)
    (ha : a≤C*hi) (hb : C*lo≤b) :
    a-b≤C*(hi-lo) := by
  rw [Nat.mul_sub_left_distrib]
  exact Nat.le_trans (Nat.sub_le_sub_left hb a) (Nat.sub_le_sub_right ha (C*lo))

def lowN (G V j : Nat) (prev : Nat→Nat×Nat) : Nat :=
  delayed (fun i => (prev i).1) j G -
    delayed (fun i => (prev i).2) (j+1) V

def highN (G V j : Nat) (prev : Nat→Nat×Nat) : Nat :=
  delayed (fun i => (prev i).2) (j+1) G -
    delayed (fun i => (prev i).1) j V

def row (G V h : Nat) (prev : Nat→Nat×Nat) : Nat→Nat×Nat
  | 0 => (0,0)
  | j+1 => if j+1≤h*G then (0,0) else
      ((row G V h prev j).1 + lowN G V j prev/(j+1),
       (row G V h prev j).2 + ceilDiv (highN G V j prev) j)

def grid (G V Q : Nat) : Nat→Nat→Nat×Nat
  | 0 => fun _ => (Q,Q)
  | h+1 => row G V (h+1) (grid G V Q h)

private theorem row_boundary (G V h : Nat) (prev : Nat→Nat×Nat) (j : Nat)
    (hj : j≤h*G) : row G V h prev j=(0,0) := by
  cases j with
  | zero => rfl
  | succ j => simp [row,hj]

theorem double_grid_boundary (G V Q h j : Nat) (hj : j≤(h+1)*G) :
    grid G V Q (h+1) j=(0,0) :=
  row_boundary G V (h+1) (grid G V Q h) j hj

/-- Two different endpoint numerator evaluations and denominator
    choices are retained in the exact simultaneous recursion. -/
theorem double_grid_cell (G V Q h j : Nat) (ha : (h+1)*G<j+1) :
    grid G V Q (h+1) (j+1)=
      ((grid G V Q (h+1) j).1 + lowN G V j (grid G V Q h)/(j+1),
       (grid G V Q (h+1) j).2 + ceilDiv (highN G V j (grid G V Q h)) j) := by
  change row G V (h+1) (grid G V Q h) (j+1)=_
  simp [row,show ¬ j+1≤(h+1)*G by omega,grid]

/-- Each interval table monotonically increases across a row;
    this is NOT an assertion about the difference of two cumulatives. -/
theorem double_grid_mono_step (G V Q h j : Nat) :
    (grid G V Q h j).1≤(grid G V Q h (j+1)).1 ∧
    (grid G V Q h j).2≤(grid G V Q h (j+1)).2 := by
  cases h with
  | zero => exact ⟨Nat.le_refl _,Nat.le_refl _⟩
  | succ h =>
    by_cases hb : j+1≤(h+1)*G
    · rw [double_grid_boundary G V Q h j (by omega),double_grid_boundary G V Q h (j+1) hb]
      exact ⟨Nat.le_refl _,Nat.le_refl _⟩
    · rw [double_grid_cell G V Q h j (by omega)]
      exact ⟨Nat.le_add_right _ _,Nat.le_add_right _ _⟩

private theorem lower_increment (C n a inc : Nat) (hn : 0<n)
    (h : C*a≤n*inc) : C*(a/n)≤inc := by
  have hc := Nat.mul_le_mul_left C (Nat.mul_div_le a n)
  apply Nat.le_of_mul_le_mul_left _ hn
  have he : n*(C*(a/n))=C*(n*(a/n)) := by ac_rfl
  rw [he]
  exact Nat.le_trans hc h

private theorem upper_increment (C n a inc : Nat) (hn : 0<n)
    (h : n*inc≤C*a) : inc≤C*ceilDiv a n := by
  have hc := Nat.mul_le_mul_left C (ceil_cover a n hn)
  apply Nat.le_of_mul_le_mul_left _ hn
  have he : n*(C*ceilDiv a n)=C*(n*ceilDiv a n) := by ac_rfl
  rw [he]
  exact Nat.le_trans h hc

/-- General theorem: bound every exact common-denominator rational
    truth table satisfying monotonicity, zero support, and the local
    delayed two-endpoint lower/upper cell products.

    No assumption is made that delayed differences are monotonically
    increasing. C is the common-denominator factor relative to Q. -/
theorem double_grid_envelope (G V Q C : Nat) (T : Nat→Nat→Nat)
    (hG : 0<G)
    (base : ∀ j,T 0 j=C*Q)
    (wall : ∀ h j,j≤(h+1)*G → T (h+1) j=0)
    (mono : ∀ h j,T h j≤T h (j+1))
    (cellLo : ∀ h j,(h+1)*G<j+1 →
      delayed (T h) j G-delayed (T h) (j+1) V ≤
        (j+1)*(T (h+1) (j+1)-T (h+1) j))
    (cellHi : ∀ h j,(h+1)*G<j+1 →
      j*(T (h+1) (j+1)-T (h+1) j) ≤
        delayed (T h) (j+1) G-delayed (T h) j V) :
    ∀ h j,C*(grid G V Q h j).1≤T h j ∧ T h j≤C*(grid G V Q h j).2 := by
  intro h
  induction h with
  | zero => intro j; rw [base j]; exact ⟨Nat.le_refl _,Nat.le_refl _⟩
  | succ h ih =>
    intro j
    induction j with
    | zero =>
      rw [double_grid_boundary G V Q h 0 (Nat.zero_le _),wall h 0 (Nat.zero_le _)]
      simp
    | succ j ij =>
      by_cases hb : j+1≤(h+1)*G
      · rw [double_grid_boundary G V Q h (j+1) hb,wall h (j+1) hb]
        simp
      · have ha : (h+1)*G<j+1 := by omega
        have hG1 : G≤(h+1)*G := by rw [Nat.add_mul,Nat.one_mul]; omega
        have hj : 0<j := by omega
        have h1 := delayed_lower C (fun i => (grid G V Q h i).1) (T h) j G (fun i => (ih i).1)
        have h2 := delayed_upper C (fun i => (grid G V Q h i).2) (T h) (j+1) V (fun i => (ih i).2)
        have h3 := delayed_upper C (fun i => (grid G V Q h i).2) (T h) (j+1) G (fun i => (ih i).2)
        have h4 := delayed_lower C (fun i => (grid G V Q h i).1) (T h) j V (fun i => (ih i).1)
        have hlow := clipped_difference_lower C _ _ _ _ h1 h2
        have hhigh := clipped_difference_upper C _ _ _ _ h3 h4
        change C*lowN G V j (grid G V Q h)≤
          delayed (T h) j G-delayed (T h) (j+1) V at hlow
        change delayed (T h) (j+1) G-delayed (T h) j V≤
          C*highN G V j (grid G V Q h) at hhigh
        have hL := lower_increment C (j+1) (lowN G V j (grid G V Q h))
          (T (h+1) (j+1)-T (h+1) j) (by omega) (Nat.le_trans hlow (cellLo h j ha))
        have hU := upper_increment C j (highN G V j (grid G V Q h))
          (T (h+1) (j+1)-T (h+1) j) hj (Nat.le_trans (cellHi h j ha) hhigh)
        rw [double_grid_cell G V Q h j ha]
        simp only [Nat.mul_add]
        have he := Nat.add_sub_of_le (mono (h+1) j)
        constructor
        · exact Nat.le_trans (Nat.add_le_add ij.1 hL) (Nat.le_of_eq he)
        · exact Nat.le_trans (Nat.le_of_eq he.symm) (Nat.add_le_add ij.2 hU)

private theorem delayed_mono (f : Nat→Nat) (i j s : Nat)
    (hij : i≤j) (hf : ∀ a b,a≤b → f a≤f b) :
    delayed f i s≤delayed f j s := by
  by_cases hi : s≤i
  · have hj : s≤j := by omega
    simpa [delayed,hi,hj] using hf (i-s) (j-s) (by omega)
  · simp [delayed,hi]

/-- Uniform interval density bound from the two endpoints, not just
    a single evaluation in its middle: if t*d(t) ≤ I(t-G)-I(t-V),
    then lo*d(t) ≤ C*[upper(hi-G)-lower(lo-V)]. -/
theorem density_endpoint_cap (G V C lo hi t d : Nat)
    (L U T : Nat→Nat) (hlo : lo≤t) (hhi : t≤hi)
    (hL : ∀ j,C*L j≤T j) (hU : ∀ j,T j≤C*U j)
    (mono : ∀ i j,i≤j → T i≤T j)
    (dens : t*d≤delayed T t G-delayed T t V) :
    lo*d≤C*(delayed U hi G-delayed L lo V) := by
  have h1 := delayed_mono T lo t V hlo mono
  have h2 := delayed_mono T t hi G hhi mono
  have h3 := delayed_lower C L T lo V hL
  have h4 := delayed_upper C U T hi G hU
  have h5 := clipped_difference_upper C _ _ _ _
    (Nat.le_trans h2 h4) (Nat.le_trans h3 h1)
  exact Nat.le_trans (Nat.mul_le_mul_right d hlo) (Nat.le_trans dens h5)

/- Independent finite Nat/Frac evaluation of the full F18 proof
   checker. Array evaluator has no external I/O. The general envelope
   theorem above concerns the abstract recursive grid; this efficient
   realization is checked by agreement with the pinned JS result. -/

structure Frac where
  n : Nat
  d : Nat
  deriving Repr, Inhabited
def fr (a : Nat) (b : Nat := 1) : Frac := ⟨a,b⟩
def fmul (a b : Frac) : Frac := ⟨a.n*b.n,a.d*b.d⟩
def fdiv (a b : Frac) : Frac := ⟨a.n*b.d,a.d*b.n⟩
def flt (a b : Frac) : Bool := a.n*b.d < b.n*a.d
def fmin (a b : Frac) : Frac := if flt a b then a else b
def up (Q : Nat) (a : Frac) : Nat := ceilDiv (Q*a.n) a.d

def M : Nat := 20000
def Q : Nat := 10^16
def A : Nat := 5400
def B : Nat := 5440
def G : Nat := 740
def S : Nat := 4700
def target : Nat := 10600
def H : Nat := 7
def LO : Nat := M-B
def HI : Nat := M-A
def Vc : Nat := target-A
def LA : Nat := M/2-B-20
def D0 : Frac := fr (H*S-HI) S

def penaltyCell (j : Nat) : Nat :=
  let su := LA-j-1
  let cap := fr 2284 1000
  let F := if G≤su then
    if su≤3*G then fmin cap (fr (2*G) su)
    else if su<4*G then fmin (fr 2 3) (fr (23*G) (10*su))
    else fr 575 1000
    else cap
  up Q (fdiv (fmul F (fr (S-j) (S*j))) D0)

def pen : Nat := ((List.range (S-G)).map (fun j => penaltyCell (j+G))).sum

def arrayAt (arr : Array Nat) (j s : Nat) : Nat :=
  if s≤j then arr[j-s]! else 0

def buildRow (V k : Nat) (prev : Array Nat×Array Nat) : Array Nat×Array Nat :=
  (List.range (HI+1)).foldl (fun (st : Array Nat×Array Nat) j =>
    if j≤k*G then (st.1.push 0,st.2.push 0)
    else
      let un := arrayAt prev.2 j G-arrayAt prev.1 (j-1) V
      let ln := arrayAt prev.1 (j-1) G-arrayAt prev.2 j V
      (st.1.push (st.1[j-1]!+ln/j),
       st.2.push (st.2[j-1]!+ceilDiv un (j-1)))) (#[],#[])

def densityCaps (V kmax : Nat) : Array Frac :=
  ((List.range kmax).foldl (fun (st : (Array Nat×Array Nat)×Array Frac) h =>
    let dn := arrayAt st.1.2 HI G-arrayAt st.1.1 LO V
    let new := buildRow V (h+1) st.1
    (new,st.2.push (fr (dn*M) (Q*LO))))
    ((Array.replicate (HI+1) Q,Array.replicate (HI+1) Q),#[])).2

def badCosts : List Nat :=
  let capped := densityCaps Vc 4
  let any := densityCaps M 6
  (List.range 6).map (fun j =>
    let h := j+1
    let den := if h=1 ∨ 5≤h then any[j]! else capped[j]!
    let w := fmin (fr 1) (fdiv (fr (H-h)) D0)
    up Q (fmul (fmul (fr (4*G) M) den) w))

def totalBudget : Nat×List Nat×Nat :=
  (pen,badCosts,549*Q/1000-pen-badCosts.sum)

def pinnedBad : List Nat :=
  [2032967032967033,2747252748157,31797657828098,266743474148278,
    1009368375500405,137356530749888]

/-- Fixed exact certificate arithmetic and strict normalized margin. -/
theorem pinned_net_certificate :
    549*Q/1000-1795061729135693-pinnedBad.sum=213957946922448 ∧
    1000*213957946922448>16*Q := by decide

/-- Endpoint log lower bound 1/136 implies the advertised coefficient:
    (.016)/(3γ*136) ≥ .001. Integer cross multiplication. -/
theorem dedup_constant :
    (16:Nat)*1000*20000≥1000*3*740*136 := by decide

#eval totalBudget

end F18TwoEndpointGrid

