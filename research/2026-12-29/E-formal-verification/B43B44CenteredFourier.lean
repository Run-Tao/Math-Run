import Std
import Lean

/-!
B43 centered signed Fourier algebra. Exponents and coefficients are integers.
The full finite Laurent factorization is an exact list identity retaining
multiplicities, independent of a choice of analytic Fourier character.
No Fourier integral, sine inequality, or prime estimate is asserted.
-/
namespace GoldbachEB43

abbrev Term := Int×Int

def centeredTerms : List Int → List Term
  | [] => [(0,1)]
  | a::xs => (centeredTerms xs).map (fun z => (a+z.1,z.2)) ++
      (centeredTerms xs).map (fun z => (-a+z.1,-z.2))

def ordinaryTerms : List Int → List Term
  | [] => [(0,1)]
  | a::xs => ordinaryTerms xs ++ (ordinaryTerms xs).map (fun z => (a+z.1,-z.2))

def total : List Int→Int
  | [] => 0
  | a::xs => a+total xs

def groupMul : List Term→List Term→List Term
  | [], _ => []
  | x::xs, ys => (ys.map (fun y => (x.1+y.1,x.2*y.2))) ++ groupMul xs ys

def factorProduct : List Int→List Term
  | [] => [(0,1)]
  | a::xs => groupMul [(a,1),(-a,-1)] (factorProduct xs)

/-- Exact finite group-ring product ∏(X^a−X^(−a)).
This identity retains all subset multiplicities including repeated exponents. -/
theorem centeredLaurentProduct (xs : List Int) :
    centeredTerms xs=factorProduct xs := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    simp [centeredTerms,factorProduct,groupMul,ih,Int.neg_mul]

/-- Explicit centered exponent total−2 sum(selected), with the ordinary
subset sign, in the same order as the Laurent expansion. -/
theorem centeredFromOrdinary (xs : List Int) :
    centeredTerms xs=(ordinaryTerms xs).map (fun z => (total xs-2*z.1,z.2)) := by
  induction xs with
  | nil => decide
  | cons a xs ih =>
    simp only [centeredTerms,ordinaryTerms,total,ih,List.map_append,List.map_map]
    have h1 : (fun z : Term => (a+(total xs-2*z.1),z.2)) =
        (fun z : Term => (a+total xs-2*z.1,z.2)) := by
      funext z; congr 1; omega
    have h2 : (fun z : Term => (-a+(total xs-2*z.1),-z.2)) =
        (fun z : Term => (a+total xs-2*(a+z.1),-z.2)) := by
      funext z; congr 1; omega
    simp only [Function.comp_def]
    rw [h1,h2]

theorem centeredMultiplicity (xs : List Int) :
    (centeredTerms xs).length=2^xs.length := by
  induction xs with
  | nil => decide
  | cons a xs ih =>
    simp [centeredTerms,ih,Nat.pow_succ,Nat.mul_two]

theorem signsUnit (xs : List Int) (z : Term) (hz : z∈centeredTerms xs) :
    z.2=1 ∨ z.2= -1 := by
  induction xs generalizing z with
  | nil =>
    simp [centeredTerms] at hz
    rw [hz]
    decide
  | cons a xs ih =>
    simp only [centeredTerms,List.mem_append] at hz
    rcases hz with hz | hz
    · obtain ⟨w,hw,he⟩ := List.mem_map.mp hz
      rw [←he]
      exact ih w hw
    · obtain ⟨w,hw,he⟩ := List.mem_map.mp hz
      rw [←he]
      have h := ih w hw
      omega

def signedEval (zs : List Term) (f : Int→Int) : Int :=
  (zs.map (fun z => z.2*f z.1)).sum

def E (xs : List Int) (f : Int→Int) : Int := signedEval (centeredTerms xs) f

private theorem appendEval (zs ws : List Term) (f : Int→Int) :
    signedEval (zs++ws) f=signedEval zs f+signedEval ws f := by
  induction zs with
  | nil => simp [signedEval]
  | cons z zs ih =>
    change z.2*f z.1+signedEval (zs++ws) f=(z.2*f z.1+signedEval zs f)+signedEval ws f
    rw [ih]; omega

