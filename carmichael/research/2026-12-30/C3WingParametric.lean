import Std
namespace C3WingParametric
set_option maxHeartbeats 2000000
structure Base (a b c m X : Int) : Prop where
  nonneg_a : 0 ≤ 1*a
  ordered_ab : 0 ≤ -1*a + 1*b
  ordered_bc : 0 ≤ -1*b + 1*c
  nonneg_m : 0 ≤ 1*m
  volume : 0 ≤ -1*a + -1*b + -1*c + -3*m + 1*X
  hb1 : 0 ≤ 881*b + 881*m + -302*X
  hb2 : 0 ≤ 881*a + -881*b + 1762*m + -302*X
  oldU : 0 ≤ 2643*a + 881*m + -453*X
  sqR : 0 ≤ 881*a + -2643*b + 3524*c + 7929*m + -1812*X
structure Dense (a b c m X : Int) : Prop where
  nonneg_a : 0 ≤ 1*a
  ordered_ab : 0 ≤ -1*a + 1*b
  ordered_bc : 0 ≤ -1*b + 1*c
  nonneg_m : 0 ≤ 1*m
  volume : 0 ≤ -1*a + -1*b + -1*c + -3*m + 1*X
  hb1 : 0 ≤ 881*b + 881*m + -302*X
  hb2 : 0 ≤ 881*a + -881*b + 1762*m + -302*X
  oldU : 0 ≤ 2643*a + 881*m + -453*X
  sqR : 0 ≤ 881*a + -2643*b + 3524*c + 7929*m + -1812*X
  oldL2 : 0 ≤ 2643*a + 1762*c + 1762*m + -906*X
  denseZ : 0 ≤ -3*a + 1*c + 1*m
theorem width_1 (a b c m X : Int) (B : Base a b c m X) (hX : 0 ≤ X) : 0 ≤ -881*a + 881*b + -25*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 881 by decide) B.ordered_bc) (Int.mul_nonneg (show (0:Int) ≤ 881 by decide) B.volume)) (Int.mul_nonneg (show (0:Int) ≤ 3 by decide) B.hb1))
  clear B hX
  omega

theorem width_2 (a b c m X : Int) (B : Base a b c m X) (hX : 0 ≤ X) : 0 ≤ -881*a + 881*c + -25*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 1762 by decide) B.ordered_bc) (Int.mul_nonneg (show (0:Int) ≤ 881 by decide) B.volume)) (Int.mul_nonneg (show (0:Int) ≤ 3 by decide) B.hb1))
  clear B hX
  omega

theorem width_3 (a b c m X : Int) (B : Base a b c m X) (hX : 0 ≤ X) : 0 ≤ -881*b + 881*m + -25*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 1762 by decide) B.nonneg_a) (Int.mul_nonneg (show (0:Int) ≤ 777923 by decide) B.ordered_ab)) (Int.mul_nonneg (show (0:Int) ≤ 888048 by decide) B.volume)) (Int.mul_nonneg (show (0:Int) ≤ 1637 by decide) B.hb2)) (Int.mul_nonneg (show (0:Int) ≤ 252 by decide) B.sqR))
  clear B hX
  omega

theorem minor_12 (a b c m X : Int) (B : Base a b c m X) (hX : 0 ≤ X) : 0 ≤ 2643*a + -2643*b + -881*c + 1762*m + -37*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 202630 by decide) B.nonneg_a) (Int.mul_nonneg (show (0:Int) ≤ 122459 by decide) B.ordered_ab)) (Int.mul_nonneg (show (0:Int) ≤ 532124 by decide) B.volume)) (Int.mul_nonneg (show (0:Int) ≤ 1347 by decide) B.hb2)) (Int.mul_nonneg (show (0:Int) ≤ 326 by decide) B.oldU))
  clear B hX
  omega

theorem minor_13 (a b c m X : Int) (B : Base a b c m X) (hX : 0 ≤ X) : 0 ≤ 1762*c + -881*m + -37*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 11453 by decide) B.ordered_bc) (Int.mul_nonneg (show (0:Int) ≤ 7929 by decide) B.volume)) (Int.mul_nonneg (show (0:Int) ≤ 22 by decide) B.hb1)) (Int.mul_nonneg (show (0:Int) ≤ 3 by decide) B.oldU))
  clear B hX
  omega

theorem minor_23 (a b c m X : Int) (B : Base a b c m X) (hX : 0 ≤ X) : 0 ≤ 2643*b + -881*c + -881*m + -37*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 6167 by decide) B.ordered_bc) (Int.mul_nonneg (show (0:Int) ≤ 7929 by decide) B.volume)) (Int.mul_nonneg (show (0:Int) ≤ 22 by decide) B.hb1)) (Int.mul_nonneg (show (0:Int) ≤ 3 by decide) B.oldU))
  clear B hX
  omega

