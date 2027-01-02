# General lower-set profile barrier for transposed pointwise surface cost

January 2, 2027. A structural limitation of the newly reviewed transposed fixed-(b,c) integral determinant fibre cap, not a lower bound on actual Carmichael incidence. The original profile with slope one and triangular width gives the genuine upper bound Z^(335/109) at the cap. Here we show that the *nonpersistent surface-cost architecture itself* cannot reach the required Z^1 pointwise neighbour cap merely by changing to arbitrary contiguous-row monomial profiles and optimizing horizontal width. No fraction tuning and no impossibility assertion outside this precise model.

At cap (Z-log units), α=13, J_R=37, D_0=64. Take a monomial profile with each row m having h=0,...,H_m, normalized scale n and nonzero cubic leading factorial weights. Assume the usual consecutive slices in the other direction needed for monic step-factorial operations and arithmetic grouping. Let S_x,S_R be the leading degree sums (integrals of h,m in the scaled profile). The x-factorial exponent is S_x. The R-factorial exponent B_R is at most S_R, since its monomial contribution is m−initial_m≤m. The arithmetic divisor exponent B_A obtained by grouping along h−m and using QR=D y+E is at most the sum/integral of min(h,m), since the group's initial m is nonnegative and at least m−h. These are upper bounds for the exact allowed operations, with any disjoint-prime-support factorial loss lower order as in PR14. This applies to any such contiguous-row profile, not just one trapezoid slope.

The usual surface exponent ratio (leading-log model) is
  R_s=max(0,E_int/F), E_int=u S_x+37 S_R−64 B_A, F=S_x+B_R.
The nonpersistent per-row box cost is 13−u+2 R_s. The direct pointwise target would need this at most 1 (and then the persistent factors still need to fit). We prove the stronger universal cost lower bound κ=103/64≈1.609 for this architecture, independent of the persistent curve estimates.

If u<13−κ this follows from 13−u alone. Otherwise let u_0=13−κ, δ=(u−u_0)/2≥0. As B_R≤S_R and B_A≤∫min(h,m),
  E_int−δ F ≥ (u−δ) S_x+(37−δ)S_R−64∫min(h,m).
Put a_*=u−δ=(u+u_0)/2 and b_*=37−δ. On each horizontal row with vertical parameter t=m/n and width H=h_max/n, the last profile expression is the integral
  I(t,H)=∫_0^H [a_* x+b_* t−64 min(x,t)] dx.
For t=0 this is nonnegative. If 0≤H≤t, its expression b_*tH−(64−a_*)H²/2 is nonnegative because b_*−(64−a_*)/2>0 throughout u_0≤u≤13 (e.g. ≥11.5−κ). If H≥t, it is exactly
  I(t,H)=(a_*/2)H²+(b_*−64)tH+32t².
The minimum over H∈R is nonnegative whenever 64 a_*≥(64−b_*)². Substitution is equivalent to
  128 (u+13−κ) ≥ (u+41+κ)².                         (1)
At u=u_0=13−κ the two sides are respectively 3328−256κ and 54²=2916, equal for κ=103/64. Their difference increases over u_0≤u≤13 because derivative 128−2(u+41+κ)>0. Thus (1) holds uniformly and every row contributes nonnegatively. In discrete monomial sums the Riemann-sum error is only O(n²) for bounded normalized profiles, hence does not alter the cubic leading coefficients. Degenerate profiles with no cubic factorial budget are not a claim of this leading-profile architecture.

Consequently E_int−δ F≥0 and R_s≥δ. Hence
  13−u+2R_s ≥13−u+(u−u_0)=κ.
This is a genuine profile-independent barrier in the named valuation model: no choice of row-width profile, slope, horizontal width or persistent-curve cap can reach pointwise exponent 1 using only this nonpersistent determinant cost. It is NOT a lower bound for actual full-neighbour occupancy, not a claim about other arithmetic determinant divisors or nonpersistent counting/refinement, and not an endpoint obstruction to true averaged pair estimates. The sharp value for the narrower slope-one family is larger, at least 114−2√3097≈2.70 by optimizing the zero of its linear surface numerator; the present 103/64 bound uses a much looser but profile-general arithmetic inequality.

Possible escape mechanisms include extracting additional arithmetic determinant valuations beyond this group-minimum, counting nonpersistent points by a different aggregate refinement rather than the M0² child-class worst-case, or avoiding a uniform sup-row estimate via the actual signed/positive pair average. The structural transposed fibre gain remains valid and useful, and this barrier explains why merely optimizing its numerical shape is insufficient.


Independent arithmetic audit passed the profile-general bound and architecture scope. No lower bound on actual Carmichael incidence is inferred.