private theorem shiftEval (zs : List Term) (a : Int) (f : Int→Int) :
    signedEval (zs.map (fun z => (a+z.1,z.2))) f =
    signedEval zs (fun x => f (a+x)) := by
  induction zs with
  | nil => rfl
  | cons z zs ih =>
    change z.2*f (a+z.1)+signedEval (zs.map (fun z => (a+z.1,z.2))) f =
      z.2*f (a+z.1)+signedEval zs (fun x => f (a+x))
    rw [ih]

private theorem shiftNegEval (zs : List Term) (a : Int) (f : Int→Int) :
    signedEval (zs.map (fun z => (a+z.1,-z.2))) f =
    -signedEval zs (fun x => f (a+x)) := by
  induction zs with
  | nil => simp [signedEval]
  | cons z zs ih =>
    change (-z.2)*f (a+z.1)+signedEval (zs.map (fun z => (a+z.1,-z.2))) f =
      -(z.2*f (a+z.1)+signedEval zs (fun x => f (a+x)))
    rw [ih,Int.neg_mul]; omega

theorem Econs (a : Int) (xs : List Int) (f : Int→Int) :
    E (a::xs) f= E xs (fun x => f (a+x))-E xs (fun x => f (-a+x)) := by
  unfold E
  rw [centeredTerms,appendEval,shiftEval,shiftNegEval]
  omega

theorem Eadd (xs : List Int) (f g : Int→Int) :
    E xs (fun x => f x+g x)=E xs f+E xs g := by
  induction xs generalizing f g with
  | nil => simp [E,signedEval,centeredTerms]
  | cons a xs ih =>
    rw [Econs,Econs,Econs]
    simp only [ih]
    omega

theorem Esub (xs : List Int) (f g : Int→Int) :
    E xs (fun x => f x-g x)=E xs f-E xs g := by
  induction xs generalizing f g with
  | nil => simp [E,signedEval,centeredTerms]
  | cons a xs ih =>
    rw [Econs,Econs,Econs]
    simp only [ih]
    omega

theorem Escale (xs : List Int) (f : Int→Int) (c : Int) :
    E xs (fun x => c*f x)=c*E xs f := by
  induction xs generalizing f with
  | nil => simp [E,signedEval,centeredTerms]
  | cons a xs ih =>
    rw [Econs,Econs]
    simp only [ih,Int.mul_sub]

/-- Centered coefficient mass is zero for every nonempty coordinate list. -/
theorem centeredMassZero (a : Int) (xs : List Int) (c : Int) :
    E (a::xs) (fun _ => c)=0 := by
  rw [Econs]
  omega

/-- Centered first moment vanishes for every list with at least two
coordinates; a singleton has moment 2a and is deliberately excluded. -/
theorem centeredLinearZero (a b : Int) (xs : List Int) :
    E (a::b::xs) (fun x=>x)=0 := by
  rw [Econs]
  rw [Eadd (b::xs) (fun _ => a) (fun x => x),
      Eadd (b::xs) (fun _ => -a) (fun x => x),
      centeredMassZero,centeredMassZero]
  omega

def paritySign : Nat→Int
  | 0 => 1
  | n+1 => -paritySign n

theorem parityOdd (n : Nat) : paritySign n=if n%2=0 then 1 else -1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    by_cases hn:n%2=0
    · have h:(n+1)%2=1 := by omega
      simp [paritySign,ih,hn,h]
    · have h:(n+1)%2=0 := by omega
      simp [paritySign,ih,hn,h]

/-- Complement on the centered subset list is exact reversal. Every term
maps to its negative exponent and parity-flipped coefficient. -/
theorem centeredComplement (xs : List Int) :
    (centeredTerms xs).reverse = (centeredTerms xs).map
      (fun z => (-z.1,paritySign xs.length*z.2)) := by
  induction xs with
  | nil => decide
  | cons a xs ih =>
    simp only [centeredTerms,List.reverse_append,←List.map_reverse,ih,
      List.map_append,List.map_map,Function.comp_def,List.length_cons,paritySign]
    have h1 : (fun z : Term => (-a + -z.1, -(paritySign xs.length*z.2))) =
      (fun z : Term => (-(a+z.1), -paritySign xs.length*z.2)) := by
      funext z
      rw [Int.neg_mul]
      congr 1; omega
    have h2 : (fun z : Term => (a + -z.1, paritySign xs.length*z.2)) =
      (fun z : Term => (-(-a+z.1), -paritySign xs.length * -z.2)) := by
      funext z
      rw [Int.neg_mul,Int.mul_neg,Int.neg_neg]
      congr 1; omega
    rw [h1,h2]

