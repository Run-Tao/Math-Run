"""Exact rational/integer audit of the explicit m=2^4096 sufficient constants.

This does not enumerate a frequency witness or verify actual Dirichlet zeros.
The manuscript proves existence by Hoeffding and a finite union bound.
"""
from fractions import Fraction as F
from pathlib import Path
import json
m=2**4096
M=m**5
N=m**7
log_m_lower=F(4096,2)  # log(2)>=1/2 by integral definition.
# Pair-separation union bound and grid failure.
pair_failure=F(1,m)
grid_failure=4*F(N+1,m**16)
assert grid_failure<=F(8,m**9)
assert pair_failure+grid_failure<1
# Derivative net variation <=4*pi/m<16/m<1;
# the unit allowance from 8 sqrt(m log m) to 9 sqrt(m log m).
assert F(16,m)<1
assert m*log_m_lower>=1
# Mean geometric-series contribution <=1/(2m^3), absorbed in 10 sqrt.
assert F(1,4*m**6)<m*log_m_lower
# Positive-y early-time bound <40/sqrt(log m)<1.
assert 40**2<log_m_lower
# Negative-y bound <160/sqrt(m)<1.
assert 160**2<m
# L=log(4m)<=m/2 for m>=16 (by initial check ln64<6<8 and monotonicity).
assert m>=16 and 6<8
# Inter-cluster distance 2*pi*t*(m^2-1)>3*(m^2-1)>=m^2.
assert 3*(m*m-1)>m*m
# d>L(1-1/m) >= log_m_lower/2 and exceeds the HB low-d thresholds.
d_lower=log_m_lower*(1-F(1,m))
assert d_lower>F(277,100)>F(69,50)
assert d_lower>1024
uniform_R_upper=2/d_lower+F(4,m)
assert uniform_R_upper<F(1,8)
# Rational bound on the exponent in mass slack: L <= (4096+2), ln2<1.
mass_slack_exponent_upper=F(4098,m)
assert mass_slack_exponent_upper<F(1,1000)
# Hence e^(L/m) < 1/(1-L/m) < 1000/999; the asymptotic proof improves to 1 for increasing m.
assert 1/(1-mass_slack_exponent_upper)<F(1000,999)
data={
    "status":"PASS: exact integer/rational sufficient-constant audit",
    "explicit_m":"2^4096",
    "sample_range_M":"m^5",
    "grid_denominator_N":"m^7",
    "proof_union_failure_upper":"1/m+8/m^9<1",
    "log_m_lower":"2048",
    "early_positive_y_bound_squared_upper":"1600/2048<1",
    "early_negative_y_bound_squared_upper":"25600/m<1",
    "d_lower_simplified":"1024",
    "uniform_R_bound_simplified":"1/512+4/m<1/8",
    "weighted_mass_upper_simplified":"1000/999",
    "no_explicit_frequency_enumeration":True,
    "no_Lean_compile":True,
    "no_actual_L_zeros":True
}
print(json.dumps(data,indent=2))
Path(__file__).with_name('constant_checks.json').write_text(json.dumps(data,indent=2)+'\n')
