import Std
namespace C3Factorial175Certificate
/- Finite rational witness checks, not a proof of enumeration completeness,
convex interpolation, or the analytic counting theorem. -/
set_option maxHeartbeats 10000000
set_option maxRecDepth 10000
abbrev Fr := Int × Int
def q (n d : Int) : Fr := (n,d)
def qa (a b : Fr) : Fr := (a.1*b.2+b.1*a.2,a.2*b.2)
def qs (a b : Fr) : Fr := (a.1*b.2-b.1*a.2,a.2*b.2)
def qm (a b : Fr) : Fr := (a.1*b.1,a.2*b.2)
def qd (a b : Fr) : Fr := (a.1*b.2,a.2*b.1)
def qle (a b : Fr) : Prop := a.1*b.2 ≤ b.1*a.2
instance dQle (a b : Fr) : Decidable (qle a b) := Int.decLe _ _
def qlt (a b : Fr) : Prop := a.1*b.2 < b.1*a.2
instance dQlt (a b : Fr) : Decidable (qlt a b) := Int.decLt _ _
def qmax (a b : Fr) : Fr := if qle a b then b else a
def qmin (a b : Fr) : Fr := if qle a b then a else b
def zero : Fr := q 0 1
infixl:65 " ⊞ " => qa
infixl:65 " ⊟ " => qs
infixl:70 " ⊠ " => qm
infixl:70 " ⊡ " => qd

def pj (i j t Hx J u W : Fr) : Fr :=
  (i ⊠ W ⊠ t ⊠ t ⊞ j ⊠ u ⊞ (i ⊠ u ⊞ j ⊠ W ⊟ Hx ⊟ J ⊠ W) ⊠ t) ⊡ ((i ⊠ t ⊞ j) ⊠ (i ⊠ t ⊞ j))

