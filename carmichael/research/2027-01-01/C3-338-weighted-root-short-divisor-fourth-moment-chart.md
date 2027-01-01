# C3-338: Weighted square-root sum and centered short rectangular divisor moments

January 1, 2027. An auxiliary stationary chart for the high-frequency divisor-weighted square-root moment relevant to possible far-label x covariance routes. The second moment below is unconditional. The required fourth moment and the full covariance transfer are left open.

## 1. Two Poisson transforms with the actual integer factors

Use positive adjacent scales \(R\asymp B\) up to the high dyad factors, \(K\ll R\), \(N=RK\), \(A\asymp T^{3-\delta}\). Write \(\Xi=A\sqrt N\), \(X_*=A^2N\). Let \(W(r/R,k/K)\) be smooth compactly supported on a fixed positive product box, with bounded fixed-order normalized derivatives. Consider
\[
S(\xi)=\sum_{r,k}W(r/R,k/K)e(\xi\sqrt{rk}),\qquad \xi\asymp\Xi>0.
\]
Only positive r,k occur. The actual r,k divisor weights are retained.

Poisson in k yields integrals with phase \(\xi\sqrt{r u}-j u\). The stationary modes are positive \(j\asymp AR\), the unique critical point \(u_0=\xi^2r/(4j^2)\), the action \(\xi^2r/(4j)\), signature factor \(e(-1/8)\). In normalized coordinate \(u/K\) the phase parameter is \(AN\) and the normalized Hessian has magnitude uniformly comparable to 1 on critical support. Smooth stationary phase, extending the compact weight smoothly by zero, gives
\[
S(\xi)=e(-1/8)\sqrt{K/(AR)}
 \sum_{j\asymp AR}\sum_{r\asymp R}
 W_1(r/R,j/(AR),\xi/\Xi)e(\xi^2r/(4j))
 +O(\sqrt{R/(AK)}).
\]
Indeed the per-(r,j) error is \(O(K(AN)^{-3/2})\), summed over \(O(AR^2)\) modes. Outside fixed enlarged stationary ranges, repeated normalized integration by parts is rapidly summable. The weight \(W_1\) includes the smooth critical amplitude, with bounded normalized derivatives, compact support in its first two coordinates. Smooth dependence in the third parameter holds on the dyad.

Put \(x=\xi^2/4\asymp X_*\). Poisson summation in r is linear and exact, giving
\[
S(\xi)=e(-1/8)\sqrt{N/A}\,\mathcal T(x)+O(\sqrt{R/(AK)}),
\qquad
\mathcal T(x)=\sum_{j,q}\widehat W_1((R/j)(qj-x),j/(AR),2\sqrt x/\Xi).
\]
The hat is Fourier transform in the first variable only. Here \(j\asymp AR\), and \(q\asymp AK\) may be imposed by a smooth fixed enlarged cutoff with rapidly negligible error, since the hat is uniformly Schwartz in its first argument. The residual \(qj-x\) is localized on scale A. For each fixed second and third parameter
\[
\int_{\mathbb R}\widehat W_1(v,\cdot,\cdot)\,dv=W_1(0,\cdot,\cdot)=0,
\]
because the original r-support stays away from zero. This is a signed centered rectangular product sum, not a positive divisor count.

## 2. Unconditional second moment by a rational Fourier comb

Write \(Q=AK\). Freeze the normalized j-parameter and the scale \(R/j\) in the rapidly localized j-sum at \(j_*=x/q\). The displacement is \(j-j_*=O(A/q)=O(1/K)\) on effective support. More explicitly, with \(v=(R/j_*)q(j-j_*)\asymp K(j-j_*)\), the pointwise difference of frozen and unfrozen kernels is
\[
\ll_J\frac{|v|+v^2}{AN}(1+|v|)^{-J}\qquad(j\asymp AR).
\]
This follows by the mean-value theorem and uniform Schwartz derivative bounds. Noncomparable j contribute arbitrarily small tails. The sum of this bound over integer j is \(O((AN)^{-1})\) for each \(x,q\), because the v-spacing is \(\asymp K\gg1\). Summing \(O(Q)\) q-values gives \(O(1/R)\). Smooth cutoff extensions justify including all integer j in the frozen sum.

