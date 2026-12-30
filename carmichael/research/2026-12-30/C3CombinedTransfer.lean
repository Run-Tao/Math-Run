import Std

/-!
# Conditional cross-energy transfer combined with the uniform square sieve

This certificate proves only integer-scaled exponent inequalities.
The analytic square-sieve upper bound R and the hypothesized collision
saving J=F-(r/s) alpha must come from separate arguments. No claims about
counting asymptotics, primes, or collision estimates are formalized here.
For eta=r/s, split s=(s-2r)+2r as in the C3JointParametric certificate.
-/
namespace C3CombinedTransfer
set_option maxHeartbeats 1000000
set_option linter.unusedVariables false

structure Common (a b c m X t : Int) : Prop where
  vol : a+b+c+3*m ≤ X
  hb1 : t ≤ b+m
  hb2 : t ≤ a-b+2*m
  square : 6*t ≤ a-3*b+4*c+9*m

/-- Exact 30J identity on U, after two homogeneous scalings. -/
theorem u_dual (a0 b0 c0 m0 a1 b1 c1 m1 : Int) :
    30*(c0+m0+2*c1+2*m1-a1) =
    46*(a0+b0+c0+3*m0)+84*(a1+b1+c1+3*m1)
    -58*(b0+m0)-102*(b1+m1)
    -7*(6*a0+2*m0)-18*(6*a1+2*m1)
    -4*(a0-3*b0+4*c0+9*m0)-6*(a1-3*b1+4*c1+9*m1) := by omega

/-- Exact 5J identity on V, multiplied by 6 to clear denominators. -/
theorem v_dual (a0 b0 c0 m0 a1 b1 c1 m1 : Int) :
    30*(c0+m0+2*c1+2*m1-a1) =
    144*(a0+b0+c0+3*m0)+336*(a1+b1+c1+3*m1)
    -156*(b0+m0)-354*(b1+m1)
    -42*(3*a0+b0+c0+2*m0)-108*(3*a1+b1+c1+2*m1)
    -18*(a0-3*b0+4*c0+9*m0)-42*(a1-3*b1+4*c1+9*m1) := by omega

theorem u_scaled (a0 b0 c0 m0 X0 t0 a1 b1 c1 m1 X1 t1 : Int)
    (B0 : Common a0 b0 c0 m0 X0 t0)
    (B1 : Common a1 b1 c1 m1 X1 t1)
    (hU0 : 3*t0 ≤ 6*a0+2*m0)
    (hU1 : 3*t1 ≤ 6*a1+2*m1)
    (hJ : t0+2*t1 ≤ c0+m0+2*c1+2*m1-a1) :
    133*t0+252*t1 ≤ 46*X0+84*X1 := by
  have H0 := B0.vol
  have H1 := B1.vol
  have J0 := B0.hb1
  have J1 := B1.hb1
  have S0 := B0.square
  have S1 := B1.square
  have ident := u_dual a0 b0 c0 m0 a1 b1 c1 m1
  clear B0 B1
  omega

theorem v_scaled (a0 b0 c0 m0 X0 t0 a1 b1 c1 m1 X1 t1 : Int)
    (B0 : Common a0 b0 c0 m0 X0 t0)
    (B1 : Common a1 b1 c1 m1 X1 t1)
    (hV0 : 3*t0 ≤ 3*a0+b0+c0+2*m0)
    (hV1 : 3*t1 ≤ 3*a1+b1+c1+2*m1)
    (hJ : t0+2*t1 ≤ c0+m0+2*c1+2*m1-a1) :
    70*t0+165*t1 ≤ 24*X0+56*X1 := by
  have H0 := B0.vol
  have H1 := B1.vol
  have J0 := B0.hb1
  have J1 := B1.hb1
  have S0 := B0.square
  have S1 := B1.square
  have ident := v_dual a0 b0 c0 m0 a1 b1 c1 m1
  clear B0 B1
  omega

