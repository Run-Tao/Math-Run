import Std
namespace C3RecenteredCertificate
/-! Exact integer cross products of rational finite certificates. Analytic counting not formalized. -/
set_option maxHeartbeats 2000000

-- 102245/140608 < 36/49
theorem central_ratio : (102245 : Int) * 49 < 36 * 140608 := by decide

-- 143/120+119/150000=59623/50000
theorem perturbed_arch : (21464280 : Int) * 50000 = 59623 * 18000000 := by decide

-- (59623/50000)^2*(1125/2197)<36/49
theorem perturbed_ratio : (3999264895125 : Int) * 49 < 36 * 5492500000000 := by decide

-- 41/4+3/10000+12/7+1/200<479/40
theorem nonpersistent : (670296800 : Int) * 40 < 479 * 56000000 := by decide

-- 41/4+3/10000+6/7+417/500<479/40
theorem persistent : (1671802000 : Int) * 40 < 479 * 140000000 := by decide

-- (15/4)*(3+3/10000)/(2*(15/4)+2*(3+3/10000))<417/500
theorem quartic_weight : (18001800000 : Int) * 500 < 417 * 21600960000 := by decide

-- (18-4/10000)/4>15/4
theorem denom_spacing : (15 : Int) * 40000 < 179996 * 4 := by decide

-- (3*(27/4+3/10000)-16)/9<417/500
theorem cubic_height : (170036 : Int) * 500 < 417 * 360000 := by decide

-- (4*(27/4+3/10000)-19)/16<417/500
theorem quartic_height : (320048 : Int) * 500 < 417 * 640000 := by decide

-- 302/881<12/35-1/1000000000
theorem threshold_range : (302 : Int) * 35000000000 < 11999999965 * 881 := by decide

-- 35*300/1000000000<1/10000
theorem neighborhood : (10500 : Int) * 10000 < 1 * 1000000000 := by decide

-- (479/40)/35<12/35-1/1000000000
theorem local_beats_target : (479 : Int) * 35000000000 < 11999999965 * 1400 := by decide

-- 12/35-1/1000000000<12/35
theorem strict_improvement : (11999999965 : Int) * 35 < 12 * 35000000000 := by decide

-- 1/3<12/35-1/1000000000
theorem endpoint_open : (1 : Int) * 35000000000 < 11999999965 * 3 := by decide

-- 41/4+12/7=335/28
theorem central_nonpersistent : (335 : Int) * 28 = 335 * 28 := by decide

-- 41/4+6/7+5/6=1003/84
theorem central_persistent : (2006 : Int) * 84 = 1003 * 168 := by decide

end C3RecenteredCertificate
