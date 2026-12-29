import Std
import Lean

/-!
F8 spectral polynomial: exact binomial-basis recurrence with denominators
cleared, plus coefficient positivity of its polynomial recurrence.
No analytic angular inner product or spectral completeness is asserted.
-/
namespace GoldbachEF8

/-- r!² times C(n,r)C(n+r,r), represented as a product with no division.
Defined for integer n, so contiguous identities hold even across boundaries. -/
def raw (n : Int) : Nat→Int
  | 0 => 1
  | r+1 => raw n r*(n-r)*(n+r+1)

private theorem rawForward (n : Int) (r : Nat) :
    (n+1-r)*raw (n+1) r=(n+1+r)*raw n r := by
  induction r with
  | zero => simp [raw]
  | succ r ih =>
    simp only [raw,Int.natCast_succ]
    rw [show n+1-(r+1:Int)=n-r by omega,
      show n+1+(r+1:Int)=n+r+2 by omega,
      show n+1+r+1=n+r+2 by omega,
      show n-(r:Int)=n-r by rfl]
    calc
      (n-r)*(raw (n+1) r*(n+1-r)*(n+r+2)) =
        ((n+1-r)*raw (n+1) r)*((n-r)*(n+r+2)) := by ac_rfl
      _ = ((n+1+r)*raw n r)*((n-r)*(n+r+2)) := by rw [ih]
      _ = (n+r+2)*(raw n r*(n-r)*(n+r+1)) := by
        rw [show n+1+r=n+r+1 by omega]
        ac_rfl

private theorem rawBackward (n : Int) (r : Nat) :
    (n+r)*raw (n-1) r=(n-r)*raw n r := by
  have h := rawForward (n-1) r
  rw [show n-1+1=n by omega] at h
  exact h.symm

private theorem rawNextForward (n : Int) (r : Nat) :
    raw (n+1) (r+1)=(n+1+r)*(n+r+2)*raw n r := by
  rw [raw,show n+1+r+1=n+r+2 by omega]
  calc
    raw (n+1) r*(n+1-r)*(n+r+2) =
      (n+1-r)*raw (n+1) r*(n+r+2) := by ac_rfl
    _ = (n+1+r)*raw n r*(n+r+2) := by rw [rawForward]
    _ = _ := by ac_rfl

private theorem rawNextBackward (n : Int) (r : Nat) :
    raw (n-1) (r+1)=(n-r-1)*(n-r)*raw n r := by
  rw [raw,show n-1+r+1=n+r by omega,show n-1-r=n-r-1 by omega]
  calc
    raw (n-1) r*(n-r-1)*(n+r) =
      ((n+r)*raw (n-1) r)*(n-r-1) := by ac_rfl
    _ = ((n-r)*raw n r)*(n-r-1) := by rw [rawBackward]
    _ = _ := by ac_rfl

