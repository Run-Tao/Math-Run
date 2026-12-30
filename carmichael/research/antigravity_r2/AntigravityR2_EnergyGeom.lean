import Std

/-!
# Antigravity Round 2 — Energy, Geometry & Factorable-a Certification (Lean 4.19.0)

Formalizes exact integer monomial counts, rational determinant thresholds,
16-corner open-neighborhood stability at `(4,5,5,7) ± 1/200` (`Δ = 1/10, D_q = 20`),
and exact algebraic/congruence/cone identities requested in board #55 (`c3-r2-energy-geom`).
Note: analytic sieve, lattice geometry, Pila (1995) Thm A, and Cohen-Macaulay proofs
are outside this file.
-/
namespace AntigravityR2EnergyGeom
set_option maxHeartbeats 1000000
set_option linter.unusedVariables false

/-! ## 1. Exact monomial counts & rational Δ_max thresholds -/

def monoCount (p r : Nat) : Nat :=
  if p = 1 then r + 1
  else if p = 2 then (r + 1) * (r + 2) / 2
  else (r + 1) * (r + 2) * (r + 3) / 6

def degSum (p r : Nat) : Nat :=
  p * r * monoCount p r / (p + 1)

def selected (m D : Nat) : Nat × Nat × Nat :=
  (List.range (2 * D / 5 + 1)).foldl
    (fun acc j =>
      let p := if j = 0 then m else m - 1
      let r := (2 * D - 5 * j) / 2
      let n := monoCount p r
      (acc.1 + n, acc.2.1 + degSum p r, acc.2.2 + j * n))
    (0, 0, 0)

def smallestDegSum (p N d : Nat) : Nat :=
  degSum p (d - 1) + (N - monoCount p (d - 1)) * d

/-- Closed-form sum_{k=0}^r (2k+1) = (r+1)^2 and sum_{k=0}^r k*(2k+1) = r*(r+1)*(4r+5)/6. -/
def hS_count (r : Nat) : Nat := (r + 1) * (r + 1)
def hS_degSum (r : Nat) : Nat := r * (r + 1) * (4 * r + 5) / 6

/-- Closed-form sum_{k=0}^r h_C(k) and sum_{k=0}^r k*h_C(k) for d_tilde ∈ {1, 2}. -/
def hC_count (dt r : Nat) : Nat :=
  if dt = 1 then r + 1
  else if r = 0 then 1 else 2 * r + 1

def hC_degSum (dt r : Nat) : Nat :=
  if dt = 1 then r * (r + 1) / 2
  else if r = 0 then 0 else r * (r + 1)

def selectedQuadric (dt D : Nat) : Nat × Nat × Nat :=
  let n0 := hS_count D
  let s0 := hS_degSum D
  (List.range (2 * D / 5)).foldl
    (fun acc idx =>
      let j := idx + 1
      let r := (2 * D - 5 * j) / 2
      let n := hC_count dt r
      (acc.1 + n, acc.2.1 + hC_degSum dt r, acc.2.2 + j * n))
    (n0, s0, 0)

def smallestDegSumQ (N d : Nat) : Nat :=
  hS_degSum (d - 1) + (N - hS_count (d - 1)) * d

/-- Cross-multiplied check that `(4*V0 - 3*J1) / (V0 + lamNum/lamDen * S + 2*J1) = tNum/tDen`. -/
def checkDeltaMax (S J1 V0 lamNum lamDen tNum tDen : Nat) : Bool :=
  let num := (4 * V0 - 3 * J1) * lamDen
  let den := (V0 + 2 * J1) * lamDen + lamNum * S
  num * tDen == tNum * den

set_option maxRecDepth 10000 in
theorem counts_3D_D200 :
    selected 3 200 = (1906981, 258845870, 10933840) ∧
    monoCount 3 223 < 1906981 ∧ 1906981 ≤ monoCount 3 224 ∧
    smallestDegSum 3 1906981 224 = 319429544 ∧
    319429544 - 258845870 - 2 * 10933840 = 38715994 ∧
    checkDeltaMax 258845870 10933840 38715994 14 9 549281052 2084547623 = true ∧
    checkDeltaMax 258845870 10933840 38715994 3 2 122062456 448852479 = true := by decide