/-- A direct consequence of the centered difference recursion: reflection
multiplies evaluation by (-1)^K. -/
theorem centeredReflection (xs : List Int) (f : Int→Int) :
    E xs (fun x => f (-x)) = paritySign xs.length*E xs f := by
  induction xs generalizing f with
  | nil => simp [E,signedEval,centeredTerms,paritySign]
  | cons a xs ih =>
    simp only [Econs,List.length_cons,paritySign]
    have h1 : (fun x : Int => f (-(a+x))) =
        (fun x=> (fun t => f (-a+t)) (-x)) := by
      funext x; congr 1; omega
    have h2 : (fun x : Int => f (-(-a+x))) =
        (fun x=> (fun t => f (a+t)) (-x)) := by
      funext x; congr 1; omega
    have hh1 := ih (fun t => f (-a+t))
    have hh2 := ih (fun t => f (a+t))
    rw [h1,h2,hh1,hh2,Int.neg_mul,Int.mul_sub]
    omega

/-- Odd factor count cancels every even functional of the center. -/
theorem oddEvenCancellation (xs : List Int) (hodd : xs.length%2=1)
    (f : Int→Int) (he : ∀ x, f (-x)=f x) : E xs f=0 := by
  have h := centeredReflection xs f
  have hf : (fun x => f (-x))=f := funext he
  rw [hf,parityOdd] at h
  have hp : ¬xs.length%2=0 := by omega
  simp [hp] at h
  omega

def pos (x : Int) : Int := max 0 x
def absI (x : Int) : Int := max x (-x)

def doubledCenterRamp (xs : List Int) : Int := E xs pos

/-- Exactly two times the doubled-coordinate truncated ramp equals the
absolute centered coefficient sum, for at least two coordinates.
If the original threshold is total/2 (unscaled), this is 4 D1. -/
theorem absRampIdentity (a b : Int) (xs : List Int) :
    2*doubledCenterRamp (a::b::xs)=E (a::b::xs) absI := by
  have hf : absI=(fun x : Int => 2*pos x-x) := by
    funext x; unfold absI pos; omega
  rw [hf,Esub,Escale,centeredLinearZero]
  simp [doubledCenterRamp]

theorem oddCenteredRampZero (xs : List Int) (hn : 2≤xs.length)
    (hodd : xs.length%2=1) : doubledCenterRamp xs=0 := by
  cases xs with
  | nil => simp at hn
  | cons a xs =>
    cases xs with
    | nil => simp at hn
    | cons b xs =>
      have h1 := absRampIdentity a b xs
      have h2 := oddEvenCancellation (a::b::xs) hodd absI (by intro x; unfold absI; omega)
      omega

/-- Original half-threshold ramp when 2*c equals the total. This theorem is
explicitly separate from the doubled-coordinate normalization above. -/
theorem ordinaryHalfCenterRamp (a b : Int) (xs : List Int) (c : Int)
    (hc : 2*c=total (a::b::xs)) :
    4*signedEval (ordinaryTerms (a::b::xs)) (fun s=>pos (c-s)) =
      E (a::b::xs) absI := by
  have h := absRampIdentity a b xs
  change 2*signedEval (centeredTerms (a::b::xs)) pos = signedEval (centeredTerms (a::b::xs)) absI at h
  have scale : ∀ zs : List Term,
    signedEval (zs.map (fun z => (total (a::b::xs)-2*z.1,z.2))) pos =
      2*signedEval zs (fun s=>pos (c-s)) := by
    intro zs; induction zs with
    | nil => simp [signedEval]
    | cons z zs ih =>
      change z.2*pos (total (a::b::xs)-2*z.1)+signedEval
        (zs.map (fun z => (total (a::b::xs)-2*z.1,z.2))) pos =
        2*(z.2*pos (c-z.1)+signedEval zs (fun s=>pos (c-s)))
      have he : pos (total (a::b::xs)-2*z.1)=2*pos (c-z.1) := by unfold pos; omega
      rw [he,ih,Int.mul_add]
      have ht : z.2*(2*pos (c-z.1))=2*(z.2*pos (c-z.1)) := by ac_rfl
      rw [ht]
  have hx : signedEval (centeredTerms (a::b::xs)) pos=2*signedEval (ordinaryTerms (a::b::xs)) (fun s=>pos (c-s)) := by
    rw [centeredFromOrdinary]
    exact scale _
  rw [hx] at h
  change 4*signedEval (ordinaryTerms (a::b::xs)) (fun s=>pos (c-s)) =
    signedEval (centeredTerms (a::b::xs)) absI
  omega


