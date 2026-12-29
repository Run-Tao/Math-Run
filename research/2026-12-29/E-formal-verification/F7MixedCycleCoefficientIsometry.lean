import Std
import Lean

/-!
F7 short polynomial proof: exact finite coefficient algebra for the
two-variable generating function of mixed cycles.

We represent a formal series by its integer coefficients Nat x Nat -> Int.
The derivative of the mixed-cycle logarithm has integer coefficients
B(m,n) for n>0; B is Pascal's two-dimensional binomial grid.

No infinite analytic series or Dirichlet integral is defined here. The
coefficient recurrence is unique, and the resulting factorial-normalized
monomial coefficient is mn/(m+n-1), by exact integer cross multiplication.
-/
namespace GoldbachEF7

abbrev Series := Nat→Nat→Int

def U (f : Series) : Series
  | 0, _ => 0
  | m+1, n => f m n

def V (f : Series) : Series
  | _, 0 => 0
  | m, n+1 => f m n

def derivU (f : Series) (m n : Nat) : Int := (m+1:Int)*f (m+1) n
def D1 (f : Series) (m n : Nat) : Int := f m n-U f m n
def D2 (f : Series) (m n : Nat) : Int := f m n-U f m n-V f m n

def unitS : Series
  | 0,0 => 1
  | _,_ => 0

/-- Coefficients of (1-u)(1-v). -/
def numerator (m n : Nat) : Int :=
  unitS m n-U unitS m n-V unitS m n+U (V unitS) m n

/-- Pascal grid B(m,n)=binomial(m+n,m), without requiring Mathlib. -/
def B : Nat→Nat→Int
  | 0, _ => 1
  | _, 0 => 1
  | m+1,n+1 => B m (n+1)+B (m+1) n
termination_by m n => m+n

/-- Coefficients of 1+uv/(1-u-v). -/
def E : Series
  | 0,0 => 1
  | 0,_+1 => 0
  | _+1,0 => 0
  | m+1,n+1 => B m n

/-- Derivative in u of the mixed-cycle logarithmic series. -/
def L' : Series
  | _,0 => 0
  | m,n+1 => B m (n+1)

/-- The exact denominator-cleared candidate identity
(1-u-v)E=(1-u)(1-v). -/
theorem mixedCycleRationalCoefficients : D2 E=numerator := by
  funext m n
  cases m with
  | zero =>
    cases n with
    | zero => decide
    | succ n => cases n <;> simp [D2,E,U,V,numerator,unitS]
  | succ m =>
    cases n with
    | zero => cases m <;> simp [D2,E,U,V,numerator,unitS]
    | succ n =>
      cases m <;> cases n <;> simp [D2,E,U,V,numerator,unitS,B] <;> first | omega | (rename_i m; cases m <;> simp [B])

private theorem derivativeDenominator (f : Series) (m n : Nat) :
    D2 (derivU f) m n = derivU (D2 f) m n + f m n := by
  cases m <;> cases n <;>
    simp [D2,derivU,U,V,Int.natCast_succ,Int.mul_sub,Int.add_mul]
  all_goals omega

private theorem numeratorDerivative : derivU numerator = (fun m n=>-unitS m n+V unitS m n) := by
  funext m n
  cases m <;> cases n <;> simp [derivU,numerator,unitS,U,V]