theorem counts_2D_plane_D10 :
    selected 2 10 = (84, 486, 33) ∧
    monoCount 2 11 < 84 ∧ 84 ≤ monoCount 2 12 ∧
    smallestDegSum 2 84 12 = 644 ∧
    644 - 486 - 2 * 33 = 92 ∧
    checkDeltaMax 486 33 92 14 9 269 914 = true ∧
    checkDeltaMax 486 33 92 3 2 269 887 = true := by decide

theorem counts_const_s_plane_D10 :
    degSum 2 10 = 440 ∧
    monoCount 2 7 + monoCount 2 4 + monoCount 2 1 = 54 ∧
    54 * 5 * 9 * 616 = 243 * 440 * 14 ∧
    54 * 5 * 2 * 22 = 9 * 440 * 3 := by decide

theorem counts_quadric_dt2_D20 :
    selectedQuadric 2 20 = (585, 6854, 440) ∧
    hS_count 23 < 585 ∧ 585 ≤ hS_count 24 ∧
    smallestDegSumQ 585 24 = 9140 ∧
    9140 - 6854 - 2 * 440 = 1406 ∧
    checkDeltaMax 6854 440 1406 14 9 19368 58265 = true ∧
    checkDeltaMax 6854 440 1406 3 2 4304 12567 = true := by decide

theorem counts_quadric_dt1_D20 :
    selectedQuadric 1 20 = (517, 6402, 238) ∧
    hS_count 21 < 517 ∧ 517 ≤ hS_count 22 ∧
    smallestDegSumQ 517 22 = 7579 ∧
    7579 - 6402 - 2 * 238 = 701 ∧
    checkDeltaMax 6402 238 701 14 9 570 3037 = true ∧
    checkDeltaMax 6402 238 701 3 2 19 98 = true := by decide

set_option maxRecDepth 10000 in
theorem counts_quadric_dt2_D100 :
    selectedQuadric 2 100 = (14121, 811070, 53720) ∧
    hS_count 117 < 14121 ∧ 14121 ≤ hS_count 118 ∧
    smallestDegSumQ 14121 118 = 1111619 ∧
    1111619 - 811070 - 2 * 53720 = 193109 ∧
    checkDeltaMax 811070 53720 193109 14 9 5501484 14059921 = true ∧
    checkDeltaMax 811070 53720 193109 3 2 305638 758577 = true := by decide

set_option maxRecDepth 10000 in
theorem counts_quadric_dt1_D100 :
    selectedQuadric 1 100 = (12181, 746410, 27270) ∧
    hS_count 109 < 12181 ∧ 12181 ≤ hS_count 110 ∧
    smallestDegSumQ 12181 110 = 890175 ∧
    890175 - 746410 - 2 * 27270 = 89225 ∧
    checkDeltaMax 746410 27270 89225 14 9 495162 2348725 = true ∧
    checkDeltaMax 746410 27270 89225 3 2 27509 126338 = true := by decide

/-! ## 2. Exact 16-corner ±1/200 open-neighborhood check (Δ = 1/10, D_q = 20) -/

/-- Check one corner `(4 + s1/200, 5 + s2/200, 5 + s3/200, 7 + s4/200)` scaled by 200
    (so A=800±1, B=1000±1, C=1000±1, M=1400±1, Delta=20, 12=2400).
    In 200-scaled units:
      P_over_D = (C + M - 3*A) + 4*Delta > 0
      minor:   3*(Z + V - D_exp) < 2*P_over_D
      saving_main: 12 - (A + 2*D_exp + (4/9)*P_over_D) ≥ 17/1800
        <=> 9*(2400 - A - 2*D_exp) - 4*P_over_D ≥ 17  (since 17/(9*200) = 17/1800!)
      saving_lam2: 12 - (A + 2*D_exp + (1/3)*P_over_D) ≥ 17/1800
        <=> 9*(2400 - A - 2*D_exp) - 3*P_over_D ≥ 17
      det margin (S, J1, V0): 18*(D_exp*V0 - (K+2*Delta)*J1) > 7*P_over_D*S
      const-s margin: 18*54*C > 7*440*P_over_D. -/
