import Std
import Lean

/-!
F13 necessary well-factorable support and sign-coherent arithmetic difference.

Exponents, scales and weights are integers after a common denominator has
been cleared. Doubled cut positions are essential: a gap of one integer
unit is visible at the half-unit midpoint. Thus the support theorem applies
to all rational/rescaled real-cut geometry, not merely integer samples.
No sieve level, Chen lower bound, or log inequality is assumed verified by
Lean here.
-/
namespace GoldbachEF13

def twoPrimeCutOK (x y theta u : Int) : Prop :=
  ∃ e : Int, (e=0 ∨ e=x ∨ e=y ∨ e=x+y) ∧
    2*e≤u ∧ 2*(x+y-e)≤2*theta-u

/-- Exact gap criterion for coverage of every doubled cut. With integer
coordinates x,y,theta, a failing continuous cut always has a half-unit
witness; hence this is the rational/real interval gap condition, not
a finite check at the coarser integer grid. -/
theorem twoPrimeSupportIff (x y theta : Int)
    (hx : 0≤x) (hxy : x≤y) (hd : x+y≤theta) :
    (∀ u : Int,0≤u→u≤2*theta→twoPrimeCutOK x y theta u) ↔
      max x (y-x)≤theta-x-y := by
  let g := theta-x-y
  have hg : 0≤g := by dsimp [g]; omega
  constructor
  · intro H
    have h1 : x≤g := by
      by_cases hn : x≤g
      · exact hn
      · exfalso
        have hpos : 0≤2*g+1 := by omega
        have hbound : 2*g+1≤2*theta := by dsimp [g] at *; omega
        obtain ⟨e,he,hlo,hhi⟩ := H (2*g+1) hpos hbound
        rcases he with rfl | rfl | rfl | rfl <;> dsimp [g] at * <;> omega
    have h2 : y-x≤g := by
      by_cases hn : y-x≤g
      · exact hn
      · exfalso
        have hpos : 0≤2*(x+g)+1 := by omega
        have hbound : 2*(x+g)+1≤2*theta := by dsimp [g] at *; omega
        obtain ⟨e,he,hlo,hhi⟩ := H (2*(x+g)+1) hpos hbound
        rcases he with rfl | rfl | rfl | rfl <;> dsimp [g] at * <;> omega
    dsimp [g] at *
    omega
  · intro H u hu hU
    have h1 : x≤g := by dsimp [g]; omega
    have h2 : y-x≤g := by dsimp [g]; omega
    by_cases h0 : u<2*x
    · refine ⟨0,Or.inl rfl,by omega,?_⟩
      dsimp [g] at *; omega
    · by_cases hY : u<2*y
      · refine ⟨x,Or.inr (Or.inl rfl),by omega,?_⟩
        dsimp [g] at *; omega
      · by_cases hD : u<2*(x+y)
        · refine ⟨y,Or.inr (Or.inr (Or.inl rfl)),by omega,?_⟩
          dsimp [g] at *; omega
        · exact ⟨x+y,Or.inr (Or.inr (Or.inr rfl)),by omega,by omega⟩

/-- The 4/3 necessary modulus exponent obstruction for two-prime support. -/
theorem twoPrimeNecessaryLevel (x y theta : Int)
    (hx : 0≤x) (hxy : x≤y) (hd : x+y≤theta)
    (H : ∀u : Int,0≤u→u≤2*theta→twoPrimeCutOK x y theta u) :
    4*(x+y)≤3*theta := by
  have h := (twoPrimeSupportIff x y theta hx hxy hd).mp H
  omega

/-- The bound is sharp as a *support cover*, at x:y=1:2. This does not
characterize existence of arbitrary coefficient convolution systems. -/
theorem twoPrimeSupportSharp (g : Int) (hg : 0≤g) :
    ∀u : Int,0≤u→u≤2*(4*g)→twoPrimeCutOK g (2*g) (4*g) u := by
  apply (twoPrimeSupportIff g (2*g) (4*g) hg (by omega) (by omega)).mpr
  omega

def singlePrimeCutOK (x theta u : Int) : Prop :=
  ∃ e : Int,(e=0∨e=x) ∧ 2*e≤u ∧ 2*(x-e)≤2*theta-u

/-- A coefficient supported on a single prime of exponent x has necessary
double-factorable support level theta>=2x, exactly. -/
theorem singlePrimeSupportIff (x theta : Int) (hx : 0≤x) (hd : x≤theta) :
    (∀u : Int,0≤u→u≤2*theta→singlePrimeCutOK x theta u) ↔ 2*x≤theta := by
  constructor
  · intro H
    by_cases hn : 2*x≤theta
    · exact hn
    · exfalso
      obtain ⟨e,he,h1,h2⟩ := H (2*(theta-x)+1) (by omega) (by omega)
      rcases he with rfl | rfl <;> omega
  · intro H u hu hU
    by_cases h : u<2*x
    · exact ⟨0,Or.inl rfl,by omega,by omega⟩
    · exact ⟨x,Or.inr rfl,by omega,by omega⟩

/-- Equal three-way level split forces at most two nonempty blocks for two
indexed prime factors. This theorem verifies the explicit allocation into
three positions, including both primes in the same block. -/
def block (x y : Int) (ix iy j : Fin 3) : Int :=
  (if ix=j then x else 0)+(if iy=j then y else 0)

private theorem finThree (i : Fin 3) : i=0 ∨ i=1 ∨ i=2 := by
  have hv : i.val=0 ∨ i.val=1 ∨ i.val=2 := by omega
  rcases hv with hh | hh | hh
  · left; exact Fin.ext hh
  · right; left; exact Fin.ext hh
  · right; right; exact Fin.ext hh