theorem crt_1 (a b c m X : Int) (B : Base a b c m X) (hX : 0 ≤ X) : 0 ≤ -1762*c + -4405*m + 1171*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 4405 by decide) B.ordered_bc) (Int.mul_nonneg (show (0:Int) ≤ 7929 by decide) B.volume)) (Int.mul_nonneg (show (0:Int) ≤ 14 by decide) B.hb1)) (Int.mul_nonneg (show (0:Int) ≤ 3 by decide) B.oldU))
  clear B hX
  omega

theorem crt_2 (a b c m X : Int) (B : Base a b c m X) (hX : 0 ≤ X) : 0 ≤ 881*b + -2643*c + -4405*m + 1171*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 2643 by decide) B.ordered_bc) (Int.mul_nonneg (show (0:Int) ≤ 7929 by decide) B.volume)) (Int.mul_nonneg (show (0:Int) ≤ 14 by decide) B.hb1)) (Int.mul_nonneg (show (0:Int) ≤ 3 by decide) B.oldU))
  clear B hX
  omega

theorem vertical (a b c m X : Int) (B : Base a b c m X) (hX : 0 ≤ X) : 0 ≤ 881*a + 881*b + -881*m + -12*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 6167 by decide) B.ordered_bc) (Int.mul_nonneg (show (0:Int) ≤ 6167 by decide) B.volume)) (Int.mul_nonneg (show (0:Int) ≤ 16 by decide) B.hb1)) (Int.mul_nonneg (show (0:Int) ≤ 3 by decide) B.oldU))
  clear B hX
  omega

theorem zero_mu (a b c m X : Int) (B : Base a b c m X) (hX : 0 ≤ X) : 0 ≤ -2643*m + 743*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 266943 by decide) B.nonneg_a) (Int.mul_nonneg (show (0:Int) ≤ 542696 by decide) B.ordered_ab)) (Int.mul_nonneg (show (0:Int) ≤ 271348 by decide) B.ordered_bc)) (Int.mul_nonneg (show (0:Int) ≤ 271348 by decide) B.volume)) (Int.mul_nonneg (show (0:Int) ≤ 207 by decide) B.oldU))
  clear B hX
  omega

theorem zero_resultant (a b c m X : Int) (B : Base a b c m X) (hX : 0 ≤ X) : 0 ≤ -3524*c + -881*m + 743*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 112768 by decide) B.volume) (Int.mul_nonneg (show (0:Int) ≤ 179 by decide) B.hb1)) (Int.mul_nonneg (show (0:Int) ≤ 37 by decide) B.oldU)) (Int.mul_nonneg (show (0:Int) ≤ 17 by decide) B.sqR))
  clear B hX
  omega

theorem theta (a b c m X : Int) (B : Dense a b c m X) (hX : 0 ≤ X) : 0 ≤ 6167*a + -654*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 1762 by decide) B.volume) (Int.mul_nonneg (show (0:Int) ≤ 2 by decide) B.hb1)) (Int.mul_nonneg (show (0:Int) ≤ 2 by decide) B.oldU)) B.oldL2)
  clear B hX
  omega

theorem gcd_cap (a b c m X : Int) (B : Dense a b c m X) (hX : 0 ≤ X) : 0 ≤ -2643*a + -1762*c + -1762*m + 910*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 51098 by decide) B.volume) (Int.mul_nonneg (show (0:Int) ≤ 79 by decide) B.hb1)) (Int.mul_nonneg (show (0:Int) ≤ 2 by decide) B.oldU)) (Int.mul_nonneg (show (0:Int) ≤ 7 by decide) B.sqR))
  clear B hX
  omega

theorem rank_absorbed (a b c m X : Int) (B : Dense a b c m X) (hX : 0 ≤ X) : 0 ≤ -3*a + 1*c + 1*m := by
  have cert := B.denseZ
  clear B hX
  omega

theorem determinant_3D (a b c m X : Int) (B : Dense a b c m X) (hX : 0 ≤ X) : 0 ≤ 3006834772991*a + -798151240145*c + -933009222705*m + -8995528572*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 1316753023111 by decide) B.volume) (Int.mul_nonneg (show (0:Int) ≤ 1494611831 by decide) B.hb1)) (Int.mul_nonneg (show (0:Int) ≤ 1341538071 by decide) B.oldU)) (Int.mul_nonneg (show (0:Int) ≤ 294325643 by decide) B.oldL2))
  clear B hX
  omega

theorem determinant_2D (a b c m X : Int) (B : Dense a b c m X) (hX : 0 ≤ X) : 0 ≤ 6037493*a + -1498581*c + -1905603*m + -28302*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 2716123 by decide) B.volume) (Int.mul_nonneg (show (0:Int) ≤ 3083 by decide) B.hb1)) (Int.mul_nonneg (show (0:Int) ≤ 2621 by decide) B.oldU)) (Int.mul_nonneg (show (0:Int) ≤ 691 by decide) B.oldL2))
  clear B hX
  omega

