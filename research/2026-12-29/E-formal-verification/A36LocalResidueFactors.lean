import Std
import Lean

/-!
A36 elementary algebra. Local singular-series factors are represented by
unnormalized integer numerator/denominator pairs and exact cross products
with proved positive denominators, not floating-point approximations.
No Euler-product convergence, prime-pair asymptotic, or Mellin calculation.
-/
namespace GoldbachEA36

abbrev Fraction := Int × Int

def fracMul (x y : Fraction) : Fraction :=
  (x.1*y.1, x.2*y.2)

def fracProd : List Fraction → Fraction
  | [] => (1,1)
  | x::xs => fracMul x (fracProd xs)

/-- At a fixed prime p, the one-root (exceptional) and two-root factors. -/
def singularLocal (p : Int) (exceptional : Bool) : Fraction :=
  if exceptional then (p,p-1) else (p*(p-2),(p-1)*(p-1))

/-- A36 (36.11) local residue multiplier at s=0, after extraction of zeta.
For generic p: (1+1/(p-2))*(1-1/p), written as the exact raw fraction. -/
def residueLocal (p : Int) (exceptional : Bool) : Fraction :=
  if exceptional then (p-1,p)
  else ((p-2+1)*(p-1), (p-2)*p)

def allowed (p : Int) (exceptional : Bool) :=
  2≤p ∧ (exceptional=false → 2<p)

theorem singularDenominator (p : Int) (e : Bool) (h : allowed p e) :
    0 < (singularLocal p e).2 := by
  cases e
  · simp only [singularLocal, Bool.false_eq_true, ↓reduceIte]
    exact Int.mul_pos (by have := h.1; omega) (by have := h.1; omega)
  · simp only [singularLocal, ↓reduceIte]
    have := h.1
    omega

theorem residueDenominator (p : Int) (e : Bool) (h : allowed p e) :
    0 < (residueLocal p e).2 := by
  cases e
  · simp only [residueLocal, Bool.false_eq_true, ↓reduceIte]
    have hp := h.2 rfl
    exact Int.mul_pos (by omega) (by omega)
  · simp only [residueLocal, ↓reduceIte]
    have := h.1
    omega

/-- Each exact local A36 residue factor cancels its singular-series factor. -/
theorem localResidueCancellation (p : Int) (e : Bool) :
    (fracMul (singularLocal p e) (residueLocal p e)).1 =
    (fracMul (singularLocal p e) (residueLocal p e)).2 := by
  cases e
  · simp only [fracMul,singularLocal,residueLocal,Bool.false_eq_true,↓reduceIte]
    rw [show p-2+1=p-1 by omega]
    ac_rfl
  · simp only [fracMul,singularLocal,residueLocal,↓reduceIte]
    exact Int.mul_comm p (p-1)

/-- Change from two roots to one root at an additional odd prime.
This is exact equality after multiplication by the two positive denominators. -/
theorem localExceptionalRatio (p : Int) :
    (singularLocal p true).1 * (singularLocal p false).2 * (p-2) =
    (singularLocal p true).2 * (singularLocal p false).1 * (p-2+1) := by
  simp only [singularLocal,↓reduceIte,Bool.false_eq_true]
  rw [show p-2+1=p-1 by omega]
  ac_rfl

/-- Denominator positivity for a product of arbitrary local rational factors. -/
theorem fractionDenPos (xs : List Fraction) (hn : ∀ x ∈ xs, 0 < x.2) :
    0 < (fracProd xs).2 := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    change 0 < x.2*(fracProd xs).2
    apply Int.mul_pos (hn x (by simp))
    exact ih (fun y hy => hn y (List.mem_cons_of_mem x hy))

theorem productDenominators (xs : List (Int × Bool))
    (h : ∀ x ∈ xs, allowed x.1 x.2) :
    0 < (fracProd (xs.map (fun x => singularLocal x.1 x.2))).2 ∧
    0 < (fracProd (xs.map (fun x => residueLocal x.1 x.2))).2 := by
  constructor
  · apply fractionDenPos
    intro y hy
    obtain ⟨z,hz,rfl⟩ := List.mem_map.mp hy
    exact singularDenominator z.1 z.2 (h z hz)
  · apply fractionDenPos
    intro y hy
    obtain ⟨z,hz,rfl⟩ := List.mem_map.mp hy
    exact residueDenominator z.1 z.2 (h z hz)