/-- Key four-variable polynomial identity (n and r may be any integers).
Its derived contiguous coefficient recurrence does not divide by n-r or
n+1-r, and therefore handles the top-degree and zero boundaries. -/
theorem spectralContiguousPolynomial (n r : Int) :
    (n+1)*(n+2)*(n+1+r)*(n+r+2) =
    2*(2*n+1)*(r+2)*((n-r)*(n+r+1)+(r+1)*(r+1))+
      n*(n-1)*(n-r-1)*(n-r) := by
  let S := r+1
  let N := n*(n+1)
  let A := (n+1)*(n+2)
  let C := n*(n-1)
  have hp : (n+1+r)*(n+r+2)=N+S*(S+1)+2*(n*S) := by
    have h1 : n+1+r=n+S := by dsimp [S]; omega
    have h2 : n+r+2=n+S+1 := by dsimp [S]; omega
    rw [h1,h2]
    dsimp [N]
    simp only [Int.mul_add,Int.add_mul,Int.mul_one]
    rw [Int.mul_comm S n]
    omega
  have hm : (n-r-1)*(n-r)=N+S*(S+1)-2*((n+1)*S) := by
    have h1 : n-r-1=n-S := by dsimp [S]; omega
    have h2 : n-r=n-S+1 := by dsimp [S]; omega
    rw [h1,h2]
    dsimp [N]
    simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul,Int.mul_one,Int.one_mul]
    rw [Int.mul_comm S n]
    omega
  have hmid : (n-r)*(n+r+1)+(r+1)*(r+1)=N+S := by
    have h1 : n-r=n+1-S := by dsimp [S]; omega
    have h2 : n+r+1=n+S := by dsimp [S]; omega
    rw [h1,h2]
    change (n+1-S)*(n+S)+S*S=n*(n+1)+S
    simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul,Int.mul_one,Int.one_mul]
    rw [Int.mul_comm S n]
    omega
  have hAC : A-C=2*(2*n+1) := by
    dsimp [A,C]
    simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul,Int.one_mul,Int.mul_one]
    omega
  have hextra : A*(2*(n*S))+C*(2*((n+1)*S))=(A-C)*(S*N) := by
    rw [hAC]
    dsimp [A,C,N]
    calc
      _ = 2*(S*(n*(n+1)*(n+2)))+2*(S*(n*(n+1)*(n-1))) := by ac_rfl
      _ = 2*(S*(n*(n+1)*((n+2)+(n-1)))) := by simp only [Int.mul_add]
      _ = 2*(2*n+1)*(S*(n*(n+1))) := by
        rw [show n+2+(n-1)=2*n+1 by omega]; ac_rfl
  have hd : A*(N+S*(S+1)+2*(n*S))-C*(N+S*(S+1)-2*((n+1)*S)) =
      (A-C)*(N+S*(S+1))+(A*(2*(n*S))+C*(2*((n+1)*S))) := by
    simp only [Int.mul_add,Int.mul_sub,Int.sub_mul]
    omega
  rw [hextra,←Int.mul_add,hAC] at hd
  have hnorm : N+S*(S+1)+S*N=(S+1)*(N+S) := by
    simp only [Int.mul_add,Int.add_mul,Int.mul_one,Int.one_mul]
    omega
  rw [hnorm] at hd
  change A*(n+1+r)*(n+r+2)=2*(2*n+1)*(r+2)*((n-r)*(n+r+1)+(r+1)*(r+1))+C*(n-r-1)*(n-r)
  rw [Int.mul_assoc A,Int.mul_assoc C]
  have he1 : r+2=S+1 := by dsimp [S]; omega
  rw [hp,hm,hmid,he1]
  rw [Int.mul_assoc (2*(2*n+1)) (S+1) (N+S)]
  omega

/-- Exact scaled recurrence for every positive basis index r+1.
The r!² denominator of a(n,r) has been cleared. -/
theorem spectralRawRecurrence (n : Int) (r : Nat) :
    (n+1)*(n+2)*raw (n+1) (r+1) =
    2*(2*n+1)*(r+2:Int)*(raw n (r+1)+(r+1:Int)*(r+1:Int)*raw n r)+
      n*(n-1)*raw (n-1) (r+1) := by
  rw [rawNextForward,rawNextBackward,show raw n (r+1)=raw n r*(n-r)*(n+r+1) by rfl]
  have h := spectralContiguousPolynomial n r
  have h1 :
      (n+1)*(n+2)*((n+1+r)*(n+r+2)*raw n r)=
        (n+1)*(n+2)*(n+1+r)*(n+r+2)*raw n r := by ac_rfl
  have h2 :
      2*(2*n+1)*(r+2:Int)*
        (raw n r*(n-r)*(n+r+1)+(r+1:Int)*(r+1:Int)*raw n r) =
      2*(2*n+1)*(r+2:Int)*((n-r)*(n+r+1)+(r+1:Int)*(r+1:Int))*raw n r := by
    have he : raw n r*(n-r)*(n+r+1)=(n-r)*(n+r+1)*raw n r := by ac_rfl
    rw [he,←Int.add_mul]
    ac_rfl
  have h3 : n*(n-1)*((n-r-1)*(n-r)*raw n r)=n*(n-1)*(n-r-1)*(n-r)*raw n r := by ac_rfl
  rw [h1,h2,h3,h]
  exact Int.add_mul _ _ _

