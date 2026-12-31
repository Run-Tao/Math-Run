import Std
namespace C3Projection135Certificate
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
  let th := q 81 100
  let arch := th ⊠ (th ⊞ q 1 1) ⊠ u ⊡ q 2 1
          ⊞ (q 1 1 ⊞ (q 3 1) ⊠ th) ⊠ (k ⊞ w) ⊡ q 6 1
          ⊟ th ⊠ h ⊡ q 2 1
  let r := q 707407 1000000 ⊠ qmax zero arch
  let proj := (q 32 1 ⊠ u ⊞ q 27 1 ⊠ w ⊟ q 12 1 ⊠ b) ⊡ q 289 1
  let sing := (q 2 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ q 2 1 ⊠ b ⊞ q 2 1 ⊠ c) ⊡ q 16 1
  let hs : List Fr :=
    [qmax u k ⊡ q 6 1, u ⊟ ((a ⊞ b) ⊡ q 2 1),
     k ⊡ q 5 1, u ⊡ q 12 1 ⊞ k ⊡ q 8 1,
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

theorem reciprocal_bound : (707407 : Int)^2 * 8 * 131^3 > 1000000^2 * 9 * 100^3 := by decide

theorem vertex_0_0_0 : margins (q 13 135) (q 16 135) (q 16 135) (q 2 9) (q 10233 200000) ∧ qlt (budget (q 13 135) (q 16 135) (q 16 135) (q 2 9) (q 10233 200000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_0_0_1 : margins (q 43 420) (q 1 7) (q 1 7) (q 257 1260) (q 23069 250000) ∧ qlt (budget (q 43 420) (q 1 7) (q 1 7) (q 257 1260) (q 23069 250000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_0_0_2 : margins (q 374 3645) (q 167 1215) (q 547 3645) (q 247 1215) (q 19367 200000) ∧ qlt (budget (q 374 3645) (q 167 1215) (q 547 3645) (q 247 1215) (q 19367 200000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_0_0_3 : margins (q 14 135) (q 19 135) (q 19 135) (q 1 5) (q 92417 1000000) ∧ qlt (budget (q 14 135) (q 19 135) (q 19 135) (q 1 5) (q 92417 1000000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_0_0_4 : margins (q 38 315) (q 1 7) (q 1 7) (q 187 945) (q 12747 125000) ∧ qlt (budget (q 38 315) (q 1 7) (q 1 7) (q 187 945) (q 12747 125000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_0_1_0 : margins (q 43 420) (q 1 7) (q 1 7) (q 257 1260) (q 23069 250000) ∧ qlt (budget (q 43 420) (q 1 7) (q 1 7) (q 257 1260) (q 23069 250000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_0_1_1 : margins (q 374 3645) (q 167 1215) (q 547 3645) (q 247 1215) (q 19367 200000) ∧ qlt (budget (q 374 3645) (q 167 1215) (q 547 3645) (q 247 1215) (q 19367 200000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_0_1_2 : margins (q 14 135) (q 19 135) (q 19 135) (q 1 5) (q 92417 1000000) ∧ qlt (budget (q 14 135) (q 19 135) (q 19 135) (q 1 5) (q 92417 1000000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_0_1_3 : margins (q 103 990) (q 74 495) (q 74 495) (q 197 990) (q 53021 500000) ∧ qlt (budget (q 103 990) (q 74 495) (q 74 495) (q 197 990) (q 53021 500000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_0_1_4 : margins (q 587 5535) (q 31 205) (q 907 5535) (q 356 1845) (q 32141 250000) ∧ qlt (budget (q 587 5535) (q 31 205) (q 907 5535) (q 356 1845) (q 32141 250000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_0_1_5 : margins (q 23 216) (q 161 1080) (q 713 4320) (q 23 120) (q 130227 1000000) ∧ qlt (budget (q 23 216) (q 161 1080) (q 713 4320) (q 23 120) (q 130227 1000000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_0_1_6 : margins (q 23 216) (q 161 1080) (q 61 360) (q 23 120) (q 6773 50000) ∧ qlt (budget (q 23 216) (q 161 1080) (q 61 360) (q 23 120) (q 6773 50000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_0_1_7 : margins (q 194 1755) (q 88 585) (q 59 351) (q 334 1755) (q 68861 500000) ∧ qlt (budget (q 194 1755) (q 88 585) (q 59 351) (q 334 1755) (q 68861 500000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_0_1_8 : margins (q 38 315) (q 1 7) (q 1 7) (q 187 945) (q 12747 125000) ∧ qlt (budget (q 38 315) (q 1 7) (q 1 7) (q 187 945) (q 12747 125000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_1_0_0 : margins (q 346 3105) (q 29 207) (q 91 621) (q 623 3105) (q 12419 125000) ∧ qlt (budget (q 346 3105) (q 29 207) (q 91 621) (q 623 3105) (q 12419 125000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_1_0_1 : margins (q 82 735) (q 1 7) (q 1 7) (q 443 2205) (q 24289 250000) ∧ qlt (budget (q 82 735) (q 1 7) (q 1 7) (q 443 2205) (q 24289 250000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_1_0_2 : margins (q 46 405) (q 11 81) (q 11 81) (q 83 405) (q 84533 1000000) ∧ qlt (budget (q 46 405) (q 11 81) (q 11 81) (q 83 405) (q 84533 1000000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_1_0_3 : margins (q 46 405) (q 23 162) (q 23 162) (q 161 810) (q 97993 1000000) ∧ qlt (budget (q 46 405) (q 23 162) (q 23 162) (q 161 810) (q 97993 1000000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_1_0_4 : margins (q 38 315) (q 1 7) (q 1 7) (q 187 945) (q 12747 125000) ∧ qlt (budget (q 38 315) (q 1 7) (q 1 7) (q 187 945) (q 12747 125000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_1_1_0 : margins (q 101 945) (q 47 315) (q 32 189) (q 181 945) (q 135681 1000000) ∧ qlt (budget (q 101 945) (q 47 315) (q 32 189) (q 181 945) (q 135681 1000000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_1_1_1 : margins (q 637 5940) (q 299 1980) (q 49 297) (q 571 2970) (q 26197 200000) ∧ qlt (budget (q 637 5940) (q 299 1980) (q 49 297) (q 571 2970) (q 26197 200000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_1_1_2 : margins (q 598 5535) (q 92 615) (q 184 1107) (q 1058 5535) (q 8319 62500) ∧ qlt (budget (q 598 5535) (q 92 615) (q 184 1107) (q 1058 5535) (q 8319 62500) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_1_1_3 : margins (q 154 1395) (q 41 279) (q 41 279) (q 277 1395) (q 20897 200000) ∧ qlt (budget (q 154 1395) (q 41 279) (q 41 279) (q 277 1395) (q 20897 200000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_1_1_4 : margins (q 194 1755) (q 88 585) (q 59 351) (q 334 1755) (q 68861 500000) ∧ qlt (budget (q 194 1755) (q 88 585) (q 59 351) (q 334 1755) (q 68861 500000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_1_1_5 : margins (q 346 3105) (q 29 207) (q 91 621) (q 623 3105) (q 12419 125000) ∧ qlt (budget (q 346 3105) (q 29 207) (q 91 621) (q 623 3105) (q 12419 125000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_1_1_6 : margins (q 82 735) (q 1 7) (q 1 7) (q 443 2205) (q 24289 250000) ∧ qlt (budget (q 82 735) (q 1 7) (q 1 7) (q 443 2205) (q 24289 250000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_1_1_7 : margins (q 46 405) (q 23 162) (q 23 162) (q 161 810) (q 97993 1000000) ∧ qlt (budget (q 46 405) (q 23 162) (q 23 162) (q 161 810) (q 97993 1000000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

theorem vertex_1_1_8 : margins (q 38 315) (q 1 7) (q 1 7) (q 187 945) (q 12747 125000) ∧ qlt (budget (q 38 315) (q 1 7) (q 1 7) (q 187 945) (q 12747 125000) ⊞ q 1 100000) (q 46 135) := by unfold margins; decide

end C3Projection135Certificate