theorem scale_common (a b c m X t k : Int) (hk : 0 ≤ k)
    (B : Common a b c m X t) :
    Common (k*a) (k*b) (k*c) (k*m) (k*X) (k*t) := by
  constructor
  · have h := Int.mul_le_mul_of_nonneg_left B.vol hk
    simpa only [Int.mul_add, Int.mul_left_comm k] using h
  · have h := Int.mul_le_mul_of_nonneg_left B.hb1 hk
    simpa only [Int.mul_add] using h
  · have h := Int.mul_le_mul_of_nonneg_left B.hb2 hk
    simpa only [Int.mul_add, Int.mul_sub, Int.mul_left_comm k] using h
  · have h := Int.mul_le_mul_of_nonneg_left B.square hk
    simpa only [Int.mul_add, Int.mul_sub, Int.mul_left_comm k] using h

theorem scale_U (a m t k : Int) (hk : 0 ≤ k)
    (h : 3*t ≤ 6*a+2*m) :
    3*(k*t) ≤ 6*(k*a)+2*(k*m) := by
  have h' := Int.mul_le_mul_of_nonneg_left h hk
  simpa only [Int.mul_add, Int.mul_left_comm k] using h'

theorem scale_V (a b c m t k : Int) (hk : 0 ≤ k)
    (h : 3*t ≤ 3*a+b+c+2*m) :
    3*(k*t) ≤ 3*(k*a)+k*b+k*c+2*(k*m) := by
  have h' := Int.mul_le_mul_of_nonneg_left h hk
  simpa only [Int.mul_add, Int.mul_left_comm k] using h'

/-- Combined U branch exponent (46-8 eta)/(133-14 eta). -/
theorem rational_u (a b c m X t s r : Int)
    (hs : 0 < s) (hr : 0 ≤ r) (h2r : 2*r ≤ s)
    (B : Common a b c m X t)
    (hU : 3*t ≤ 6*a+2*m)
    (hJ : s*t ≤ s*(c+m)-r*a) :
    (133*s-14*r)*t ≤ (46*s-8*r)*X := by
  have hq : 0 ≤ s-2*r := by omega
  have B0 := scale_common a b c m X t (s-2*r) hq B
  have B1 := scale_common a b c m X t r hr B
  have U0 := scale_U a m t (s-2*r) hq hU
  have U1 := scale_U a m t r hr hU
  have hj : (s-2*r)*t+2*(r*t) ≤ (s-2*r)*c+(s-2*r)*m+2*(r*c)+2*(r*m)-r*a := by
    simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul, Int.mul_assoc] at hJ ⊢
    omega
  have H := u_scaled ((s-2*r)*a) ((s-2*r)*b) ((s-2*r)*c) ((s-2*r)*m)
      ((s-2*r)*X) ((s-2*r)*t) (r*a) (r*b) (r*c) (r*m) (r*X) (r*t)
      B0 B1 U0 U1 hj
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub, Int.mul_assoc] at H ⊢
  omega

/-- Combined V branch exponent (24+8 eta)/(70+25 eta). -/
theorem rational_v (a b c m X t s r : Int)
    (hs : 0 < s) (hr : 0 ≤ r) (h2r : 2*r ≤ s)
    (B : Common a b c m X t)
    (hV : 3*t ≤ 3*a+b+c+2*m)
    (hJ : s*t ≤ s*(c+m)-r*a) :
    (70*s+25*r)*t ≤ (24*s+8*r)*X := by
  have hq : 0 ≤ s-2*r := by omega
  have B0 := scale_common a b c m X t (s-2*r) hq B
  have B1 := scale_common a b c m X t r hr B
  have V0 := scale_V a b c m t (s-2*r) hq hV
  have V1 := scale_V a b c m t r hr hV
  have hj : (s-2*r)*t+2*(r*t) ≤ (s-2*r)*c+(s-2*r)*m+2*(r*c)+2*(r*m)-r*a := by
    simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul, Int.mul_assoc] at hJ ⊢
    omega
  have H := v_scaled ((s-2*r)*a) ((s-2*r)*b) ((s-2*r)*c) ((s-2*r)*m)
      ((s-2*r)*X) ((s-2*r)*t) (r*a) (r*b) (r*c) (r*m) (r*X) (r*t)
      B0 B1 V0 V1 hj
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub, Int.mul_assoc] at H ⊢
  omega

