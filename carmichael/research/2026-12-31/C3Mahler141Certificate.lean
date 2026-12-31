import Std
namespace C3Mahler141Certificate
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
  let th := q 4 5
  let arch := th ⊠ (th ⊞ q 1 1) ⊠ u ⊡ q 2 1
          ⊞ (q 1 1 ⊞ (q 3 1) ⊠ th) ⊠ (k ⊞ w) ⊡ q 6 1
          ⊟ th ⊠ h ⊡ q 2 1
  let r := q 357793 500000 ⊠ qmax zero arch
  let proj := (q 44 1 ⊠ u ⊞ q 27 1 ⊠ w ⊟ q 12 1 ⊠ b ⊟ q 12 1 ⊠ c) ⊡ q 289 1
  let sing := (q 2 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ q 2 1 ⊠ b ⊞ q 2 1 ⊠ c) ⊡ q 16 1
  let hs : List Fr :=
    [qmax u k ⊡ q 6 1, u ⊟ ((a ⊞ b) ⊡ q 2 1),
     k ⊡ q 5 1, (q 32 1 ⊠ u ⊞ q 75 1 ⊠ k) ⊡ q 529 1,
      (q 3 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ b ⊟ q 2 1 ⊠ a ⊞ q 2 1 ⊠ c) ⊡ q 25 1,
      (q 4 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ c) ⊡ q 25 1,
      (q 5 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ b ⊟ c) ⊡ q 25 1,
      (q 4 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 25 1,
     (q 5 1 ⊠ u ⊞ k ⊟ b ⊟ c) ⊡ q 25 1,
     (q 4 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 25 1,
     (q 4 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ b ⊟ c) ⊡ q 16 1,
     (q 3 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 16 1, proj,sing]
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
  qlt m (a ⊞ b ⊞ c)

theorem reciprocal_bound : (357793 : Int)^2 * 8 * 13^3 > 500000^2 * 9 * 10^3 := by decide

theorem vertex_0_0_0 : margins (q 9 94) (q 11 94) (q 11 94) (q 21 94) (q 48239 1000000) ∧ qlt (budget (q 9 94) (q 11 94) (q 11 94) (q 21 94) (q 48239 1000000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_0_0_1 : margins (q 269 2632) (q 1 7) (q 1 7) (q 537 2632) (q 46029 500000) ∧ qlt (budget (q 269 2632) (q 1 7) (q 1 7) (q 537 2632) (q 46029 500000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_0_0_2 : margins (q 130 1269) (q 58 423) (q 191 1269) (q 86 423) (q 96199 1000000) ∧ qlt (budget (q 130 1269) (q 58 423) (q 191 1269) (q 86 423) (q 96199 1000000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_0_0_3 : margins (q 112 1081) (q 152 1081) (q 152 1081) (q 216 1081) (q 45767 500000) ∧ qlt (budget (q 112 1081) (q 152 1081) (q 152 1081) (q 216 1081) (q 45767 500000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_0_0_4 : margins (q 40 329) (q 1 7) (q 1 7) (q 65 329) (q 50309 500000) ∧ qlt (budget (q 40 329) (q 1 7) (q 1 7) (q 65 329) (q 50309 500000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_0_1_0 : margins (q 269 2632) (q 1 7) (q 1 7) (q 537 2632) (q 46029 500000) ∧ qlt (budget (q 269 2632) (q 1 7) (q 1 7) (q 537 2632) (q 46029 500000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_0_1_1 : margins (q 130 1269) (q 58 423) (q 191 1269) (q 86 423) (q 96199 1000000) ∧ qlt (budget (q 130 1269) (q 58 423) (q 191 1269) (q 86 423) (q 96199 1000000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_0_1_2 : margins (q 112 1081) (q 152 1081) (q 152 1081) (q 216 1081) (q 45767 500000) ∧ qlt (budget (q 112 1081) (q 152 1081) (q 152 1081) (q 216 1081) (q 45767 500000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_0_1_3 : margins (q 215 2068) (q 155 1034) (q 155 1034) (q 411 2068) (q 26339 250000) ∧ qlt (budget (q 215 2068) (q 155 1034) (q 155 1034) (q 411 2068) (q 26339 250000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_0_1_4 : margins (q 204 1927) (q 292 1927) (q 315 1927) (q 372 1927) (q 32097 250000) ∧ qlt (budget (q 204 1927) (q 292 1927) (q 315 1927) (q 372 1927) (q 32097 250000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_0_1_5 : margins (q 5 47) (q 7 47) (q 31 188) (q 9 47) (q 13043 100000) ∧ qlt (budget (q 5 47) (q 7 47) (q 31 188) (q 9 47) (q 13043 100000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_0_1_6 : margins (q 5 47) (q 7 47) (q 8 47) (q 9 47) (q 5473 40000) ∧ qlt (budget (q 5 47) (q 7 47) (q 8 47) (q 9 47) (q 5473 40000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_0_1_7 : margins (q 68 611) (q 92 611) (q 103 611) (q 116 611) (q 13957 100000) ∧ qlt (budget (q 68 611) (q 92 611) (q 103 611) (q 116 611) (q 13957 100000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_0_1_8 : margins (q 40 329) (q 1 7) (q 1 7) (q 65 329) (q 50309 500000) ∧ qlt (budget (q 40 329) (q 1 7) (q 1 7) (q 65 329) (q 50309 500000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_1_0_0 : margins (q 120 1081) (q 151 1081) (q 159 1081) (q 217 1081) (q 157 1600) ∧ qlt (budget (q 120 1081) (q 151 1081) (q 159 1081) (q 217 1081) (q 157 1600) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_1_0_1 : margins (q 256 2303) (q 1 7) (q 1 7) (q 463 2303) (q 95677 1000000) ∧ qlt (budget (q 256 2303) (q 1 7) (q 1 7) (q 463 2303) (q 95677 1000000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_1_0_2 : margins (q 16 141) (q 19 141) (q 19 141) (q 29 141) (q 82387 1000000) ∧ qlt (budget (q 16 141) (q 19 141) (q 19 141) (q 29 141) (q 82387 1000000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_1_0_3 : margins (q 16 141) (q 20 141) (q 20 141) (q 28 141) (q 9647 100000) ∧ qlt (budget (q 16 141) (q 20 141) (q 20 141) (q 28 141) (q 9647 100000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_1_0_4 : margins (q 40 329) (q 1 7) (q 1 7) (q 65 329) (q 50309 500000) ∧ qlt (budget (q 40 329) (q 1 7) (q 1 7) (q 65 329) (q 50309 500000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_1_1_0 : margins (q 5 47) (q 7 47) (q 8 47) (q 9 47) (q 5473 40000) ∧ qlt (budget (q 5 47) (q 7 47) (q 8 47) (q 9 47) (q 5473 40000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_1_1_1 : margins (q 221 2068) (q 313 2068) (q 85 517) (q 199 1034) (q 130453 1000000) ∧ qlt (budget (q 221 2068) (q 313 2068) (q 85 517) (q 199 1034) (q 130453 1000000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_1_1_2 : margins (q 208 1927) (q 288 1927) (q 320 1927) (q 368 1927) (q 8333 62500) ∧ qlt (budget (q 208 1927) (q 288 1927) (q 320 1927) (q 368 1927) (q 8333 62500) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_1_1_3 : margins (q 160 1457) (q 215 1457) (q 215 1457) (q 289 1457) (q 103783 1000000) ∧ qlt (budget (q 160 1457) (q 215 1457) (q 215 1457) (q 289 1457) (q 103783 1000000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_1_1_4 : margins (q 120 1081) (q 151 1081) (q 159 1081) (q 217 1081) (q 157 1600) ∧ qlt (budget (q 120 1081) (q 151 1081) (q 159 1081) (q 217 1081) (q 157 1600) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_1_1_5 : margins (q 256 2303) (q 1 7) (q 1 7) (q 463 2303) (q 95677 1000000) ∧ qlt (budget (q 256 2303) (q 1 7) (q 1 7) (q 463 2303) (q 95677 1000000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_1_1_6 : margins (q 68 611) (q 92 611) (q 103 611) (q 116 611) (q 13957 100000) ∧ qlt (budget (q 68 611) (q 92 611) (q 103 611) (q 116 611) (q 13957 100000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_1_1_7 : margins (q 16 141) (q 20 141) (q 20 141) (q 28 141) (q 9647 100000) ∧ qlt (budget (q 16 141) (q 20 141) (q 20 141) (q 28 141) (q 9647 100000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

theorem vertex_1_1_8 : margins (q 40 329) (q 1 7) (q 1 7) (q 65 329) (q 50309 500000) ∧ qlt (budget (q 40 329) (q 1 7) (q 1 7) (q 65 329) (q 50309 500000) ⊞ q 1 100000) (q 16 47) := by unfold margins; decide

end C3Mahler141Certificate
