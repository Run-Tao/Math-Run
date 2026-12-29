import Std
import Lean

/-!
B38 and B36: exact finite-difference algebra of the truncated linear ramp,
on arbitrary lists of integer coordinates. All statements are algebraic:
this file neither asserts a prime distribution bound nor proves Goldbach.
-/
namespace GoldbachE

def delta : List Int → (Int → Int) → Int → Int
  | [], f, t => f t
  | x :: xs, f, t => delta xs f t - delta xs f (t - x)

def pos (x : Int) : Int := max x 0
def F (xs : List Int) (t : Int) : Int := delta xs pos t
def total : List Int → Int
  | [] => 0
  | x :: xs => x + total xs

def allNonneg (xs : List Int) : Prop := ∀ x ∈ xs, 0 ≤ x

theorem tailNonneg {a : Int} {xs : List Int} (h : allNonneg (a::xs)) :
    allNonneg xs := by
  intro x hx
  exact h x (List.mem_cons_of_mem a hx)

theorem headNonneg {a : Int} {xs : List Int} (h : allNonneg (a::xs)) :
    0 ≤ a := h a (by simp)

theorem zeroBelow (xs : List Int) (t : Int)
    (h : allNonneg xs) (ht : t ≤ 0) : F xs t = 0 := by
  induction xs generalizing t with
  | nil => simp [F, delta, pos]; omega
  | cons a xs ih =>
    change F xs t - F xs (t-a) = 0
    have ha := headNonneg h
    rw [ih t (tailNonneg h) ht, ih (t-a) (tailNonneg h) (by omega)]
    decide

theorem upperAffine (xs : List Int) (t : Int)
    (h : allNonneg xs) (ht : total xs ≤ t) :
    F xs t = delta xs (fun v => v) t := by
  induction xs generalizing t with
  | nil => simp [total] at ht; simp [F, delta, pos]; omega
  | cons a xs ih =>
    have ha := headNonneg h
    simp only [total] at ht
    change F xs t - F xs (t-a) = _
    rw [ih t (tailNonneg h) (by omega), ih (t-a) (tailNonneg h) (by omega)]
    rfl

theorem affineTwo (a b : Int) (xs : List Int) (t : Int) :
    delta (a :: b :: xs) (fun v => v) t = 0 := by
  induction xs generalizing a b t with
  | nil => simp [delta]; omega
  | cons c xs ih =>
    change delta (b::c::xs) (fun v => v) t - delta (b::c::xs) (fun v => v) (t-a) = 0
    rw [ih b c t, ih b c (t-a)]
    decide

def affineValue (xs : List Int) (t : Int) : Int :=
  match xs with
  | [] => t
  | [a] => a
  | _ :: _ :: _ => 0

theorem affineClass (xs : List Int) (t : Int) (h : allNonneg xs)
    (ht : total xs ≤ t) : F xs t = affineValue xs t := by
  rw [upperAffine xs t h ht]
  cases xs with
  | nil => rfl
  | cons a xs =>
    cases xs with
    | nil => simp [delta, affineValue]; omega
    | cons b xs => exact affineTwo a b xs t

theorem forgetLarge (q : Int) (xs : List Int) (t : Int)
    (h : allNonneg xs) (hq : t ≤ q) : F (q :: xs) t = F xs t := by
  change F xs t - F xs (t-q) = F xs t
  rw [zeroBelow xs (t-q) h (by omega)]
  omega

/-- B38: the large coordinate is invisible; the small list is evaluated exactly.
Both inequalities allow equality at the endpoints. -/
theorem b38ExactCofactor (q : Int) (xs : List Int) (t : Int)
    (h : allNonneg xs) (ht : total xs ≤ t) (hq : t ≤ q) :
    F (q :: xs) t = affineValue xs t := by
  rw [forgetLarge q xs t h hq, affineClass xs t h ht]

/-- Explicit list enumerating the empty/selected choice for each coordinate,
with subset sum in the first component and sign in the second. -/
def subsets : List Int → List (Int × Int)
  | [] => [(0,1)]
  | a :: xs => subsets xs ++ (subsets xs).map (fun z => (z.1+a,-z.2))

def evalSum (pairs : List (Int × Int)) (f : Int → Int) (t : Int) : Int :=
  (pairs.map (fun z => z.2 * f (t-z.1))).sum