def checkCorner (s1 s2 s3 s4 : Int) : Bool :=
  let A : Int := 800 + s1
  let B : Int := 1000 + s2
  let C : Int := 1000 + s3
  let M : Int := 1400 + s4
  let H : Int := A + M - B
  let K : Int := M - A
  let D_exp : Int := A - 20
  let Z : Int := C - D_exp
  let V : Int := H - D_exp
  let P_over_D : Int := (C + M - 3 * A) + 80
  let kappa : Int := K + 40
  let sav_main : Int := 9 * (2400 - A - 2 * D_exp) - 4 * P_over_D
  let sav_lam2 : Int := 9 * (2400 - A - 2 * D_exp) - 3 * P_over_D
  let det_ok (S J1 V0 : Int) : Bool :=
    18 * (D_exp * V0 - kappa * J1) > 7 * P_over_D * S
  decide (0 < P_over_D) &&
  decide (3 * (Z + V - D_exp) < 2 * P_over_D) &&
  decide (17 ≤ sav_main) &&
  decide (17 ≤ sav_lam2) &&
  det_ok 258845870 10933840 38715994 &&
  det_ok 486 33 92 &&
  det_ok 6402 238 701 &&
  det_ok 6854 440 1406 &&
  decide (18 * 54 * C > 7 * 440 * P_over_D)

def allCornersPass : Bool :=
  [-1, 1].all fun s1 =>
  [-1, 1].all fun s2 =>
  [-1, 1].all fun s3 =>
  [-1, 1].all fun s4 =>
    checkCorner s1 s2 s3 s4

theorem neighborhood_16_corners_pass : allCornersPass = true := by decide

/-- Exact worst corner `(s1,s2,s3,s4) = (1,*,1,1)` achieves saving `17/1800` (17 in 1800-scaled units). -/
theorem neighborhood_min_saving_exact :
    let A : Int := 801
    let C : Int := 1001
    let M : Int := 1401
    let D_exp : Int := A - 20
    let P_over_D : Int := (C + M - 3 * A) + 80
    9 * (2400 - A - 2 * D_exp) - 4 * P_over_D = 17 := by decide

/-! ## 3. Exact algebraic, cone, q-vdC, and collision identities over Int -/

/-- Fixed-(a, b) divisor identity connecting Korselt residual to `k*a^2*b^2 + a^2 + a*b + b^2`. -/
theorem fixed_ab_divisor_identity (a b c h k : Int) :
    (a * b + (a + b) * c) * ((a + b) * h - 1 - k * a * a)
      - (k * a * a * b * b + a * a + a * b + b * b)
    = (a + b) * (h * (b * c + a * (b + c)) - (1 + k * a * a) * (b + c) - a) := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.mul_one, Int.one_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- Fixed-(a, s) first-quadrant Coppersmith cone obstruction (`α=5/13, β=6/13`):
    `∀ i, j ≥ 0, (5/13)i + (6/13)j ≥ min(j, i/2)`. -/
theorem fixed_as_cone_obstruction (i j : Int) (hi : 0 ≤ i) (hj : 0 ≤ j) :
    (2 * j ≤ i → 13 * j ≤ 5 * i + 6 * j) ∧
    (i ≤ 2 * j → 13 * i ≤ 10 * i + 12 * j) := by
  constructor <;> intro h <;> omega

/-- Exact Q(b + a*h) shift identity for `Q(b) = (a + b)*s - b^2`. -/
theorem qvdc_Q_shift (a b s h : Int) :
    ((a + (b + a * h)) * s - (b + a * h) * (b + a * h))
    = ((a + b) * s - b * b) + a * h * (s - 2 * b) - a * a * h * h := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.mul_one, Int.one_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  have hc : a * (b * (h * 2)) = 2 * (a * (b * h)) := by ac_rfl
  rw [hc]
  omega

/-- Exact mod-a^2 collapse identity for Q(b)^{-1}:
    `Q(b)^2 - Q(b+ah)*(Q(b) - ah*(s-2b)) ≡ 0 (mod a^2)`. -/
