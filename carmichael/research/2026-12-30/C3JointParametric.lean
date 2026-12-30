import Std
/-!
# Parameterized conditional joint square-sieve exponent certificate

This file certifies exact algebra, not the analytic joint estimate.
All exponents are integers after clearing logarithmic denominators.
For eta=r/s (s>0, 0<=2r<=s), we split s=(s-2r)+2r.
The two independent copies in the scaled lemmas below correspond to
multiplication of the same exponent box by s-2r and by r. This lets
omega verify every dual inequality using constant integer coefficients.

The analytic hypothesis S(P~A) <= X^eps MC/P^eta is NOT a theorem here.
Nor is the asymptotic counting conclusion formalized. The algebraic
conclusion is valid for rational exponents and rational eta; the paper's
explicit nonnegative dual identities are algebraically valid over Reals.
-/
namespace C3JointParametric
set_option maxHeartbeats 1000000
set_option linter.unusedVariables false

/-- Scaled localization assumptions for one old box. -/
structure Common (a b c m X t : Int) : Prop where
  vol : a+b+c+3*m ≤ X
  hb1 : t ≤ b+m
  hb2 : t ≤ a-b+2*m

/-- U dual identity, in the two independent homogeneous scales. -/
theorem u_dual (a0 b0 c0 m0 a1 b1 c1 m1 : Int) :
    16*(c0+m0+2*c1+2*m1-a1) =
    16*(a0+b0+c0+3*m0)+32*(a1+b1+c1+3*m1)
    -20*(b0+m0)-38*(b1+m1)
    -4*(a0-b0+2*m0)-6*(a1-b1+2*m1)
    -2*(6*a0+2*m0)-7*(6*a1+2*m1) := by omega

/-- V dual identity, in the two independent homogeneous scales. -/
theorem v_dual (a0 b0 c0 m0 a1 b1 c1 m1 : Int) :
    7*(c0+m0+2*c1+2*m1-a1) =
    9*(a0+b0+c0+3*m0)+21*(a1+b1+c1+3*m1)
    -10*(b0+m0)-21*(b1+m1)
    -3*(a0-b0+2*m0)-7*(a1-b1+2*m1)
    -2*(3*a0+b0+c0+2*m0)-7*(3*a1+b1+c1+2*m1) := by omega

/-- (46s+5r)t <= 16sX, where the two scales are s-2r and r. -/
theorem u_scaled (a0 b0 c0 m0 X0 t0 a1 b1 c1 m1 X1 t1 : Int)
    (B0 : Common a0 b0 c0 m0 X0 t0)
    (B1 : Common a1 b1 c1 m1 X1 t1)
    (u0 : 3*t0 ≤ 6*a0+2*m0)
    (u1 : 3*t1 ≤ 6*a1+2*m1)
    (joint : t0+2*t1 ≤ c0+m0+2*c1+2*m1-a1) :
    46*t0+97*t1 ≤ 16*X0+32*X1 := by
  have V0 := B0.vol
  have V1 := B1.vol
  have H0 := B0.hb1
  have H1 := B1.hb1
  have K0 := B0.hb2
  have K1 := B1.hb2
  have ident := u_dual a0 b0 c0 m0 a1 b1 c1 m1
  clear B0 B1
  omega

/-- (26s+11r)t <= (9s+3r)X, in the same scales. -/
theorem v_scaled (a0 b0 c0 m0 X0 t0 a1 b1 c1 m1 X1 t1 : Int)
    (B0 : Common a0 b0 c0 m0 X0 t0)
    (B1 : Common a1 b1 c1 m1 X1 t1)
    (v0 : 3*t0 ≤ 3*a0+b0+c0+2*m0)
    (v1 : 3*t1 ≤ 3*a1+b1+c1+2*m1)
    (joint : t0+2*t1 ≤ c0+m0+2*c1+2*m1-a1) :
    26*t0+63*t1 ≤ 9*X0+21*X1 := by
  have V0 := B0.vol
  have V1 := B1.vol
  have H0 := B0.hb1
  have H1 := B1.hb1
  have K0 := B0.hb2
  have K1 := B1.hb2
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

/-- Fully parameterized U inequality with eta = r/s. -/
theorem rational_u (a b c m X t s r : Int)
    (hs : 0 < s) (hr : 0 ≤ r) (h2r : 2*r ≤ s)
    (B : Common a b c m X t)
    (hU : 3*t ≤ 6*a+2*m)
    (hJ : s*t ≤ s*(c+m)-r*a) :
    (46*s+5*r)*t ≤ 16*s*X := by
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

