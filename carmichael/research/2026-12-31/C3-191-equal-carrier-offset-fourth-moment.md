# Equal integer carrier-offset sector of the reciprocal fourth moment

This bounds a separated-carrier sector, distinct from a fixed bounded-offset estimate. It uses the averaged perturbed Farey inner fourth moment and elementary frequency-band overlap.

Retain the smooth reciprocal sums and balanced/high dyadic parameter assumptions from the inner Farey theorem. Put X0=A²N and
 D_m(t)=sum_theta b_{m,theta}(t)e(X0 t/(m−theta)),   D(t)=sum_{m~A}D_m(t),
 where theta has reduced denominator d≤K and the coefficients and their fixed t derivatives are O(1/d), smoothly supported on a fixed positive normalized t interval (a smooth cutoff can be inserted). The exact reciprocal remainder is included in the earlier averaged inner-m estimate. For each signed integer offset h define
 P_h(t)=sum_{m,m+h~A} D_{m+h}(t) overline{D_m(t)}.
Then |D|²=sum_h P_h, and the h=e terms in the fourth-moment expansion are the nonnegative sum sum_h |P_h|². We prove the normalized estimate
 sum_h int_{t~1}|P_h(t)|² dt ≪_epsilon X^epsilon A² [1+K⁴/A²+K⁴/(AN)+K⁴/N].
In particular this is the diagonal order at balance A=K³,N=K⁴. It lets h span all integer carrier differences of size O(A), not just bounded offsets.

## Band overlap for fixed h

Insert a smooth compact t cutoff chi equal to one on the integration interval, and supported in a slightly larger fixed positive interval where the amplitudes are smooth. Each term f_{m,h}=chi D_{m+h} overline{D_m} has Fourier frequencies (in normalized t)
 X0[(m+h−theta1)^(-1)−(m−theta2)^(-1)].
They lie in an interval of width O(N) around X0 c_m, where
 c_m=1/(m+h)−1/m=−h/[m(m+h)],
 since subtracting theta changes a reciprocal by O(A^(-2)).

Although the smooth amplitude is not exactly bandlimited, we may project to a fixed larger band of width C N around X0 c_m with negligible L² tail. Indeed the Fourier transform is a sum of translates of Fourier transforms of the smooth compact coefficient products. Each such transform decays like any fixed negative power of distance from its center, with a factor 1/(denom(theta1)denom(theta2)), by repeated integration by parts. The sum of these factors is O(K²), and outside the enlarged band the distance is at least a fixed multiple of N plus the remaining distance beyond the band. Hence the tail L² norm is O_L(K² N^(1/2−L)), and summing all relevant polynomial-height m,h and choosing L large is negligible since N grows by a fixed positive power. This argument does not assume Omega-independent coefficients.

For h≠0 the centers are monotone in m, with
 |d c_m/dm|=|h|(2m+h)/[m²(m+h)²] comparable to |h|/A³
 on the allowed positive dyadic ranges. Thus any normalized Fourier frequency lies in O(1+A/|h|) of the enlarged bands: the ratio of their width N to their central spacing X0 |h|/A³ is A/|h|. Since |h|≪A, this is O(A/|h|). For h=0 use overlap O(A). Pointwise Cauchy on the Fourier side and Plancherel now give
 int |chi P_h|² ≪ (A/max(1,|h|)) sum_m int |chi D_{m+h} overline{D_m}|²
 plus the negligible projection errors (a fixed factor of two in the squared norm absorbs the projected/tail split).

## Inner moment transfer

By the pointwise inequality |D_{m+h}|² |D_m|² ≤ (|D_{m+h}|⁴+|D_m|⁴)/2 and boundedness of chi, the last sum of integrals is bounded by a constant times the total inner fourth moment over the m labels. Writing v=X0 t/m², the exact carrier factor has modulus one and the inner rational-twist sum is the B_m(v) of the averaged perturbed Farey theorem, with the exact smooth remainder retained. Since dv/dt=X0/m²~N, that theorem gives
 sum_m int |D_m(t)|⁴ dt ≪_epsilon X^epsilon A [1+K⁴/A²+K⁴/(AN)+K⁴/N].
Consequently
 int_{t~1}|P_h(t)|² dt ≪_epsilon X^epsilon [A²/max(1,|h|)] [1+K⁴/A²+K⁴/(AN)+K⁴/N].
The harmonic sum over |h|≪A proves the statement.

This estimate uses only the h=e terms of the offset decomposition. The off-diagonal correlations int P_h overline{P_e} for h≠e remain uncontrolled. Dropping or bounding them by the same diagonal sum without justification would be incorrect. Hard endpoint smoothing is still a separate issue.


**Independent audit:** PASS (smooth Fourier tails, normalized frequency width, overlaps, inner fourth transfer and restricted sector). External human review pending.