/-- All denominator signs in comparisons are positive. -/
theorem positive_denominators (s r : Int) (hs : 0 < s) (hr : 0 ≤ r)
    (h2r : 2*r ≤ s) :
    0 < 133*s-14*r ∧ 0 < 70*s+25*r ∧ 0 < 46*s+5*r ∧ 0 < 26*s+11*r := by omega

theorem u_cross_identity (s r : Int) :
    (46*s-8*r)*(46*s+5*r)-16*s*(133*s-14*r) =
    2*(20*r-3*s)*(2*s-r) := by
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub, Int.mul_assoc]
  simp only [Int.mul_left_comm s, Int.mul_left_comm r, Int.mul_comm s r]
  omega

theorem v_cross_identity (s r : Int) :
    (24*s+8*r)*(26*s+11*r)-(9*s+3*r)*(70*s+25*r) =
    (3*s+r)*(13*r-2*s) := by
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub, Int.mul_assoc]
  simp only [Int.mul_left_comm s, Int.mul_left_comm r, Int.mul_comm s r]
  omega

theorem uv_combined_cross_identity (s r : Int) :
    (46*s-8*r)*(70*s+25*r)-(24*s+8*r)*(133*s-14*r) =
    2*(2*s-11*r)*(7*s+4*r) := by
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub, Int.mul_assoc]
  simp only [Int.mul_left_comm s, Int.mul_left_comm r, Int.mul_comm s r]
  omega

/-- U combined branch beats old U iff eta<=3/20. -/
theorem u_combined_le_old_iff (s r : Int) (hs : 0 < s) (hr : 0 ≤ r)
    (h2r : 2*r ≤ s) :
    (46*s-8*r)*(46*s+5*r) ≤ 16*s*(133*s-14*r) ↔ 20*r ≤ 3*s := by
  have h := u_cross_identity s r
  have hz : 0 < 2*s-r := by omega
  have h' : 2*(20*r-3*s)*(2*s-r) = (2*(20*r-3*s))*(2*s-r) := rfl
  constructor
  · intro hp
    by_cases hn : 20*r ≤ 3*s
    · exact hn
    · have hn' : 0 < 2*(20*r-3*s) := by omega
      have bad := Int.mul_pos hn' hz
      omega
  · intro hp
    by_cases he : 20*r = 3*s
    · have q : 2*(20*r-3*s)=0 := by omega
      rw [q, Int.zero_mul] at h
      omega
    · have hn' : 2*(20*r-3*s) < 0 := by omega
      have good := Int.mul_neg_of_neg_of_pos hn' hz
      omega

/-- V combined branch beats old V iff eta<=2/13. -/
theorem v_combined_le_old_iff (s r : Int) (hs : 0 < s) (hr : 0 ≤ r) :
    (24*s+8*r)*(26*s+11*r) ≤ (9*s+3*r)*(70*s+25*r) ↔ 13*r ≤ 2*s := by
  have h := v_cross_identity s r
  have hz : 0 < 3*s+r := by omega
  constructor
  · intro hp
    by_cases hn : 13*r ≤ 2*s
    · exact hn
    · have hn' : 0 < 13*r-2*s := by omega
      have bad := Int.mul_pos hz hn'
      omega
  · intro hp
    by_cases he : 13*r = 2*s
    · have q : 13*r-2*s=0 := by omega
      rw [q, Int.mul_zero] at h
      omega
    · have hn' : 13*r-2*s < 0 := by omega
      have good := Int.mul_neg_of_pos_of_neg hz hn'
      omega

