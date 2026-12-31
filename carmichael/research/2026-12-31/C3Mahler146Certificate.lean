import Std
namespace C3Mahler146Certificate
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
  let th := q 817 1000
  let arch := th ⊠ (th ⊞ q 1 1) ⊠ u ⊡ q 2 1
          ⊞ (q 1 1 ⊞ (q 3 1) ⊠ th) ⊠ (k ⊞ w) ⊡ q 6 1
          ⊟ th ⊠ h ⊡ q 2 1
  let r := q 28071 40000 ⊠ qmax zero arch
  let hs : List Fr := [qmax u k ⊡ q 10 1,
    (q 2 1 ⊠ u ⊟ a ⊟ b) ⊡ q 2 1,
    (q 2 1 ⊠ u ⊟ b ⊟ c) ⊡ q 4 1,
    (q 2 1 ⊠ u ⊟ q 2 1 ⊠ a ⊟ q 2 1 ⊠ b) ⊡ q 4 1,
    (q 3 1 ⊠ u ⊞ k ⊟ b ⊟ c) ⊡ q 9 1,
    (q 2 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 9 1,
    (q 4 1 ⊠ u ⊞ k ⊟ b ⊟ c) ⊡ q 16 1,
    (q 3 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 16 1,
    (q 3 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ b ⊟ c) ⊡ q 16 1,
    (q 3 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 16 1,
    (q 2 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ q 2 1 ⊠ b ⊞ q 2 1 ⊠ c) ⊡ q 16 1,
    (q 4 1 ⊠ u ⊞ q 2 1 ⊠ w ⊟ q 2 1 ⊠ b ⊟ q 2 1 ⊠ c) ⊡ q 16 1,
    (q 5 1 ⊠ u ⊞ q 3 1 ⊠ w ⊟ q 2 1 ⊠ b ⊟ q 2 1 ⊠ c) ⊡ q 25 1,
    (q 44 1 ⊠ u ⊞ q 27 1 ⊠ w ⊟ q 12 1 ⊠ b ⊟ q 12 1 ⊠ c) ⊡ q 289 1,
    (k) ⊡ q 5 1,
    (q 64 1 ⊠ k ⊞ q 9 1 ⊠ u) ⊡ q 361 1,
    (q 45 1 ⊠ w ⊞ q 32 1 ⊠ u ⊟ q 24 1 ⊠ a ⊟ q 24 1 ⊠ b ⊞ q 12 1 ⊠ c) ⊡ q 529 1,
    (q 36 1 ⊠ w ⊞ q 44 1 ⊠ u ⊟ q 12 1 ⊠ b ⊟ q 12 1 ⊠ c) ⊡ q 400 1,
    (q 2 1 ⊠ u ⊞ q 3 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ b ⊞ q 3 1 ⊠ c) ⊡ q 25 1,
    (q 3 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ b) ⊡ q 25 1,
    (q 3 1 ⊠ u ⊞ q 2 1 ⊠ k ⊟ q 4 1 ⊠ a ⊟ q 2 1 ⊠ b ⊞ q 2 1 ⊠ c) ⊡ q 25 1,
    (q 3 1 ⊠ w ⊞ q 6 1 ⊠ u ⊟ q 2 1 ⊠ b ⊟ q 2 1 ⊠ c) ⊡ q 48 1,
    (q 5 1 ⊠ u ⊞ k ⊟ b ⊟ c) ⊡ q 25 1,
    (q 4 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 25 1,
    (k) ⊡ q 6 1,
    (q 8 1 ⊠ u ⊞ q 9 1 ⊠ k) ⊡ q 98 1,
    (q 6 1 ⊠ u ⊞ k ⊟ b ⊟ c) ⊡ q 36 1,
    (q 5 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 36 1,
    (q 7 1 ⊠ u ⊞ k ⊟ b ⊟ c) ⊡ q 49 1,
    (q 6 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 49 1,
    (q 8 1 ⊠ u ⊞ k ⊟ b ⊟ c) ⊡ q 64 1,
    (q 7 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 64 1,
    (q 9 1 ⊠ u ⊞ k ⊟ b ⊟ c) ⊡ q 81 1,
    (q 8 1 ⊠ u ⊞ k ⊟ q 2 1 ⊠ a ⊟ b ⊞ c) ⊡ q 81 1]
  let p := hs.foldl qmax zero
  a ⊞ b ⊞ c ⊟ u ⊞ r ⊞ qmax r p

def margins (a b c m u : Fr) : Prop :=
  qlt zero u ∧ qle u c ∧ qlt a c ∧ qlt a m ∧
  qlt m (a ⊞ b ⊞ c) ∧ qlt c (q 2 1 ⊠ a)

theorem reciprocal_bound : (28071 : Int)^2 * 8 * 1317^3 > 40000^2 * 9 * 1000^3 := by decide

theorem vertex_0 : margins (q 167 1752) (q 203 1752) (q 203 1752) (q 131 584) (q 937 20000) ∧ qlt (budget (q 167 1752) (q 203 1752) (q 203 1752) (q 131 584) (q 937 20000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_1 : margins (q 1669 16352) (q 1 7) (q 1 7) (q 3337 16352) (q 921 10000) ∧ qlt (budget (q 1669 16352) (q 1 7) (q 1 7) (q 3337 16352) (q 921 10000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_2 : margins (q 605 5913) (q 1079 7884) (q 892 5913) (q 1603 7884) (q 48193 500000) ∧ qlt (budget (q 605 5913) (q 1079 7884) (q 892 5913) (q 1603 7884) (q 48193 500000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_3 : margins (q 1043 10074) (q 2831 20148) (q 2831 20148) (q 1341 6716) (q 91701 1000000) ∧ qlt (budget (q 1043 10074) (q 2831 20148) (q 2831 20148) (q 1341 6716) (q 91701 1000000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_4 : margins (q 125 1022) (q 1 7) (q 1 7) (q 605 3066) (q 49729 500000) ∧ qlt (budget (q 125 1022) (q 1 7) (q 1 7) (q 605 3066) (q 49729 500000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_5 : margins (q 1669 16352) (q 1 7) (q 1 7) (q 3337 16352) (q 921 10000) ∧ qlt (budget (q 1669 16352) (q 1 7) (q 1 7) (q 3337 16352) (q 921 10000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_6 : margins (q 605 5913) (q 1079 7884) (q 892 5913) (q 1603 7884) (q 48193 500000) ∧ qlt (budget (q 605 5913) (q 1079 7884) (q 892 5913) (q 1603 7884) (q 48193 500000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_7 : margins (q 1043 10074) (q 2831 20148) (q 2831 20148) (q 1341 6716) (q 91701 1000000) ∧ qlt (budget (q 1043 10074) (q 2831 20148) (q 2831 20148) (q 1341 6716) (q 91701 1000000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_8 : margins (q 1335 12848) (q 965 6424) (q 965 6424) (q 2551 12848) (q 105181 1000000) ∧ qlt (budget (q 1335 12848) (q 965 6424) (q 965 6424) (q 2551 12848) (q 105181 1000000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_9 : margins (q 3797 35916) (q 1817 11972) (q 1465 8979) (q 578 2993) (q 125771 1000000) ∧ qlt (budget (q 3797 35916) (q 1817 11972) (q 1465 8979) (q 578 2993) (q 125771 1000000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_10 : margins (q 745 7008) (q 1043 7008) (q 4619 28032) (q 447 2336) (q 127999 1000000) ∧ qlt (budget (q 745 7008) (q 1043 7008) (q 4619 28032) (q 447 2336) (q 127999 1000000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_11 : margins (q 745 7008) (q 1043 7008) (q 399 2336) (q 447 2336) (q 27161 200000) ∧ qlt (budget (q 745 7008) (q 1043 7008) (q 399 2336) (q 447 2336) (q 27161 200000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_12 : margins (q 49 438) (q 11 73) (q 37 219) (q 83 438) (q 136409 1000000) ∧ qlt (budget (q 49 438) (q 11 73) (q 37 219) (q 83 438) (q 136409 1000000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_13 : margins (q 125 1022) (q 1 7) (q 1 7) (q 605 3066) (q 49729 500000) ∧ qlt (budget (q 125 1022) (q 1 7) (q 1 7) (q 605 3066) (q 49729 500000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_14 : margins (q 1115 10074) (q 234 1679) (q 743 5037) (q 2023 10074) (q 97747 1000000) ∧ qlt (budget (q 1115 10074) (q 234 1679) (q 743 5037) (q 2023 10074) (q 97747 1000000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_15 : margins (q 793 7154) (q 1 7) (q 1 7) (q 1439 7154) (q 11909 125000) ∧ qlt (budget (q 793 7154) (q 1 7) (q 1 7) (q 1439 7154) (q 11909 125000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_16 : margins (q 149 1314) (q 88 657) (q 88 657) (q 271 1314) (q 81267 1000000) ∧ qlt (budget (q 149 1314) (q 88 657) (q 88 657) (q 271 1314) (q 81267 1000000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_17 : margins (q 149 1314) (q 745 5256) (q 745 5256) (q 1043 5256) (q 3831 40000) ∧ qlt (budget (q 149 1314) (q 745 5256) (q 745 5256) (q 1043 5256) (q 3831 40000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_18 : margins (q 125 1022) (q 1 7) (q 1 7) (q 605 3066) (q 49729 500000) ∧ qlt (budget (q 125 1022) (q 1 7) (q 1 7) (q 605 3066) (q 49729 500000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_19 : margins (q 325 3066) (q 76 511) (q 262 1533) (q 587 3066) (q 33943 250000) ∧ qlt (budget (q 325 3066) (q 76 511) (q 262 1533) (q 587 3066) (q 33943 250000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_20 : margins (q 1027 9636) (q 487 3212) (q 395 2409) (q 464 2409) (q 127259 1000000) ∧ qlt (budget (q 1027 9636) (q 487 3212) (q 395 2409) (q 464 2409) (q 127259 1000000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_21 : margins (q 1937 17958) (q 447 2993) (q 1490 8979) (q 3427 17958) (q 2607 20000) ∧ qlt (budget (q 1937 17958) (q 447 2993) (q 1490 8979) (q 3427 17958) (q 2607 20000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_22 : margins (q 495 4526) (q 335 2263) (q 335 2263) (q 897 4526) (q 103483 1000000) ∧ qlt (budget (q 495 4526) (q 335 2263) (q 335 2263) (q 897 4526) (q 103483 1000000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_23 : margins (q 1115 10074) (q 234 1679) (q 743 5037) (q 2023 10074) (q 97747 1000000) ∧ qlt (budget (q 1115 10074) (q 234 1679) (q 743 5037) (q 2023 10074) (q 97747 1000000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_24 : margins (q 793 7154) (q 1 7) (q 1 7) (q 1439 7154) (q 11909 125000) ∧ qlt (budget (q 793 7154) (q 1 7) (q 1 7) (q 1439 7154) (q 11909 125000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_25 : margins (q 49 438) (q 11 73) (q 37 219) (q 83 438) (q 136409 1000000) ∧ qlt (budget (q 49 438) (q 11 73) (q 37 219) (q 83 438) (q 136409 1000000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_26 : margins (q 149 1314) (q 745 5256) (q 745 5256) (q 1043 5256) (q 3831 40000) ∧ qlt (budget (q 149 1314) (q 745 5256) (q 745 5256) (q 1043 5256) (q 3831 40000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

theorem vertex_27 : margins (q 125 1022) (q 1 7) (q 1 7) (q 605 3066) (q 49729 500000) ∧ qlt (budget (q 125 1022) (q 1 7) (q 1 7) (q 605 3066) (q 49729 500000) ⊞ q 1 100000) (q 149 438) := by unfold margins; decide

end C3Mahler146Certificate
