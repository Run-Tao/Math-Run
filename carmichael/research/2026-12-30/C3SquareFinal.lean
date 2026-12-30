import Std

/-!
# C3-14: the homogeneous polyhedral certificate at 58/169

All variables are *integer-scaled exponents*, with X the common denominator
or positive unit. There is no dependence on enumeration or on an external
LP solver in the checked artifact. Each bound contains explicit nonnegative
dual multipliers; Lean verifies the identities and inequalities by 'omega'.
Homogeneity permits clearing denominators for rational points. Passing from
rational polyhedra to real points by density is an ordinary mathematical
step outside this file. Analytic bounds, their arithmetic hypotheses, and
the theorem for the actual counting function are NOT formalized here.

Order of coordinates: a, b, c, m correspond to alpha, beta, gamma, mu.
The U and V inputs are the two old third-moment branches. A Raw or Opt
input contains both its square-sieve branch condition and its threshold.
The scale X is not the unlogged counting parameter.
-/
namespace C3SquareFinal
set_option maxHeartbeats 1000000
-- Each branch lemma uses a common interface, even when a bound needs fewer inputs.
set_option linter.unusedVariables false


structure Box (a b c m X : Int) : Prop where
  a_nonneg : 0 ≤ a
  ab : 0 ≤ -a + b
  bc : 0 ≤ -b + c
  m_nonneg : 0 ≤ m
  volume : 0 ≤ -a - b - c - 3*m + X
  hb1 : 0 ≤ 169*b + 169*m - 58*X
  hb2 : 0 ≤ 169*a - 169*b + 338*m - 58*X

structure Raw (a b c m X : Int) : Prop where
  compare : 0 ≤ a - 3*b - 2*c + 3*m
  live : 0 ≤ 169*a - 507*b + 845*m - 116*X

structure Opt (a b c m X : Int) : Prop where
  compare : 0 ≤ -a + 3*b + 2*c - 3*m
  live : 0 ≤ 169*a - 507*b + 676*c + 1521*m - 348*X

/-- Explicit dual identity: HB1, U, L2 and Opt have weights 79,3,45,42. -/
theorem dual_identity (a b c m : Int) :
    79*(b+m) + (6*a+2*m) + (45*a+30*c+30*m) +
      (7*a-21*b+28*c+63*m) = 58*(a+b+c+3*m) := by omega

/-- The final four-branch bound at any common scale (no integrality slack). -/
theorem dual_bound (a b c m t X : Int)
    (vol : a+b+c+3*m ≤ X) (h1 : t ≤ b+m)
    (hU : 3*t ≤ 6*a+2*m) (hL : 3*t ≤ 3*a+2*c+2*m)
    (hE : 6*t ≤ a-3*b+4*c+9*m) : 169*t ≤ 58*X := by
  have h := dual_identity a b c m
  have k1 := Int.mul_le_mul_of_nonneg_left h1 (show (0:Int) ≤ 79 by decide)
  have k2 := Int.mul_le_mul_of_nonneg_left hL (show (0:Int) ≤ 15 by decide)
  have k3 := Int.mul_le_mul_of_nonneg_left hE (show (0:Int) ≤ 7 by decide)
  have k4 := Int.mul_le_mul_of_nonneg_left vol (show (0:Int) ≤ 58 by decide)
  clear vol h1 hL hE
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 17/169. -/
theorem u_a_positive (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) :
    0 ≤ 169*a - 17*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 169 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 169 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) B.hb1)) hU)
  clear B hU
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 5/169. -/
theorem u_A_below_H (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) :
    0 ≤ -169*b + 169*m - 5*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 169 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 169 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) B.hb1)) B.hb2)
  clear B hU
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 249/2704. -/
theorem u_probe_below_A (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) :
    0 ≤ 9464*a - 4056*b - 2704*c + 4056*m - 747*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 2704 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 13 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 21 by decide) B.hb2)) (Int.mul_nonneg (show (0 : Int) ≤ 17 by decide) hU))
  clear B hU
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 5/169. -/
theorem u_raw_width_u (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Raw a b c m X) :
    0 ≤ -169*a + 169*b - 5*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 169 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 169 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) B.hb1))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 5/169. -/
theorem u_raw_width_v (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Raw a b c m X) :
    0 ≤ -169*a + 169*c - 5*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 338 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 169 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) B.hb1))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 68/1183. -/