theorem evalAppend (xs ys : List (Int × Int)) (f : Int → Int) (t : Int) :
    evalSum (xs++ys) f t = evalSum xs f t + evalSum ys f t := by
  induction xs with
  | nil => simp [evalSum]
  | cons a xs ih =>
    change a.2*f (t-a.1) + evalSum (xs++ys) f t = (a.2*f (t-a.1) + evalSum xs f t) + evalSum ys f t
    rw [ih]; omega

theorem evalChoose (xs : List (Int × Int)) (a : Int) (f : Int → Int) (t : Int) :
    evalSum (xs.map (fun z => (z.1+a,-z.2))) f t = -evalSum xs f (t-a) := by
  induction xs with
  | nil => simp [evalSum]
  | cons z xs ih =>
    change (-z.2)*f (t-(z.1+a)) + evalSum (xs.map (fun v => (v.1+a,-v.2))) f t =
      -(z.2*f (t-a-z.1) + evalSum xs f (t-a))
    have he : t-(z.1+a) = t-a-z.1 := by omega
    rw [he, ih, Int.neg_mul]; omega

theorem enumerateDifference (xs : List Int) (f : Int → Int) (t : Int) :
    delta xs f t = evalSum (subsets xs) f t := by
  induction xs generalizing t with
  | nil => simp [delta, subsets, evalSum]
  | cons a xs ih =>
    rw [subsets, evalAppend, evalChoose]
    change delta xs f t - delta xs f (t-a) = _
    rw [ih t, ih (t-a)]; omega

theorem b38SignedSubsetSum (q : Int) (xs : List Int) (t : Int)
    (h : allNonneg xs) (ht : total xs ≤ t) (hq : t ≤ q) :
    evalSum (subsets (q :: xs)) pos t = affineValue xs t := by
  rw [←enumerateDifference]; exact b38ExactCofactor q xs t h ht hq

/-! B36: exact complement reflection for *off-center* thresholds. -/
def sg : Nat → Int
  | 0 => 1
  | n+1 => -sg n

theorem sgParity (n : Nat) : sg n = if n % 2 = 0 then 1 else -1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    by_cases h : n % 2 = 0
    · have hn : (n+1)%2 = 1 := by omega
      simp [sg, ih, h, hn]
    · have hn : (n+1)%2 = 0 := by omega
      simp [sg, ih, h, hn]

theorem reflection (xs : List Int) (f : Int → Int) (t : Int) :
    delta xs (fun x => f (-x)) t = sg xs.length * delta xs f (total xs - t) := by
  induction xs generalizing t with
  | nil => simp [delta, sg, total]
  | cons a xs ih =>
    simp only [delta, List.length_cons, sg, total, ih]
    have h₁ : total xs - (t - a) = a + total xs - t := by omega
    have h₂ : a + total xs - t - a = total xs - t := by omega
    rw [h₁,h₂]
    simp only [Int.neg_mul, Int.mul_sub]; omega

theorem deltaSub (xs : List Int) (f g : Int → Int) (t : Int) :
    delta xs (fun x => f x-g x) t = delta xs f t - delta xs g t := by
  induction xs generalizing t with
  | nil => rfl
  | cons a xs ih => simp only [delta, ih]; omega

theorem mirrorRamp (a b : Int) (xs : List Int) (t : Int) :
    F (a::b::xs) t = sg (a::b::xs).length * F (a::b::xs) (total (a::b::xs)-t) := by
  let ys := a::b::xs
  have hl : delta ys (fun x => x) t = 0 := affineTwo a b xs t
  have hf : (fun x : Int => pos x - pos (-x)) = (fun x : Int => x) := by
    funext x; unfold pos; omega
  have h := deltaSub ys pos (fun x => pos (-x)) t
  rw [hf, hl, reflection] at h
  change delta ys pos t = sg ys.length * delta ys pos (total ys-t)
  omega

theorem lowerEdge (xs : List Int) (t : Int) (ht : 0 ≤ t)
    (h : ∀ x ∈ xs, t ≤ x) : F xs t = t := by
  induction xs with
  | nil => simp [F, delta, pos]; omega
  | cons a xs ih =>
    have ha := h a (by simp)
    have hxs : ∀ x ∈ xs, t ≤ x := fun x hx => h x (List.mem_cons_of_mem a hx)
    have hn : allNonneg xs := by
      intro x hx; have := hxs x hx; omega
    change F xs t - F xs (t-a) = t
    rw [ih hxs, zeroBelow xs (t-a) hn (by omega)]
    omega