Poisson in j for the frozen Schwartz function gives a sum of the form
\[
\mathcal T(x)=\sum_{q\asymp Q}\sum_{|\ell|\asymp K}
 c_{q,\ell}(x)e(\ell x/q)+O(1/R),
\]
where the sign of ell can be reversed depending on Fourier convention. Coefficients have size \(O(1/K)\) and derivatives of order d in x bounded by \(O_d(K^{-1}X_*^{-d})\). The coefficient is exactly a smooth multiple of \(W_1(-\ell j_*/(Rq),j_*/(AR),2\sqrt x/\Xi)\) times \(j_*/(Rq)\); support forces \(|\ell|\asymp K\), in particular excludes zero frequency.

Group the nonzero frequencies \(\ell/q\) into reduced signed fractions p/d. Then \(d\ll Q,\ d\gg A,\ |p|\ll d/A\). For fixed p/d their multiplicity is \(O(Q/d)\), so the grouped coefficient and normalized derivatives are \(O(A/d)\). The squared sum of these uniform bounds is
\[
\ll\sum_{cA\le d\le CQ}(1+d/A)(A/d)^2\ll A\log(2Q).
\]
Distinct reduced fractions have spacing \(\gg Q^{-2}\). Smooth parameter dependence of the coefficients can be separated by a Fourier series on a fixed enlarged normalized x-interval: coefficients decay at every fixed polynomial rate, with the same bound \(A/d\) times the decay factor. Apply continuous large sieve to each term (a common x-frequency shift causes no change in the integral of its modulus), and sum by the L² triangle inequality. This yields
\[
\int_{x\asymp X_*}|\mathcal T(x)|^2dx\ll_\epsilon X^\epsilon(X_*+Q^2)A\ll_\epsilon X^\epsilon X_*A
\]
using \(X_*/Q^2=R/K\gg1\). The \(O(1/R)\) freezing error is negligible. This does not prove a fourth moment: frequencies of pair sums can be much denser than the individual reduced rational frequencies.

## 3. Exact fourth-moment target and limitation

The diagonal weighted square-root fourth moment
\[
\int_{\xi\asymp\Xi}|S(\xi)|^4d\xi\ll_\epsilon X^\epsilon\Xi N^2
\]
is, for this fixed smooth weight and chart, equivalent up to the negligible stated stationary error to
\[
\int_{x\asymp X_*}|\mathcal T(x)|^4dx\ll_\epsilon X^\epsilon X_* A^2.
\]
Indeed \(dx\asymp\Xi\,d\xi\) and the amplitude is \(\sqrt{N/A}\); either direction follows by the L⁴ triangle inequality. The error \(\sqrt{R/(AK)}\) is far below \(\sqrt N\). Replacing the signed kernel with its absolute value is not a legitimate substitute: it would permit mean size \(\asymp A\) rather than square-root scale.

At balance \(A=B,R\asymp B,K=B^{1/3}\), one has \(X_*\asymp B^{10/3}\), and short product width \(A=X_*^{3/10}\). This is reminiscent of Jutila's conjectural fourth moment for the full divisor error increment. The classical theorem of Ivić recorded in Tanigawa–Zhai, arXiv:0805.1525 [https://arxiv.org/abs/0805.1525], introduction, gives the analogous full-divisor upper bound for width at least \(X_*^{3/8}\), not the present width. That full-divisor theorem also does not automatically cover the present smooth weighted rectangular divisor sum even in its established range. No implication between the two different divisor sums is claimed.

The fourth moment for these signed rectangular weights remains unproved. No deduction of a global x variance or C3 exponent from this chart alone is asserted. Independent mathematical cross-check: the auxiliary transform, second moment, exact fourth-frequency energy, and limitations were independently reviewed and verified by the coordinating reviewer. The needed near-unequal fourth moment and covariance transfer are not proved.


## 4. Exact additive fourth diagonal of the rational comb

There is also an unconditional diagonal-scale bound for ALL exact fourth-frequency equalities in the comb of §2, including unequal reduced fractions whose pair sums coincide. This bound does not require short divisor discrepancy.

