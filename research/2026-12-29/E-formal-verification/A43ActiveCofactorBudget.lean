import Std
import Lean

/-!
A43 exact active-divisor marker algebra. A marker is an indexed Boolean
selection from a finite list; repeated coordinate values retain distinct
factor positions. All identities are for arbitrary integer logs and weights,
hence finite rational data after common-denominator scaling.
No BV, prime factorization bridge, or true first-moment asymptotic is claimed.
-/
namespace GoldbachEA43

def pos (x : Int) : Int := max x 0

private def delta : List Int→(Int→Int)→Int→Int
  | [],f,t => f t
  | a::xs,f,t => delta xs f t-delta xs f (t-a)

def ramp (xs : List Int) (t : Int) := delta xs pos t
def total : List Int→Int
  | []=>0
  | a::xs=>a+total xs

def paritySign : Nat→Int
  | 0=>1
  | n+1=> -paritySign n

private theorem parityFormula (n : Nat) : paritySign n=if n%2=0 then 1 else -1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    by_cases h : n%2=0
    · have h1 : (n+1)%2=1 := by omega
      simp [paritySign,ih,h,h1]
    · have h1 : (n+1)%2=0 := by omega
      simp [paritySign,ih,h,h1]

structure DivisorChoice where
  mask : List Bool
  exponent : Int
  sign : Int

private def skipFactor (z : DivisorChoice) : DivisorChoice :=
  ⟨false::z.mask,z.exponent,z.sign⟩
private def includeFactor (a : Int) (z : DivisorChoice) : DivisorChoice :=
  ⟨true::z.mask,a+z.exponent,-z.sign⟩

/-- Explicit indexed subset enumeration, including all multiplicities. -/
def choices : List Int→List DivisorChoice
  | []=>[⟨[],0,1⟩]
  | a::xs=>(choices xs).map skipFactor ++ (choices xs).map (includeFactor a)

def covers : List Bool→List Bool→Bool
  | [],[]=>true
  | m::ms,v::vs=>(!m||v)&&covers ms vs
  | _,_=>false

private def isum {α : Type} : List α→(α→Int)→Int
  | [],_=>0
  | a::xs,f=>f a+isum xs f

private theorem isumAppend {α : Type} (xs ys : List α) (f : α→Int) :
    isum (xs++ys) f=isum xs f+isum ys f := by
  induction xs with
  | nil => simp [isum]
  | cons a xs ih => simp only [List.cons_append,isum,ih]; omega

private theorem isumMap {α β : Type} (xs : List α) (f : α→β) (g : β→Int) :
    isum (xs.map f) g=isum xs (fun x=>g (f x)) := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp [isum,ih]

private theorem isumZero {α : Type} (xs : List α) : isum xs (fun _=>0)=0 := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp [isum,ih]

private theorem isumScale {α : Type} (xs : List α) (f : α→Int) (c : Int) :
    isum xs (fun x=>c*f x)=c*isum xs f := by
  induction xs with
  | nil => simp [isum]
  | cons a xs ih => simp only [isum,ih,Int.mul_add]

private theorem isumAdd {α : Type} (xs : List α) (f g : α→Int) :
    isum xs (fun x=>f x+g x)=isum xs f+isum xs g := by
  induction xs with
  | nil => simp [isum]
  | cons a xs ih => simp only [isum,ih]; omega

private theorem isumCongr {α : Type} (xs : List α) (f g : α→Int) (h : ∀x∈xs,f x=g x) :
    isum xs f=isum xs g := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    simp only [isum]
    rw [h a (by simp),ih (fun x hx=>h x (List.mem_cons_of_mem a hx))]

private theorem swapSums {α β : Type} (xs : List α) (ys : List β) (f : α→β→Int) :
    isum xs (fun x=>isum ys (f x))=isum ys (fun y=>isum xs (fun x=>f x y)) := by
  induction xs with
  | nil => simp [isum,isumZero]
  | cons a xs ih => simp only [isum,ih,isumAdd]

private def activeValue (mask : List Bool) (c : Int) (v : DivisorChoice) : Int :=
  if covers mask v.mask then v.sign*pos (c-v.exponent) else 0

/-- Sum over all indexed divisors containing the marked subset, with the
actual signed truncated ramp. Inactive divisors have zero ramp value. -/
def activeSum (xs : List Int) (mask : List Bool) (c : Int) : Int :=
  isum (choices xs) (activeValue mask c)

