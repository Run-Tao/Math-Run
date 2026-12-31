import Std
namespace C3Weighted126Certificate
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

def qh (a b c m u : Fr) : Fr :=
  let k := m ⊟ a
  qmin ((q 2 1) ⊠ (u ⊞ k) ⊞ b ⊞ (q 2 1) ⊠ a ⊟ (q 2 1) ⊠ c)
    (u ⊞ (q 2 1) ⊠ k ⊞ c)

def budget (a b c m u : Fr) : Fr :=
  let k := m ⊟ a
  let w := k ⊞ qmax zero (u ⊞ (q 2 1) ⊠ a ⊟ (q 2 1) ⊠ c)
  let h := b ⊞ c ⊞ w
  let th := q 161 200
  let arch := th ⊠ (th ⊞ q 1 1) ⊠ u ⊡ q 2 1
          ⊞ (q 1 1 ⊞ (q 3 1) ⊠ th) ⊠ (k ⊞ w) ⊡ q 6 1
          ⊟ th ⊠ h ⊡ q 2 1
  let r := q 711477 1000000 ⊠ qmax zero arch
  let hh := qh a b c m u
  let g := q 7 8 ⊠ u ⊞ k ⊡ q 7 8
  let f0 := g ⊠ g ⊡ (q 4 1 ⊠ hh)
  let hs : List Fr :=
    [qmax u k ⊡ q 6 1, u ⊟ ((a ⊞ b) ⊡ q 2 1),
     k ⊡ q 5 1, u ⊡ q 12 1 ⊞ k ⊡ q 8 1,
     (q 5 1 ⊠ u ⊞ k ⊟ b ⊟ c) ⊡ q 25 1,
     (q 4 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 25 1,
     (q 4 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ b ⊟ c) ⊡ q 16 1,
     (q 3 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 16 1, f0]
  let heights : List (Int × Int) := [(2,2),(3,2),(3,3),(4,3),(4,4)]
  let hs := hs ++ heights.map (fun dj =>
    let d:=q dj.1 1
    let j:=q dj.2 1
    let h0:=qmin (b ⊞ c ⊞ j ⊠ k)
      (q 2 1 ⊠ a ⊞ q 2 1 ⊠ b ⊟ (b ⊞ c ⊟ u) ⊠ (d ⊟ j) ⊞ j ⊠ k)
    (d ⊠ (u ⊞ k) ⊟ h0) ⊡ (d ⊠ d))
  let p := hs.foldl qmax zero
  a ⊞ b ⊞ c ⊟ u ⊞ r ⊞ qmax r p

def margins (a b c m u : Fr) : Prop :=
  qlt zero u ∧ qle u c ∧ qlt a c ∧ qlt a m ∧
  qlt m (a ⊞ b ⊞ c) ∧ qlt zero (qh a b c m u)

theorem reciprocal_bound :
 (711477 : Int)^2 * 8 * 261^3 > 1000000^2 * 9 * 200^3 := by decide

theorem vertex_0_0_0 : margins (q 7 72) (q 61 504) (q 61 504) (q 37 168) (q 2767 50000) ∧ qlt (budget (q 7 72) (q 61 504) (q 61 504) (q 37 168) (q 2767 50000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_0_0_1 : margins (q 23 224) (q 1 7) (q 1 7) (q 137 672) (q 47949 500000) ∧ qlt (budget (q 23 224) (q 1 7) (q 1 7) (q 137 672) (q 47949 500000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_0_0_2 : margins (q 25 243) (q 313 2268) (q 254 1701) (q 461 2268) (q 12529 125000) ∧ qlt (budget (q 25 243) (q 313 2268) (q 254 1701) (q 461 2268) (q 12529 125000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_0_0_3 : margins (q 43 414) (q 817 5796) (q 817 5796) (q 129 644) (q 47971 500000) ∧ qlt (budget (q 43 414) (q 817 5796) (q 817 5796) (q 129 644) (q 47971 500000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_0_0_4 : margins (q 5 42) (q 1 7) (q 1 7) (q 25 126) (q 104363 1000000) ∧ qlt (budget (q 5 42) (q 1 7) (q 1 7) (q 25 126) (q 104363 1000000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_0_1_0 : margins (q 23 224) (q 1 7) (q 1 7) (q 137 672) (q 47949 500000) ∧ qlt (budget (q 23 224) (q 1 7) (q 1 7) (q 137 672) (q 47949 500000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_0_1_1 : margins (q 25 243) (q 313 2268) (q 254 1701) (q 461 2268) (q 12529 125000) ∧ qlt (budget (q 25 243) (q 313 2268) (q 254 1701) (q 461 2268) (q 12529 125000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_0_1_2 : margins (q 43 414) (q 817 5796) (q 817 5796) (q 129 644) (q 47971 500000) ∧ qlt (budget (q 43 414) (q 817 5796) (q 817 5796) (q 129 644) (q 47971 500000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_0_1_3 : margins (q 5 48) (q 25 168) (q 25 168) (q 67 336) (q 108893 1000000) ∧ qlt (budget (q 5 48) (q 25 168) (q 25 168) (q 67 336) (q 108893 1000000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_0_1_4 : margins (q 157 1476) (q 173 1148) (q 425 2583) (q 166 861) (q 2043 15625) ∧ qlt (budget (q 157 1476) (q 173 1148) (q 425 2583) (q 166 861) (q 2043 15625) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_0_1_5 : margins (q 215 2016) (q 43 288) (q 1333 8064) (q 43 224) (q 131563 1000000) ∧ qlt (budget (q 215 2016) (q 43 288) (q 1333 8064) (q 43 224) (q 131563 1000000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_0_1_6 : margins (q 215 2016) (q 43 288) (q 113 672) (q 43 224) (q 26977 200000) ∧ qlt (budget (q 215 2016) (q 43 288) (q 113 672) (q 43 224) (q 26977 200000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_0_1_7 : margins (q 179 1638) (q 41 273) (q 137 819) (q 313 1638) (q 135473 1000000) ∧ qlt (budget (q 179 1638) (q 41 273) (q 137 819) (q 313 1638) (q 135473 1000000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_0_1_8 : margins (q 5 42) (q 1 7) (q 1 7) (q 25 126) (q 104363 1000000) ∧ qlt (budget (q 5 42) (q 1 7) (q 1 7) (q 25 126) (q 104363 1000000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_1_0_0 : margins (q 325 2898) (q 68 483) (q 211 1449) (q 83 414) (q 102423 1000000) ∧ qlt (budget (q 325 2898) (q 68 483) (q 211 1449) (q 83 414) (q 102423 1000000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_1_0_1 : margins (q 11 98) (q 1 7) (q 1 7) (q 59 294) (q 25211 250000) ∧ qlt (budget (q 11 98) (q 1 7) (q 1 7) (q 59 294) (q 25211 250000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_1_0_2 : margins (q 43 378) (q 26 189) (q 26 189) (q 11 54) (q 90767 1000000) ∧ qlt (budget (q 43 378) (q 26 189) (q 26 189) (q 11 54) (q 90767 1000000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_1_0_3 : margins (q 43 378) (q 215 1512) (q 215 1512) (q 43 216) (q 25357 250000) ∧ qlt (budget (q 43 378) (q 215 1512) (q 215 1512) (q 43 216) (q 25357 250000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_1_0_4 : margins (q 5 42) (q 1 7) (q 1 7) (q 25 126) (q 104363 1000000) ∧ qlt (budget (q 5 42) (q 1 7) (q 1 7) (q 25 126) (q 104363 1000000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_1_1_0 : margins (q 95 882) (q 22 147) (q 74 441) (q 169 882) (q 2108 15625) ∧ qlt (budget (q 95 882) (q 22 147) (q 74 441) (q 169 882) (q 2108 15625) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_1_1_1 : margins (q 299 2772) (q 139 924) (q 115 693) (q 19 99) (q 133017 1000000) ∧ qlt (budget (q 299 2772) (q 139 924) (q 115 693) (q 19 99) (q 133017 1000000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_1_1_2 : margins (q 559 5166) (q 43 287) (q 430 2583) (q 989 5166) (q 6681 50000) ∧ qlt (budget (q 559 5166) (q 43 287) (q 430 2583) (q 989 5166) (q 6681 50000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_1_1_3 : margins (q 179 1638) (q 41 273) (q 137 819) (q 313 1638) (q 135473 1000000) ∧ qlt (budget (q 179 1638) (q 41 273) (q 137 819) (q 313 1638) (q 135473 1000000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_1_1_4 : margins (q 145 1302) (q 95 651) (q 95 651) (q 37 186) (q 53349 500000) ∧ qlt (budget (q 145 1302) (q 95 651) (q 95 651) (q 37 186) (q 53349 500000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_1_1_5 : margins (q 325 2898) (q 68 483) (q 211 1449) (q 83 414) (q 102423 1000000) ∧ qlt (budget (q 325 2898) (q 68 483) (q 211 1449) (q 83 414) (q 102423 1000000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_1_1_6 : margins (q 11 98) (q 1 7) (q 1 7) (q 59 294) (q 25211 250000) ∧ qlt (budget (q 11 98) (q 1 7) (q 1 7) (q 59 294) (q 25211 250000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_1_1_7 : margins (q 43 378) (q 215 1512) (q 215 1512) (q 43 216) (q 25357 250000) ∧ qlt (budget (q 43 378) (q 215 1512) (q 215 1512) (q 43 216) (q 25357 250000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

theorem vertex_1_1_8 : margins (q 5 42) (q 1 7) (q 1 7) (q 25 126) (q 104363 1000000) ∧ qlt (budget (q 5 42) (q 1 7) (q 1 7) (q 25 126) (q 104363 1000000) ⊞ q 1 100000) (q 43 126) := by unfold margins; decide

end C3Weighted126Certificate