theorem u_raw_width_w (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Raw a b c m X) :
    0 ≤ -1183*b + 1183*m - 68*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 338 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 338 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) S.live))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 695/14196. -/
theorem u_raw_minor_uv (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Raw a b c m X) :
    0 ≤ 14196*a - 14196*b - 4732*c + 9464*m - 695*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 6253 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 2873 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 49 by decide) hU)) (Int.mul_nonneg (show (0 : Int) ≤ 6422 by decide) S.compare))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 8/507. -/
theorem u_raw_minor_uw (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Raw a b c m X) :
    0 ≤ 338*c - 169*m - 8*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 2197 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 1521 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 22 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) hU))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 8/507. -/
theorem u_raw_minor_vw (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Raw a b c m X) :
    0 ≤ 507*b - 169*c - 169*m - 8*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 1183 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 1521 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 22 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) hU))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 8/169. -/
theorem u_raw_adaptive_crt_u (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Raw a b c m X) :
    0 ≤ -338*c - 845*m + 224*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 845 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 1521 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 14 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) hU))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 8/169. -/
theorem u_raw_adaptive_crt_v (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Raw a b c m X) :
    0 ≤ 169*b - 507*c - 845*m + 224*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 507 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 1521 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 14 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) hU))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 3/169. -/
theorem u_raw_vertical (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Raw a b c m X) :
    0 ≤ 169*a + 169*b - 169*m - 3*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 1183 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 1183 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 16 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) hU))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 22/169. -/
theorem u_raw_strip_mu (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Raw a b c m X) :
    0 ≤ -169*m + 36*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 507 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 507 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 6 by decide) B.hb1)) hU)
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 365/4563. -/
theorem u_raw_strip_resultant (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Raw a b c m X) :
    0 ≤ -6084*c - 1521*m + 1201*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 12506 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 125 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 19 by decide) hU)) (Int.mul_nonneg (show (0 : Int) ≤ 2873 by decide) S.compare))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 4/1183. -/
theorem u_raw_lattice1 (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Raw a b c m X) :
    0 ≤ -1183*a + 134*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 1352 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 1352 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 19 by decide) B.hb1)) S.live)
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 4/3549. -/
theorem u_raw_lattice2 (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Raw a b c m X) :
    0 ≤ -3549*a - 2366*c - 2366*m + 1214*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 1690 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 4056 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 43 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) S.live))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 5/169. -/
theorem u_opt_width_u (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X) :
    0 ≤ -169*a + 169*b - 5*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 1014 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 12 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 169 by decide) S.compare)) S.live)
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 5/169. -/
theorem u_opt_width_v (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X) :
    0 ≤ -169*a + 169*c - 5*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 507 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 169 by decide) S.compare)) S.live)
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 8/169. -/
theorem u_opt_width_w (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X) :
    0 ≤ -169*b + 169*m - 8*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 1352 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 9 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) hU)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) S.live))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 6/169. -/
theorem u_opt_minor_uv (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X) :
    0 ≤ 507*a - 507*b - 169*c + 338*m - 18*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 14027 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 89 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 37 by decide) hU)) (Int.mul_nonneg (show (0 : Int) ≤ 17 by decide) S.live))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 319/11661. -/
theorem u_opt_minor_uw (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X) :
    0 ≤ 7774*c - 3887*m - 319*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 27378 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 18 by decide) hU)) (Int.mul_nonneg (show (0 : Int) ≤ 9295 by decide) S.compare)) S.live)
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 107/4563. -/
theorem u_opt_minor_vw (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X) :
    0 ≤ 4563*b - 1521*c - 1521*m - 107*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 6929 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 101 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 16 by decide) hU)) (Int.mul_nonneg (show (0 : Int) ≤ 1183 by decide) S.compare))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 97/1521. -/
theorem u_opt_adaptive_crt_u (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X) :
    0 ≤ -3042*c - 7605*m + 1991*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 10816 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 49 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 23 by decide) hU)) (Int.mul_nonneg (show (0 : Int) ≤ 845 by decide) S.compare))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 29/507. -/
theorem u_opt_adaptive_crt_v (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X) :
    0 ≤ 507*b - 1521*c - 2535*m + 667*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 4901 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 35 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 10 by decide) hU)) (Int.mul_nonneg (show (0 : Int) ≤ 169 by decide) S.compare))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 62/1521. -/