theorem constant_plane (a b c m X : Int) (B : Dense a b c m X) (hX : 0 ≤ X) : 0 ≤ 851046*a + 166509*b + -672203*c + -1171730*m + 221952*X := by
  have cert := (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg (show (0:Int) ≤ 1102131 by decide) B.volume) (Int.mul_nonneg (show (0:Int) ≤ 1440 by decide) B.hb1)) (Int.mul_nonneg (show (0:Int) ≤ 495 by decide) B.oldU)) (Int.mul_nonneg (show (0:Int) ≤ 244 by decide) B.oldL2))
  clear B hX
  omega

theorem dense_transfer_const (a b c m X : Int) : ((24)*c + (24)*m) = (72)*((24)*a + (24)*b + (24)*c + (72)*m) + (-99)*((24)*b + (24)*m) + (-54)*((4)*a + (-12)*b + (16)*c + (36)*m) + (-56)*((27)*a + (15)*c + (15)*m) := by omega
theorem dense_transfer_eta (a b c m X : Int) : ((-24)*a) = (40)*((24)*a + (24)*b + (24)*c + (72)*m) + (-55)*((24)*b + (24)*m) + (-30)*((4)*a + (-12)*b + (16)*c + (36)*m) + (-32)*((27)*a + (15)*c + (15)*m) := by omega
theorem sparse_transfer_const (a b c m X : Int) : ((114)*c + (114)*m) = (24)*((6)*a + (6)*b + (6)*c + (18)*m) + (-33)*((6)*b + (6)*m) + (-18)*((1)*a + (-3)*b + (4)*c + (9)*m) + (-7)*((18)*a + (-6)*c + (-6)*m) := by omega
theorem sparse_transfer_eta (a b c m X : Int) : ((-114)*a) = (-8)*((6)*a + (6)*b + (6)*c + (18)*m) + (11)*((6)*b + (6)*m) + (6)*((1)*a + (-3)*b + (4)*c + (9)*m) + (-4)*((18)*a + (-6)*c + (-6)*m) := by omega
theorem U1_const (a b c m X : Int) : ((180)*c + (180)*m) = (46)*((6)*a + (6)*b + (6)*c + (18)*m) + (-58)*((6)*b + (6)*m) + (-21)*((12)*a + (4)*m) + (-24)*((1)*a + (-3)*b + (4)*c + (9)*m) := by omega
theorem U1_eta (a b c m X : Int) : ((-180)*a) = (-8)*((6)*a + (6)*b + (6)*c + (18)*m) + (14)*((6)*b + (6)*m) + (-12)*((12)*a + (4)*m) + (12)*((1)*a + (-3)*b + (4)*c + (9)*m) := by omega
theorem U2_const (a b c m X : Int) : ((48)*c + (48)*m) = (16)*((3)*a + (3)*b + (3)*c + (9)*m) + (-20)*((3)*b + (3)*m) + (-6)*((6)*a + (2)*m) + (-4)*((3)*a + (-3)*b + (6)*m) := by omega
theorem U2_eta (a b c m X : Int) : ((-48)*a) = (2)*((3)*b + (3)*m) + (-9)*((6)*a + (2)*m) + (2)*((3)*a + (-3)*b + (6)*m) := by omega
theorem V1_const (a b c m X : Int) : ((30)*c + (30)*m) = (24)*((6)*a + (6)*b + (6)*c + (18)*m) + (-26)*((6)*b + (6)*m) + (-21)*((6)*a + (2)*b + (2)*c + (4)*m) + (-18)*((1)*a + (-3)*b + (4)*c + (9)*m) := by omega
theorem V1_eta (a b c m X : Int) : ((-30)*a) = (8)*((6)*a + (6)*b + (6)*c + (18)*m) + (-7)*((6)*b + (6)*m) + (-12)*((6)*a + (2)*b + (2)*c + (4)*m) + (-6)*((1)*a + (-3)*b + (4)*c + (9)*m) := by omega
theorem V2_const (a b c m X : Int) : ((21)*c + (21)*m) = (9)*((3)*a + (3)*b + (3)*c + (9)*m) + (-10)*((3)*b + (3)*m) + (-6)*((3)*a + (1)*b + (1)*c + (2)*m) + (-3)*((3)*a + (-3)*b + (6)*m) := by omega
theorem V2_eta (a b c m X : Int) : ((-21)*a) = (3)*((3)*a + (3)*b + (3)*c + (9)*m) + (-1)*((3)*b + (3)*m) + (-9)*((3)*a + (1)*b + (1)*c + (2)*m) + (-1)*((3)*a + (-3)*b + (6)*m) := by omega
end C3WingParametric
