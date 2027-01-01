# Global base-gap coordinates, sharp self-dual weights, and an all-gap bridge

January 1, 2027. Structural enlargement of the smooth self-dual intermediate determinant band C3-368/C3-372. The weight is separated globally in a base product and a normalized product difference, rather than by many pairs of short boxes. The gap cutoff is separated by an ordinary Fourier integral, and its exact modulation cost is paid in the ordinary fourth moment. Combining with the localized small-gap theorem now gives an all-gap band strictly beyond the previous all-gap cutoff. The generic highest product scale is still unresolved.

Work only with the smooth common determinant t dyads and the exact self-dual stationary chart already independently reviewed. Use \(U\asymp tBH\), \(1\lesssim U\lesssim B\), \(N=UK\), \(P'=N\rho^2\), \(P\asymp C_0H\), \(H=BK\rho^2\), \(y=N/A\), \(G=|a-a'|\), \(e=G/A\), and \(L=Ne\). As in the earlier all-gap/mixed proofs, the main high-product range has \(N G/A\gg1\); small product/gap and equal-label terms were already controlled. All actual factor labels are retained.

## 1. Refined smooth derivative budget for the self-dual weights

The self-dual intermediate weights satisfy the earlier anisotropic derivative hypotheses with
\[
 \boxed{D=\rho^{-1},\qquad\text{short-factor derivative scale }1,} \tag{1}
\]
rather than \(D_0=C_0/\rho\) and factor derivative scale \(C_0\). This statement concerns the intermediate determinant transform, not arbitrary generic original x covariance weights.

