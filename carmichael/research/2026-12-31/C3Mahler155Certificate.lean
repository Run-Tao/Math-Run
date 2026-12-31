import Std
namespace C3Mahler155Certificate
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

def budget (a b c m u : Fr) : Fr :=
  let k := m ⊟ a
  let w := k ⊞ qmax zero (u ⊞ (q 2 1) ⊠ a ⊟ (q 2 1) ⊠ c)
  let h := b ⊞ c ⊞ w
  let th := q 411 500
  let arch := th ⊠ (th ⊞ q 1 1) ⊠ u ⊡ q 2 1
          ⊞ (q 1 1 ⊞ (q 3 1) ⊠ th) ⊠ (k ⊞ w) ⊡ q 6 1
          ⊟ th ⊠ h ⊡ q 2 1
  let r := q 697797 1000000 ⊠ qmax zero arch
  let bc := b ⊞ c
  let D0 := q 2 1 ⊠ a ⊞ b ⊟ c
  let g := qmin (b ⊞ q 2 1 ⊠ a ⊟ q 2 1 ⊠ c) (c ⊟ u)
  let hs : List Fr := [zero,
    k ⊟ b,
    (q 2 1 ⊠ u ⊟ bc) ⊡ q 4 1,
    (q 2 1 ⊠ u ⊟ q 2 1 ⊠ a ⊟ q 2 1 ⊠ b) ⊡ q 4 1,
    (q 3 1 ⊠ u ⊞ k ⊟ bc) ⊡ q 9 1,
    (q 2 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 9 1,
    (q 4 1 ⊠ u ⊞ k ⊟ bc) ⊡ q 16 1,
    (q 3 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 16 1,
    (q 4 1 ⊠ k ⊟ b) ⊡ q 16 1,
    (q 6 1 ⊠ w ⊞ q 13 1 ⊠ u ⊟ q 6 1 ⊠ a ⊟ q 6 1 ⊠ b) ⊡ q 64 1,
    (q 3 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ q 3 1 ⊠ b ⊞ c) ⊡ q 16 1,
    (q 8 1 ⊠ u ⊞ q 3 1 ⊠ w ⊟ q 3 1 ⊠ bc) ⊡ q 32 1,
    (q 3 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ bc) ⊡ q 16 1,
    (q 2 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ q 2 1 ⊠ b ⊞ q 2 1 ⊠ c) ⊡ q 16 1,
    (q 44 1 ⊠ u ⊞ q 27 1 ⊠ w ⊟ q 12 1 ⊠ bc ⊟ q 12 1 ⊠ g) ⊡ q 289 1,
    (q 5 1 ⊠ k ⊟ b) ⊡ q 25 1,
    (q 2 1 ⊠ u ⊞ q 4 1 ⊠ k ⊟ bc) ⊡ q 25 1,
    (q 2 1 ⊠ u ⊞ q 3 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ b ⊞ q 3 1 ⊠ c) ⊡ q 25 1,
    (q 45 1 ⊠ w ⊞ q 16 1 ⊠ u ⊟ q 12 1 ⊠ D0) ⊡ q 361 1,
    (q 54 1 ⊠ w ⊞ q 16 1 ⊠ u ⊟ q 24 1 ⊠ D0) ⊡ q 484 1,
    (q 33 1 ⊠ w ⊞ q 92 1 ⊠ u ⊟ q 36 1 ⊠ bc) ⊡ q 529 1,
    (q 33 1 ⊠ w ⊞ q 80 1 ⊠ u ⊟ q 24 1 ⊠ a ⊟ q 36 1 ⊠ b ⊟ q 12 1 ⊠ c) ⊡ q 529 1,
    (q 16 1 ⊠ w ⊞ q 24 1 ⊠ u ⊟ q 6 1 ⊠ bc) ⊡ q 196 1,
    (q 3 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ b) ⊡ q 25 1,
    (q 3 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ q 2 1 ⊠ b ⊞ q 2 1 ⊠ c) ⊡ q 25 1,
    (q 3 1 ⊠ w ⊞ q 6 1 ⊠ u ⊟ q 2 1 ⊠ bc) ⊡ q 48 1,
    (q 5 1 ⊠ u ⊞ k ⊟ bc) ⊡ q 25 1,
    (q 4 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 25 1,
    (u ⊞ q 5 1 ⊠ k) ⊡ q 36 1,
    (q 9 1 ⊠ u ⊞ q 16 1 ⊠ k) ⊡ q 147 1,
    (qmax u k) ⊡ q 10 1,
    (q 6 1 ⊠ k ⊟ b) ⊡ q 36 1,
    (q 6 1 ⊠ u ⊞ k ⊟ bc) ⊡ q 36 1,
    (q 5 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 36 1,
    (q 5 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ bc) ⊡ q 36 1,
    (q 4 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ q 2 1 ⊠ b ⊞ q 2 1 ⊠ c) ⊡ q 36 1,
    (q 45 1 ⊠ w ⊞ q 64 1 ⊠ u ⊟ q 12 1 ⊠ (q 3 1 ⊠ (bc ⊟ u) ⊞ g)) ⊡ q 961 1,
    (q 7 1 ⊠ k ⊟ b) ⊡ q 49 1,
    (q 7 1 ⊠ u ⊞ k ⊟ bc) ⊡ q 49 1,
    (q 6 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 49 1,
    (q 6 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ bc) ⊡ q 49 1,
    (q 5 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ q 2 1 ⊠ b ⊞ q 2 1 ⊠ c) ⊡ q 49 1,
    (q 54 1 ⊠ w ⊞ q 80 1 ⊠ u ⊟ q 12 1 ⊠ (q 4 1 ⊠ (bc ⊟ u) ⊞ g)) ⊡ q 1444 1,
    (q 8 1 ⊠ k ⊟ b) ⊡ q 64 1,
    (q 8 1 ⊠ u ⊞ k ⊟ bc) ⊡ q 64 1,
    (q 7 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 64 1,
    (q 7 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ bc) ⊡ q 64 1,
    (q 6 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ q 2 1 ⊠ b ⊞ q 2 1 ⊠ c) ⊡ q 64 1,
    (q 63 1 ⊠ w ⊞ q 96 1 ⊠ u ⊟ q 12 1 ⊠ (q 5 1 ⊠ (bc ⊟ u) ⊞ g)) ⊡ q 2025 1,
    (q 9 1 ⊠ k ⊟ b) ⊡ q 81 1,
    (q 9 1 ⊠ u ⊞ k ⊟ bc) ⊡ q 81 1,
    (q 8 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 81 1,
    (q 8 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ bc) ⊡ q 81 1,
    (q 7 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ q 2 1 ⊠ b ⊞ q 2 1 ⊠ c) ⊡ q 81 1,
    (q 72 1 ⊠ w ⊞ q 112 1 ⊠ u ⊟ q 12 1 ⊠ (q 6 1 ⊠ (bc ⊟ u) ⊞ g)) ⊡ q 2704 1]
  let p := hs.foldl qmax zero
  a ⊞ b ⊞ c ⊟ u ⊞ r ⊞ qmax r p

def margins (a b c m u : Fr) : Prop :=
  qlt zero u ∧ qle u c ∧ qlt a c ∧ qlt a m ∧
  qlt m (a ⊞ b ⊞ c) ∧ qlt c (q 2 1 ⊠ a)

theorem reciprocal_bound : (697797 : Int)^2 * 8 * 661^3 > 1000000^2 * 9 * 500^3 := by decide

theorem vertex_0 : margins (q 44 465) (q 53 465) (q 53 465) (q 7 31) (q 21457 500000) ∧ qlt (budget (q 44 465) (q 53 465) (q 53 465) (q 7 31) (q 21457 500000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_1 : margins (q 221 2170) (q 1 7) (q 1 7) (q 443 2170) (q 43041 500000) ∧ qlt (budget (q 221 2170) (q 1 7) (q 1 7) (q 443 2170) (q 43041 500000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_2 : margins (q 1282 12555) (q 571 4185) (q 1901 12555) (q 851 4185) (q 44739 500000) ∧ qlt (budget (q 1282 12555) (q 571 4185) (q 1901 12555) (q 851 4185) (q 44739 500000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_3 : margins (q 1106 10695) (q 1501 10695) (q 1501 10695) (q 711 3565) (q 86003 1000000) ∧ qlt (budget (q 1106 10695) (q 1501 10695) (q 1501 10695) (q 711 3565) (q 86003 1000000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_4 : margins (q 134 1085) (q 1 7) (q 1 7) (q 641 3255) (q 12189 125000) ∧ qlt (budget (q 134 1085) (q 1 7) (q 1 7) (q 641 3255) (q 12189 125000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_5 : margins (q 221 2170) (q 1 7) (q 1 7) (q 443 2170) (q 43041 500000) ∧ qlt (budget (q 221 2170) (q 1 7) (q 1 7) (q 443 2170) (q 43041 500000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_6 : margins (q 1282 12555) (q 571 4185) (q 1901 12555) (q 851 4185) (q 44739 500000) ∧ qlt (budget (q 1282 12555) (q 571 4185) (q 1901 12555) (q 851 4185) (q 44739 500000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_7 : margins (q 1106 10695) (q 1501 10695) (q 1501 10695) (q 711 3565) (q 86003 1000000) ∧ qlt (budget (q 1106 10695) (q 1501 10695) (q 1501 10695) (q 711 3565) (q 86003 1000000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_8 : margins (q 177 1705) (q 257 1705) (q 257 1705) (q 338 1705) (q 101461 1000000) ∧ qlt (budget (q 177 1705) (q 257 1705) (q 257 1705) (q 338 1705) (q 101461 1000000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_9 : margins (q 2011 19065) (q 967 6355) (q 3101 19065) (q 1228 6355) (q 116963 1000000) ∧ qlt (budget (q 2011 19065) (q 967 6355) (q 3101 19065) (q 1228 6355) (q 116963 1000000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_10 : margins (q 79 744) (q 553 3720) (q 79 480) (q 237 1240) (q 29667 250000) ∧ qlt (budget (q 79 744) (q 553 3720) (q 79 480) (q 237 1240) (q 29667 250000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_11 : margins (q 79 744) (q 553 3720) (q 213 1240) (q 237 1240) (q 125747 1000000) ∧ qlt (budget (q 79 744) (q 553 3720) (q 213 1240) (q 237 1240) (q 125747 1000000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_12 : margins (q 22 195) (q 304 2015) (q 205 1209) (q 1142 6045) (q 64681 500000) ∧ qlt (budget (q 22 195) (q 304 2015) (q 205 1209) (q 1142 6045) (q 64681 500000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_13 : margins (q 134 1085) (q 1 7) (q 1 7) (q 641 3255) (q 12189 125000) ∧ qlt (budget (q 134 1085) (q 1 7) (q 1 7) (q 641 3255) (q 12189 125000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_14 : margins (q 38 345) (q 99 713) (q 317 2139) (q 2149 10695) (q 46659 500000) ∧ qlt (budget (q 38 345) (q 99 713) (q 317 2139) (q 2149 10695) (q 46659 500000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_15 : margins (q 838 7595) (q 1 7) (q 1 7) (q 1529 7595) (q 90291 1000000) ∧ qlt (budget (q 838 7595) (q 1 7) (q 1 7) (q 1529 7595) (q 90291 1000000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_16 : margins (q 158 1395) (q 37 279) (q 37 279) (q 289 1395) (q 9193 125000) ∧ qlt (budget (q 158 1395) (q 37 279) (q 37 279) (q 289 1395) (q 9193 125000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_17 : margins (q 158 1395) (q 79 558) (q 79 558) (q 553 2790) (q 2863 31250) ∧ qlt (budget (q 158 1395) (q 79 558) (q 79 558) (q 553 2790) (q 2863 31250) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_18 : margins (q 134 1085) (q 1 7) (q 1 7) (q 641 3255) (q 12189 125000) ∧ qlt (budget (q 134 1085) (q 1 7) (q 1 7) (q 641 3255) (q 12189 125000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_19 : margins (q 49 465) (q 23 155) (q 16 93) (q 89 465) (q 62583 500000) ∧ qlt (budget (q 49 465) (q 23 155) (q 16 93) (q 89 465) (q 62583 500000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_20 : margins (q 2171 20460) (q 1037 6820) (q 167 1023) (q 1973 10230) (q 14737 125000) ∧ qlt (budget (q 2171 20460) (q 1037 6820) (q 167 1023) (q 1973 10230) (q 14737 125000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_21 : margins (q 2054 19065) (q 948 6355) (q 632 3813) (q 3634 19065) (q 6041 50000) ∧ qlt (budget (q 2054 19065) (q 948 6355) (q 632 3813) (q 3634 19065) (q 6041 50000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_22 : margins (q 522 4805) (q 143 961) (q 143 961) (q 951 4805) (q 50241 500000) ∧ qlt (budget (q 522 4805) (q 143 961) (q 143 961) (q 951 4805) (q 50241 500000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_23 : margins (q 38 345) (q 99 713) (q 317 2139) (q 2149 10695) (q 46659 500000) ∧ qlt (budget (q 38 345) (q 99 713) (q 317 2139) (q 2149 10695) (q 46659 500000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_24 : margins (q 838 7595) (q 1 7) (q 1 7) (q 1529 7595) (q 90291 1000000) ∧ qlt (budget (q 838 7595) (q 1 7) (q 1 7) (q 1529 7595) (q 90291 1000000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_25 : margins (q 22 195) (q 304 2015) (q 205 1209) (q 1142 6045) (q 64681 500000) ∧ qlt (budget (q 22 195) (q 304 2015) (q 205 1209) (q 1142 6045) (q 64681 500000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_26 : margins (q 158 1395) (q 79 558) (q 79 558) (q 553 2790) (q 2863 31250) ∧ qlt (budget (q 158 1395) (q 79 558) (q 79 558) (q 553 2790) (q 2863 31250) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

theorem vertex_27 : margins (q 134 1085) (q 1 7) (q 1 7) (q 641 3255) (q 12189 125000) ∧ qlt (budget (q 134 1085) (q 1 7) (q 1 7) (q 641 3255) (q 12189 125000) ⊞ q 1 100000) (q 158 465) := by unfold margins; decide

end C3Mahler155Certificate