theorem triplyFactorableTwoPrimeSupport (x y theta : Int) (ix iy : Fin 3)
    (H : ∀ j:Fin 3,3*block x y ix iy j≤theta) :
    3*(x+y)≤2*theta := by
  have h0 := H 0
  have h1 := H 1
  have h2 := H 2
  rcases finThree ix with rfl | rfl | rfl <;>
    rcases finThree iy with rfl | rfl | rfl <;>
      simp [block] at h0 h1 h2 <;> omega

/-- Single-prime three-way support must fit one of the equal blocks. -/
theorem triplyFactorablePrimeSupport (x theta : Int) (ix : Fin 3)
    (H : ∀ j:Fin 3,3*block x 0 ix ix j≤theta) : 3*x≤theta := by
  have h := H ix
  simpa [block] using h

/-- Chen-range semiprime marginal ratio >=4/3 in exact scaled coordinates:
L=1 unit, d=L/25, half=c=L/2, L/8<=x<=c. The two other coordinates of the
deleted balanced triple are v=max(d,c-x) and w=L-x-v, so log(w/v)>=log(4/3)
by external monotonicity of log. This proves the rational geometric input. -/
theorem chenMarginalRatio (L d c x : Int) (hL : 0<L)
    (hd : 25*d=L) (hc : 2*c=L) (hx : L≤8*x) (hxc : x≤c) :
    let v:= max d (c-x)
    let w:=L-x-v
    0<v ∧ 3*w≥4*v := by
  dsimp only
  by_cases h : d≤c-x
  · rw [Int.max_eq_right h]
    omega
  · rw [Int.max_eq_left (by omega)]
    omega

/-! Exact finite sign-coherent sample difference. D is the positive
denominator/scale of relative weights; G,H are the similarly scaled
nonnegative boost and deletion coefficients. -/
structure Record where
  k : Nat
  weight : Int
  boost : Int
  delete : Int
  chen : Bool

def muSign (k : Nat) : Int := if k%2=0 then 1 else -1

def relativeChange (D : Int) (p : Record) : Int :=
  if p.k=1 then -D else if p.k=2 then p.boost else if p.k=3 then -p.delete else 0

def coherent (D : Int) (p : Record) : Int := muSign p.k*relativeChange D p

/-- The sign coherence is exact BEFORE summation: μ(P)(v−1) equals D, boost,
delete or zero respectively in the one-, two-, three- and other-factor
sectors. Retains the original record multiplicities. -/
theorem coherentDifference (D : Int) (p : Record) :
    coherent D p=if p.k=1 then D else if p.k=2 then p.boost else if p.k=3 then p.delete else 0 := by
  unfold coherent relativeChange muSign
  by_cases h1 : p.k=1
  · simp [h1]
  · by_cases h2 : p.k=2
    · simp [h1,h2]
    · by_cases h3 : p.k=3
      · simp [h1,h2,h3]
      · simp [h1,h2,h3]

private theorem coherentNonneg (D : Int) (p : Record)
    (hD : 0≤D) (hg : 0≤p.boost) (hh : 0≤p.delete) : 0≤coherent D p := by
  rw [coherentDifference]
  split <;> first | exact hD | split <;> first | exact hg | split <;> omega

def differenceSum (D : Int) : List Record→Int
  | []=>0
  | p::ps=>p.weight*coherent D p+differenceSum D ps

def chenMass : List Record→Int
  | []=>0
  | p::ps=>(if p.chen then p.weight else 0)+chenMass ps

def Admissible (D : Int) (ps : List Record) : Prop :=
    ∀ p∈ps,0≤p.weight ∧ 0≤p.boost ∧ 0≤p.delete ∧
      (p.chen=true→p.k=1 ∨ (p.k=2 ∧ D≤8*p.boost))

/-- Exact finite assembly of the F13 sign-coherent lower bound:
if Chen-selected records have prime or eligible semiprime kind and
the boost>=1/8, then the signed DIFFERENCE controls their mass.
No positivity of the original or modified signed sum separately is asserted. -/
theorem coherentChenLower (D : Int) (ps : List Record) (hD : 0≤D)
    (h : Admissible D ps) :
    D*chenMass ps≤8*differenceSum D ps := by
  induction ps with
  | nil => simp [chenMass,differenceSum]
  | cons p ps ih =>
    obtain ⟨hw,hb,hd,hc⟩ := h p (by simp)
    have ht := ih (fun q hq=>h q (List.mem_cons_of_mem p hq))
    have hp : D*(if p.chen then p.weight else 0)≤8*(p.weight*coherent D p) := by
      by_cases hc' : p.chen=true
      · rw [if_pos hc']
        rcases hc hc' with hp | ⟨hp,hm⟩
        · rw [coherentDifference,hp]
          simp only [↓reduceIte]
          have hn := Int.mul_nonneg hD hw
          rw [Int.mul_comm p.weight D]
          omega
        · rw [coherentDifference,hp]
          simp only [show (2:Nat)≠1 by decide,↓reduceIte]
          have H := Int.mul_le_mul_of_nonneg_right hm hw
          rw [show (8*p.boost)*p.weight=8*(p.weight*p.boost) by ac_rfl] at H
          exact H
      · rw [if_neg hc',Int.mul_zero]
        exact Int.mul_nonneg (by decide) (Int.mul_nonneg hw (coherentNonneg D p hD hb hd))
    simp only [chenMass,differenceSum,Int.mul_add]
    omega

end GoldbachEF13