theorem spectralRawZeroRecurrence (n : Int) :
    (n+1)*(n+2)*raw (n+1) 0 =
      2*(2*n+1)*raw n 0+n*(n-1)*raw (n-1) 0 := by
  simp only [raw,Int.mul_one]
  simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul,Int.mul_comm]
  omega

/-- Raw product vanishes beyond its natural finite row n. -/
theorem rawOutsideSupport (n r : Nat) (h : n<r) : raw n r=0 := by
  induction r with
  | zero => omega
  | succ r ih =>
    rw [raw]
    by_cases he : n=r
    · subst n; simp
    · have hr : n<r := by omega
      rw [ih hr]
      simp

def fact (n : Nat) : Int :=
  match n with
  | 0 => 1
  | n+1 => (n+1:Int)*fact n

private theorem factPos (n : Nat) : 0<fact n := by
  induction n with
  | zero => decide
  | succ n ih => exact Int.mul_pos (by omega) ih

/-- The exact factorial cross product behind raw(n,r). -/
theorem rawFactorial (n r : Nat) (h : r≤n) :
    raw n r*fact (n-r)=fact (n+r) := by
  induction r with
  | zero => simp [raw]
  | succ r ih =>
    have hn : r<n := by omega
    have he : n-r=(n-(r+1))+1 := by omega
    have hp := ih (by omega)
    rw [he,fact] at hp
    have hc : ((n-(r+1):Nat):Int)+1=(n-r:Int) := by omega
    rw [hc] at hp
    rw [raw,show n+(r+1)=n+r+1 by omega,fact]
    calc
      raw n r*(n-r)*(n+r+1)*fact (n-(r+1))=
        (n+r+1)*(raw n r*((n-r)*fact (n-(r+1)))) := by ac_rfl
      _ = _ := by rw [hp]; simp [Int.natCast_succ,Int.natCast_add]

/-- Pascal grid: B(m,n)=C(m+n,m). Used internally to identify the
factorial-scaled raw recurrence with the desired binomial coefficients. -/
private def B : Nat→Nat→Int
  | 0,_=>1
  | _,0=>1
  | m+1,n+1=>B m (n+1)+B (m+1) n
termination_by m n => m+n

private theorem pascalFact (m n : Nat) : B m n*fact m*fact n=fact (m+n) := by
  induction m generalizing n with
  | zero => simp [B,fact]
  | succ m ih =>
    induction n with
    | zero => simp [B,fact]
    | succ n jh =>
      have h1 := ih (n+1)
      have h2 := jh
      have he : (m+1+(n+1):Nat)=m+n+1+1 := by omega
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

/-- Actual integer binomial-basis coefficients a(n,r) including zero beyond
degree n; B(r,n-r)=C(n,r), B(r,n)=C(n+r,r). -/
def coeffA (n r : Nat) : Int := if r≤n then B r (n-r)*B r n else 0

theorem rawEqualsBinomialProduct (n r : Nat) :
    raw n r = fact r*fact r*coeffA n r := by
  by_cases h : r≤n
  · unfold coeffA
    rw [if_pos h]
    have h1 := pascalFact r (n-r)
    have h2 := pascalFact r n
    have hr := rawFactorial n r h
    rw [show r+(n-r)=n by omega] at h1
    rw [show r+n=n+r by omega] at h2
    apply Int.eq_of_mul_eq_mul_right (show fact (n-r) ≠ 0 by have := factPos (n-r); omega)
    calc
      raw n r*fact (n-r) = fact (n+r) := hr
      _ = B r n*fact r*fact n := h2.symm
      _ = B r n*fact r*(B r (n-r)*fact r*fact (n-r)) := by rw [h1]
      _ = fact r*fact r*(B r (n-r)*B r n)*fact (n-r) := by ac_rfl
  · simp [coeffA,h,rawOutsideSupport n r (by omega)]


private def prevA (n : Nat) : Nat→Int
  | 0 => 0
  | r+1 => coeffA n r