/-- The two complementary thin-window terms appearing in B36, at both parities. -/
theorem reflectedEdges (a b : Int) (xs : List Int) (t : Int) (ht : 0 ≤ t)
    (h : ∀ x ∈ a::b::xs, t ≤ x) :
    F (a::b::xs) (total (a::b::xs)-t) =
      (if (a::b::xs).length % 2 = 0 then t else -t) := by
  let ys := a::b::xs
  have hm := mirrorRamp a b xs t
  have he := lowerEdge ys t ht h
  change F ys t = sg ys.length * F ys (total ys-t) at hm
  change F ys (total ys-t) = if ys.length % 2 = 0 then t else -t
  rw [he, sgParity] at hm
  by_cases hp : ys.length % 2 = 0
  · simp [hp] at hm ⊢; omega
  · simp [hp] at hm ⊢; omega

theorem Fcons (a : Int) (xs : List Int) (t : Int) :
    F (a :: xs) t = F xs t - F xs (t-a) := rfl

theorem upperZero (xs : List Int) (hn : allNonneg xs)
    (hk : 2 ≤ xs.length) (t : Int) (he : total xs ≤ t) : F xs t = 0 := by
  rw [affineClass xs t hn he]
  cases xs with
  | nil => simp at hk
  | cons a xs =>
    cases xs with
    | nil => simp at hk
    | cons b xs => rfl

theorem complementaryEdge (xs : List Int) (hk : 2 ≤ xs.length) (t : Int)
    (ht : 0 ≤ t) (h : ∀ x ∈ xs, t ≤ x) :
    F xs (total xs-t) = if xs.length%2 = 0 then t else -t := by
  cases xs with
  | nil => simp at hk
  | cons a xs =>
    cases xs with
    | nil => simp at hk
    | cons b xs => exact reflectedEdges a b xs t ht h

/-- B36 favorable sector: the eight subsets of three large coordinates have
only two nonzero small-list ramps. The condition '2*c = ...' puts c at center. -/
theorem b36ThreeLargeNegative (xs : List Int) (hk : 2 ≤ xs.length)
    (hodd : xs.length%2 = 1) (p q r c t : Int)
    (hq : 0 ≤ q)
    (hc : 2*c = total xs+p+q+r) (hpt : c-p=t)
    (t0 : 0 ≤ t) (hedge : ∀ x ∈ xs, t ≤ x)
    (loq : total xs+q ≤ c) (lor : total xs+r ≤ c) :
    F (p::q::r::xs) c = -2*t := by
  have hn : allNonneg xs := by intro x hx; have := hedge x hx; omega
  have top := upperZero xs hn hk
  have bot : ∀ s, s ≤ 0 → F xs s = 0 := fun s hs => zeroBelow xs s hn hs
  have hfar := complementaryEdge xs hk t t0 hedge
  have nod : ¬ xs.length%2 = 0 := by omega
  simp only [nod, ↓reduceIte] at hfar
  have hqr : c-q-r = total xs-t := by omega
  simp (disch := omega) only [Fcons, top, bot]
  rw [hqr,hfar,hpt,lowerEdge xs t t0 hedge]; omega

/-- B36 unfavorable sector with four increasing large coordinates.
The complementary pairs x+w and y+z are the only active large subsets. -/
theorem b36FourLargePositive (xs : List Int) (hk : 2 ≤ xs.length)
    (hev : xs.length%2 = 0) (x y z w c t : Int)
    (x0 : 0 ≤ x) (xy : x ≤ y) (yz : y ≤ z) (zw : z ≤ w)
    (hc : 2*c = total xs+x+y+z+w) (hxt : c-x-w=t)
    (t0 : 0 ≤ t) (hedge : ∀ s ∈ xs, t ≤ s)
    (solo : total xs+w ≤ c) (low : total xs+x+z ≤ c) :
    F (x::w::y::z::xs) c = 2*t := by
  have hn : allNonneg xs := by intro s hs; have := hedge s hs; omega
  have top := upperZero xs hn hk
  have bot : ∀ s, s ≤ 0 → F xs s = 0 := fun s hs => zeroBelow xs s hn hs
  have hfar := complementaryEdge xs hk t t0 hedge
  simp only [hev, ↓reduceIte] at hfar
  have hyz : c-y-z = total xs-t := by omega
  simp (disch := omega) only [Fcons, top, bot]
  rw [hyz,hfar,hxt,lowerEdge xs t t0 hedge]; omega

end GoldbachE