theorem u_opt_vertical (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X) :
    0 ≤ 1521*a + 1521*b - 1521*m - 62*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 2366 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 20 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 16 by decide) hU)) (Int.mul_nonneg (show (0 : Int) ≤ 1183 by decide) S.compare))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 661/4732. -/
theorem u_opt_strip_mu (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X) :
    0 ≤ -4732*m + 963*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 507 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 2535 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 7 by decide) hU)) (Int.mul_nonneg (show (0 : Int) ≤ 1014 by decide) S.compare))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 11/169. -/
theorem u_opt_strip_resultant (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X) :
    0 ≤ -676*c - 169*m + 141*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 21632 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 179 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 37 by decide) hU)) (Int.mul_nonneg (show (0 : Int) ≤ 17 by decide) S.live))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 4/1183. -/
theorem u_opt_lattice1 (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X) :
    0 ≤ -1183*a + 134*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 4056 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 33 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 338 by decide) S.compare)) (Int.mul_nonneg (show (0 : Int) ≤ 5 by decide) S.live))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 0. -/
theorem u_opt_lattice2 (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X) :
    0 ≤ -507*a - 338*c - 338*m + 174*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 9802 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 79 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) hU)) (Int.mul_nonneg (show (0 : Int) ≤ 7 by decide) S.live))
  clear B hU S
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 131/1183. -/
theorem v_a_positive (a b c m X : Int) (B : Box a b c m X)
    (hV : 0 ≤ 507*a + 169*b + 169*c + 338*m - 174*X) :
    0 ≤ 1183*a - 131*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 507 by decide) B.volume) B.hb1) B.hb2) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) hV))
  clear B hV
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 5/169. -/
theorem v_A_below_H (a b c m X : Int) (B : Box a b c m X)
    (hV : 0 ≤ 507*a + 169*b + 169*c + 338*m - 174*X) :
    0 ≤ -169*b + 169*m - 5*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 169 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 169 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) B.hb1)) B.hb2)
  clear B hV
  omega

/-- Certified lower bound for the homogeneous form divided by positive X: 677/7098. -/
theorem v_probe_below_A (a b c m X : Int) (B : Box a b c m X)
    (hV : 0 ≤ 507*a + 169*b + 169*c + 338*m - 174*X) :
    0 ≤ 8281*a - 3549*b - 2366*c + 3549*m - 677*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 5239 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 22 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 29 by decide) B.hb2)) (Int.mul_nonneg (show (0 : Int) ≤ 17 by decide) hV))
  clear B hV
  omega

theorem v_raw_impossible (a b c m X : Int) (B : Box a b c m X)
    (hV : 0 ≤ 507*a + 169*b + 169*c + 338*m - 174*X) (S : Raw a b c m X) :
    0 ≤ -X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 2873 by decide) B.bc) (Int.mul_nonneg (show (0 : Int) ≤ 4056 by decide) B.volume)) (Int.mul_nonneg (show (0 : Int) ≤ 43 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 7 by decide) hV)) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) S.live))
  clear B hV S
  omega

theorem v_opt_impossible (a b c m X : Int) (B : Box a b c m X)
    (hV : 0 ≤ 507*a + 169*b + 169*c + 338*m - 174*X) (S : Opt a b c m X) :
    0 ≤ -X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 24336 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 156 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 42 by decide) hV)) (Int.mul_nonneg (show (0 : Int) ≤ 845 by decide) S.compare)) (Int.mul_nonneg (show (0 : Int) ≤ 23 by decide) S.live))
  clear B hV S
  omega

theorem unique_a_lo (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X)
    (l2 : 0 ≤ 507*a + 338*c + 338*m - 174*X) :
    0 ≤ 169*a - 18*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 338 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) hU)) l2)
  clear B hU S l2
  omega

theorem unique_a_hi (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X)
    (l2 : 0 ≤ 507*a + 338*c + 338*m - 174*X) :
    0 ≤ -169*a + 18*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 1352 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 11 by decide) B.hb1)) S.live) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) l2))
  clear B hU S l2
  omega

theorem unique_b_lo (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X)
    (l2 : 0 ≤ 507*a + 338*c + 338*m - 174*X) :
    0 ≤ 169*b - 25*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 1690 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 15 by decide) B.hb1)) S.live) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) l2))
  clear B hU S l2
  omega