private theorem activeFalse (a : Int) (xs : List Int) (ms : List Bool) (c : Int) :
    activeSum (a::xs) (false::ms) c=activeSum xs ms c-activeSum xs ms (c-a) := by
  unfold activeSum
  rw [choices,isumAppend,isumMap,isumMap]
  have he : ∀ z : DivisorChoice, activeValue (false::ms) c (skipFactor z)=activeValue ms c z := by
    intro z; simp [activeValue,skipFactor,covers]
  have hf : ∀ z : DivisorChoice,activeValue (false::ms) c (includeFactor a z)=
       -(activeValue ms (c-a) z) := by
    intro z
    have h : c-(a+z.exponent)=c-a-z.exponent := by omega
    by_cases hh : covers ms z.mask=true <;> simp [activeValue,includeFactor,covers,hh,h,Int.neg_mul]
  simp only [he,hf]
  have hg : (fun z => -activeValue ms (c-a) z)=(fun z => (-1:Int)*activeValue ms (c-a) z) := by funext z; simp
  rw [hg,isumScale]
  change activeSum xs ms c+(-1:Int)*activeSum xs ms (c-a)=activeSum xs ms c-activeSum xs ms (c-a)
  omega

private theorem activeTrue (a : Int) (xs : List Int) (ms : List Bool) (c : Int) :
    activeSum (a::xs) (true::ms) c= -activeSum xs ms (c-a) := by
  unfold activeSum
  rw [choices,isumAppend,isumMap,isumMap]
  have he : ∀ z : DivisorChoice, activeValue (true::ms) c (skipFactor z)=0 := by
    intro z; simp [activeValue,skipFactor,covers]
  have hf : ∀ z : DivisorChoice,activeValue (true::ms) c (includeFactor a z)=
       -(activeValue ms (c-a) z) := by
    intro z
    have h : c-(a+z.exponent)=c-a-z.exponent := by omega
    by_cases hh : covers ms z.mask=true <;> simp [activeValue,includeFactor,covers,hh,h,Int.neg_mul]
  simp only [he,hf,isumZero,Int.zero_add]
  have hg : (fun z => -activeValue ms (c-a) z)=(fun z => (-1:Int)*activeValue ms (c-a) z) := by funext z; simp
  rw [hg,isumScale]
  simp

def markedTotal : List Int→List Bool→Int
  | a::xs,b::ms => (if b then a else 0)+markedTotal xs ms
  | _,_=>0

def unmarkedLogs : List Int→List Bool→List Int
  | a::xs,b::ms => if b then unmarkedLogs xs ms else a::unmarkedLogs xs ms
  | _,_=>[]

def markerCount : List Bool→Nat
  | []=>0
  | b::bs=>(if b then 1 else 0)+markerCount bs

/-- A43 (43.5) pointwise marked active-divisor identity, for every
indexed subset and every threshold. A cutoff restriction is not needed:
truncation by the positive part exactly implements active divisors. -/
theorem activeSelectedDivisors (xs : List Int) (ms : List Bool) (hlen : xs.length=ms.length) (c : Int) :
    activeSum xs ms c=paritySign (markerCount ms)*ramp (unmarkedLogs xs ms) (c-markedTotal xs ms) := by
  induction xs generalizing ms c with
  | nil =>
    have he : ms=[] := List.length_eq_zero_iff.mp (by simpa using hlen.symm)
    subst ms
    simp [activeSum,choices,isum,activeValue,covers,markerCount,paritySign,ramp,delta,unmarkedLogs,markedTotal]
  | cons a xs ih =>
    cases ms with
    | nil => simp at hlen
    | cons b ms =>
      have ht : xs.length=ms.length := by simpa using hlen
      cases b with
      | false =>
        rw [activeFalse,ih ms ht c,ih ms ht (c-a)]
        simp only [markerCount,markedTotal,unmarkedLogs,Bool.false_eq_true,↓reduceIte,
          Nat.zero_add,Int.zero_add,ramp,delta,Int.mul_sub]
        have he : c-a-markedTotal xs ms=c-markedTotal xs ms-a := by omega
        rw [he]
      | true =>
        rw [activeTrue,ih ms ht (c-a)]
        simp only [markerCount,markedTotal,unmarkedLogs,↓reduceIte]
        have he : c-a-markedTotal xs ms=c-(a+markedTotal xs ms) := by omega
        rw [he,show 1+markerCount ms=markerCount ms+1 by omega,paritySign,Int.neg_mul]

structure Marker where
  mask : List Bool
  weight : Int

/-- Swap actual active divisor/marker sums, allowing arbitrary signed
integer weights and repeated marker entries. -/
def weightedDivisorMarkers (xs : List Int) (ms : List Marker) (c : Int) : Int :=
  isum (choices xs) (fun v=>v.sign*pos (c-v.exponent)*
    isum ms (fun u=> if covers u.mask v.mask then u.weight else 0))

