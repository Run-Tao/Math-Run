import Std

/-!
# C3-38 subdivision exponent: exact rational finite inequalities

Theorems certify only homogeneous integer-scaled exponent arithmetic and
finite determinant margins. The analytic sieve, lattice basis construction,
and determinant divisibility/point-counting proofs are outside this file.
All multipliers below are nonnegative dual certificates.
-/
namespace C3Subdivision
set_option maxHeartbeats 1000000
set_option linter.unusedVariables false

structure Live (a b c m X : Int) : Prop where
  ha : 0 ≤ a
  hab : 0 ≤ -a + b
  hbc : 0 ≤ -b + c
  hm : 0 ≤ m
  volume : 0 ≤ -a - b - c - 3*m + X
  hb1 : 0 ≤ 35*b + 35*m - 12*X
  hb2 : 0 ≤ 35*a - 35*b + 70*m - 12*X
  oldU : 0 ≤ 105*a + 35*m - 18*X
  lattice2 : 0 ≤ 105*a + 70*c + 70*m - 36*X
  compare : 0 ≤ -a + 3*b + 2*c - 3*m
  square : 0 ≤ 35*a - 105*b + 140*c + 315*m - 72*X

/-- Explicit nonnegative dual certificate. -/
theorem A_lower (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ 245*a - 26*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 70 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) B.oldU)) B.lattice2)
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem H_over_A (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ -175*b + 175*m - 8*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 280 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 9 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) B.oldU)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) B.square))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem probe_opt_lt_A (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ 175*a - 75*b - 50*c + 75*m - 14*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 1330 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 44 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 22 by decide) B.oldU)) (Int.mul_nonneg (show (0 : Int) ≤ 7 by decide) B.square))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem width_u (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ -35*a + 35*b - X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 35 by decide) B.hbc) (Int.mul_nonneg (show (0 : Int) ≤ 35 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) B.hb1))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem width_v (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ -35*a + 35*c - X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 70 by decide) B.hbc) (Int.mul_nonneg (show (0 : Int) ≤ 35 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) B.hb1))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem width_w (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ -175*b + 175*m - 8*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 280 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 9 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) B.oldU)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) B.square))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem minor_uv (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ 1575*a - 1575*b - 525*c + 1050*m - 53*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 2905 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 89 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 37 by decide) B.oldU)) (Int.mul_nonneg (show (0 : Int) ≤ 17 by decide) B.square))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem minor_uw (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ 70*c - 35*m - 3*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 105 by decide) B.hbc) (Int.mul_nonneg (show (0 : Int) ≤ 105 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 6 by decide) B.hb1)) B.lattice2)
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem minor_vw (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ 105*b - 35*c - 35*m - 3*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 105 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 6 by decide) B.hb1)) B.lattice2)
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem adaptive_crt_u (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ -490*c - 1225*m + 318*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 840 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 24 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) B.oldU)) (Int.mul_nonneg (show (0 : Int) ≤ 5 by decide) B.lattice2))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem adaptive_crt_v (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ 245*b - 735*c - 1225*m + 321*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 945 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 34 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 6 by decide) B.oldU)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) B.lattice2))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem vertical_margin (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ 35*a + 35*b - 35*m - 2*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 70 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) B.hb1)) B.lattice2)
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem strip_mu (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ -5*m + X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 35 by decide) B.hbc) (Int.mul_nonneg (show (0 : Int) ≤ 105 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 4 by decide) B.hb1)) B.lattice2)
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem strip_resultant (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ -2100*c - 525*m + 442*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 4480 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 179 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 37 by decide) B.oldU)) (Int.mul_nonneg (show (0 : Int) ≤ 17 by decide) B.square))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem volume_Z_nonnegative (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ -3*a + c + m := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 665 by decide) B.hbc) (Int.mul_nonneg (show (0 : Int) ≤ 840 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 52 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) B.square))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem new_count_cap (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ -315*a - 175*c - 175*m + 96*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 35 by decide) B.hbc) (Int.mul_nonneg (show (0 : Int) ≤ 2520 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 100 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 9 by decide) B.square))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem rank2_cap (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ -210*a - 35*c - 35*m + 36*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 595 by decide) B.hbc) (Int.mul_nonneg (show (0 : Int) ≤ 1680 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 83 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 6 by decide) B.square))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem old_lattice_L1_cap (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ -35*a + 4*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 140 by decide) B.hbc) (Int.mul_nonneg (show (0 : Int) ≤ 280 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 15 by decide) B.hb1)) B.square)
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem old_lattice_L2_cap (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ -1575*a - 1050*c - 1050*m + 542*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 2030 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 79 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) B.oldU)) (Int.mul_nonneg (show (0 : Int) ≤ 7 by decide) B.square))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem large_g_cap (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ -10500*a - 7000*c - 7000*m + 3621*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 40600 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 1580 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 40 by decide) B.oldU)) (Int.mul_nonneg (show (0 : Int) ≤ 140 by decide) B.square)) (Int.mul_nonneg (show (0 : Int) ≤ 23 by decide) hX))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem determinant_3D_D200 (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ 119454275885*a - 31708619075*c - 37066200675*m - 367336313*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 52311414085 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 1494611831 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 1341538071 by decide) B.oldU)) (Int.mul_nonneg (show (0 : Int) ≤ 294325643 by decide) B.lattice2))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem determinant_2D_D10 (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ 47971*a - 11907*c - 15141*m - 229*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 107905 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 3083 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 2621 by decide) B.oldU)) (Int.mul_nonneg (show (0 : Int) ≤ 691 by decide) B.lattice2))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem determinant_2D_D200 (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ 419837880*a - 98983675*c - 125411825*m - 4227159*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 185027955 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 5286513 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 4531423 by decide) B.oldU)) (Int.mul_nonneg (show (0 : Int) ≤ 1229204 by decide) B.lattice2))
  clear B hX
  omega