/-- Actual ordinary binomial-basis recurrence (n=m+1 ≥1); this also includes
r=0 and r=n+1 without division by a vanishing boundary factor. -/
theorem spectralBinomialRecurrence (m r : Nat) :
    (m+2:Int)*(m+3:Int)*coeffA (m+2) r =
      2*(2*(m+1:Int)+1)*(r+1:Int)*(coeffA (m+1) r+prevA (m+1) r)+
        (m+1:Int)*(m:Int)*coeffA m r := by
  cases r with
  | zero =>
    have hA : ∀ n:Nat, coeffA n 0=1 := by intro n; simp [coeffA,B]
    simp [hA,prevA]
    simp only [Int.add_mul,Int.mul_add]
    omega
  | succ r =>
    have h := spectralRawRecurrence ((m+1:Nat):Int) r
    have h1 : ((m+1:Nat):Int)+1=(m+2:Nat) := by omega
    have h2 : ((m+1:Nat):Int)-1=m := by omega
    rw [h1,h2] at h
    rw [rawEqualsBinomialProduct,rawEqualsBinomialProduct,rawEqualsBinomialProduct,
        rawEqualsBinomialProduct] at h
    simp only [Int.natCast_succ] at h
    let S := fact (r+1)*fact (r+1)
    have hs : 0<S := Int.mul_pos (factPos _) (factPos _)
    have he : (r+1:Int)*(r+1:Int)*(fact r*fact r*coeffA (m+1) r) =
        S*coeffA (m+1) r := by
      dsimp [S]
      rw [fact]
      ac_rfl
    rw [he] at h
    change (((m+2:Nat):Int))*((m+1:Int)+2)*(S*coeffA (m+2) (r+1)) =
      2*(2*(m+1:Int)+1)*(r+2:Int)*(S*coeffA (m+1) (r+1)+S*coeffA (m+1) r)+
      (m+1:Int)*(m:Int)*(S*coeffA m (r+1)) at h
    rw [←Int.mul_add] at h
    simp only [prevA]
    apply Int.eq_of_mul_eq_mul_left (show S≠0 by omega)
    simp only [Int.natCast_succ] at h
    have hL : S*((m+2:Int)*(m+3:Int)*coeffA (m+2) (r+1)) =
       (m+2:Int)*(m+3:Int)*(S*coeffA (m+2) (r+1)) := by ac_rfl
    have hR : S*(2*(2*(m+1:Int)+1)*(r+2:Int)*(coeffA (m+1) (r+1)+coeffA (m+1) r)+
        (m+1:Int)*(m:Int)*coeffA m (r+1))=
      2*(2*(m+1:Int)+1)*(r+2:Int)*(S*(coeffA (m+1) (r+1)+coeffA (m+1) r))+
        (m+1:Int)*(m:Int)*(S*coeffA m (r+1)) := by
      rw [Int.mul_add]; congr 1 <;> ac_rfl
    rw [hL]
    simp only [Int.natCast_succ]
    rw [show (r+1+1:Int)=r+2 by omega,hR]
    rw [show (m+1+1:Int)=m+2 by omega,show (m+1+2:Int)=m+3 by omega] at h
    exact h


/-! Explicit finite polynomial coefficient transfer. No numerical evaluations
of z are used. A common denominator D on a finite basis range is enough. -/
abbrev Poly := Nat→Int

def Z (f : Poly) : Poly
  | 0 => 0
  | k+1 => f k

/-- Coefficients of the falling-factorial polynomial z(z−1)...(z−j+1). -/
def falling : Nat→Poly
  | 0,k => if k=0 then 1 else 0
  | j+1,k => Z (falling j) k-(j:Int)*falling j k

def ScaledBasis (N : Nat→Poly) (D R : Nat) : Prop :=
  ∀ j≤R+2,∀ k, fact j*N j k=(D:Int)*falling j k