/-! B44 infrared product bounds, after clearing common rational denominators.
Pointwise sine bounds are external analytic input, not a Lean assumption about
actual Fourier frequencies. -/

def product : List Int→Int
  | [] => 1
  | x::xs => x*product xs

theorem productNonnegative (xs : List Int) (h : ∀ x∈xs, 0≤x) :
    0≤product xs := by
  induction xs with
  | nil => decide
  | cons x xs ih => exact Int.mul_nonneg (h x (by simp)) (ih (fun y hy=>h y (List.mem_cons_of_mem x hy)))

/-- Products of nonnegative factors preserve coordinatewise domination. -/
theorem productDomination (xs : List (Int×Int)) (h : ∀ z∈xs,0≤z.1 ∧ z.1≤z.2) :
    product (xs.map Prod.fst)≤product (xs.map Prod.snd) := by
  induction xs with
  | nil => simp [product]
  | cons z xs ih =>
    have hz := h z (by simp)
    have hs := ih (fun y hy=>h y (List.mem_cons_of_mem z hy))
    have ht := productNonnegative (xs.map Prod.fst) (by
      intro y hy
      obtain ⟨z,hz,rfl⟩ := List.mem_map.mp hy
      exact (h z (List.mem_cons_of_mem _ hz)).1)
    simp only [List.map_cons,product]
    exact Int.le_trans (Int.mul_le_mul_of_nonneg_right hz.2 ht)
      (Int.mul_le_mul_of_nonneg_left hs (by omega))

/-- Uniform clipped bound: if the analytic factor has each numerator
bounded by min(2D,b_i), the product is bounded by the product of those caps. -/
theorem clippedProduct (xs : List (Int×Int)) (D : Int)
    (h : ∀ z∈xs,0≤z.1 ∧ z.1≤min (2*D) z.2) :
    product (xs.map Prod.fst)≤product (xs.map (fun z=>min (2*D) z.2)) := by
  have H := productDomination (xs.map (fun z=>(z.1,min (2*D) z.2))) (by
    intro z hz
    obtain ⟨w,hw,rfl⟩ := List.mem_map.mp hz
    exact h w hw)
  simp only [List.map_map,Function.comp_def] at H
  exact H

theorem productScale (xs : List Int) (k : Int) :
    product (xs.map (fun x=>k*x))=k^xs.length*product xs := by
  induction xs with
  | nil => simp [product]
  | cons x xs ih =>
    simp only [List.map_cons,product,ih,List.length_cons,Int.pow_succ]
    ac_rfl

theorem intPowMonotone (a b : Int) (ha : 0≤a) (hab : a≤b) (n : Nat) :
    a^n≤b^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    simp only [Int.pow_succ]
    exact Int.le_trans (Int.mul_le_mul_of_nonneg_right ih ha)
      (Int.mul_le_mul_of_nonneg_left hab (Int.pow_nonneg (by omega)))