def budget (a b c m u delta : Fr) (near : Bool) : Fr :=
  let k := m ⊟ a
  let w := k ⊞ qmax zero (u ⊞ q 2 1 ⊠ a ⊟ q 2 1 ⊠ c)
  let th := q 41 50
  let bc := b ⊞ c
  let arch := (th ⊠ (th ⊞ q 1 1) ⊡ q 2 1 ⊞ q 1 6) ⊠ u ⊞ (th ⊡ q 2 1 ⊞ q 1 3) ⊠ k ⊟ th ⊠ bc ⊡ q 2 1 ⊞ (a ⊟ c) ⊡ q 3 1
  let r := q 671355 1000000 ⊠ qmax zero arch
  let q1 := pj (q 3 1) (q 2 1) (q 3 4) (q 2 1 ⊠ u ⊞ q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ c) (q 2 1) u w
  let q2 := pj (q 3 1) (q 2 1) (q 3 4) (u ⊞ b ⊞ q 2 1 ⊠ c) (q 2 1) u w
  let qgood := pj (q 3 1) (q 2 1) (q 3 4) (u ⊞ b ⊞ q 2 1 ⊠ c ⊞ delta) (q 2 1) u w
  let hs : List Fr := [u ⊡ q 9 1,
    k ⊡ q 9 1,
    k ⊡ q 7 1,
    u ⊡ q 16 1 ⊞ k ⊡ q 12 1,
    k ⊡ q 8 1,
    u ⊡ q 20 1 ⊞ k ⊡ q 12 1,
    k ⊟ b,
    k ⊡ q 6 1,
    (q 6 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ b ⊟ c) ⊡ q 36 1,
    (q 5 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 36 1,
    (q 2 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ q 2 1 ⊠ b ⊞ q 2 1 ⊠ c) ⊡ q 16 1,
    (q 4 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 2 1 ⊠ a ⊟ q 2 1 ⊠ b) ⊡ q 16 1,
    (q 3 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ q 3 1 ⊠ b ⊞ c) ⊡ q 16 1,
    (q 2 1 ⊠ u ⊞ q 3 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ b ⊞ q 3 1 ⊠ c) ⊡ q 25 1,
    (q 2 1 ⊠ u ⊞ q 4 1 ⊠ k ⊟ b ⊟ q 4 1 ⊠ a ⊞ q 4 1 ⊠ c) ⊡ q 36 1,
    (q 3 1 ⊠ u ⊞ q 4 1 ⊠ k ⊟ c) ⊡ q 36 1,
    (q 3 1 ⊠ u ⊞ q 4 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ b ⊞ q 3 1 ⊠ c) ⊡ q 36 1,
    (q 5 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 2 1 ⊠ a ⊟ q 2 1 ⊠ b) ⊡ q 25 1,
    pj (q 4 1) (q 1 1) (q 3 4) (q 2 1 ⊠ (b ⊞ c)) (q 2 1) u w,
    pj (q 5 1) (q 0 1) (q 3 4) (q 2 1 ⊠ (b ⊞ c)) (q 2 1) u w,
    pj (q 4 1) (q 1 1) (q 3 4) (u ⊞ q 2 1 ⊠ (a ⊞ b)) (q 2 1) u w,
    pj (q 5 1) (q 0 1) (q 3 4) (u ⊞ q 2 1 ⊠ (a ⊞ b)) (q 2 1) u w,
    pj (q 5 1) (q 4 1) (q 3 4) (q 2 1 ⊠ u ⊞ q 3 1 ⊠ (b ⊞ c)) (q 4 1) u w,
    (q 3 1 ⊠ (k ⊞ w) ⊟ (q 2 1 ⊠ k ⊞ q 2 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 3 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 9 1,
    (q 4 1 ⊠ (k ⊞ w) ⊟ (q 2 1 ⊠ k ⊞ q 2 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 3 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 16 1,
    (q 4 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 3 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 4 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 16 1,
    (q 5 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 3 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 4 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 25 1,
    (q 5 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 4 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 5 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 25 1,
    (q 6 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 4 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 5 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 36 1,
    (q 4 1 ⊠ (k ⊞ w) ⊟ (q 2 1 ⊠ k ⊞ q 3 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 4 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 16 1,
    (q 5 1 ⊠ (k ⊞ w) ⊟ (q 2 1 ⊠ k ⊞ q 3 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 4 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 25 1,
    (q 5 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 4 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 5 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 25 1,
    (q 6 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 4 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 5 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 36 1,
    (q 6 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 5 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 6 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 36 1,
    (q 7 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 5 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 6 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 49 1,
    (q 3 1 ⊠ (k ⊞ w) ⊟ (q 3 1 ⊠ k ⊞ q 2 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 3 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 9 1,
    (q 4 1 ⊠ (k ⊞ w) ⊟ (q 3 1 ⊠ k ⊞ q 2 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 3 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 16 1,
    (q 5 1 ⊠ (k ⊞ w) ⊟ (q 3 1 ⊠ k ⊞ q 2 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 3 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 25 1,
    (q 4 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 3 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 4 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 16 1,
    (q 5 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 3 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 4 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 25 1,
    (q 6 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 3 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 4 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 36 1,
    (q 5 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 4 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 5 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 25 1,
    (q 6 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 4 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 5 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 36 1,
    (q 7 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 4 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 5 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 49 1,
    (q 6 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 5 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 6 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 36 1,
    (q 7 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 5 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 6 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 49 1,
    (q 8 1 ⊠ (k ⊞ w) ⊟ (q 0 1 ⊠ k ⊞ q 5 1 ⊠ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊞ k) ⊟ q 6 1 ⊠ (b ⊞ c ⊟ u))) ⊡ q 64 1,
    pj (q 4 1) (q 3 1) (q 3 4) (q 2 1 ⊠ u ⊞ q 2 1 ⊠ a ⊞ q 3 1 ⊠ b) (q 3 1) u w,
    pj (q 4 1) (q 3 1) (q 3 4) (u ⊞ q 2 1 ⊠ b ⊞ q 3 1 ⊠ c) (q 3 1) u w,
    pj (q 5 1) (q 2 1) (q 3 4) (q 3 1 ⊠ (b ⊞ c)) (q 3 1) u w,
    pj (q 6 1) (q 1 1) (q 3 4) (q 3 1 ⊠ (b ⊞ c)) (q 3 1) u w,
    pj (q 7 1) (q 0 1) (q 3 4) (q 3 1 ⊠ (b ⊞ c)) (q 3 1) u w,
    pj (q 5 1) (q 2 1) (q 3 4) (u ⊞ q 2 1 ⊠ a ⊞ q 3 1 ⊠ b ⊞ c) (q 3 1) u w,
    pj (q 6 1) (q 1 1) (q 3 4) (u ⊞ q 2 1 ⊠ a ⊞ q 3 1 ⊠ b ⊞ c) (q 3 1) u w,
    pj (q 7 1) (q 0 1) (q 3 4) (u ⊞ q 2 1 ⊠ a ⊞ q 3 1 ⊠ b ⊞ c) (q 3 1) u w,
    (q 2 1 ⊠ (u ⊞ k) ⊟ (b ⊞ c ⊞ q 2 1 ⊠ k)) ⊡ q 4 1,
    (q 2 1 ⊠ (u ⊞ k) ⊟ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ (b ⊞ c ⊟ u) ⊠ q 0 1 ⊞ q 2 1 ⊠ k)) ⊡ q 4 1,
    (q 3 1 ⊠ (u ⊞ k) ⊟ (b ⊞ c ⊞ q 2 1 ⊠ k)) ⊡ q 9 1,
    (q 3 1 ⊠ (u ⊞ k) ⊟ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ (b ⊞ c ⊟ u) ⊠ q 1 1 ⊞ q 2 1 ⊠ k)) ⊡ q 9 1,
    (q 3 1 ⊠ (u ⊞ k) ⊟ (b ⊞ c ⊞ q 3 1 ⊠ k)) ⊡ q 9 1,
    (q 3 1 ⊠ (u ⊞ k) ⊟ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ (b ⊞ c ⊟ u) ⊠ q 0 1 ⊞ q 3 1 ⊠ k)) ⊡ q 9 1,
    (q 4 1 ⊠ (u ⊞ k) ⊟ (b ⊞ c ⊞ q 3 1 ⊠ k)) ⊡ q 16 1,
    (q 4 1 ⊠ (u ⊞ k) ⊟ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ (b ⊞ c ⊟ u) ⊠ q 1 1 ⊞ q 3 1 ⊠ k)) ⊡ q 16 1,
    (q 4 1 ⊠ (u ⊞ k) ⊟ (b ⊞ c ⊞ q 4 1 ⊠ k)) ⊡ q 16 1,
    (q 4 1 ⊠ (u ⊞ k) ⊟ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ (b ⊞ c ⊟ u) ⊠ q 0 1 ⊞ q 4 1 ⊠ k)) ⊡ q 16 1,
    (q 5 1 ⊠ (u ⊞ k) ⊟ (b ⊞ c ⊞ q 4 1 ⊠ k)) ⊡ q 25 1,
    (q 5 1 ⊠ (u ⊞ k) ⊟ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ (b ⊞ c ⊟ u) ⊠ q 1 1 ⊞ q 4 1 ⊠ k)) ⊡ q 25 1,
    (q 5 1 ⊠ (u ⊞ k) ⊟ (b ⊞ c ⊞ q 5 1 ⊠ k)) ⊡ q 25 1,
    (q 5 1 ⊠ (u ⊞ k) ⊟ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ (b ⊞ c ⊟ u) ⊠ q 0 1 ⊞ q 5 1 ⊠ k)) ⊡ q 25 1,
    (q 6 1 ⊠ (u ⊞ k) ⊟ (b ⊞ c ⊞ q 5 1 ⊠ k)) ⊡ q 36 1,
    (q 6 1 ⊠ (u ⊞ k) ⊟ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ (b ⊞ c ⊟ u) ⊠ q 1 1 ⊞ q 5 1 ⊠ k)) ⊡ q 36 1,
    (q 6 1 ⊠ (u ⊞ k) ⊟ (b ⊞ c ⊞ q 6 1 ⊠ k)) ⊡ q 36 1,
    (q 6 1 ⊠ (u ⊞ k) ⊟ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ (b ⊞ c ⊟ u) ⊠ q 0 1 ⊞ q 6 1 ⊠ k)) ⊡ q 36 1,
    (q 7 1 ⊠ (u ⊞ k) ⊟ (b ⊞ c ⊞ q 6 1 ⊠ k)) ⊡ q 49 1,
    (q 7 1 ⊠ (u ⊞ k) ⊟ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ (b ⊞ c ⊟ u) ⊠ q 1 1 ⊞ q 6 1 ⊠ k)) ⊡ q 49 1,
    (q 7 1 ⊠ (u ⊞ k) ⊟ (b ⊞ c ⊞ q 7 1 ⊠ k)) ⊡ q 49 1,
    (q 7 1 ⊠ (u ⊞ k) ⊟ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ (b ⊞ c ⊟ u) ⊠ q 0 1 ⊞ q 7 1 ⊠ k)) ⊡ q 49 1,
    (q 8 1 ⊠ (u ⊞ k) ⊟ (b ⊞ c ⊞ q 7 1 ⊠ k)) ⊡ q 64 1,
    (q 8 1 ⊠ (u ⊞ k) ⊟ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ (b ⊞ c ⊟ u) ⊠ q 1 1 ⊞ q 7 1 ⊠ k)) ⊡ q 64 1,
    (q 8 1 ⊠ (u ⊞ k) ⊟ (b ⊞ c ⊞ q 8 1 ⊠ k)) ⊡ q 64 1,
    (q 8 1 ⊠ (u ⊞ k) ⊟ (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ (b ⊞ c ⊟ u) ⊠ q 0 1 ⊞ q 8 1 ⊠ k)) ⊡ q 64 1,
    (q 5 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ b ⊟ q 2 1 ⊠ a ⊞ q 2 1 ⊠ c) ⊡ q 49 1,
    (q 6 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ c) ⊡ q 49 1,
    (q 7 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ b ⊟ c) ⊡ q 49 1,
    (q 6 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 49 1,
    (q 6 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ b ⊟ q 2 1 ⊠ a ⊞ q 2 1 ⊠ c) ⊡ q 64 1,
    (q 7 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ c) ⊡ q 64 1,
    (q 8 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ b ⊟ c) ⊡ q 64 1,
    (q 7 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 64 1]
  let p := hs.foldl qmax (if near then qmax zero qgood else qmax zero (qmax q1 q2))
  let main := a ⊞ b ⊞ c ⊟ u ⊞ r ⊞ qmax r p
  let rare := a ⊞ c ⊞ q 2 1 ⊠ delta ⊞ r ⊞ qmax zero (qmax q1 q2)
  (if near then qmax main rare else main) ⊞ q 3 1000000

def margins (a b c m u delta : Fr) (near : Bool) : Prop :=
  qlt zero u ∧ qlt u c ∧ qlt a c ∧ qlt a m ∧ qlt m (a ⊞ b ⊞ c) ∧ qlt (q 4 5 ⊠ c) b ∧
  (if near then qlt zero delta ∧ qlt delta (c ⊟ u) ∧ qlt delta (b ⊞ q 2 1 ⊠ a ⊟ q 3 1 ⊠ c ⊞ u) else True)
theorem reciprocal_bound : (671355 : Int)*22343 > 1000000*15000 := by decide
theorem vertex_0 : margins (q 7 75) (q 58 525) (q 58 525) (q 8 35) (q 35779 1000000) (q 1 1000) true ∧ qlt (budget (q 7 75) (q 58 525) (q 58 525) (q 8 35) (q 35779 1000000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_1 : margins (q 73 750) (q 643 5250) (q 137 1050) (q 379 1750) (q 2353 31250) (q 1 1000) true ∧ qlt (budget (q 73 750) (q 643 5250) (q 137 1050) (q 379 1750) (q 2353 31250) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_2 : margins (q 71 700) (q 1 7) (q 1 7) (q 143 700) (q 87669 1000000) (q 1 1000) true ∧ qlt (budget (q 71 700) (q 1 7) (q 1 7) (q 143 700) (q 87669 1000000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_3 : margins (q 711 7000) (q 122 875) (q 129 875) (q 1427 7000) (q 4029 40000) (q 1 1000) true ∧ qlt (budget (q 711 7000) (q 122 875) (q 129 875) (q 1427 7000) (q 4029 40000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_4 : margins (q 884 8625) (q 8329 60375) (q 8812 60375) (q 4047 20125) (q 47967 500000) (q 1 1000) true ∧ qlt (budget (q 884 8625) (q 8329 60375) (q 8812 60375) (q 4047 20125) (q 47967 500000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_5 : margins (q 178 1725) (q 1691 12075) (q 1691 12075) (q 801 4025) (q 87287 1000000) (q 1 1000) true ∧ qlt (budget (q 178 1725) (q 1691 12075) (q 1691 12075) (q 801 4025) (q 87287 1000000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_6 : margins (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) true ∧ qlt (budget (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_7 : margins (q 22 175) (q 1 7) (q 1 7) (q 103 525) (q 3073 31250) (q 21 1000) true ∧ qlt (budget (q 22 175) (q 1 7) (q 1 7) (q 103 525) (q 3073 31250) (q 21 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_8 : margins (q 73 750) (q 643 5250) (q 137 1050) (q 379 1750) (q 12209 200000) (q 1 1000) false ∧ qlt (budget (q 73 750) (q 643 5250) (q 137 1050) (q 379 1750) (q 12209 200000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_9 : margins (q 711 7000) (q 122 875) (q 129 875) (q 1427 7000) (q 5693 62500) (q 1 1000) false ∧ qlt (budget (q 711 7000) (q 122 875) (q 129 875) (q 1427 7000) (q 5693 62500) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_10 : margins (q 206 2025) (q 641 4725) (q 2161 14175) (q 961 4725) (q 47629 500000) (q 1 1000) false ∧ qlt (budget (q 206 2025) (q 641 4725) (q 2161 14175) (q 961 4725) (q 47629 500000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_11 : margins (q 884 8625) (q 8329 60375) (q 8812 60375) (q 4047 20125) (q 5677 62500) (q 1 1000) false ∧ qlt (budget (q 884 8625) (q 8329 60375) (q 8812 60375) (q 4047 20125) (q 5677 62500) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_12 : margins (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) false ∧ qlt (budget (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_13 : margins (q 71 700) (q 1 7) (q 1 7) (q 143 700) (q 87669 1000000) (q 1 1000) true ∧ qlt (budget (q 71 700) (q 1 7) (q 1 7) (q 143 700) (q 87669 1000000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_14 : margins (q 711 7000) (q 122 875) (q 129 875) (q 1427 7000) (q 4029 40000) (q 1 1000) true ∧ qlt (budget (q 711 7000) (q 122 875) (q 129 875) (q 1427 7000) (q 4029 40000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_15 : margins (q 884 8625) (q 8329 60375) (q 8812 60375) (q 4047 20125) (q 47967 500000) (q 1 1000) true ∧ qlt (budget (q 884 8625) (q 8329 60375) (q 8812 60375) (q 4047 20125) (q 47967 500000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_16 : margins (q 178 1725) (q 1691 12075) (q 1691 12075) (q 801 4025) (q 87287 1000000) (q 1 1000) true ∧ qlt (budget (q 178 1725) (q 1691 12075) (q 1691 12075) (q 801 4025) (q 87287 1000000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_17 : margins (q 57 550) (q 292 1925) (q 292 1925) (q 761 3850) (q 21141 200000) (q 1 1000) true ∧ qlt (budget (q 57 550) (q 292 1925) (q 292 1925) (q 761 3850) (q 21141 200000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_18 : margins (q 902 8625) (q 8707 60375) (q 1838 12075) (q 3921 20125) (q 105023 1000000) (q 1 1000) true ∧ qlt (budget (q 902 8625) (q 8707 60375) (q 1838 12075) (q 3921 20125) (q 105023 1000000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_19 : margins (q 577 5500) (q 2941 19250) (q 619 3850) (q 7463 38500) (q 120751 1000000) (q 1 1000) true ∧ qlt (budget (q 577 5500) (q 2941 19250) (q 619 3850) (q 7463 38500) (q 120751 1000000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_20 : margins (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) true ∧ qlt (budget (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_21 : margins (q 106 875) (q 128 875) (q 27 175) (q 506 2625) (q 112149 1000000) (q 1 1000) true ∧ qlt (budget (q 106 875) (q 128 875) (q 27 175) (q 506 2625) (q 112149 1000000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_22 : margins (q 22 175) (q 1 7) (q 1 7) (q 103 525) (q 3073 31250) (q 21 1000) true ∧ qlt (budget (q 22 175) (q 1 7) (q 1 7) (q 103 525) (q 3073 31250) (q 21 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_23 : margins (q 711 7000) (q 122 875) (q 129 875) (q 1427 7000) (q 5693 62500) (q 1 1000) false ∧ qlt (budget (q 711 7000) (q 122 875) (q 129 875) (q 1427 7000) (q 5693 62500) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_24 : margins (q 206 2025) (q 641 4725) (q 2161 14175) (q 961 4725) (q 47629 500000) (q 1 1000) false ∧ qlt (budget (q 206 2025) (q 641 4725) (q 2161 14175) (q 961 4725) (q 47629 500000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_25 : margins (q 884 8625) (q 8329 60375) (q 8812 60375) (q 4047 20125) (q 5677 62500) (q 1 1000) false ∧ qlt (budget (q 884 8625) (q 8329 60375) (q 8812 60375) (q 4047 20125) (q 5677 62500) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_26 : margins (q 902 8625) (q 8707 60375) (q 1838 12075) (q 3921 20125) (q 105023 1000000) (q 1 1000) false ∧ qlt (budget (q 902 8625) (q 8707 60375) (q 1838 12075) (q 3921 20125) (q 105023 1000000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_27 : margins (q 577 5500) (q 2941 19250) (q 619 3850) (q 7463 38500) (q 118921 1000000) (q 1 1000) false ∧ qlt (budget (q 577 5500) (q 2941 19250) (q 619 3850) (q 7463 38500) (q 118921 1000000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_28 : margins (q 323 3075) (q 1097 7175) (q 3481 21525) (q 1388 7175) (q 120287 1000000) (q 1 1000) false ∧ qlt (budget (q 323 3075) (q 1097 7175) (q 3481 21525) (q 1388 7175) (q 120287 1000000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_29 : margins (q 89 840) (q 89 600) (q 2759 16800) (q 267 1400) (q 122999 1000000) (q 1 1000) false ∧ qlt (budget (q 89 840) (q 89 600) (q 2759 16800) (q 267 1400) (q 122999 1000000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_30 : margins (q 89 840) (q 89 600) (q 243 1400) (q 267 1400) (q 13323 100000) (q 1 1000) false ∧ qlt (budget (q 89 840) (q 89 600) (q 243 1400) (q 267 1400) (q 13323 100000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_31 : margins (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) false ∧ qlt (budget (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_32 : margins (q 782 6825) (q 344 2275) (q 233 1365) (q 1282 6825) (q 8451 62500) (q 1 1000) false ∧ qlt (budget (q 782 6825) (q 344 2275) (q 233 1365) (q 1282 6825) (q 8451 62500) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_33 : margins (q 106 875) (q 128 875) (q 27 175) (q 506 2625) (q 112149 1000000) (q 1 1000) false ∧ qlt (budget (q 106 875) (q 128 875) (q 27 175) (q 506 2625) (q 112149 1000000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_34 : margins (q 669 6125) (q 122 875) (q 129 875) (q 1233 6125) (q 11699 125000) (q 1 1000) true ∧ qlt (budget (q 669 6125) (q 122 875) (q 129 875) (q 1233 6125) (q 11699 125000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_35 : margins (q 134 1225) (q 1 7) (q 1 7) (q 247 1225) (q 45259 500000) (q 1 1000) true ∧ qlt (budget (q 134 1225) (q 1 7) (q 1 7) (q 247 1225) (q 45259 500000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_36 : margins (q 869 7875) (q 1067 7875) (q 226 1575) (q 229 1125) (q 17371 200000) (q 1 1000) true ∧ qlt (budget (q 869 7875) (q 1067 7875) (q 226 1575) (q 229 1125) (q 17371 200000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_37 : margins (q 869 7875) (q 8753 63000) (q 9257 63000) (q 1801 9000) (q 46887 500000) (q 1 1000) true ∧ qlt (budget (q 869 7875) (q 8753 63000) (q 9257 63000) (q 1801 9000) (q 46887 500000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_38 : margins (q 178 1575) (q 41 315) (q 41 315) (q 47 225) (q 35591 500000) (q 1 1000) true ∧ qlt (budget (q 178 1575) (q 41 315) (q 41 315) (q 47 225) (q 35591 500000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_39 : margins (q 178 1575) (q 89 630) (q 89 630) (q 89 450) (q 45623 500000) (q 1 1000) true ∧ qlt (budget (q 178 1575) (q 89 630) (q 89 630) (q 89 450) (q 45623 500000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_40 : margins (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) true ∧ qlt (budget (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_41 : margins (q 22 175) (q 1 7) (q 1 7) (q 103 525) (q 3073 31250) (q 21 1000) true ∧ qlt (budget (q 22 175) (q 1 7) (q 1 7) (q 103 525) (q 3073 31250) (q 21 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_42 : margins (q 1318 12075) (q 111 805) (q 361 2415) (q 347 1725) (q 23813 250000) (q 1 1000) false ∧ qlt (budget (q 1318 12075) (q 111 805) (q 361 2415) (q 347 1725) (q 23813 250000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_43 : margins (q 669 6125) (q 122 875) (q 129 875) (q 1233 6125) (q 11699 125000) (q 1 1000) false ∧ qlt (budget (q 669 6125) (q 122 875) (q 129 875) (q 1233 6125) (q 11699 125000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_44 : margins (q 869 7875) (q 1067 7875) (q 226 1575) (q 229 1125) (q 17371 200000) (q 1 1000) false ∧ qlt (budget (q 869 7875) (q 1067 7875) (q 226 1575) (q 229 1125) (q 17371 200000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_45 : margins (q 869 7875) (q 8753 63000) (q 9257 63000) (q 1801 9000) (q 46887 500000) (q 1 1000) false ∧ qlt (budget (q 869 7875) (q 8753 63000) (q 9257 63000) (q 1801 9000) (q 46887 500000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_46 : margins (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) false ∧ qlt (budget (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_47 : margins (q 2861 27125) (q 4138 27125) (q 871 5425) (q 751 3875) (q 119167 1000000) (q 1 1000) true ∧ qlt (budget (q 2861 27125) (q 4138 27125) (q 871 5425) (q 751 3875) (q 119167 1000000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_48 : margins (q 582 5425) (q 163 1085) (q 163 1085) (q 153 775) (q 103977 1000000) (q 1 1000) true ∧ qlt (budget (q 582 5425) (q 163 1085) (q 163 1085) (q 153 775) (q 103977 1000000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_49 : margins (q 669 6125) (q 122 875) (q 129 875) (q 1233 6125) (q 11699 125000) (q 1 1000) true ∧ qlt (budget (q 669 6125) (q 122 875) (q 129 875) (q 1233 6125) (q 11699 125000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_50 : margins (q 134 1225) (q 1 7) (q 1 7) (q 247 1225) (q 45259 500000) (q 1 1000) true ∧ qlt (budget (q 134 1225) (q 1 7) (q 1 7) (q 247 1225) (q 45259 500000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_51 : margins (q 869 7875) (q 8753 63000) (q 9257 63000) (q 1801 9000) (q 46887 500000) (q 1 1000) true ∧ qlt (budget (q 869 7875) (q 8753 63000) (q 9257 63000) (q 1801 9000) (q 46887 500000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_52 : margins (q 869 7875) (q 9131 63000) (q 1927 12600) (q 1747 9000) (q 6699 62500) (q 1 1000) true ∧ qlt (budget (q 869 7875) (q 9131 63000) (q 1927 12600) (q 1747 9000) (q 6699 62500) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_53 : margins (q 178 1575) (q 89 630) (q 89 630) (q 89 450) (q 45623 500000) (q 1 1000) true ∧ qlt (budget (q 178 1575) (q 89 630) (q 89 630) (q 89 450) (q 45623 500000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_54 : margins (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) true ∧ qlt (budget (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_55 : margins (q 106 875) (q 128 875) (q 27 175) (q 506 2625) (q 112149 1000000) (q 1 1000) true ∧ qlt (budget (q 106 875) (q 128 875) (q 27 175) (q 506 2625) (q 112149 1000000) (q 1 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_56 : margins (q 22 175) (q 1 7) (q 1 7) (q 103 525) (q 3073 31250) (q 21 1000) true ∧ qlt (budget (q 22 175) (q 1 7) (q 1 7) (q 103 525) (q 3073 31250) (q 21 1000) true ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_57 : margins (q 383 3675) (q 181 1225) (q 128 735) (q 703 3675) (q 133039 1000000) (q 1 1000) false ∧ qlt (budget (q 383 3675) (q 181 1225) (q 128 735) (q 703 3675) (q 133039 1000000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_58 : margins (q 221 2100) (q 107 700) (q 17 105) (q 29 150) (q 4823 40000) (q 1 1000) false ∧ qlt (budget (q 221 2100) (q 107 700) (q 17 105) (q 29 150) (q 4823 40000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_59 : margins (q 2861 27125) (q 4138 27125) (q 871 5425) (q 751 3875) (q 118653 1000000) (q 1 1000) false ∧ qlt (budget (q 2861 27125) (q 4138 27125) (q 871 5425) (q 751 3875) (q 118653 1000000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_60 : margins (q 2314 21525) (q 1068 7175) (q 712 4305) (q 4094 21525) (q 125009 1000000) (q 1 1000) false ∧ qlt (budget (q 2314 21525) (q 1068 7175) (q 712 4305) (q 4094 21525) (q 125009 1000000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_61 : margins (q 1318 12075) (q 111 805) (q 361 2415) (q 347 1725) (q 23813 250000) (q 1 1000) false ∧ qlt (budget (q 1318 12075) (q 111 805) (q 361 2415) (q 347 1725) (q 23813 250000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_62 : margins (q 669 6125) (q 122 875) (q 129 875) (q 1233 6125) (q 11699 125000) (q 1 1000) false ∧ qlt (budget (q 669 6125) (q 122 875) (q 129 875) (q 1233 6125) (q 11699 125000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_63 : margins (q 869 7875) (q 8753 63000) (q 9257 63000) (q 1801 9000) (q 46887 500000) (q 1 1000) false ∧ qlt (budget (q 869 7875) (q 8753 63000) (q 9257 63000) (q 1801 9000) (q 46887 500000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_64 : margins (q 869 7875) (q 9131 63000) (q 1927 12600) (q 1747 9000) (q 6699 62500) (q 1 1000) false ∧ qlt (budget (q 869 7875) (q 9131 63000) (q 1927 12600) (q 1747 9000) (q 6699 62500) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_65 : margins (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) false ∧ qlt (budget (q 4 35) (q 122 875) (q 129 875) (q 524 2625) (q 5953 62500) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_66 : margins (q 782 6825) (q 344 2275) (q 233 1365) (q 1282 6825) (q 8451 62500) (q 1 1000) false ∧ qlt (budget (q 782 6825) (q 344 2275) (q 233 1365) (q 1282 6825) (q 8451 62500) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
theorem vertex_67 : margins (q 106 875) (q 128 875) (q 27 175) (q 506 2625) (q 112149 1000000) (q 1 1000) false ∧ qlt (budget (q 106 875) (q 128 875) (q 27 175) (q 506 2625) (q 112149 1000000) (q 1 1000) false ⊞ q 1 100000) (q 178 525) := by unfold margins; decide
end C3Factorial175Certificate