private theorem basisMulZ (N : Nat→Poly) (D R j k : Nat)
    (h : ScaledBasis N D R) (hj : j+1≤R+2) :
    Z (N j) k=(j:Int)*N j k+(j+1:Int)*N (j+1) k := by
  have h1 := h j (by omega) k
  have h2 := h (j+1) hj k
  have h3 : fact j*Z (N j) k=(D:Int)*Z (falling j) k := by
    cases k with
    | zero => simp [Z]
    | succ k => exact h j (by omega) k
  apply Int.eq_of_mul_eq_mul_left (show fact j≠0 by have := factPos j; omega)
  rw [h3,Int.mul_add]
  have he1 : fact j*((j:Int)*N j k)=(j:Int)*(fact j*N j k) := by ac_rfl
  have he2 : fact j*((j+1:Int)*N (j+1) k)=fact (j+1)*N (j+1) k := by rw [fact]; ac_rfl
  rw [he1,he2,h1,h2,falling,Int.mul_sub]
  have he : (j:Int)*((D:Int)*falling j k)=(D:Int)*((j:Int)*falling j k) := by ac_rfl
  rw [he]; omega

private def sumTo : Nat→(Nat→Int)→Int
  | 0,f=>f 0
  | n+1,f=>f 0+sumTo n (fun i=>f (i+1))

private theorem sumToZero (n : Nat) : sumTo n (fun _=>0)=0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [sumTo,ih]

private theorem sumToCongr (n : Nat) (f g : Nat→Int) (h : ∀ i≤n,f i=g i) :
    sumTo n f=sumTo n g := by
  induction n generalizing f g with
  | zero => exact h 0 (by omega)
  | succ n ih =>
    simp only [sumTo]
    rw [h 0 (by omega),ih (fun i=>f (i+1)) (fun i=>g (i+1)) (fun i hi=>h (i+1) (by omega))]

private theorem sumToAdd (n : Nat) (f g : Nat→Int) :
    sumTo n (fun i=>f i+g i)=sumTo n f+sumTo n g := by
  induction n generalizing f g with
  | zero => rfl
  | succ n ih => simp only [sumTo,ih]; omega

private theorem sumToScale (n : Nat) (f : Nat→Int) (c : Int) :
    sumTo n (fun i=>c*f i)=c*sumTo n f := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih => simp only [sumTo,ih,Int.mul_add]

private theorem sumToLast (n : Nat) (f : Nat→Int) :
    sumTo (n+1) f=sumTo n f+f (n+1) := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    simp only [sumTo] at *
    rw [ih (fun i=>f (i+1))]
    omega

/-- Coefficients of D W_n on the common denominator D. The cutoff R must
include the degree n of the binomial-basis coefficient list. -/
def W (R : Nat) (N : Nat→Poly) (n k : Nat) : Int :=
  sumTo R (fun r=>coeffA n r*N (r+1) k)