/-- B44: arbitrary number of factors, each current numerator bounded by
tau times its beta numerator. The sharper order >=2 infrared bound follows
without selecting a favorable subset or sign. -/
theorem infraredProduct (xs : List (Int×Int)) (tau D : Int)
    (h0 : 0≤tau) (hD : tau≤D) (hl : 2≤xs.length)
    (h : ∀ z∈xs,0≤z.1 ∧ 0≤z.2 ∧ z.1≤tau*z.2) :
    product (xs.map Prod.fst) ≤ tau*tau*D^(xs.length-2)*product (xs.map Prod.snd) := by
  have H := productDomination (xs.map (fun z=>(z.1,tau*z.2))) (by
    intro z hz
    obtain ⟨w,hw,rfl⟩ := List.mem_map.mp hz
    exact ⟨(h w hw).1,(h w hw).2.2⟩)
  simp only [List.map_map,Function.comp_def] at H
  have he : xs.map (fun z => tau*z.2) = (xs.map Prod.snd).map (fun z=>tau*z) := by simp [List.map_map,Function.comp_def]
  rw [he,productScale,List.length_map] at H
  have hp := productNonnegative (xs.map Prod.snd) (by
    intro z hz
    obtain ⟨w,hw,rfl⟩ := List.mem_map.mp hz
    exact (h w hw).2.1)
  cases xs with
  | nil => simp at hl
  | cons a xs =>
    cases xs with
    | nil => simp at hl
    | cons b xs =>
      have h1 := intPowMonotone tau D h0 hD xs.length
      have h2 := Int.mul_le_mul_of_nonneg_right h1 (Int.mul_nonneg h0 h0)
      have h3 := Int.mul_le_mul_of_nonneg_right h2 hp
      simp only [List.length_cons,Int.pow_succ] at H
      simp only [List.length_cons,Nat.add_sub_cancel]
      have he1 : tau^xs.length*tau*tau = tau^xs.length*(tau*tau) := by ac_rfl
      have he2 : tau*tau*D^xs.length=D^xs.length*(tau*tau) := by ac_rfl
      rw [he1] at H
      rw [show xs.length+1+1-2=xs.length by omega,he2]
      exact Int.le_trans H h3

/-! Exact B44 rational arithmetic certificates. Raw fractions avoid floating
point and require no Mathlib. These certify the rational estimates *used by*
Machin/arctanh analytic bounds, rather than proving the real analytic identities.
-/
abbrev Fraction := Int×Int

def qadd (x y : Fraction) : Fraction := (x.1*y.2+y.1*x.2,x.2*y.2)
def qneg (x : Fraction) : Fraction := (-x.1,x.2)
def qsub (x y : Fraction) : Fraction := qadd x (qneg y)
def qmul (x y : Fraction) : Fraction := (x.1*y.1,x.2*y.2)
abbrev qlt (x y : Fraction) : Prop := x.1*y.2<y.1*x.2

/-- Term 2(p/q)^(2j+1)/(2j+1) of log((q+p)/(q-p)). -/
def atanhTerm (p q : Int) (j : Nat) : Fraction :=
  (2*p^(2*j+1), ((2*j+1 : Nat):Int)*q^(2*j+1))

def atanhLower (p q : Int) : Nat→Fraction
  | 0 => (0,1)
  | n+1 => qadd (atanhLower p q n) (atanhTerm p q n)

/-- Positive geometric tail bound after n terms. This is its raw rational
value; the infinite-series remainder inequality remains analytic input. -/
def atanhTail (p q : Int) (n : Nat) : Fraction :=
  (2*p^(2*n+1)*q*q, ((2*n+1:Nat):Int)*q^(2*n+1)*(q*q-p*p))

def atanhUpper (p q : Int) (n : Nat) : Fraction :=
  qadd (atanhLower p q n) (atanhTail p q n)

theorem log2LowerCertificate : qlt (69,100) (atanhLower 1 3 2) := by decide
theorem log2UpperCertificate : qlt (atanhUpper 1 3 1) (7,10) := by decide
theorem log4UpperCertificate : qlt (qmul (2,1) (atanhUpper 1 3 1)) (14,10) := by decide
theorem logFiveHalvesCertificate : qlt (atanhUpper 3 7 4) (917,1000) := by decide
theorem logNineFifthsCertificate : qlt (587,1000) (atanhLower 2 7 3) := by decide

/-- Alternating atan lower partial through x^7, x=1/5. -/
def atanFifthLower : Fraction :=
  qsub (qadd (qsub (1,5) (1,3*5^3)) (1,5*5^5)) (1,7*5^7)