/-- Explicit nonnegative dual certificate. -/
theorem constant_plane_D10 (a b c m X : Int) (B : Live a b c m X) (hX : 0 ≤ X) :
    0 ≤ 5775*a - 3815*c - 4760*m + 927*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 4095 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 117 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 90 by decide) B.oldU)) (Int.mul_nonneg (show (0 : Int) ≤ 4 by decide) B.lattice2))
  clear B hX
  omega

/-- Other branches close at 12/35 without enhanced cell counting. -/
theorem other_L1 (a b c m X : Int) (vol : a+b+c+3*m≤X)
    (h1 : 12*X≤35*(b+m)) (hR : 72*X≤35*(a-3*b+4*c+9*m))
    (hbc : b≤c) : 35*(3*a)≤12*X := by omega

theorem other_V (a b c m X : Int) (vol : a+b+c+3*m≤X)
    (h1 : 12*X≤35*(b+m)) (hR : 72*X≤35*(a-3*b+4*c+9*m))
    (hbc : b≤c) : 35*(3*a+b+c+2*m)≤36*X := by omega

theorem raw_L2 (a b c m X : Int) (vol : a+b+c+3*m≤X)
    (h1 : 12*X≤35*(b+m))
    (hL : 36*X≤35*(3*a+2*c+2*m))
    (raw : 0≤a-3*b-2*c+3*m) :
    35*(c+m)≤12*X := by omega

/-- Primary direct dual identity for the subdivision envelope Bnew. -/
theorem Bnew_identity (a b c m : Int) :
    9*(9*a+5*(c+m)) =
      96*(a+b+c+3*m)-133*(b+m)-(3*a+2*c+2*m)
      -12*(a-3*b+4*c+9*m)-(c-b) := by omega

/-- Number of p-variate monomials of total degree <=r for p=1,2,3. -/
def monoCount (p r : Nat) : Nat :=
  if p=1 then r+1
  else if p=2 then (r+1)*(r+2)/2
  else (r+1)*(r+2)*(r+3)/6

/-- Their total unweighted degree. -/
def degSum (p r : Nat) : Nat :=
  p*r*monoCount p r/(p+1)

/-- For w=5/2, use p=m at j=0 and p=m-1 thereafter.
The three sums are N, sum |alpha|, sum j. -/
def selected (m D : Nat) : Nat × Nat × Nat :=
  (List.range (2*D/5+1)).foldl
    (fun acc j =>
      let p := if j=0 then m else m-1
      let r := (2*D-5*j)/2
      let n := monoCount p r
      (acc.1+n, acc.2.1+degSum p r, acc.2.2+j*n))
    (0,0,0)

/-- The degree sum of N smallest pure monomials when d is the last degree. -/
def smallestDegSum (p N d : Nat) : Nat :=
  degSum p (d-1) + (N-monoCount p (d-1))*d

set_option maxRecDepth 10000 in
theorem determinant_counts3_D200 :
    selected 3 200 = (1906981,258845870,10933840) := by decide

theorem determinant_min3_D200 :
    monoCount 3 223 < 1906981 ∧ 1906981 ≤ monoCount 3 224 ∧
    smallestDegSum 3 1906981 224 = 319429544 ∧
    319429544-258845870-2*10933840 = (38715994:Nat) := by decide

theorem determinant_counts2_D10 :
    selected 2 10=(84,486,33) := by decide

theorem determinant_min2_D10 :
    monoCount 2 11 < 84 ∧ 84 ≤ monoCount 2 12 ∧
    smallestDegSum 2 84 12=644 ∧ 644-486-2*33=(92:Nat) := by decide

set_option maxRecDepth 10000 in
theorem determinant_counts2_D200 :
    selected 2 200=(28261,3232120,215740) := by decide

theorem determinant_min2_D200 :
    monoCount 2 236 < 28261 ∧ 28261 ≤ monoCount 2 237 ∧
    smallestDegSum 2 28261 237=4451018 ∧ 4451018-3232120-2*215740=(787418:Nat) := by decide

/-- For a degree-3 leading monomial in two variables, count
the sum of divisibility multiplicities for degree <=10. -/
theorem constant_plane_counts_D10 :
    degSum 2 10=440 ∧ monoCount 2 7+monoCount 2 4+monoCount 2 1=54 := by decide

#print axioms new_count_cap
#print axioms rank2_cap
#print axioms determinant_3D_D200
#print axioms determinant_2D_D10
#print axioms constant_plane_D10
#print axioms determinant_counts3_D200
#print axioms determinant_counts2_D10
#print axioms constant_plane_counts_D10
end C3Subdivision