/-- U combined dominates V combined iff eta<=2/11. -/
theorem u_combined_dominant_iff (s r : Int) (hs : 0 < s) (hr : 0 ≤ r) :
    (24*s+8*r)*(133*s-14*r) ≤ (46*s-8*r)*(70*s+25*r) ↔ 11*r ≤ 2*s := by
  have h := uv_combined_cross_identity s r
  have hz : 0 < 7*s+4*r := by omega
  constructor
  · intro hp
    by_cases hn : 11*r ≤ 2*s
    · exact hn
    · have hn' : 2*(2*s-11*r) < 0 := by omega
      have bad := Int.mul_neg_of_neg_of_pos hn' hz
      omega
  · intro hp
    have hp' : 0 ≤ 2*(2*s-11*r) := by omega
    have good := Int.mul_nonneg hp' (Int.le_of_lt hz)
    omega

/-- Exact strict-improvement threshold eta>1/9 (energy nu>2/9). -/
theorem u_below_current_iff (s r : Int) :
    169*(46*s-8*r) < 58*(133*s-14*r) ↔ s < 9*r := by omega

/-- Full endpoint U region, enough to validate the square-sieve probe choice.
The last inequality states 2(F-E_raw)<=3*a, so optimal probe logarithm
max(0,(F-E_raw)/3) <= a/2. -/
theorem u_applicable (a b c m X : Int)
    (ha : 0 ≤ a) (hab : a ≤ b) (hbc : b ≤ c) (hm : 0 ≤ m)
    (vol : a+b+c+3*m ≤ X) (h1 : X ≤ 3*(b+m))
    (h2 : X ≤ 3*(a-b+2*m)) (hU : X ≤ 6*a+2*m) :
    X ≤ 12*a ∧ 6*b≤X ∧ c≤m ∧ b≤2*a ∧ -a+3*b+2*c-3*m≤3*a := by omega

theorem v_applicable (a b c m X : Int)
    (ha : 0 ≤ a) (hab : a ≤ b) (hbc : b ≤ c) (hm : 0 ≤ m)
    (vol : a+b+c+3*m ≤ X) (h1 : X ≤ 3*(b+m))
    (h2 : X ≤ 3*(a-b+2*m)) (hV : X ≤ 3*a+b+c+2*m) :
    2*X ≤ 21*a ∧ 6*b≤X ∧ c≤m ∧ b≤2*a ∧ -a+3*b+2*c-3*m≤3*a := by omega

/-- If E_raw>=F, the elementary raw count F suffices to imply R>=F. -/
theorem raw_branch (a b c m : Int) (hs : 0≤a-3*b-2*c+3*m) :
    6*(c+m)≤a-3*b+4*c+9*m := by omega

/-- The new combined U envelope is sharp in the relaxed exponent model
for 1/9<=eta<=3/20. It even satisfies the old final lattice threshold L2. -/
theorem u_witness (s r : Int) (hs : 0 < s) (hr : 0≤r)
    (hlo : s≤9*r) (hhi : 20*r≤3*s) :
    let a := 420*s
    let b := 570*s+120*r
    let c := 570*s+540*r
    let m := 810*s-360*r
    let X := 3990*s-420*r
    let t := 1380*s-240*r
    0≤a ∧ a≤b ∧ b≤c ∧ c≤m ∧
    a+b+c+3*m=X ∧ b+m=t ∧ t≤a-b+2*m ∧
    6*a+2*m=3*t ∧ a-3*b+4*c+9*m=6*t ∧
    3*t≤3*a+2*c+2*m ∧ s*t=s*(c+m)-r*a := by
  dsimp
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub, Int.mul_assoc,
    Int.mul_left_comm s, Int.mul_left_comm r, Int.mul_comm s r]
  omega

#print axioms rational_u
#print axioms rational_v
#print axioms u_combined_le_old_iff
#print axioms v_combined_le_old_iff
#print axioms u_combined_dominant_iff
#print axioms u_below_current_iff
#print axioms u_applicable
#print axioms v_applicable
#print axioms u_witness
end C3CombinedTransfer

