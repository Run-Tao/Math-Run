import Std
namespace C3SameAEnergy
set_option linter.unusedVariables false
/-! Coefficient identities only; no conditional analytic estimate or full theorem proved. -/
theorem dense_const (a b c m : Int) : ((24)*a + (48)*c + (24)*m) = (135)*((24)*a + (24)*b + (24)*c + (72)*m) + (-186)*((24)*b + (24)*m) + (-102)*((4)*a + (-12)*b + (16)*c + (36)*m) + (-104)*((27)*a + (15)*c + (15)*m) := by omega
theorem dense_kappa (a b c m : Int) : ((-24)*a + (24)*m) = (9)*((24)*a + (24)*b + (24)*c + (72)*m) + (-12)*((24)*b + (24)*m) + (-6)*((4)*a + (-12)*b + (16)*c + (36)*m) + (-8)*((27)*a + (15)*c + (15)*m) := by omega
theorem sparse_const (a b c m : Int) : ((114)*a + (228)*c + (114)*m) = (69)*((6)*a + (6)*b + (6)*c + (18)*m) + (-102)*((6)*b + (6)*m) + (-66)*((1)*a + (-3)*b + (4)*c + (9)*m) + (-13)*((18)*a + (-6)*c + (-6)*m) := by omega
theorem sparse_kappa (a b c m : Int) : ((-114)*a + (114)*m) = (-21)*((6)*a + (6)*b + (6)*c + (18)*m) + (36)*((6)*b + (6)*m) + (30)*((1)*a + (-3)*b + (4)*c + (9)*m) + (-1)*((18)*a + (-6)*c + (-6)*m) := by omega
theorem Uone_const (a b c m : Int) : ((180)*a + (360)*c + (180)*m) = (124)*((6)*a + (6)*b + (6)*c + (18)*m) + (-172)*((6)*b + (6)*m) + (-39)*((12)*a + (4)*m) + (-96)*((1)*a + (-3)*b + (4)*c + (9)*m) := by omega
theorem Uone_kappa (a b c m : Int) : ((-180)*a + (180)*m) = (-32)*((6)*a + (6)*b + (6)*c + (18)*m) + (56)*((6)*b + (6)*m) + (-3)*((12)*a + (4)*m) + (48)*((1)*a + (-3)*b + (4)*c + (9)*m) := by omega
theorem Utwo_const (a b c m : Int) : ((12)*a + (24)*c + (12)*m) = (8)*((3)*a + (3)*b + (3)*c + (9)*m) + (-12)*((3)*b + (3)*m) + (-4)*((3)*a + (-3)*b + (6)*m) := by omega
theorem Utwo_kappa (a b c m : Int) : ((-12)*a + (12)*m) = (2)*((3)*b + (3)*m) + (-3)*((6)*a + (2)*m) + (2)*((3)*a + (-3)*b + (6)*m) := by omega
theorem Vone_const (a b c m : Int) : ((30)*a + (60)*c + (30)*m) = (51)*((6)*a + (6)*b + (6)*c + (18)*m) + (-59)*((6)*b + (6)*m) + (-39)*((6)*a + (2)*b + (2)*c + (4)*m) + (-42)*((1)*a + (-3)*b + (4)*c + (9)*m) := by omega
theorem Vone_kappa (a b c m : Int) : ((-30)*a + (30)*m) = (-3)*((6)*a + (6)*b + (6)*c + (18)*m) + (7)*((6)*b + (6)*m) + (-3)*((6)*a + (2)*b + (2)*c + (4)*m) + (6)*((1)*a + (-3)*b + (4)*c + (9)*m) := by omega
theorem Vtwo_const (a b c m : Int) : ((21)*a + (42)*c + (21)*m) = (14)*((3)*a + (3)*b + (3)*c + (9)*m) + (-21)*((3)*b + (3)*m) + (-7)*((3)*a + (-3)*b + (6)*m) := by omega
theorem Vtwo_kappa (a b c m : Int) : ((-21)*a + (21)*m) = (4)*((3)*a + (3)*b + (3)*c + (9)*m) + (1)*((3)*b + (3)*m) + (-12)*((3)*a + (1)*b + (1)*c + (2)*m) + (1)*((3)*a + (-3)*b + (6)*m) := by omega
end C3SameAEnergy