/-- The candidate satisfies the differential relation for exp of the
mixed-cycle logarithm, after multiplying by (1-u)(1-u-v). -/
theorem mixedCyclePDE :
    D1 (D2 (derivU E))=V E := by
  funext m n
  have h := derivativeDenominator E m n
  rw [mixedCycleRationalCoefficients,numeratorDerivative] at h
  cases m with
  | zero =>
    have hn := congrFun (congrFun mixedCycleRationalCoefficients 0) n
    simp only [D1,U] at *
    unfold D2 at hn
    simp only [U] at hn
    cases n <;> simp [numerator,U,V,unitS] at h hn ⊢ <;> omega
  | succ m =>
    have h' := derivativeDenominator E m n
    rw [mixedCycleRationalCoefficients,numeratorDerivative] at h'
    simp only [D1,U]
    rw [h,h']
    have he := congrFun (congrFun mixedCycleRationalCoefficients (m+1)) n
    simp only [D2,U] at he
    unfold numerator at he
    simp only [U] at he
    dsimp only
    omega

private theorem D2Lprime : D2 L' = (fun _ n=>if n=1 then 1 else 0) := by
  funext m n
  cases m with
  | zero => cases n with
    | zero => decide
    | succ n => cases n <;> simp [D2,L',U,V,B]
  | succ m =>
    cases n with
    | zero => simp [D2,L',U,V]
    | succ n =>
      cases n with
      | zero => simp [D2,L',U,V,B]; omega
      | succ n =>
        simp [D2,L',U,V,B]; omega

/-- The logarithmic derivative satisfies (1-u)(1-u-v)L'=v. -/
theorem mixedLogDerivative : D1 (D2 L')=V unitS := by
  rw [D2Lprime]
  funext m n
  cases m <;> cases n <;> simp [D1,U,V,unitS] <;> (rename_i n; cases n <;> simp [unitS])

/-! Finite convolution on a rectangular coefficient array. -/
def sumTo : Nat→(Nat→Int)→Int
  | 0, f => f 0
  | k+1,f => f 0+sumTo k (fun i=>f (i+1))

private theorem sumToZero (k : Nat) : sumTo k (fun _=>0)=0 := by
  induction k with
  | zero => rfl
  | succ k ih => simp [sumTo,ih]

private theorem sumToAdd (k : Nat) (f g : Nat→Int) :
    sumTo k (fun i=>f i+g i)=sumTo k f+sumTo k g := by
  induction k generalizing f g with
  | zero => rfl
  | succ k ih => simp only [sumTo,ih]; omega

private theorem sumToSub (k : Nat) (f g : Nat→Int) :
    sumTo k (fun i=>f i-g i)=sumTo k f-sumTo k g := by
  induction k generalizing f g with
  | zero => rfl
  | succ k ih => simp only [sumTo,ih]; omega

private theorem sumToCongr (k : Nat) (f g : Nat→Int) (h : ∀ i,f i=g i) :
    sumTo k f=sumTo k g := by rw [funext h]

def convolution (f g : Series) (m n : Nat) : Int :=
  sumTo m (fun i=>sumTo n (fun j=>f i j*g (m-i) (n-j)))

/-- Shifts commute with left multiplication in finite coefficient convolution. -/
private theorem convU (f g : Series) : convolution (U f) g = U (convolution f g) := by
  funext m n
  cases m with
  | zero => simp [convolution,U,sumTo,sumToZero]
  | succ m =>
    simp only [convolution,U,sumTo]
    have hz : sumTo n (fun j=>(0:Int)*g (m+1-0) (n-j))=0 := by simp [sumToZero]
    rw [hz,Int.zero_add]
    apply sumToCongr
    intro i
    apply sumToCongr
    intro j
    rw [show m+1-(i+1)=m-i by omega]

private theorem convV (f g : Series) : convolution (V f) g = V (convolution f g) := by
  funext m n
  cases n with
  | zero => simp [convolution,V,sumTo,sumToZero]
  | succ n =>
    simp only [convolution,V]
    apply sumToCongr
    intro i
    simp only [sumTo]
    rw [show (0:Int)*g (m-i) (n+1-0)=0 by simp,Int.zero_add]
    apply sumToCongr
    intro j
    rw [show n+1-(j+1)=n-j by omega]

private theorem convSub (f h g : Series) :
    convolution (fun m n=>f m n-h m n) g =
      (fun m n=>convolution f g m n-convolution h g m n) := by
  funext m n
  simp only [convolution,Int.sub_mul,sumToSub]

private theorem convD1 (f g : Series) : convolution (D1 f) g = D1 (convolution f g) := by
  unfold D1
  rw [convSub,convU]

private theorem convD2 (f g : Series) : convolution (D2 f) g = D2 (convolution f g) := by
  unfold D2
  rw [convSub,convSub,convU,convV]

private theorem convUnit (g : Series) : convolution unitS g=g := by
  funext m n
  cases m <;> cases n <;> simp [convolution,unitS,sumTo,sumToZero]

/-- Formal series multiplication by Q=(1-u)(1-u-v) is injective,
since its constant coefficient is one. -/
private theorem D1Injective (f g : Series) (h : D1 f=D1 g) : f=g := by
  funext m n
  induction m with
  | zero =>
    have H := congrFun (congrFun h 0) n
    simpa [D1,U] using H
  | succ m ih =>
    have H := congrFun (congrFun h (m+1)) n
    simp only [D1,U] at H
    omega

private theorem D2Injective (f g : Series) (h : D2 f=D2 g) : f=g := by
  have hrows : ∀ m n, f m n=g m n := by
    intro m
    induction m with
    | zero =>
      intro n
      induction n with
      | zero =>
        have H := congrFun (congrFun h 0) 0
        simpa [D2,U,V] using H
      | succ n ih =>
        have H := congrFun (congrFun h 0) (n+1)
        simp only [D2,U,V] at H
        omega
    | succ m ih =>
      intro n
      induction n with
      | zero =>
        have H := congrFun (congrFun h (m+1)) 0
        simp only [D2,U,V] at H
        have hh := ih 0
        omega
      | succ n hn =>
        have H := congrFun (congrFun h (m+1)) (n+1)
        simp only [D2,U,V] at H
        have hh := ih (n+1)
        omega
  funext m n
  exact hrows m n

/-- The candidate *really* solves the formal exponential coefficient
recurrence E_u = L'_u E, not just the cleared rational identity. -/
theorem formalExponentialRecurrence :
    derivU E=convolution L' E := by
  apply D2Injective
  apply D1Injective
  rw [mixedCyclePDE,←convD2,←convD1,mixedLogDerivative,convV,convUnit]

/-- This is a uniqueness principle for the exponential recurrence with the
boundary E(0,n)=1 for n=0 and 0 otherwise. We prove uniqueness coefficientwise,
not by asserting any analytic convergence. -/
theorem exponentialCoefficientUnique (f : Series)
    (hf : derivU f=convolution L' f) (h0 : ∀ n,f 0 n=E 0 n) :
    f=E := by
  have hs : ∀ m, ∀ i≤m, ∀ n,f i n=E i n := by
    intro m
    induction m with
    | zero =>
      intro i hi n
      have he : i=0 := by omega
      simpa [he] using h0 n
    | succ m ih =>
      intro i hi n
      by_cases H : i≤m
      · exact ih i H n
      · have he : i=m+1 := by omega
        rw [he]
        have hh := congrFun (congrFun hf m) n
        have hE := congrFun (congrFun formalExponentialRecurrence m) n
        have heq : convolution L' f m n=convolution L' E m n := by
          unfold convolution
          apply sumToCongr
          intro j
          apply sumToCongr
          intro l
          rw [ih (m-j) (by omega) (n-l)]
        rw [heq,←hE] at hh
        exact Int.eq_of_mul_eq_mul_left (show (m+1:Int)≠0 by omega) hh
  funext m n
  exact hs m m (by omega) n

def fact : Nat→Int
  | 0 => 1
  | n+1 => (n+1:Int)*fact n

private theorem factPositive (n : Nat) : 0<fact n := by
  induction n with
  | zero => decide
  | succ n ih => exact Int.mul_pos (by omega) ih

/-- Exact factorial/binomial identity for the Pascal grid. -/
theorem pascalFactorial (m n : Nat) : B m n*fact m*fact n=fact (m+n) := by
  induction m generalizing n with
  | zero => simp [B,fact]
  | succ m ih =>
    induction n with
    | zero => simp [B,fact]
    | succ n jh =>
      have h1 := ih (n+1)
      have h2 := jh
      have he : (m+1+(n+1) : Nat)=m+n+1+1 := by omega
      -- Keep factorials in cross products, so only integer identities enter.
      rw [B,fact,fact]
      change (B m (n+1)+B (m+1) n)*((m+1:Int)*fact m)*((n+1:Int)*fact n) =
        fact (m+1+(n+1))
      have he1 :
          B m (n+1)*((m+1:Int)*fact m)*((n+1:Int)*fact n) =
            (m+1:Int)*fact (m+n+1) := by
        have ht : B m (n+1)*fact m*((n+1:Int)*fact n)=fact (m+n+1) := by
          simpa [fact,Nat.add_assoc] using h1
        calc
          _ = (m+1:Int)*(B m (n+1)*fact m*((n+1:Int)*fact n)) := by ac_rfl
          _ = _ := by rw [ht]
      have he2 :
          B (m+1) n*((m+1:Int)*fact m)*((n+1:Int)*fact n) =
            (n+1:Int)*fact (m+n+1) := by
        have ht : B (m+1) n*((m+1:Int)*fact m)*fact n=fact (m+n+1) := by
          simpa [fact,show m+1+n=m+n+1 by omega] using h2
        calc
          _ = (n+1:Int)*(B (m+1) n*((m+1:Int)*fact m)*fact n) := by ac_rfl
          _ = _ := by rw [ht]
      rw [Int.add_mul,Int.add_mul,he1,he2,he,←Int.add_mul]
      have hz : fact (m+n+1+1) = (m+n+2:Int)*fact (m+n+1) := by
        rw [fact]
        simp only [Int.natCast_succ,Int.natCast_add]
        congr 1 <;> omega
      rw [hz]
      congr 1 <;> omega

/-- Final monomial Dirichlet multiplier identity. The (m+1,n+1)
coefficient of exp of the mixed-cycle log, multiplied by the Dirichlet
factor factorial(m+1) factorial(n+1) / factorial(m+n+1), is
(m+1)(n+1)/(m+n+1) as an exact rational cross product. -/
theorem monomialGramCoefficient (f : Series)
    (hf : derivU f=convolution L' f) (h0 : ∀ n,f 0 n=E 0 n) (m n : Nat) :
    (m+n+1:Int)*(fact (m+1)*fact (n+1)*f (m+1) (n+1)) =
      ((m+1:Int)*(n+1:Int))*fact (m+n+1) ∧ 0<fact (m+n+1) := by
  have he := exponentialCoefficientUnique f hf h0
  rw [he]
  simp only [E]
  have h := pascalFactorial m n
  constructor
  · rw [fact,fact,fact]
    have h1 : (m+n+1:Int)*(((m+1:Int)*fact m)*((n+1:Int)*fact n)*B m n) =
        ((m+1:Int)*(n+1:Int))*((m+n+1:Int)*(B m n*fact m*fact n)) := by ac_rfl
    rw [h1,h]
    simp only [Int.natCast_add]
  · exact factPositive _


/-- Explicit identification of L' with the rational logarithmic coefficients
of the F7 proof, after multiplying by factorial denominators. For n>0,
r=m+1 and s=n characterize the coefficient after differentiating in u. -/
theorem mixedLogFactorial (m n : Nat) (hn : 0<n) :
    L' m n*fact (m+1)*fact n=(m+1:Int)*fact (m+n) := by
  cases n with
  | zero => omega
  | succ n =>
    rw [L',fact]
    have h := pascalFactorial m (n+1)
    -- Keep fact(n+1) unexpanded.
    calc
      B m (n+1)*((m+1:Int)*fact m)*fact (n+1) =
        (m+1:Int)*(B m (n+1)*fact m*fact (n+1)) := by ac_rfl
      _ = _ := by rw [h]

private theorem sumToScale (k : Nat) (f : Nat→Int) (d : Int) :
    sumTo k (fun i=>d*f i)=d*sumTo k f := by
  induction k generalizing f with
  | zero => rfl
  | succ k ih => simp only [sumTo,ih,Int.mul_add]

private theorem convScaleRight (f g : Series) (d : Int) (m n : Nat) :
    convolution f (fun i j=>d*g i j) m n=d*convolution f g m n := by
  unfold convolution
  have h : ∀ i j, f i j*(d*g (m-i) (n-j))=d*(f i j*g (m-i) (n-j)) := by intros; ac_rfl
  simp only [h,sumToScale]

/-- Uniform integer scaling over any finite rectangle: if f contains
common-denominator numerators for rational coefficients on that rectangle,
the recurrence and boundary force f = d*E there. This formulation does
not require one denominator for all infinitely many rational coefficients. -/
theorem finiteRectangleScaledUnique (f : Series) (d : Int) (M N : Nat)
    (hf : ∀ m<M,∀ n≤N,derivU f m n=convolution L' f m n)
    (h0 : ∀ n≤N,f 0 n=d*E 0 n) :
    ∀ m≤M,∀ n≤N,f m n=d*E m n := by
  have hs : ∀ m≤M, ∀ i≤m, ∀ n≤N, f i n=d*E i n := by
    intro m
    induction m with
    | zero =>
      intro hm i hi n hn
      have he : i=0 := by omega
      simpa [he] using h0 n hn
    | succ m ih =>
      intro hm i hi n hn
      by_cases H : i≤m
      · exact ih (by omega) i H n hn
      · have he : i=m+1 := by omega
        rw [he]
        have hh := hf m (by omega) n hn
        have hE := congrFun (congrFun formalExponentialRecurrence m) n
        have heq : convolution L' f m n=convolution L' (fun i j=>d*E i j) m n := by
          unfold convolution
          apply sumToCongr
          intro j
          apply sumToCongr
          intro l
          rw [ih (by omega) (m-j) (by omega) (n-l) (by omega)]
        rw [heq,convScaleRight,←hE] at hh
        change (m+1:Int)*f (m+1) n=d*((m+1:Int)*E (m+1) n) at hh
        have hc : d*((m+1:Int)*E (m+1) n)=(m+1:Int)*(d*E (m+1) n) := by ac_rfl
        rw [hc] at hh
        exact Int.eq_of_mul_eq_mul_left (show (m+1:Int)≠0 by omega) hh
  intro m hm n hn
  exact hs m hm m (by omega) n hn

/-- Rational Dirichlet multiplier identity on a finite coefficient rectangle,
after arbitrary positive common-denominator scaling d. -/
theorem finiteRectangleMonomialGram (f : Series) (d : Int) (M N : Nat)
    (hd : 0<d)
    (hf : ∀ m<M,∀ n≤N,derivU f m n=convolution L' f m n)
    (h0 : ∀ n≤N,f 0 n=d*E 0 n) (m n : Nat) (hm : m+1≤M) (hn : n+1≤N) :
    (m+n+1:Int)*(fact (m+1)*fact (n+1)*f (m+1) (n+1)) =
      d*((m+1:Int)*(n+1:Int))*fact (m+n+1) ∧ 0<d*fact (m+n+1) := by
  have H := monomialGramCoefficient E formalExponentialRecurrence (fun _=>rfl) m n
  have he := finiteRectangleScaledUnique f d M N hf h0 (m+1) hm (n+1) hn
  constructor
  · rw [he]
    have he1 :
        (m+n+1:Int)*(fact (m+1)*fact (n+1)*(d*E (m+1) (n+1))) =
        d*((m+n+1:Int)*(fact (m+1)*fact (n+1)*E (m+1) (n+1))) := by ac_rfl
    rw [he1,H.1]
    ac_rfl
  · exact Int.mul_pos hd (factPositive _)

end GoldbachEF7