/-- Fully parameterized V inequality with eta = r/s. -/
theorem rational_v (a b c m X t s r : Int)
    (hs : 0 < s) (hr : 0 ≤ r) (h2r : 2*r ≤ s)
    (B : Common a b c m X t)
    (hV : 3*t ≤ 3*a+b+c+2*m)
    (hJ : s*t ≤ s*(c+m)-r*a) :
    (26*s+11*r)*t ≤ (9*s+3*r)*X := by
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

/-- The two rational branch fractions cross at eta=1/5. -/
theorem cross_identity (s r : Int) :
    16*s*(26*s+11*r)-(9*s+3*r)*(46*s+5*r)
      = (s-5*r)*(2*s+3*r) := by
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub, Int.mul_assoc]
  simp only [Int.mul_left_comm s, Int.mul_left_comm r, Int.mul_comm s r]
  omega

/-- U is dominant up to eta=1/5; V afterwards. -/
theorem u_dominant_iff (s r : Int) (hs : 0 < s) (hr : 0 ≤ r) :
    (9*s+3*r)*(46*s+5*r) ≤ 16*s*(26*s+11*r) ↔ 5*r ≤ s := by
  have h := cross_identity s r
  have hz : 0 < 2*s+3*r := by omega
  constructor
  · intro hp
    by_cases hn : 5*r ≤ s
    · exact hn
    · have hn' : s-5*r < 0 := by omega
      have bad := Int.mul_neg_of_neg_of_pos hn' hz
      omega
  · intro hp
    have hp' : 0 ≤ s-5*r := by omega
    have good := Int.mul_nonneg hp' (Int.le_of_lt hz)
    omega

/-- Comparing the dominant U branch with the preexisting 58/169 bound. -/
theorem u_below_current (s r : Int) :
    16*169*s < 58*(46*s+5*r) ↔ 18*s < 145*r := by omega

/-- The V branch reaches the endpoint eta=1/2. -/
theorem v_endpoint (s r : Int) (h : s=2*r) :
    3*(9*s+3*r)=26*s+11*r := by omega

/-- U old-localization all the way down to t=X/3. -/
theorem u_localize (a b c m X : Int)
    (ha : 0 ≤ a) (hab : a ≤ b) (hbc : b ≤ c) (hm : 0 ≤ m)
    (vol : a+b+c+3*m ≤ X) (h1 : X ≤ 3*(b+m))
    (h2 : X ≤ 3*(a-b+2*m)) (hU : X ≤ 6*a+2*m) :
    X ≤ 12*a ∧ 0 ≤ m-b ∧ 15*(c+m) ≤ 6*a+5*X ∧ m ≤ a+b+c := by omega

/-- V old-localization all the way down to t=X/3. -/
theorem v_localize (a b c m X : Int)
    (ha : 0 ≤ a) (hab : a ≤ b) (hbc : b ≤ c) (hm : 0 ≤ m)
    (vol : a+b+c+3*m ≤ X) (h1 : X ≤ 3*(b+m))
    (h2 : X ≤ 3*(a-b+2*m)) (hV : X ≤ 3*a+b+c+2*m) :
    2*X ≤ 21*a ∧ 0 ≤ m-b ∧ 6*(c+m) ≤ 3*a+2*X ∧ m ≤ a+b+c := by omega


/-- An explicit extremal U scale in the exponent polytope; not an actual tuple. -/
theorem u_witness (s r : Int) (hs : 0 < s) (hr : 0 ≤ r) :
    Common (5*s) (7*s) (7*s+5*r) (9*s) (46*s+5*r) (16*s) ∧
    0 ≤ 5*s ∧ 5*s ≤ 7*s ∧ 7*s ≤ 7*s+5*r ∧ 0 ≤ 9*s ∧
    3*(16*s) = 6*(5*s)+2*(9*s) ∧
    s*(16*s)=s*((7*s+5*r)+9*s)-r*(5*s) := by
  constructor
  · constructor <;> omega
  · simp only [Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_left_comm s,
      Int.mul_left_comm r, Int.mul_comm s r]
    omega