theorem allMarkerActiveIdentity (xs : List Int) (ms : List Marker) (c : Int)
    (hl : ∀ u∈ms,u.mask.length=xs.length) :
    weightedDivisorMarkers xs ms c =
    isum ms (fun u=>u.weight*(paritySign (markerCount u.mask)*
                         ramp (unmarkedLogs xs u.mask) (c-markedTotal xs u.mask))) := by
  unfold weightedDivisorMarkers
  have he : ∀ v : DivisorChoice, v.sign*pos (c-v.exponent)*
      isum ms (fun u=>if covers u.mask v.mask then u.weight else 0) =
      isum ms (fun u=>u.weight*activeValue u.mask c v) := by
    intro v
    rw [←isumScale]
    apply isumCongr
    intro u hu
    unfold activeValue
    by_cases hh : covers u.mask v.mask=true
    · simp [hh] <;> ac_rfl
    · simp [hh]
  simp only [he]
  rw [swapSums]
  apply isumCongr
  intro u hu
  rw [isumScale]
  change u.weight*activeSum xs u.mask c=
    u.weight*(paritySign (markerCount u.mask)*ramp (unmarkedLogs xs u.mask) (c-markedTotal xs u.mask))
  rw [activeSelectedDivisors xs u.mask (hl u hu).symm c]

/-! Complement reflection for at least two unmarked factors, used as private
algebra from E1. It is not counted a second time as a new public result. -/
private theorem affineZero (a b : Int) (xs : List Int) (t : Int) :
    delta (a::b::xs) (fun x=>x) t=0 := by
  induction xs generalizing a b t with
  | nil => simp [delta]; omega
  | cons z xs ih =>
    change delta (b::z::xs) (fun x=>x) t-delta (b::z::xs) (fun x=>x) (t-a)=0
    rw [ih b z t,ih b z (t-a)]
    decide

private theorem reflection (xs : List Int) (f : Int→Int) (t : Int) :
    delta xs (fun x=>f (-x)) t=paritySign xs.length*delta xs f (total xs-t) := by
  induction xs generalizing t with
  | nil => simp [delta,paritySign,total]
  | cons a xs ih =>
    simp only [delta,List.length_cons,paritySign,total,ih]
    have h1 : total xs-(t-a)=a+total xs-t := by omega
    have h2 : a+total xs-t-a=total xs-t := by omega
    rw [h1,h2]
    simp only [Int.neg_mul,Int.mul_sub]; omega

private theorem deltaSub (xs : List Int) (f g : Int→Int) (t : Int) :
    delta xs (fun x=>f x-g x) t=delta xs f t-delta xs g t := by
  induction xs generalizing t with
  | nil => rfl
  | cons a xs ih => simp only [delta,ih]; omega

private theorem complementRamp (xs : List Int) (hk : 2≤xs.length) (t : Int) :
    ramp xs (total xs-t)=paritySign xs.length*ramp xs t := by
  cases xs with
  | nil => simp at hk
  | cons a xs => cases xs with
    | nil => simp at hk
    | cons b xs =>
      let ys:=a::b::xs
      have hl : delta ys (fun v=>v) t=0 := affineZero a b xs t
      have hp : (fun v : Int => pos v-pos (-v))=(fun v=>v) := by funext v; unfold pos; omega
      have hz := deltaSub ys pos (fun v=>pos (-v)) t
      rw [hp,hl,reflection,parityFormula] at hz
      have hsg := parityFormula ys.length
      change delta ys pos (total ys-t)=paritySign ys.length*delta ys pos t
      rw [hsg]
      by_cases he : ys.length%2=0
      · simp [he] at hz ⊢; omega
      · simp [he] at hz ⊢; omega

/-- Critical cofactor single-marker identity. For at least two factors the
parity coefficient is (mu(h)-1), with the true half-threshold relation. -/
theorem singleMarkerComposite (a c : Int) (hs : List Int) (hk : 2≤hs.length)
    (hc : 2*c=a+total hs) :
    ramp (a::hs) c=(paritySign hs.length-1)*ramp hs (c-a) := by
  have he : total hs-(c-a)=c := by omega
  have hh := complementRamp hs hk (c-a)
  rw [he] at hh
  change ramp hs c-ramp hs (c-a)=(paritySign hs.length-1)*ramp hs (c-a)
  rw [hh,Int.sub_mul,Int.one_mul]

/-- The prime cofactor exception: both thresholds are below the one factor,
so the center ramp is the marker log, not the composite formula. -/
theorem singleMarkerPrime (a b c : Int) (ha : 0≤a) (hg : a≤c)
    (hc : 2*c=a+b) :
    ramp (a::[b]) c=a ∧ ramp [b] (c-a)=c-a := by
  simp [ramp,delta,pos]
  omega

def primeCofactorTerm (xs : List Int) : Int := if xs.length=1 then total xs else 0
def evenCofactorTerm (xs : List Int) (g : Int) : Int :=
  if xs.length%2=0 then ramp xs g else 0