For any list of reduced signed nonzero fractions \(p/d\) with \(cA\le d\le CQ\) and \(|p|\le C d/A\), assign nonnegative weight at most \(C A/d\) to each distinct fraction. (In our comb this bounds the absolute grouped smooth coefficient and all its normalized derivatives.) Then the weighted exact additive energy is
\[
\sum_{\alpha_1+\alpha_2=\alpha_3+\alpha_4}\prod_{i=1}^4 w_{\alpha_i}\ll_\epsilon X^\epsilon A^2.
\]

Proof. Write \(R_\beta=\sum_{\alpha+\alpha'=\beta}w_\alpha w_{\alpha'}\). The mass at \(\beta=0\) is at most the squared coefficient sum from §2, which is \(O(A\log(2Q))\); its square fits. Other \(\beta=P_\beta/D\) are reduced nonzero and satisfy \(|\beta|\ll1/A\), hence \(D\gg A\).

Decompose a denominator pair \(d_1,d_2\) into dyads \(d_i\asymp L_i\), \(g=(d_1,d_2)\asymp G\), and write \(d_1=g a_0,d_2=g b_0\), \((a_0,b_0)=1\). For reduced numerators \(p_1,p_2\), the numerator \(p_1b_0+p_2a_0\) is coprime to \(a_0b_0\); cancellation in the sum can only come from g. Specifically
\[
D=g a_0b_0/j_0,\qquad j_0=(g,p_1b_0+p_2a_0)\mid g.
\]
Further dyadically fix \(j_0\asymp J_0\le C G\). Then
\[
D\asymp D_0:=L_1L_2/(GJ_0).
\]
For a fixed nonzero \(\beta\), both \(a_0,b_0\) divide D, so their choices are divisor-many. Fix them and put \(t=D/(a_0b_0)\). We have \(g=t j_0\), so \(g\asymp G,j_0\asymp J_0\) allows \(O(J_0)\) choices. The equation for the two numerators is
\[
p_1b_0+p_2a_0=P_\beta j_0.
\]
Its solutions, if any, vary in progression step \((a_0,-b_0)\). Since \(|p_i|\ll d_i/A\), there are \(O(1+G/A)\) choices. Including the product of weights, the representation mass on the fixed dyadic sector thus obeys
\[
R_\beta^{(L_1,L_2,G,J_0)}\ll_\epsilon
 X^\epsilon \frac{A^2 J_0}{L_1L_2}(1+G/A).
\]
Also the total mass of this sector over all \(\beta\) is \(O(L_1L_2/G)\): there are at most this many denominator pairs with gcd in the given dyad, by summing over g; for any fixed denominator pair the total numerator-pair weight is \(O(1)\), since each \(d_i\gg A\). If \(G\le A\), multiplying total mass by the pointwise maximum gives squared mass \(O_\epsilon(X^\epsilon A^2 J_0/G)\ll_\epsilon X^\epsilon A^2\).

If \(G>A\), use instead that the number of possible nonzero \(\beta\) in this dyad is \(O(D_0^2/A)\), since \(D\asymp D_0\gg A\) and numerator magnitude \(\ll D/A\). Multiplying this by the square of the pointwise representation bound gives
\[
\ll_\epsilon X^\epsilon \frac{A^3}{G^2}(1+G/A)^2\ll_\epsilon X^\epsilon A^2.
\]
Minkowski's inequality for the \(\ell^2\) representation mass over the logarithmically many dyadic choices proves the exact energy assertion.

In particular, integrating the full fourth-power expansion of the comb, the selected terms with \(\alpha_1+\alpha_2=\alpha_3+\alpha_4\) have absolute total contribution \(O_\epsilon(X^\epsilon X_* A^2)\) on the x dyad. This includes the exact-pattern overlaps with all other masks if retained in this same expansion. The assertion uses absolute coefficient bounds, so their smooth x dependence is harmless here.

The remaining near unequal pair sums are not covered. For example, typical reduced pair-sum denominators can be of size \(Q^2\), with mutual rational spacing as small as \(Q^{-4}\ll X_*^{-1}\). The exact-energy bound cannot be extrapolated to near coincidences on this larger resolution. A signed cancellation theorem or an accurate centered density estimate is still required. Independent mathematical cross-check: the auxiliary transform, second moment, exact fourth-frequency energy, and limitations were independently reviewed and verified by the coordinating reviewer. The needed near-unequal fourth moment and covariance transfer are not proved.
