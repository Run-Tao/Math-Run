import Std
import Lean

/-!
F5 rational-witness certificate support. The actual F5 checker minorizes
on full integration cells, not samples. This module proves finite cell
envelope arithmetic, exact directed rounding, and alternating truncations.
It does not prove convergence of arctan/log series or a real integral.
-/
namespace GoldbachEF5

/-- Given a rational numerator/denominator, Euclidean division produces the
unique half-open unit cell covering it. This covers the entire rational mesh,
not just the integer endpoint samples. -/
theorem rationalGridCover (Y D lo hi : Int) (hD : 0<D)
    (hl : lo*D≤Y) (hh : Y<hi*D) :
    ∃ j : Int, lo≤j ∧ j<hi ∧ j*D≤Y ∧ Y<(j+1)*D := by
  let j:=Y/D
  have h1 : lo≤j := (Int.le_ediv_iff_mul_le hD).mpr hl
  have h2 : j<hi := (Int.ediv_lt_iff_lt_mul hD).mpr hh
  have h3 : j*D≤Y := Int.ediv_mul_le Y (by omega)
  have hed := Int.ediv_add_emod Y D
  have hr := Int.emod_lt Y (show D≠0 by omega)
  have hdabs : (D.natAbs:Int)=D := by omega
  rw [hdabs] at hr
  have h4 : Y<(j+1)*D := by
    rw [Int.add_mul,Int.one_mul]
    have h' : j*D=D*(Y/D) := by unfold j; ac_rfl
    rw [h']
    omega
  exact ⟨j,h1,h2,h3,h4⟩

/-- Directed rounding used in check-F5.py: floor(S p/q), for arbitrary
signed rational p/q and positive q. -/
theorem floorRound (S p q : Int) (hq : 0<q) :
    let z := (S*p)/q
    z*q≤S*p ∧ S*p<(z+1)*q := by
  let z := (S*p)/q
  have hl := Int.ediv_mul_le (S*p) (show q≠0 by omega)
  have hed := Int.ediv_add_emod (S*p) q
  have hr := Int.emod_lt (S*p) (show q≠0 by omega)
  have ha : (q.natAbs:Int)=q := by omega
  rw [ha] at hr
  change z*q≤S*p ∧ S*p<(z+1)*q
  constructor
  · exact hl
  · rw [Int.add_mul,Int.one_mul,Int.mul_comm z q]
    unfold z
    omega

/-- Ceil(S p/q)=-floor(-S p/q), exact for negative numbers as well. -/
theorem ceilRound (S p q : Int) (hq : 0<q) :
    let z := -((S*(-p))/q)
    (z-1)*q<S*p ∧ S*p≤z*q := by
  have h := floorRound S (-p) q hq
  dsimp at h
  change (-((S*(-p))/q)-1)*q<S*p ∧ S*p≤-((S*(-p))/q)*q
  simp only [Int.sub_mul,Int.one_mul,Int.neg_mul,Int.add_mul,Int.mul_neg] at h ⊢
  omega

private def absI (x : Int) : Int := max x (-x)

private theorem absNonneg (x : Int) : 0≤absI x := by unfold absI; omega

private theorem absSquare (x : Int) : absI x*absI x=x*x := by
  unfold absI
  by_cases h : 0≤x
  · simp [Int.max_eq_left (show -x≤x by omega)]
  · rw [Int.max_eq_right (show x≤-x by omega),Int.neg_mul,Int.mul_neg,Int.neg_neg]

private theorem squareMono {a b : Int} (ha : 0≤a) (hab : a≤b) : a*a≤b*b := by
  exact Int.le_trans (Int.mul_le_mul_of_nonneg_right hab ha)
    (Int.mul_le_mul_of_nonneg_left hab (by omega))

private theorem powMono {a b : Int} (ha : 0≤a) (hab : a≤b) (k : Nat) : a^k≤b^k := by
  induction k with
  | zero => simp
  | succ k ih =>
    simp only [Int.pow_succ]
    exact Int.le_trans (Int.mul_le_mul_of_nonneg_right ih ha)
      (Int.mul_le_mul_of_nonneg_left hab (Int.pow_nonneg (by omega)))

/-- Monotone signed-magnitude cell envelopes, with exact denominator clearing:
a^k / y² <= u^k / t² <= b^k / x² when a<=u<=b and 0<x<=t<=y.
All a,u,b and x,t,y can be common-denominator rational numerators. -/
theorem signedMagnitudeCell (a u b x t y : Int) (k : Nat)
    (ha : 0≤a) (hau : a≤u) (hub : u≤b) (hx : 0<x) (hxt : x≤t) (hty : t≤y) :
    a^k*(t*t)≤u^k*(y*y) ∧ u^k*(x*x)≤b^k*(t*t) := by
  have hu : 0≤u := by omega
  have ht : 0≤t := by omega
  have hx0 : 0≤x := by omega
  constructor
  · exact Int.le_trans (Int.mul_le_mul_of_nonneg_right (powMono ha hau k) (Int.mul_nonneg ht ht))
      (Int.mul_le_mul_of_nonneg_left (squareMono ht hty) (Int.pow_nonneg hu))
  · exact Int.le_trans (Int.mul_le_mul_of_nonneg_right (powMono hu hub k) (Int.mul_nonneg hx0 hx0))
      (Int.mul_le_mul_of_nonneg_left (squareMono hx0 hxt) (Int.pow_nonneg (by omega)))

/-- First cell at the singular endpoint t=0: u<=t implies u^k/t²<=y^(k-2)
for k>=2. This exactly avoids dividing by the left endpoint zero. -/
theorem signedFirstCell (u t y : Int) (k : Nat)
    (hu : 0≤u) (hut : u≤t) (hty : t≤y) (hk : 2≤k) :
    u^k≤t*t*y^(k-2) := by
  have ht : 0≤t := by omega
  have hp := powMono hu hut k
  have he : k=(k-2)+1+1 := by omega
  have H : t^k=(t^(k-2)*t)*t := by
    calc
      t^k=t^((k-2)+1+1) := by rw [←he]
      _=(t^(k-2)*t)*t := by simp [Int.pow_succ]
  rw [H] at hp
  have hm := powMono ht hty (k-2)
  have hm2 := Int.mul_le_mul_of_nonneg_left hm (Int.mul_nonneg ht ht)
  have ha : t^(k-2)*t*t=t*t*t^(k-2) := by ac_rfl
  rw [ha] at hp
  exact Int.le_trans hp hm2

/-- atan-complement half after t=1/u in F5: ordered lower/upper endpoints
for (pi/2-atan u)^k with no denominator issue. -/
theorem transformedMagnitudeCell (p0 p p1 a u b : Int) (k : Nat)
    (hp0 : p0≤p) (hp1 : p≤p1) (ha : a≤u) (hb : u≤b) (hl : 0≤p0-b) :
    (p0-b)^k≤(p-u)^k ∧ (p-u)^k≤(p1-a)^k := by
  exact ⟨powMono hl (by omega) k,powMono (by omega) (by omega) k⟩

/-- F5 logarithmic witness ratio. For one grid cell j<=x<=j+1 with x=Y/D,
let P=G²+(b+j)² and Q=G²+max(|b−j|,|b−j−1|)².
Then P/Q is a lower bound throughout the full cell:
   P*(G²D²+(bD−Y)²) <= Q*(G²D²+(bD+Y)²).
In the checker b=m*T*G and x=t*G, so this is precisely its ratio numerator
minimum and denominator maximum. -/
theorem witnessCellRatio (b j G D Y : Int)
    (hb : 0≤b) (hj : 0≤j) (hG : 0<G) (hD : 0<D)
    (hl : j*D≤Y) (hh : Y≤(j+1)*D) :
    let P := G*G+(b+j)*(b+j)
    let M := max (absI (b-j)) (absI (b-j-1))
    let Q := G*G+M*M
    let Num := (G*D)*(G*D)+(b*D+Y)*(b*D+Y)
    let Den := (G*D)*(G*D)+(b*D-Y)*(b*D-Y)
    0<Q ∧ 0<Den ∧ Den≤Num ∧ P*Den≤Q*Num := by
  let P := G*G+(b+j)*(b+j)
  let M := max (absI (b-j)) (absI (b-j-1))
  let Q := G*G+M*M
  let Num := (G*D)*(G*D)+(b*D+Y)*(b*D+Y)
  let Den := (G*D)*(G*D)+(b*D-Y)*(b*D-Y)
  change 0<Q ∧ 0<Den ∧ Den≤Num ∧ P*Den≤Q*Num
  have hD0 : 0≤D := by omega
  have hM : 0≤M := by dsimp [M]; have := absNonneg (b-j); omega
  have hP0 : 0≤P := by
    dsimp [P]
    have h1 := Int.mul_nonneg (show 0≤G by omega) (show 0≤G by omega)
    have h2 := Int.mul_nonneg (show 0≤b+j by omega) (show 0≤b+j by omega)
    omega
  have hQ : 0<Q := by
    dsimp [Q]
    have h1 := Int.mul_pos hG hG
    have h2 := Int.mul_nonneg hM hM
    omega
  have hGD := Int.mul_pos hG hD
  have hNs : 0≤(b*D-Y)*(b*D-Y) := by
    rw [←absSquare]
    exact Int.mul_nonneg (absNonneg _) (absNonneg _)
  have hDen : 0<Den := by dsimp [Den]; have := Int.mul_pos hGD hGD; omega
  have hNumLower : P*(D*D)≤Num := by
    dsimp [P,Num]
    have h1 : (b+j)*D≤b*D+Y := by rw [Int.add_mul]; omega
    have h2 := squareMono (Int.mul_nonneg (show 0≤b+j by omega) hD0) h1
    rw [Int.add_mul]
    have he1 : (G*G)*(D*D)=(G*D)*(G*D) := by ac_rfl
    have he2 : ((b+j)*(b+j))*(D*D)=((b+j)*D)*((b+j)*D) := by ac_rfl
    rw [he1,he2]
    omega
  have hU : b-j≤M := by dsimp [M,absI]; omega
  have hV : -(b-j-1)≤M := by dsimp [M,absI]; omega
  have h1 := Int.mul_le_mul_of_nonneg_right hU hD0
  have h2 := Int.mul_le_mul_of_nonneg_right hV hD0
  rw [Int.sub_mul] at h1
  rw [Int.neg_mul,Int.sub_mul,Int.sub_mul,Int.one_mul] at h2
  have h3 : (j+1)*D=j*D+D := by rw [Int.add_mul,Int.one_mul]
  rw [h3] at hh
  have hab : absI (b*D-Y)≤M*D := by unfold absI; omega
  have hDenUpper : Den≤Q*(D*D) := by
    dsimp [Den,Q]
    have h' := squareMono (absNonneg (b*D-Y)) hab
    rw [absSquare] at h'
    rw [Int.add_mul]
    have he1 : (G*G)*(D*D)=(G*D)*(G*D) := by ac_rfl
    have he2 : (M*M)*(D*D)=(M*D)*(M*D) := by ac_rfl
    rw [he1,he2]
    omega
  have hp := Int.mul_le_mul_of_nonneg_left hDenUpper hP0
  have hq := Int.mul_le_mul_of_nonneg_left hNumLower (show 0≤Q by omega)
  have he : P*(Q*(D*D))=Q*(P*(D*D)) := by ac_rfl
  rw [he] at hp
  have hY : 0≤Y := by have := Int.mul_nonneg hj hD0; omega
  have hbD := Int.mul_nonneg hb hD0
  have hz : absI (b*D-Y)≤b*D+Y := by unfold absI; omega
  have hh := squareMono (absNonneg (b*D-Y)) hz
  rw [absSquare] at hh
  have hn : Den≤Num := by dsimp [Den,Num]; omega
  exact ⟨hQ,hDen,hn,Int.le_trans hp hq⟩

/-! Directed alternating-series brackets; all finite rational term values
can be represented by their common-denominator nonnegative integers. -/
def alt : List Int→Int
  | [] => 0
  | a::xs => a-alt xs

def first : List Int→Int
  | [] => 0
  | a::_ => a

private theorem altBounds (xs : List Int)
    (h : xs.Pairwise (fun a b=>b≤a)) (hn : ∀ x∈xs,0≤x) :
    0≤alt xs ∧ alt xs≤first xs := by
  induction xs with
  | nil => simp [alt,first]
  | cons a xs ih =>
    have hp := List.pairwise_cons.mp h
    have ha := hn a (by simp)
    have H := ih hp.2 (fun x hx=>hn x (List.mem_cons_of_mem a hx))
    have hh : first xs≤a := by
      cases xs with
      | nil => exact ha
      | cons b xs => exact hp.1 b (by simp)
    simp only [alt,first]
    omega

private theorem altAppend (xs ys : List Int) :
    alt (xs++ys)=alt xs+(if xs.length%2=0 then alt ys else -alt ys) := by
  induction xs with
  | nil => simp [alt]
  | cons x xs ih =>
    simp only [List.cons_append,alt,List.length_cons,ih]
    by_cases h : xs.length%2=0
    · have h1 : (xs.length+1)%2=1 := by omega
      simp [h,h1]; omega
    · have h1 : (xs.length+1)%2=0 := by omega
      simp [h,h1]; omega

/-- Every even partial sum brackets every longer finite alternating
partial sum between it and the next positive term, provided omitted terms
are nonnegative and decreasing. For a convergent arctan series, the same
bracket then persists in the limit by the ordinary external limit theorem. -/
theorem atanFiniteAlternatingBracket (pre suffix : List Int)
    (he : pre.length%2=0)
    (hs : suffix.Pairwise (fun a b=>b≤a)) (hn : ∀ x∈suffix,0≤x) :
    alt pre≤alt (pre++suffix) ∧ alt (pre++suffix)≤alt pre+first suffix := by
  rw [altAppend,if_pos he]
  have h := altBounds suffix hs hn
  omega


/-- Each successive absolute atan term with exponent raised by 2 decreases,
proved on exact integer numerator/denominator cross products. The numerator
and denominator of p^e/(e q^e) have the required signs. -/
theorem atanTermMonotone (p q : Int) (e : Nat) (hp : 0≤p)
    (hpq : p≤q) (hq : 0<q) (he : 0<e) :
    0≤p^e ∧ 0<(e:Int)*q^e ∧
    p^(e+2)*((e:Int)*q^e)≤p^e*((e+2:Int)*q^(e+2)) := by
  have H := squareMono hp hpq
  have eq0 : 0≤(e:Int) := by omega
  have eq1 : (e:Int)≤(e+2:Int) := by omega
  have h1 := Int.mul_le_mul_of_nonneg_right H eq0
  have q0 : 0≤q := by omega
  have h2 := Int.mul_le_mul_of_nonneg_left eq1 (Int.mul_nonneg q0 q0)
  have h3 : p*p*(e:Int)≤q*q*(e+2:Int) := Int.le_trans h1 h2
  have hpq0 : 0≤p^e*q^e := Int.mul_nonneg (Int.pow_nonneg hp) (Int.pow_nonneg q0)
  have h4 := Int.mul_le_mul_of_nonneg_left h3 hpq0
  have hqpow' : ∀ k:Nat,0<q^k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih => exact Int.mul_pos ih hq
  have hqpow := hqpow' e
  refine ⟨Int.pow_nonneg hp,Int.mul_pos (by omega) hqpow,?_⟩
  simp only [show e+2=e+1+1 by omega,Int.pow_succ]
  calc
    p^e*p*p*((e:Int)*q^e) = p^e*q^e*(p*p*(e:Int)) := by ac_rfl
    _ ≤ p^e*q^e*(q*q*(e+2:Int)) := h4
    _ = p^e*((e+2:Int)*(q^e*q*q)) := by ac_rfl

/-- Binary mantissa normalization in F5: if 1<=p/q<=2 then the atanh
argument (p-q)/(p+q) belongs to [0,1/3]. -/
theorem mantissaAtanhBound (p q : Int) (hq : 0<q) (hl : q≤p) (hu : p≤2*q) :
    0≤p-q ∧ 0<p+q ∧ 3*(p-q)≤p+q := by omega

/-- If 0<=p/q<=1/3, the positive atanh (or absolute atan) term at e+2 is
at most 1/9 of the term at e. Again all fractions compare by cross products. -/
theorem atanhTermRatio (p q : Int) (e : Nat) (hp : 0≤p)
    (h : 3*p≤q) :
    9*p^(e+2)*((e:Int)*q^e)≤p^e*((e+2:Int)*q^(e+2)) := by
  have h1 := squareMono (show 0≤3*p by omega) h
  have he1 : (3*p)*(3*p)=9*(p*p) := by
    calc
      (3*p)*(3*p)=(3*3)*(p*p) := by ac_rfl
      _=_ := rfl
  rw [he1] at h1
  have he0 : 0≤(e:Int) := by omega
  have h2 := Int.mul_le_mul_of_nonneg_right h1 he0
  have h3 := Int.mul_le_mul_of_nonneg_left (show (e:Int)≤(e+2:Int) by omega)
    (Int.mul_nonneg (show 0≤q by omega) (show 0≤q by omega))
  have h4 := Int.le_trans h2 h3
  have hpq0 : 0≤p^e*q^e := Int.mul_nonneg (Int.pow_nonneg hp) (Int.pow_nonneg (show 0≤q by omega))
  have hm := Int.mul_le_mul_of_nonneg_left h4 hpq0
  simp only [show e+2=e+1+1 by omega,Int.pow_succ]
  calc
    9*(p^e*p*p)*((e:Int)*q^e)=p^e*q^e*(9*(p*p)*(e:Int)) := by ac_rfl
    _≤p^e*q^e*(q*q*(e+2:Int)) := hm
    _=p^e*((e+2:Int)*(q^e*q*q)) := by ac_rfl

def geometricNine : List Int→Prop
  | [] => True
  | [_] => True
  | a::b::xs => 9*b≤a ∧ geometricNine (b::xs)

private def total : List Int→Int
  | [] => 0
  | x::xs => x+total xs

/-- A universal exact finite geometric remainder bound: nonnegative terms
with 9*a_(j+1)<=a_j satisfy 8*sum<=9*first. This is the rational 9/8
tail control used for atanh at z<=1/3; an infinite limit requires external
convergence. -/
theorem finiteGeometricNinthTail (xs : List Int)
    (h : geometricNine xs) (hn : ∀ x∈xs,0≤x) :
    8*total xs≤9*first xs := by
  induction xs with
  | nil => decide
  | cons a xs ih =>
    have ha := hn a (by simp)
    cases xs with
    | nil => simp [total,first]; omega
    | cons b xs =>
      have H : 9*b≤a ∧ geometricNine (b::xs) := h
      have ht := ih H.2 (fun x hx=>hn x (List.mem_cons_of_mem a hx))
      change 8*total (b::xs)≤9*b at ht
      change 8*(a+total (b::xs))≤9*a
      omega

end GoldbachEF5