/-- Every finite collection of allowed primes has exact product cancellation.
With productDenominators this is equality to the rational number 1. -/
theorem finiteResidueCancellation (xs : List (Int × Bool)) :
    (fracMul (fracProd (xs.map (fun x => singularLocal x.1 x.2)))
             (fracProd (xs.map (fun x => residueLocal x.1 x.2)))).1 =
    (fracMul (fracProd (xs.map (fun x => singularLocal x.1 x.2)))
             (fracProd (xs.map (fun x => residueLocal x.1 x.2)))).2 := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    let s := singularLocal x.1 x.2
    let r := residueLocal x.1 x.2
    let S := fracProd (xs.map (fun x => singularLocal x.1 x.2))
    let R := fracProd (xs.map (fun x => residueLocal x.1 x.2))
    change (s.1*S.1)*(r.1*R.1)=(s.2*S.2)*(r.2*R.2)
    change S.1*R.1=S.2*R.2 at ih
    have h : s.1*r.1=s.2*r.2 := localResidueCancellation x.1 x.2
    calc
      (s.1*S.1)*(r.1*R.1) = (s.1*r.1)*(S.1*R.1) := by ac_rfl
      _ = (s.2*r.2)*(S.2*R.2) := by rw [h,ih]
      _ = (s.2*S.2)*(r.2*R.2) := by ac_rfl

/-- Local exclusion and line parametrization use the gcd=1 cancellation.
Kept private here: the same coprime cancellation was covered in A34A35. -/
private theorem cancel {p b u : Int} (h : p.natAbs.gcd b.natAbs=1)
    (hm : p ∣ b*u) : p ∣ u := by
  apply Int.natAbs_dvd_natAbs.mp
  have hh := Int.natAbs_dvd_natAbs.mpr hm
  rw [Int.natAbs_mul, Nat.mul_comm] at hh
  have h' := Nat.dvd_mul_gcd_iff_dvd_mul.mpr hh
  simpa [h] using h'

/-- If a slope divides the first coefficient and the shift, the second variable
must have this divisor. Both signs covered by allowing signed y. -/
theorem slopeAdmissibility {p a b x y n d : Int}
    (ha : p ∣ a) (hn : p ∣ n) (hc : p.natAbs.gcd b.natAbs=1)
    (h : a*x+b*y=n*d) : p∣y := by
  have h1 := Int.dvd_trans ha (Int.dvd_mul_right a x)
  have h2 := Int.dvd_trans hn (Int.dvd_mul_right n d)
  rw [←h] at h2
  have h3 := Int.dvd_sub h2 h1
  rw [show a*x+b*y-a*x=b*y by omega] at h3
  exact cancel hc h3

/-- For an allowed slope prime, coincident roots occur precisely when it divides
the source shift, once the first form already vanishes. -/
theorem localCoincidence {p a b x y c : Int} (hc : p.natAbs.gcd b.natAbs=1)
    (hx : p∣x) (he : a*x+b*y=c) : (p∣y) ↔ (p∣c) := by
  have h1 := Int.dvd_trans hx (Int.dvd_mul_left a x)
  constructor
  · intro hy
    rw [←he]
    exact Int.dvd_add h1 (Int.dvd_trans hy (Int.dvd_mul_left b y))
  · intro ht
    rw [←he] at ht
    have hh := Int.dvd_sub ht h1
    rw [show a*x+b*y-a*x=b*y by omega] at hh
    exact cancel hc hh

/-- If p divides the slope but not the shift, the constant form is always a unit. -/
theorem constantFormUnit {p a b x y c : Int}
    (ha : p∣a) (hc : ¬ p∣c) (he : a*x+b*y=c) : ¬ p∣y := by
  intro hy
  apply hc
  rw [←he]
  exact Int.dvd_add (Int.dvd_trans ha (Int.dvd_mul_right a x))
    (Int.dvd_trans hy (Int.dvd_mul_left b y))

/-- For a unit slope modulo p, any two roots of the same affine form coincide
modulo p. No use of a finite search or numerical primality check. -/
theorem affineRootUnique {p b l0 u v : Int} (hc : p.natAbs.gcd b.natAbs=1)
    (hu : p ∣ l0+b*u) (hv : p ∣ l0+b*v) : p∣u-v := by
  have h := Int.dvd_sub hu hv
  rw [show l0+b*u-(l0+b*v)=b*(u-v) by rw [Int.mul_sub]; omega] at h
  exact cancel hc h

/-- Existence of a root from a modular inverse certificate (independent of
existence of a prime value of the affine form). -/
theorem affineRootExists {p b l0 inv : Int} (hi : p∣b*inv-1) :
    ∃ u : Int, p ∣ l0+b*u := by
  refine ⟨-inv*l0, ?_⟩
  have hh := Int.dvd_trans hi (Int.dvd_mul_right (b*inv-1) (-l0))
  rw [show (b*inv-1)*(-l0)=l0+b*(-inv*l0) by
    simp only [Int.sub_mul,Int.one_mul,Int.mul_neg,Int.neg_mul,Int.mul_assoc]
    omega] at hh
  exact hh