/-- Full A43 (43.8) pointwise identity including the distinct prime case,
without sign assumptions on even-cofactor ramp values. -/
theorem cofactorPointBudget (a c : Int) (hs : List Int)
    (hne : hs≠[]) (ha : 0≤a) (hg : a≤c) (hc : 2*c=a+total hs) :
    ramp (a::hs) c+2*ramp hs (c-a)=primeCofactorTerm hs+2*evenCofactorTerm hs (c-a) := by
  cases hs with
  | nil => contradiction
  | cons b xs =>
    cases xs with
    | nil =>
      have H := singleMarkerPrime a b c ha hg (by simpa [total] using hc)
      rw [H.1,H.2]
      simp [primeCofactorTerm,evenCofactorTerm,total]
      simp [total] at hc
      omega
    | cons d xs =>
      have hb : 2≤(b::d::xs).length := by simp
      rw [singleMarkerComposite a c (b::d::xs) hb hc,parityFormula]
      have he : (b::d::xs).length≠1 := by omega
      unfold primeCofactorTerm evenCofactorTerm
      rw [if_neg he]
      by_cases hp : (b::d::xs).length%2=0
      · simp only [List.length_cons] at hp
        simp [hp]
      · simp only [List.length_cons] at hp
        simp [hp,Int.neg_mul]
        omega

structure CofactorPacket where
  markerLog : Int
  cofactorLogs : List Int
  center : Int
  weight : Int

def PacketValid (p : CofactorPacket) : Prop :=
  p.cofactorLogs≠[] ∧ 0≤p.markerLog ∧ p.markerLog≤p.center ∧
  2*p.center=p.markerLog+total p.cofactorLogs

def Tmark (ps : List CofactorPacket) : Int :=
  isum ps (fun p=>p.weight*ramp (p.markerLog::p.cofactorLogs) p.center)
def Ucofactor (ps : List CofactorPacket) : Int :=
  isum ps (fun p=>p.weight*ramp p.cofactorLogs (p.center-p.markerLog))
def Gsemi (ps : List CofactorPacket) : Int :=
  isum ps (fun p=>p.weight*primeCofactorTerm p.cofactorLogs)
def Ueven (ps : List CofactorPacket) : Int :=
  isum ps (fun p=>p.weight*evenCofactorTerm p.cofactorLogs (p.center-p.markerLog))

/-- Exact weighted finite coupling T+2U=Gsemi+2Ueven, for arbitrary signed
weights. It provides no favorable sign of U_even. -/
theorem cofactorWeightedBudget (ps : List CofactorPacket) (hv : ∀p∈ps,PacketValid p) :
    Tmark ps+2*Ucofactor ps=Gsemi ps+2*Ueven ps := by
  induction ps with
  | nil => simp [Tmark,Ucofactor,Gsemi,Ueven,isum]
  | cons p ps ih =>
    obtain ⟨h0,h1,h2,h3⟩ := hv p (by simp)
    have H := cofactorPointBudget p.markerLog p.center p.cofactorLogs h0 h1 h2 h3
    have hp := congrArg (fun z:Int=>p.weight*z) H
    have ht := ih (fun q hq=>hv q (List.mem_cons_of_mem p hq))
    unfold Tmark Ucofactor Gsemi Ueven at *
    simp only [isum] at *
    simp only [Int.mul_add,Int.add_mul] at hp
    have hx : p.weight*(2*ramp p.cofactorLogs (p.center-p.markerLog))=
      2*(p.weight*ramp p.cofactorLogs (p.center-p.markerLog)) := by ac_rfl
    have hy : p.weight*(2*evenCofactorTerm p.cofactorLogs (p.center-p.markerLog))=
      2*(p.weight*evenCofactorTerm p.cofactorLogs (p.center-p.markerLog)) := by ac_rfl
    rw [hx,hy] at hp
    simp only [Int.mul_add]
    omega

/-- F12 separation: for a fixed marked x and two other factors y,z whose
pair sums with x exceed the midpoint, both cofactor ramps equal g=c-x.
Their one-factor versus two-factor parity signs differ by -2g, an actual
additional test not implied by the unsigned active-divisor moment. -/
theorem markedParitySeparation (x y z c : Int)
    (_hx : 0≤x) (hy : 0≤y) (_hz : 0≤z)
    (hc : 2*c=x+y+z) (hg : x≤c)
    (hxy : c≤x+y) (hxz : c≤x+z) :
    ramp [y,z] (c-x)=c-x ∧ ramp [y+z] (c-x)=c-x ∧
    paritySign [y+z].length*ramp [y+z] (c-x)-
      paritySign [y,z].length*ramp [y,z] (c-x) = -2*(c-x) := by
  simp [ramp,delta,pos,paritySign]
  omega

end GoldbachEA43