theorem unique_b_hi (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X)
    (l2 : 0 ≤ 507*a + 338*c + 338*m - 174*X) :
    0 ≤ -169*b + 25*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 676 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) B.hb1)) hU) S.live)
  clear B hU S l2
  omega

theorem unique_c_lo (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X)
    (l2 : 0 ≤ 507*a + 338*c + 338*m - 174*X) :
    0 ≤ 169*c - 27*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 2873 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 23 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) S.live)) (Int.mul_nonneg (show (0 : Int) ≤ 5 by decide) l2))
  clear B hU S l2
  omega

theorem unique_c_hi (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X)
    (l2 : 0 ≤ 507*a + 338*c + 338*m - 174*X) :
    0 ≤ -169*c + 27*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 1183 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 10 by decide) B.hb1)) (Int.mul_nonneg (show (0 : Int) ≤ 2 by decide) hU)) S.live)
  clear B hU S l2
  omega

theorem unique_m_lo (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X)
    (l2 : 0 ≤ 507*a + 338*c + 338*m - 174*X) :
    0 ≤ 169*m - 33*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 676 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 7 by decide) B.hb1)) hU) S.live)
  clear B hU S l2
  omega

theorem unique_m_hi (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X)
    (l2 : 0 ≤ 507*a + 338*c + 338*m - 174*X) :
    0 ≤ -169*m + 33*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0 : Int) ≤ 1690 by decide) B.volume) (Int.mul_nonneg (show (0 : Int) ≤ 13 by decide) B.hb1)) S.live) (Int.mul_nonneg (show (0 : Int) ≤ 3 by decide) l2))
  clear B hU S l2
  omega

theorem unique_equality_vertex (a b c m X : Int) (B : Box a b c m X)
    (hU : 0 ≤ 507*a + 169*m - 87*X) (S : Opt a b c m X)
    (l2 : 0 ≤ 507*a + 338*c + 338*m - 174*X) :
    169*a=18*X ∧ 169*b=25*X ∧ 169*c=27*X ∧ 169*m=33*X := by
  have a1 := unique_a_lo a b c m X B hU S l2
  have a2 := unique_a_hi a b c m X B hU S l2
  have b1 := unique_b_lo a b c m X B hU S l2
  have b2 := unique_b_hi a b c m X B hU S l2
  have c1 := unique_c_lo a b c m X B hU S l2
  have c2 := unique_c_hi a b c m X B hU S l2
  have m1 := unique_m_lo a b c m X B hU S l2
  have m2 := unique_m_hi a b c m X B hU S l2
  clear B hU S l2
  omega

/-- No box strictly exceeds the threshold under all three sets of input bounds. -/
theorem exclude_supercritical (a b c m X : Int) (B : Box a b c m X) (hX : 0 < X)
    (old : 0 ≤ 507*a + 169*m - 87*X ∨ 0 ≤ 507*a + 169*b + 169*c + 338*m - 174*X)
    (sieve : Raw a b c m X ∨ Opt a b c m X)
    (lattice : 0 < 507*a - 58*X ∨ 0 < 507*a + 338*c + 338*m - 174*X) : False := by
  rcases old with hU | hV
  · rcases sieve with S | S
    · have k1 := u_raw_lattice1 a b c m X B hU S
      have k2 := u_raw_lattice2 a b c m X B hU S
      clear B hU S
      omega
    · have k1 := u_opt_lattice1 a b c m X B hU S
      have k2 := u_opt_lattice2 a b c m X B hU S
      clear B hU S
      omega
  · rcases sieve with S | S
    · have k1 := v_raw_impossible a b c m X B hV S
      omega
    · have k1 := v_opt_impossible a b c m X B hV S
      omega

/-- Exact attainment in the normalized scale X=169 (only the polyhedral model). -/
theorem witness :
    Box 18 25 27 33 169 ∧ Opt 18 25 27 33 169 ∧
    25+33=(58:Int) ∧ 6*18+2*33=(3*58:Int) ∧
    3*18+2*27+2*33=(3*58:Int) ∧ 18-3*25+4*27+9*33=(6*58:Int) := by
  constructor
  · constructor <;> decide
  constructor
  · constructor <;> decide
  decide

-- These commands expose any unintended dependency on placeholder axioms.
#print axioms exclude_supercritical
#print axioms unique_equality_vertex
#print axioms dual_bound
#print axioms witness

end C3SquareFinal