/-- All integral solutions of a*x+b*y=c lie on the expected affine arithmetic
line, once one reference solution is supplied. Signed y handles the minus form. -/
theorem affineLine {a b c x y x0 y0 : Int} (hb : b≠0)
    (hc : b.natAbs.gcd a.natAbs=1)
    (h : a*x+b*y=c) (h0 : a*x0+b*y0=c) :
    ∃ k : Int, x=x0+b*k ∧ y=y0-a*k := by
  have he : a*(x-x0)=b*(y0-y) := by
    rw [Int.mul_sub,Int.mul_sub]
    omega
  have hx : b∣x-x0 := cancel hc (he ▸ Int.dvd_mul_right b (y0-y))
  obtain ⟨k,hk⟩ := hx
  refine ⟨k, by omega, ?_⟩
  rw [hk] at he
  have ht : b*(a*k) = a*(b*k) := by ac_rfl
  rw [←ht] at he
  have hy := Int.eq_of_mul_eq_mul_left hb he
  omega

/-- A36 line parametrization gives the physical step g*a*b = lcm(v,w)
when positive slopes a,b are coprime and v=g*a, w=g*b. -/
theorem physicalStep (a b g x0 k : Int) :
    (g*a)*(x0+b*k)-(g*a)*x0=(g*a*b)*k := by
  rw [Int.mul_add]
  have h : (g*a)*(b*k)=(g*a*b)*k := by ac_rfl
  rw [h]
  omega


/-- Squarefree subset choices with signed weights, retaining multiplicity.
When ps is the list of distinct prime factors of a positive B, this is exactly
the usual squarefree-divisor Möbius expansion. -/
def mobiusChoices : List Int → List (Int × Int)
  | [] => [(1,1)]
  | p::ps => mobiusChoices ps ++ (mobiusChoices ps).map (fun z => (p*z.1,-z.2))

def signsTotal (xs : List (Int × Int)) : Int := (xs.map Prod.snd).sum

theorem signsAppend (xs ys : List (Int × Int)) :
    signsTotal (xs++ys) = signsTotal xs + signsTotal ys := by
  induction xs with
  | nil => simp [signsTotal]
  | cons z xs ih =>
    change z.2+signsTotal (xs++ys)=(z.2+signsTotal xs)+signsTotal ys
    rw [ih]; omega

theorem signsFlip (p : Int) (xs : List (Int × Int)) :
    signsTotal (xs.map (fun z => (p*z.1,-z.2))) = -signsTotal xs := by
  induction xs with
  | nil => simp [signsTotal]
  | cons z xs ih =>
    change -z.2+signsTotal (xs.map (fun w => (p*w.1,-w.2))) =
      -(z.2+signsTotal xs)
    rw [ih]
    omega

/-- The off-slope main model residue vanishes whenever there is any slope
prime. This is the finite signed squarefree-selection identity. -/
theorem offSlopeMobiusCancellation (ps : List Int) :
    signsTotal (mobiusChoices ps) = if ps=[] then 1 else 0 := by
  cases ps with
  | nil => decide
  | cons p ps =>
    simp only [mobiusChoices,signsAppend,signsFlip]
    simp; omega

/-- Restricted squarefree choices: only entries dividing the shift may be
selected. For a distinct prime-factor list this models sum_{t|B,t|n} mu(t). -/
def restrictedChoices (n : Int) : List Int → List (Int × Int)
  | [] => [(1,1)]
  | p::ps =>
    if p∣n then restrictedChoices n ps ++
        (restrictedChoices n ps).map (fun z => (p*z.1,-z.2))
    else restrictedChoices n ps

theorem restrictedMobiusIndicator (n : Int) (ps : List Int) :
    signsTotal (restrictedChoices n ps) = if (∀ p ∈ ps, ¬p∣n) then 1 else 0 := by
  induction ps with
  | nil => simp [restrictedChoices,signsTotal]
  | cons p ps ih =>
    by_cases hp : p∣n
    · have ha : ¬ (∀ q ∈ p::ps, ¬ q∣n) := by
        intro h; exact h p (by simp) hp
      simp [restrictedChoices,hp,ha,signsAppend,signsFlip]; omega
    · have he : (∀ q ∈ p::ps, ¬q∣n) ↔ (∀ q ∈ ps, ¬q∣n) := by
        constructor
        · intro h q hq
          exact h q (List.mem_cons_of_mem p hq)
        · intro h q hq
          rcases List.mem_cons.mp hq with rfl | hq
          · exact hp
          · exact h q hq
      simp [restrictedChoices,hp,he,ih]

/-- Generic p=2 has the vanishing singular factor (its denominator is 1). -/
theorem parityObstruction : singularLocal 2 false=(0,1) := by decide

end GoldbachEA36