private theorem shiftedW (R D n k : Nat) (N : Nat→Poly) (h : ScaledBasis N D R) (hn : n<R) :
    Z (W R N n) k=sumTo R (fun r=>(r+1:Int)*(coeffA n r+prevA n r)*N (r+1) k) := by
  have hstart : Z (W R N n) k=sumTo R (fun r=>coeffA n r*Z (N (r+1)) k) := by
    cases k with
    | zero => simp [Z,sumToZero]
    | succ k => rfl
  rw [hstart]
  have hshift := sumToCongr R (fun r=>coeffA n r*Z (N (r+1)) k)
      (fun r=>coeffA n r*((r+1:Int)*N (r+1) k+(r+2:Int)*N (r+2) k)) (by
        intro r hr
        have hb := basisMulZ N D R (r+1) k h (by omega)
        simp only [Int.natCast_succ] at hb
        rw [show (r+1+1:Int)=r+2 by omega] at hb
        change coeffA n r*Z (N (r+1)) k=coeffA n r*((r+1:Int)*N (r+1) k+(r+2:Int)*N (r+2) k)
        rw [hb])
  rw [hshift]
  simp only [Int.mul_add,sumToAdd]
  let g := fun r=>prevA n r*((r+1:Int)*N (r+1) k)
  have hfirst : g 0=0 := by simp [g,prevA]
  have hlast : g (R+1)=0 := by
    dsimp [g,prevA]
    have hA : coeffA n R=0 := by simp [coeffA,show ¬R≤n by omega]
    rw [hA]; simp
  have hg : sumTo R (fun r=>coeffA n r*((r+2:Int)*N (r+2) k))=sumTo R g := by
    have he : sumTo (R+1) g=g 0+sumTo R (fun i=>g (i+1)) := rfl
    rw [hfirst,Int.zero_add,sumToLast,hlast,Int.add_zero] at he
    have h' : sumTo R (fun i=>g (i+1))=sumTo R (fun r=>coeffA n r*((r+2:Int)*N (r+2) k)) := by
      apply sumToCongr
      intro i hi
      dsimp [g,prevA]
      rw [show i+1+1=i+2 by omega]
      simp only [Int.natCast_succ]
      rw [show (i+1+1:Int)=i+2 by omega]
    rw [h'] at he
    exact he.symm
  rw [hg,←sumToAdd]
  apply sumToCongr
  intro i hi
  dsimp only [g]
  rw [Int.add_mul ((i+1:Int)*coeffA n i) ((i+1:Int)*prevA n i)]
  congr 1 <;> ac_rfl

/-- Exact F8 recurrence in ordinary monomial coordinates, for every
rational basis coefficient array represented by a single denominator on the
needed finite range. It is derived from the binomial-basis recurrence. -/
theorem spectralMonomialRecurrence (R D m k : Nat) (N : Nat→Poly)
    (h : ScaledBasis N D R) (hm : m+2≤R) :
    (m+2:Int)*(m+3:Int)*W R N (m+2) k =
      2*(2*(m+1:Int)+1)*Z (W R N (m+1)) k+
        (m+1:Int)*(m:Int)*W R N m k := by
  rw [shiftedW R D (m+1) k N h (by omega)]
  unfold W
  rw [←sumToScale,←sumToScale,←sumToScale,←sumToAdd]
  apply sumToCongr
  intro r hr
  have ha := spectralBinomialRecurrence m r
  have h1 : (m+2:Int)*(m+3:Int)*(coeffA (m+2) r*N (r+1) k) =
     ((m+2:Int)*(m+3:Int)*coeffA (m+2) r)*N (r+1) k := by ac_rfl
  rw [h1,ha,Int.add_mul]
  congr 1 <;> ac_rfl

private theorem coeffAZero (r : Nat) : coeffA 0 r=if r=0 then 1 else 0 := by
  cases r <;> simp [coeffA,B]

private theorem coeffAOne (r : Nat) : coeffA 1 r=if r=0 then 1 else if r=1 then 2 else 0 := by
  cases r with
  | zero => simp [coeffA,B]
  | succ r => cases r with
    | zero => simp [coeffA,B]
    | succ r => simp [coeffA]

private theorem initialW0 (R k : Nat) (N : Nat→Poly) : W R N 0 k=N 1 k := by
  unfold W
  cases R <;> simp [sumTo,coeffAZero,sumToZero]

private theorem initialW1 (R k : Nat) (N : Nat→Poly) (hR : 1≤R) :
    W R N 1 k=N 1 k+2*N 2 k := by
  cases R with
  | zero => omega
  | succ R =>
    unfold W
    cases R <;> simp [sumTo,coeffAOne,sumToZero]

/-- Exact W_0=z and W_1=z² on the positive common denominator D. -/
theorem spectralInitialMonomials (R D k : Nat) (N : Nat→Poly) (h : ScaledBasis N D R)
    (hR : 1≤R) :
    W R N 0 k=(if k=1 then (D:Int) else 0) ∧
    W R N 1 k=(if k=2 then (D:Int) else 0) := by
  rw [initialW0,initialW1 R k N hR]
  have h1 := h 1 (by omega) k
  have h2 := h 2 (by omega) k
  simp only [fact,Int.natCast_succ,Int.natCast_zero,Int.zero_add,Int.one_mul,falling,Int.zero_mul,Int.sub_zero] at h1 h2
  cases k with
  | zero => simp [Z] at h1 h2 ⊢; omega
  | succ k =>
    cases k with
    | zero => simp [Z] at h1 h2 ⊢; omega
    | succ k =>
      cases k with
      | zero => simp [Z] at h1 h2 ⊢; omega
      | succ k => simp [Z] at h1 h2 ⊢; omega

/-- Positivity and parity support of the **actual explicit binomial sum**
in ordinary monomial coordinates, for any finite common denominator D.
For all n≤R only degrees k≡n+1 mod2 can be nonzero. -/
theorem spectralMonomialPositiveParity (R D : Nat) (N : Nat→Poly)
    (h : ScaledBasis N D R) (hR : 1≤R) :
    ∀ n≤R,∀ k, 0≤W R N n k ∧ (k%2≠(n+1)%2→W R N n k=0) := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro hn k
    cases n with
    | zero =>
      have h0 := (spectralInitialMonomials R D k N h hR).1
      rw [h0]
      by_cases hk : k=1
      · subst k; simp
      · simp [hk]
    | succ n =>
      cases n with
      | zero =>
        have h1 := (spectralInitialMonomials R D k N h hR).2
        rw [h1]
        by_cases hk : k=2
        · subst k; simp
        · simp [hk]
      | succ m =>
        have hr := spectralMonomialRecurrence R D m k N h (by omega)
        have hp := ih m (by omega) (by omega) k
        have hz : 0≤Z (W R N (m+1)) k := by
          cases k with
          | zero => simp [Z]
          | succ k => exact (ih (m+1) (by omega) (by omega) k).1
        have h2 : 0≤2*(2*(m+1:Int)+1) := by omega
        have h3 : 0≤(m+1:Int)*(m:Int) := Int.mul_nonneg (by omega) (by omega)
        have hpos : 0<(m+2:Int)*(m+3:Int) := Int.mul_pos (by omega) (by omega)
        constructor
        · have hnon : 0≤(m+2:Int)*(m+3:Int)*W R N (m+2) k := by
            rw [hr]
            exact Int.add_nonneg (Int.mul_nonneg h2 hz) (Int.mul_nonneg h3 hp.1)
          exact Int.nonneg_of_mul_nonneg_right hnon hpos
        · intro hk
          have hpz : W R N m k=0 := hp.2 (by omega)
          have hzz : Z (W R N (m+1)) k=0 := by
            cases k with
            | zero => rfl
            | succ k =>
              exact (ih (m+1) (by omega) (by omega) k).2 (by omega)
          rw [hpz,hzz] at hr
          simp at hr
          apply Int.eq_of_mul_eq_mul_left (show (m+2:Int)*(m+3:Int)≠0 by omega)
          simpa using hr


private def factorialRatio (a : Nat) : Nat→Int
  | 0=>1
  | k+1=>(a+k+1:Int)*factorialRatio a k

private theorem factorialSplit (a k : Nat) : fact a*factorialRatio a k=fact (a+k) := by
  induction k with
  | zero => simp [factorialRatio]
  | succ k ih =>
    rw [factorialRatio]
    have he : fact a*((a+k+1:Int)*factorialRatio a k)=
        (a+k+1:Int)*(fact a*factorialRatio a k) := by ac_rfl
    rw [he,ih,show a+(k+1)=a+k+1 by omega,fact]
    simp only [Int.natCast_succ,Int.natCast_add]

/-- Construct an actual common denominator and coefficient array for every
finite spectral row range. Thus positivity of the scaled actual polynomial
is not vacuous: D=factorial(R+2) is positive and divides each basis scale. -/
theorem spectralBasisExists (R : Nat) :
    ∃ D : Nat,0<D ∧ ∃ N : Nat→Poly,ScaledBasis N D R := by
  let D := (fact (R+2)).natAbs
  let N := fun j k=>factorialRatio j (R+2-j)*falling j k
  have hd : (D:Int)=fact (R+2) := by
    dsimp [D]; have := factPos (R+2); omega
  refine ⟨D,by have := factPos (R+2); omega,N,?_⟩
  intro j hj k
  dsimp [N]
  rw [←Int.mul_assoc,factorialSplit,show j+(R+2-j)=R+2 by omega,hd]

/-- There are no monomial coefficients beyond the polynomial degree n+1. -/
theorem spectralDegreeBound (R D : Nat) (N : Nat→Poly) (h : ScaledBasis N D R)
    (hR : 1≤R) : ∀ n≤R,∀ k, n+1<k→W R N n k=0 := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro hn k hk
    cases n with
    | zero =>
      rw [(spectralInitialMonomials R D k N h hR).1]
      have he : k≠1 := by omega
      simp [he]
    | succ n =>
      cases n with
      | zero =>
        rw [(spectralInitialMonomials R D k N h hR).2]
        have he : k≠2 := by omega
        simp [he]
      | succ m =>
        have hr := spectralMonomialRecurrence R D m k N h (by omega)
        have hp : W R N m k=0 := ih m (by omega) (by omega) k (by omega)
        have hz : Z (W R N (m+1)) k=0 := by
          cases k with
          | zero => rfl
          | succ k => exact ih (m+1) (by omega) (by omega) k (by omega)
        rw [hp,hz] at hr
        simp at hr
        have hpos : 0<(m+2:Int)*(m+3:Int) := Int.mul_pos (by omega) (by omega)
        apply Int.eq_of_mul_eq_mul_left (show (m+2:Int)*(m+3:Int)≠0 by omega)
        simpa using hr

private theorem sumToDelta (K j : Nat) (a : Int) (h : j≤K) :
    sumTo K (fun k=>if k=j then a else 0)=a := by
  induction K generalizing j with
  | zero =>
    have he : j=0 := by omega
    simp [he,sumTo]
  | succ K ih =>
    cases j with
    | zero => simp [sumTo,sumToZero]
    | succ j =>
      simpa [sumTo] using ih j (by omega)

private theorem sumToZ (K : Nat) (f : Poly) (hK : 0<K) (h : f K=0) :
    sumTo K (Z f)=sumTo K f := by
  cases K with
  | zero => omega
  | succ K =>
    rw [sumToLast K f,h,Int.add_zero]
    change 0+sumTo K (fun i=>f i)=sumTo K f
    simp

/-- Total of every scaled spectral polynomial is D, i.e. W_n(1)=1.
The sum covers all degrees on any common coefficient cutoff K≥R+1. -/
theorem spectralProbabilityNormalization (R D K : Nat) (N : Nat→Poly)
    (h : ScaledBasis N D R) (hR : 1≤R) (hK : R+1≤K) :
    ∀ n≤R,sumTo K (W R N n)=(D:Int) := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro hn
    cases n with
    | zero =>
      have hf : W R N 0=(fun k=>if k=1 then (D:Int) else 0) :=
        funext (fun k=>(spectralInitialMonomials R D k N h hR).1)
      rw [hf,sumToDelta K 1 (D:Int) (by omega)]
    | succ n =>
      cases n with
      | zero =>
        have hf : W R N 1=(fun k=>if k=2 then (D:Int) else 0) :=
          funext (fun k=>(spectralInitialMonomials R D k N h hR).2)
        rw [hf,sumToDelta K 2 (D:Int) (by omega)]
      | succ m =>
        have hr : (m+2:Int)*(m+3:Int)*sumTo K (W R N (m+2)) =
            2*(2*(m+1:Int)+1)*sumTo K (Z (W R N (m+1)))+
              (m+1:Int)*(m:Int)*sumTo K (W R N m) := by
          rw [←sumToScale,←sumToScale,←sumToScale,←sumToAdd]
          apply sumToCongr
          intro k hk
          exact spectralMonomialRecurrence R D m k N h (by omega)
        have hprev := ih m (by omega) (by omega)
        have hmain := ih (m+1) (by omega) (by omega)
        have hz : W R N (m+1) K=0 := spectralDegreeBound R D N h hR (m+1) (by omega) K (by omega)
        rw [sumToZ K _ (by omega) hz,hprev,hmain] at hr
        have he : 2*(2*(m+1:Int)+1)+(m+1:Int)*(m:Int)=(m+2:Int)*(m+3:Int) := by
          simp only [Int.mul_add,Int.add_mul]
          omega
        rw [←Int.add_mul,he] at hr
        have hp : 0<(m+2:Int)*(m+3:Int) := Int.mul_pos (by omega) (by omega)
        exact Int.eq_of_mul_eq_mul_left (show (m+2:Int)*(m+3:Int)≠0 by omega) hr

end GoldbachEF8