def machinPiLower : Fraction := qsub (qmul (16,1) atanFifthLower) (4,239)

theorem machinLowerCertificate : qlt (6283,2000) machinPiLower := by decide
theorem piMeanCertificate : qlt (2000,637) machinPiLower := by decide

/-- B44 coarse frequency/order wedge, rational endpoints. -/
theorem exactCoarseLow :
    (qadd (-1,2) (qmul (1,10) (14,10))).1*100 =
      (-36)*(qadd (-1,2) (qmul (1,10) (14,10))).2 := by decide
theorem coarseHighRational :
    qlt (qsub (3,1) (qmul (8,1) (69,100))) (-25,10) := by decide

/-- Sharp wedge: exact upper exponents −319/10000 and −569/10000. -/
theorem sharpLowRational :
    qlt (qadd (qsub (qmul (2,5) (637,500)) (1,1)) (qmul (1,2) (917,1000)))
      (-3,100) := by decide

theorem sharpHighRational :
    qlt (qsub (qsub (qmul (9,5) (637,500)) (1,1)) (qmul (23,10) (587,1000)))
      (-5,100) := by decide

theorem exactSharpLow :
    (qadd (qsub (qmul (2,5) (637,500)) (1,1)) (qmul (1,2) (917,1000))).1*10000 =
    (-319)*(qadd (qsub (qmul (2,5) (637,500)) (1,1)) (qmul (1,2) (917,1000))).2 := by decide

theorem exactSharpHigh :
    (qsub (qsub (qmul (9,5) (637,500)) (1,1)) (qmul (23,10) (587,1000))).1*10000 =
    (-569)*(qsub (qsub (qmul (9,5) (637,500)) (1,1)) (qmul (23,10) (587,1000))).2 := by decide


/-- Evaluation of the exact Laurent list by an integer-valued multiplicative
character. The list factorization itself is independent of the coefficient
ring; this additional evaluator is a concrete formal algebraic instance. -/
theorem multiplicativeEval (xs : List Int) (f : Int→Int)
    (h0 : f 0=1) (hm : ∀ a b, f (a+b)=f a*f b) :
    E xs f=product (xs.map (fun a=>f a-f (-a))) := by
  induction xs with
  | nil => simp [E,signedEval,centeredTerms,h0,product]
  | cons a xs ih =>
    rw [Econs]
    simp only [hm,Escale,List.map_cons,product,Int.sub_mul,ih]

/-- B43 fixed band constants used in the high-t cutoff estimate. -/
def b43Theta : Fraction := (1,4)
def b43Kappa : Fraction := (1,1000)
def b43BandRatio : Fraction := (1000,1001)
def b43Alpha : Fraction := (3,100)
def b43Delta : Fraction := qmul (qsub b43Theta b43Kappa) b43BandRatio
def b43BStar : Fraction :=
  qadd (qmul (2,1) b43Kappa) (qmul (637,500) (qsub (qsub (1,1) b43Kappa) b43Delta))

theorem b43DeltaAdmissible : qlt b43Kappa b43Delta ∧
    qlt (qsub b43Alpha b43Kappa) b43Delta := by decide

theorem b43BandAdmissible :
    qlt (qadd (qmul (2,1) b43Theta) (qmul (3,1) b43Kappa)) (1,1) ∧
    qlt b43Kappa b43Alpha ∧ qlt b43Alpha b43Theta := by decide

theorem b43HarmonicExponentCertificate : qlt b43BStar (958,1000) := by decide
theorem b43IntegratedExponentCertificate : qlt (qadd b43Alpha b43BStar) (99,100) := by decide

/-- Positivity of the raw denominators of every analytic-input certificate,
and the B43 fixed exponent. The original analytic inequalities are not
formalized by these finite arithmetic checks. -/
theorem rationalCertificateDenominators :
    0<(atanhLower 1 3 2).2 ∧ 0<(atanhUpper 1 3 1).2 ∧
    0<(atanhUpper 3 7 4).2 ∧ 0<(atanhLower 2 7 3).2 ∧
    0<machinPiLower.2 ∧ 0<b43BStar.2 := by decide

end GoldbachEB43