/-- An explicit extremal V scale in the exponent polytope; not an actual tuple. -/
theorem v_witness (s r : Int) (hs : 0 < s) (hr : 0 ≤ r) :
    Common (21*s) (28*s+7*r) (28*s+28*r) (35*s+14*r)
      (182*s+77*r) (63*s+21*r) ∧
    0 ≤ 21*s ∧ 21*s ≤ 28*s+7*r ∧ 28*s+7*r ≤ 28*s+28*r ∧ 0 ≤ 35*s+14*r ∧
    3*(63*s+21*r)=3*(21*s)+(28*s+7*r)+(28*s+28*r)+2*(35*s+14*r) ∧
    s*(63*s+21*r)=s*((28*s+28*r)+(35*s+14*r))-r*(21*s) := by
  constructor
  · constructor <;> omega
  · simp only [Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_left_comm s,
      Int.mul_left_comm r, Int.mul_comm s r]
    omega

/-- T2 is 2(E+2F). Exact sensitivity bound on U+L2. -/
theorem sensitivity_uL2 (a b c m X t : Int)
    (vol : a+b+c+3*m ≤ X) (h1 : t ≤ b+m)
    (hU : 3*t ≤ 6*a+2*m) (hL2 : 3*t ≤ 3*a+2*c+2*m) :
    7*(a-3*b+4*c+9*m)-42*t ≤ 58*X-169*t := by omega

/-- Same T2 on L1, where the available savings requirement is even weaker. -/
theorem sensitivity_L1 (a b c m X t : Int)
    (vol : a+b+c+3*m ≤ X) (h1 : t ≤ b+m)
    (hbc : b ≤ c) (hL1 : t ≤ 3*a) :
    3*(a-3*b+4*c+9*m)-18*t ≤ 24*X-70*t := by omega

/-- Same T2 on V. -/
theorem sensitivity_V (a b c m X t : Int)
    (vol : a+b+c+3*m ≤ X) (h1 : t ≤ b+m)
    (hbc : b ≤ c) (hV : 3*t ≤ 3*a+b+c+2*m) :
    3*(a-3*b+4*c+9*m)-18*t ≤ 24*X-70*t := by omega

/-- Residual AK P^2 is <= target at the minimal probe p=F-target (U). -/
theorem residual_U (a b c m X : Int)
    (vol : a+b+c+3*m ≤ X) (h1 : X ≤ 3*(b+m))
    (h2 : X ≤ 3*(a-b+2*m)) (hU : X ≤ 6*a+2*m) :
    16*(2*c+3*m) ≤ 15*X := by omega

/-- Residual AK P^2 is <= target at the same minimal probe (V). -/
theorem residual_V (a b c m X : Int)
    (vol : a+b+c+3*m ≤ X) (h1 : X ≤ 3*(b+m))
    (h2 : X ≤ 3*(a-b+2*m)) (hV : X ≤ 3*a+b+c+2*m) :
    21*(2*c+3*m) ≤ 20*X := by omega


/-- The full uniform old active domain also satisfies M >= C. -/
theorem m_ge_c (a b c m X : Int)
    (vol : a+b+c+3*m ≤ X) (h1 : X ≤ 3*(b+m))
    (h2 : X ≤ 3*(a-b+2*m)) : c ≤ m := by omega

/-- Explicit rational extremal vector on U+L2 for any threshold t/X
between 1/3 and 58/169; confirms the local saving sensitivity is sharp
within the hypothetical globally extended lattice model. -/
theorem sensitivity_witness (t X : Int) (hX : 0 < X)
    (hlo : X ≤ 3*t) (hhi : 169*t ≤ 58*X) :
    let a := 16*t-4*X
    let b := 41*t-12*X
    let c := 24*t-6*X
    let m := 12*X-27*t
    0 ≤ a ∧ a ≤ b ∧ b ≤ c ∧ 0 ≤ m ∧
    a+b+c+3*m=14*X ∧
    b+m=14*t ∧ a-b+2*m≥14*t ∧
    6*a+2*m=42*t ∧ 3*a+2*c+2*m=42*t ∧
    a-3*b+4*c+9*m=116*X-254*t := by
  dsimp
  omega


#print axioms rational_u
#print axioms rational_v
#print axioms u_dominant_iff
#print axioms u_localize
#print axioms v_localize
#print axioms u_witness
#print axioms v_witness
#print axioms sensitivity_witness
end C3JointParametric