theorem qvdc_mod_a2_collapse (a b s h : Int) :
    let Q := (a + b) * s - b * b
    let Qh := (a + (b + a * h)) * s - (b + a * h) * (b + a * h)
    Q * Q - Qh * (Q - a * h * (s - 2 * b))
    = (a * a) * (h * h * (s - 2 * b) * (s - 2 * b) + h * h * (Q - a * h * (s - 2 * b))) := by
  dsimp only
  have hs := qvdc_Q_shift a b s h
  rw [hs]
  have halg : ∀ Q D E : Int, Q * Q - (Q + D - E) * (Q - D) = D * D + E * (Q - D) := by
    intro Q D E
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
               Int.mul_one, Int.one_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    omega
  rw [halg ((a + b) * s - b * b) (a * h * (s - 2 * b)) (a * a * h * h)]
  rw [Int.mul_add]
  have p1 : a * h * (s - 2 * b) * (a * h * (s - 2 * b)) =
      a * a * (h * h * (s - 2 * b) * (s - 2 * b)) := by ac_rfl
  have p2 : a * a * h * h * ((a + b) * s - b * b - a * h * (s - 2 * b)) =
      a * a * (h * h * ((a + b) * s - b * b - a * h * (s - 2 * b))) := by ac_rfl
  rw [p1, p2]

/-- Exact fixed-(a, Δ) collision identity 1: `4*(Q1 - Q2) = (s1 - s2)*(s1 + s2 + 4*a)`. -/
theorem collision_4Q_diff (a s1 s2 Q1 Q2 v2 : Int)
    (h1 : 4 * Q1 = s1 * s1 + 4 * a * s1 - v2)
    (h2 : 4 * Q2 = s2 * s2 + 4 * a * s2 - v2) :
    4 * (Q1 - Q2) = (s1 - s2) * (s1 + s2 + 4 * a) := by
  have hsub : 4 * (Q1 - Q2) = 4 * Q1 - 4 * Q2 := by omega
  rw [hsub, h1, h2]
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- Exact fixed-(a, Δ) collision identity 2: `h2*r1*s1 - h1*r2*s2 = 4*a*(h2 - h1)`
    where `r_i = h_i*(s_i + 4*a) - 4*(1 + k_i*a^2)`. -/
theorem collision_hr_diff (a s1 s2 h1 h2 k1 k2 v2 : Int)
    (heq1 : h1 * (s1 * s1 + 4 * a * s1 - v2) = 4 * (1 + k1 * a * a) * s1 + 4 * a)
    (heq2 : h2 * (s2 * s2 + 4 * a * s2 - v2) = 4 * (1 + k2 * a * a) * s2 + 4 * a) :
    let r1 := h1 * (s1 + 4 * a) - 4 * (1 + k1 * a * a)
    let r2 := h2 * (s2 + 4 * a) - 4 * (1 + k2 * a * a)
    h2 * r1 * s1 - h1 * r2 * s2 = 4 * a * (h2 - h1) := by
  intro r1 r2
  have hr1 : r1 * s1 = h1 * v2 + 4 * a := by
    dsimp only [r1]
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
               Int.mul_one, Int.one_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] at heq1 ⊢
    omega
  have hr2 : r2 * s2 = h2 * v2 + 4 * a := by
    dsimp only [r2]
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
               Int.mul_one, Int.one_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] at heq2 ⊢
    omega
  have hcomb : h2 * (r1 * s1) - h1 * (r2 * s2) = h2 * (h1 * v2 + 4 * a) - h1 * (h2 * v2 + 4 * a) := by
    rw [hr1, hr2]
  have hL : h2 * r1 * s1 - h1 * r2 * s2 = h2 * (r1 * s1) - h1 * (r2 * s2) := by
    rw [Int.mul_assoc h2 r1 s1, Int.mul_assoc h1 r2 s2]
  rw [hL, hcomb, Int.mul_add, Int.mul_add, Int.mul_sub]
  have t1 : h2 * (h1 * v2) = h1 * (h2 * v2) := by ac_rfl
  have t2 : h2 * (4 * a) = 4 * a * h2 := by ac_rfl
  have t3 : h1 * (4 * a) = 4 * a * h1 := by ac_rfl
  rw [t1, t2, t3]
  omega

#print axioms counts_3D_D200
#print axioms counts_2D_plane_D10
#print axioms counts_const_s_plane_D10
#print axioms counts_quadric_dt2_D20
#print axioms counts_quadric_dt1_D20
#print axioms counts_quadric_dt2_D100
#print axioms counts_quadric_dt1_D100
#print axioms neighborhood_16_corners_pass
#print axioms neighborhood_min_saving_exact
#print axioms fixed_ab_divisor_identity
#print axioms fixed_as_cone_obstruction
#print axioms qvdc_Q_shift
#print axioms qvdc_mod_a2_collapse
#print axioms collision_4Q_diff
#print axioms collision_hr_diff

end AntigravityR2EnergyGeom