To check it, the original smooth t selection is a fixed normalized bump in \(t/t_0\), \(t_0=U/(BH)\), and the smoothing multiplier \(W(thh'/P)\) has bounded normalized derivatives: its argument is of size \(U/(B C_0)\lesssim1\). The normalized \(a,h,k\) cutoff coordinates after the successive stationary transformations are exactly the bounded smooth ratios verified in the self-dual weight-transfer proof. Reciprocal t Jacobians, normalized Hessians and their inverses involve only those same compact positive coordinates; their derivatives are independent of \(C_0\). The initial correction terms and remainders have already been discarded at the proved scales, so only the leading weights need be considered.

The only oscillatory factor included in the final weight is the exact finite action correction. On the physical radical support it has size \(O(U/B)\lesssim1\); its fixed normalized derivatives cost at most \(\rho^{-j}\) in the \(a,g\) and product-coordinate variables, and \(O_j(1)\) per genuine short-factor derivative at fixed product. These are precisely the bounds proved in the earlier companion: the homogeneous radical difference is independent of the short factor at fixed product, and every such derivative of its normalized finite error is \(O_j(1/(AKG))\ll\rho\). The quotient for the x critical point therefore absorbs the inverse-\(\rho\) factor each time a denominator-derivative block contains a short-factor derivative. Other derivatives cost at most one \(\rho^{-1}\) each. The correction has no independent \(C_0\) large parameter: the exact finite radical errors are from \(n\asymp U\), not the full original carrier scale. Thus (1) follows. The double-Poisson angular Gaussian derivative proof retains this smaller budget since its parameter \(\Lambda\asymp NG\gg D^2\); the subsequent radial linearization has bounded normalized derivatives in the coordinates below. Outside factors \(1/C_0\) and \(P\) are retained exactly in the normalization and are not derivative costs.

In particular the earlier all-gap lower-product bound may be used with \(D\) in place of \(D_0\), and we may always use the previously proved (possibly weaker) all-gap lower cutoff
\[
 y\lesssim y_{\rm low}=K^{1/2}\rho^{1/3}.
\]
For the high range above it, \(y\gg D X^\zeta\) by a fixed power, for sufficiently small fixed \(\zeta>0\). All modulation and quotient assumptions used below are made only in that high range.

## 2. Global base/difference coordinates

The exact signed double-Poisson radial chart of C3-337/C3-339 has the positive ordered differences
\[
 N_1-N_2\asymp L,\qquad N_3-N_4=p\asymp L,
 \qquad N_i\asymp N.
\]
Instead of dividing the four products into short blocks, take independent normalized variables
\[
 \nu_1=N_2/N,\quad \eta_1=(N_1-N_2)/L,\qquad
 \nu_2=N_4/N,\quad \eta_2=(N_3-N_4)/L,\qquad
 \tau,\ k_1/K,\ k_2/K.                                  \tag{2}
\]
All lie in fixed compact comparable intervals on the central physical support. Their smooth cutoffs can be enlarged by fixed factors with the positive gap sizes retained. The base-coordinate derivatives are at FIXED difference, not arbitrary independent long-scale product derivatives.

For example
\[
 \frac{\sqrt{N_1}-\sqrt{N_2}}{e\sqrt N}
 =\frac{\eta_1}{\sqrt{\nu_1+e\eta_1}+\sqrt{\nu_1}} .
\]
This smooth positive expression and the analogous ordinary difference have bounded fixed derivatives in (2) uniformly in \(e\). The homogeneous part of \((R_2-R_1)/(G\sqrt N)\) is a signed sum of
\((g/G)\sqrt{\nu_1}\) and \((a/A)(\sqrt{\nu_1+e\eta_1}-\sqrt{\nu_1})/e\). Its normalized derivatives in a,g and (2) are bounded. The homogeneous numerator of the exact critical x quotient involves \(aa'(\sqrt{N_2}-\sqrt{N_1})\), with the same scale after division by \(AG\sqrt N\). Their finite terms and mixed factorization derivatives have the bounds of §1; the normalized quotient denominator has size \(\asymp\rho\) on the physical support, as before. Smooth cutoffs in that nonvanishing denominator therefore cost \(D^j\) in the other variables and O(1) per short-factor derivative. The same is true of the final stationary curvature and the exact finite correction. No independent global full-product-coordinate derivative has been invoked.

Write \(\mathcal U=(\sqrt{N_1}-\sqrt{N_2})^2\), so
\(\mathcal U\asymp Ne^2,\ \Lambda=\mathcal U A^2/G\asymp NG\).
The angular center \(z_*=(p-\mathcal U)A/(2\Lambda)\) is smooth with bounded normalized derivatives in (2), since \(p=Ne\eta_2\). The exact radial linearization factor of C3-339 is
\[
 \sigma=\frac{G}{4\mathcal U A\sqrt N}
 (\sqrt{N_3}+\sqrt{N_4}+\sqrt{\mathcal U})
 (p-\mathcal U+2\sqrt{\mathcal U N_4}).
\]
Its two brackets have respective scales \(\sqrt N,Ne\), and all fixed normalized derivatives in (2) preserve the scales; thus \(\sigma\asymp1\) with uniform derivatives. The change \(\tau=\sigma s\), made in the exact radial integral, gives the linear phase
\[
 e\left(A\sqrt N\,\tau
 (\sqrt{N_3}-\sqrt{N_4}-\sqrt{N_1}+\sqrt{N_2})\right).  \tag{3}
\]
The Gaussian shell proof in the angular variable, with the above shifted center and phase scale derivatives, preserves (1) in these seven normalized coordinates. Thus the global coefficient in (2) is smooth compactly supported and obeys \(D^j\) per total order of the first five derivatives, and bounded derivatives in the last two coordinates at fixed products. It is not claimed smooth in four independent full-scale \(N_i/N\) coordinates.

## 3. Global Fourier separation without a block-degree loss

Choose fixed one-variable cutoffs equal to one on the compact support of (2), and extend the normalized coefficient smoothly periodically in an enlarged fixed box. Fourier expansion, Parseval and Cauchy--Schwarz give an absolute coefficient sum
\[
 O_\epsilon(X^\epsilon D^{5/2}).
\]
The first five frequency indices can be restricted to \(D X^\zeta\) and the last two to \(X^\zeta\), for arbitrarily small fixed \(\zeta\), by enough integrations by parts; remote tails are power-small against the polynomially many labels and scales. The extra one-variable cutoffs remain in the summands.

For each mode and each pair, the base cutoff is already separate (in \(N_2/N\) or \(N_4/N\)). The gap cutoff is removed EXACTLY by the ordinary Fourier integral
\[
 \chi((N_1-N_2)/L)=
   \int_{\mathbb R}\widehat\chi(s)
       e(s(N_1-N_2)/L)\,ds ,
\]
and similarly for the ordinary pair. The L1 norms of these fixed Schwartz transforms are O(1), independently of e. The integrals can be truncated at \(|s|\le X^\zeta\) with arbitrarily small absolute tails. Insert also fixed compact individual cutoffs in \(N_1/N,N_3/N\), equal to one on the original compact support; this does not change the pre-expansion expression and keeps the separated sums in comparable positive N ranges.

The mode phase in gap and base coordinates, including the integral variable, now separates:
\[
 e\left(\mu_\nu N_2/N+(\mu_\eta+s)(N_1-N_2)/L\right)
 =e\left(\frac{\mu_\eta+s}{e}\frac{N_1}{N}\right)
  e\left(\left(\mu_\nu-\frac{\mu_\eta+s}{e}\right)\frac{N_2}{N}\right).
\]
Thus all root factors are globally separated. The modulation in an ordinary root factor \(e(m N_i/N)\) is a real number satisfying \(|m|\ll D X^\zeta/e\).
An actual product coefficient still comes only from its actual factorization labels, short-factor modulations, and bounded smooth cutoff values, so its absolute size is subpower by the divisor bound. This global separation incurs no count of local block pairs and no neighbor factor. The modulation increase is explicitly retained in the ordinary moment bound, rather than silently dropped.

Use the previously proved ordinary fourth-moment estimate of C3-339,
\[
 \int |F_{\mathrm{ordinary},m}|^4
 \ll_\epsilon X^\epsilon N^2[1+(1+|m|) A/N].
\]
That proof works for real m: its Poisson shift is \(\theta=m/N\), and the exact stationary action is quadratic in τ times \(1/(u-\theta)\); the only bound on the modulation is its magnitude. Here
\(|\theta|\ll D X^\zeta/(eN)\le D X^\zeta/y=o(1)\), so all hypotheses are met. Moving the shifted reciprocals to ordinary ones widens their Robert--Sargos tolerance by \(1+|m|\) as in that reviewed proof. Thus the ordinary factor is \(O_\epsilon(X^\epsilon N^2[1+D/(e y)])\), after absorbing arbitrarily small powers. The actual product factors retain the ordinary positive upper bound \(O_\epsilon(X^\epsilon N^2(1+y))\) from the same note, not a diagonal-sized assumption. Use mixed Hölder on (3), sum the separated Fourier coefficients and integrate the two absolute Schwartz gap-transform weights. The common amplitude and target are exactly those in C3-339 divided by P, as proved for the self-dual chart. The normalized ratio of this global signed estimate is consequently
\[
 \mathcal R_{\rm large}\ll_\epsilon X^\epsilon
   \rho^{-19/6}(P'/P)\sqrt{(1+y)(1+D/(ey))}
 \ll_\epsilon X^\epsilon
   (y/y_*)^{3/2}\sqrt{1+D/(ey)},                         \tag{4}
\]
where the new far-product threshold is
\[
          y_*=K^{2/3}\rho^{13/9}C_0^{2/3}.
\]
Here \(P'/P\asymp\rho y/(C_0K)\), \(D=\rho^{-1}\),
and \(y_*^{3/2}=C_0K\rho^{13/6}\).
For \(y\lesssim y_*\) the estimate (4) is within target whenever
\[
                   e\gtrsim D y^2/y_*^3.                 \tag{5}
\]
This is a genuine large-G estimate all the way down to the indicated gap, not a restatement of the far \(G\asymp A\) theorem. It uses global base-gap coordinates to remove the former normalized-derivative obstruction and pays exactly the resulting ordinary modulation cost.

## 4. Small gaps with the refined weight budget

Use the independently reviewed localized phase-compatible subbox proof of C3-372 §§1--7, with the derivative and factorization budget (1). We give explicitly the slight changes in its margins to allow the new, larger \(y_*\).

The block-summed local spacing bounds and the phase-compatible degree counting are unchanged. In their ordinary moment use \(W=D X^\zeta\). For \(y\) above the earlier all-gap cutoff and \(y\lesssim y_*\), all those estimates apply: in particular \(y\gg W\), \(y\le K^{2/3}\ll\sqrt A\).

For extra small gaps \(e\le A^{-1/4}\), the equal block width \(e\) suffices. If \(e\le A^{-1/3}\) and \(Ne^2<W\), the direct root monotone-count bound on both sides is diagonal because \(Ne^3\le W^{3/2}/\sqrt N\ll1\), \(Ne/A\le\sqrt{yW/A}\ll1\). If instead \(Ne^2\ge W\), the reversed ordinary local monotone count is diagonal and the actual product bound costs at most \(1+y\), exactly as in the earlier proof. For \(A^{-1/3}\le e\le A^{-1/4}\), the local curvature estimates give \(Q_p\ll\sqrt y\) and \(Q_o\ll1+\sqrt{W/(ye)}\). Indeed \(y e\le\sqrt y\), \(A\sqrt y\,e^4\le\sqrt y\), and the ordinary derivative term
\(A\sqrt{y/W}\,e^{9/2}\le1\) because \(y\le W A^{1/4}\).
Also \(\sqrt{W A^{1/3}}\ll X^\epsilon y\) now holds throughout the high-product range: at its lower end \(y\gtrsim K^{1/2}\rho^{1/3}\),
\[
 W A^{1/3}/y^2 \ll X^\zeta A^{1/3}\rho^{-5/3}/K
                     = X^\zeta
\]
on the adjacent exponents. Thus the equal-block mixed loss is at most \(X^\epsilon\sqrt y\) for all these extra small gaps. This verification avoids importing the earlier skew checks with the old, smaller \(y_*\).

For \(e\ge A^{-1/4}\), choose the asymmetric widths
\(b_p=A^{-1/4}\), \(b_o=\min(e,z_o)\), \(z_o=(W/N)^{1/5}\).
We still have \(y\ll W A^{1/4}\) by a fixed power:
at \(y_*\) the ratio is bounded by
\(K^{2/3}A^{-1/4}\rho^{20/9}\), with negative T exponent.
The verified phase-compatible subbox proof therefore gives, when \(e\ge z_o\), the loss \(e A^{3/10}W^{1/5}y^{1/20}\).
If \(e<z_o\), its identical bridge estimate gives
\(A^{1/10}W^{2/5}y^{-3/20}\ll\sqrt y\),
using \(A^{2/13}W^{8/13}\ll y\). That last comparison is even easier
with the refined \(W=\rho^{-1}X^\zeta\): the previous proof used
\(W\lesssim\rho^{-4/3}X^\zeta\) and already had a uniform strict
margin at the lower cutoff. All compatible-box derivative and degree
arguments are unchanged because (1) only reduces their derivative
norms.

Thus in the remaining small-gap case \(e\ge z_o\) the ratio is
\[
 \mathcal R_{\rm small}\ll_\epsilon X^\epsilon
     \frac{e A^{3/10}D^{1/5} y^{21/20}}{y_*^{3/2}} .
\]
(The arbitrarily small power from \(W^{1/5}\) is absorbed.)
It fits the target whenever
\[
                   e\lesssim
      y_*^{3/2} A^{-3/10}D^{-1/5} y^{-21/20}.              \tag{6}
\]
The smaller special cases just discussed already fit for every \(y\lesssim y_*\), independently of (6). This is a bound at the actual product scale y, not only at the upper endpoint.

## 5. All-gap bridge and verified quantitative improvement

The two inequalities (5) and (6) cover the entire gap interval,
after choosing appropriate fixed constants, if
\[
 D y^2/y_*^3
    \lesssim y_*^{3/2} A^{-3/10}D^{-1/5} y^{-21/20}.
\]
Together with \(y\lesssim y_*\), this is
\[
 \boxed{\quad y\lesssim \min(y_*,y_b),\qquad
 y_b=y_*^{90/61} A^{-6/61}D^{-24/61}
      =A^{-6/61}K^{60/61}\rho^{154/61}C_0^{60/61}.\quad}  \tag{7}
\]
A sufficiently small fixed constant in the y cutoff makes the two
intervals overlap despite fixed constants in their individual bounds.
The finite choice of which bound is used is on a smooth gap dyad
scale, not a pointwise discontinuous filter of the transformed labels.
Logarithmically many gap and t dyads cost subpowers.
The already reviewed d=0, nonstationary and remainder estimates
continue to apply.

Equivalently the new all-gap intermediate determinant band is
\[
 \boxed{\
 U=tBH\lesssim
 \min\left(B K^{-1/3}\rho^{22/9}C_0^{2/3},
           A^{55/61}K^{-1/61}\rho^{154/61}C_0^{60/61}\right).
 }\tag{8}
\]
At balance \(U\lesssim T^{8/3}\), since the bridge cutoff there is
\(T^{164/61}\), slightly larger. A uniform bound on all the adjacent
outer dyads is obtained by taking \(C_0\gtrsim1\):
\[
 U\lesssim
 \min\left(T^{8/3-26\delta/9},
           T^{164/61-631\delta/183}\right).
\]
Both exponents strictly exceed the previous all-gap \(5/2-2\delta\)
for all \(0\le\delta\le1/10\): the first difference is
\(1/6-8\delta/9>0\); the second is
\(23/122-265\delta/183>0\).
This controls all gap dyads on the stated improved intermediate
product range, not just another smaller or farther G sector.

The original high determinant scale \(U\asymp B\) is not covered.
The global coordinate method removes the earlier derivative and
block-multiplicity obstruction, but its product fourth-moment dense
term remains. No full centered variance or global C3 endpoint is
asserted. All weights and factorization choices are those of the
actual signed self-dual smooth t chart.

Independent mathematical arithmetic cross-check passed the refined derivative scale, global base/difference Fourier separation and real modulation, small-gap estimates, and the all-gap overlap inequalities. Internal AI review, not human peer review.
