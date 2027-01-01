# Low and intermediate Fourier energy for product-radical differences

January 1, 2027. Restricted unconditional progress on the new product-radical y-side of the far quadratic reciprocal-carrier chart. It handles low and intermediate Fourier frequencies of the smooth centered product measure, with actual integer products. High frequencies still require a centered short-divisor fourth moment.

## 1. Setup

Let \(M=nb,\ M'=n'b'\), with \(n,n'\asymp Y/K\), \(b,b'\asymp K\), all positive integers. Assume \(Y\gtrsim A\) on the high-dyad sector of the far quadratic chart; in particular \(Y\gg K^2\) and \(Y\gg K^{3/2}\) by fixed powers on the named adjacent scales. Smooth compact weights in these four normalized coordinates have fixed-order derivative bounds. The support lies on a fixed far region, say \(M'>M\) with \(\sqrt{M'}-\sqrt M\asymp\sqrt Y\), as in the far covariance transformation. Set \(y=(\sqrt M-\sqrt{M'})^2\asymp Y\).

The discrete product-radical measure and its continuous reference are defined by summing, respectively integrating, the same smooth weight over \((n,b,n',b')\) and pushing forward by y. Denote their Fourier transforms by \(G_y(t)\) and \(G_{0,y}(t)\). The continuous density is smooth at scale Y: for example, at fixed b,n',b' solve for n, using \(\partial y/\partial n\asymp K\) with fixed nonzero sign on the far support. Every fixed derivative in scaled y/Y is bounded in L1 by the mass \(O(Y^2)\) times a finite smooth-weight norm. In particular well above \(1/Y\) its Fourier contribution is rapidly small.

We prove that for \(T_1\le\sqrt A\),
\[
 \frac1A\int_{|t|\le T_1}|G_y(t)-G_{0,y}(t)|^2\,dt
       \ll_\epsilon X^\epsilon \frac{Y^2}{A}(1+T_1)^2 .       \tag{1}
\]
At exact balance this establishes the desired diagonal order for this low/intermediate Fourier sector of the new far covariance transfer at scale \(1/A\). Constants depend polynomially on a fixed finite normalized smooth derivative norm. For positive \(\delta\), any extra desired \(\rho\)-margin must be accounted for separately.

## 2. The very low-frequency gap

For completeness, the centered measure is rapidly small at \(|t|\le c/K\) for a sufficiently small fixed \(c>0\). In the four-variable Poisson formula the zero mode is the continuous reference. The other modes have separated gradients: derivatives of \(y\) in n,n' have magnitude comparable to K and fixed nonzero signs on the far support, while b,b' derivatives have magnitude comparable to \(Y/K\), and all normalized derivatives of \(y/Y\) are bounded.

If \(|t|\le c_1 K/Y\) with small fixed \(c_1\), all four unscaled derivatives of \(t y\) are smaller than \(1/4\), because \(K^2\ll Y\). Every nonzero integer dual mode has a normalized coordinate derivative bounded below by a fixed fraction of its corresponding nonzero normalized dual frequency. If \(c_1 K/Y\le|t|\le c/K\), n or n' nonzero dual modes are separated in that coordinate; when the corresponding dual index is zero the normalized derivative there has magnitude comparable to \(|t|Y\gtrsim K\). In either case, if some normalized dual frequency dominates \(|t|Y\) by a sufficiently large fixed factor, use that coordinate instead. Thus a normalized gradient is at least a constant times the maximum of \(|t|Y\) and the normalized dual magnitudes. Higher derivatives are bounded by the same scale. Repeated integration by parts and summation of polynomially many dyadic shells are arbitrarily power-small: the minimal normalized large scale is a fixed positive power of X (\(K\) or \(Y/K\)). The thresholds overlap without a gap since \(K^2\ll Y\). Negative t are treated by conjugating complex weights. This proves the low-frequency assertion.

## 3. Fresnel transfer from product-root fourth moments

Consider a dyad \(c/K\lesssim T\), \(t\asymp T>0\). Smoothly partition the far product support into fixed product subboxes of the two pairs (n,b) and (n',b'), still satisfying a fixed separation margin. Fourier expansion in the normalized coordinates then expresses each weight as an absolutely summable combination of product weights. As usual, the coefficients decay faster than any fixed power, and each separated factor has fixed derivative norms with polynomial dependence on the Fourier mode. It suffices to handle one factor pair.

Let \(F(\xi)=\sum_{n,b}w(n/(Y/K),b/K)e(\xi\sqrt{nb})\) and \(F'(\xi)\) be the corresponding second factor (using a conjugated weight if needed). The exact Fresnel identity for real S,
\[
 e(tS^2)= e(1/8)(2t)^{-1/2}
      \int_{\mathbb R}e\bigl(-\xi^2/(4t)+\xi S\bigr)\,d\xi,
\]
in the usual oscillatory sense, can be applied with \(S=\sqrt{nb}-\sqrt{n'b'}\). On each product subbox \(S/\sqrt Y\) has fixed sign and magnitude bounded above and away from zero. Insert a fixed smooth frequency cutoff to the corresponding signed \(\xi\asymp T\sqrt Y\), equal to one near all critical \(\xi=2tS\). Its complement is arbitrarily power-small: scale by \(T\sqrt Y\), giving phase parameter \(TY\), and integrate by parts away from the critical point (the unbounded Gaussian tails are justified by regularization). Since \(TY\gtrsim Y/K\) is a power of X, summing over \(O(Y^2)\) product pairs preserves negligible errors. Consequently the relevant Fourier sum is
\[
 G_y(t)=e(1/8)(2t)^{-1/2}
 \int\chi(\xi/(T\sqrt Y))
       F(\xi)\overline{F'(\xi)}\,e(-\xi^2/(4t))\,d\xi
      +\text{negligible}.
\]
Here replacing the second weight by its conjugate gives the displayed convention. On this band the reference \(G_{0,y}\) is negligible by the smooth density estimates in §1.

Change \(t\) to \(1/t\) and \(\xi\) to \(\xi^2/4\) on its fixed sign support; Plancherel after extending the first integral domain to the real line bounds
\[
 \int_{t\asymp T}|G_y(t)-G_{0,y}(t)|^2dt
 \ll \frac1{\sqrt Y}\int_{|\xi|\asymp T\sqrt Y}
                      |F(\xi)|^2|F'(\xi)|^2\,d\xi
       +\text{negligible}.                              \tag{2}
\]
Indeed the change in t replaces the squared prefactor and measure by a factor O(T), and the change in \(\xi\) contributes the density factor \(O((T\sqrt Y)^{-1})\) inside the Plancherel bound. Use Cauchy on the right of (2). A bound for fourth moments of each one-factor root sum suffices.

## 4. Exact centered short-product representation of the root sum

It suffices to take \(\xi>0\), conjugating the weights otherwise, with \(\xi\asymp T\sqrt Y\). Apply Poisson in n for each fixed b. The exact stationary equation for positive dual j is
\[
 j=\frac{\xi\sqrt b}{2\sqrt n},\qquad
 n_*=\frac{\xi^2 b}{4j^2},\qquad \text{action}=\frac{\xi^2 b}{4j}.
\]
Thus \(j\asymp T K\). The scaled phase parameter is \(TY\), the Hessian in n is negative, and the leading amplitude is
\((Y/K)/\sqrt{TY}=\sqrt{Y/T}/K\).
All normalized derivatives of the resulting smooth weight in \(j/(TK),b/K,\xi/(T\sqrt Y)\) are uniformly bounded because the explicit stationary ratios are comparable to one. For points outside the occupied stationary support extend the smooth weight by zero and use uniform stationary phase; noncentral j are summably nonstationary. The remainder per mode is \(O((Y/K)(TY)^{-3/2})\), hence after \(O(TK)\) possible j and \(O(K)\) choices of b the error is \(O(K/\sqrt{TY})\). These formulas also hold for the smallest dyads \(T\asymp1/K\), with a bounded number or no positive central indices as appropriate.

Put \(x=\xi^2/4\asymp X_0=T^2Y\). Now Poisson in b, where the action is exactly linear. We obtain
\[
 F(\xi)=e(-1/8)\sqrt{Y/T}\,\mathcal D(x)+O(K/\sqrt{TY}),
 \quad
 \mathcal D(x)=\sum_{j\asymp TK}\sum_{m\in\mathbb Z}
       \widehat W_{x,j}\big((K/j)(jm-x)\big),            \tag{3}
\]
where \(W_{x,j}\) is smooth compactly supported in the positive normalized b-coordinate. Its normalized x and j derivatives are uniform. The displayed product labels \(j m\) are exact and the window width is \(j/K\asymp T\). The kernel has exact zero integral in product displacement, since \(W_{x,j}(0)=0\). No full-divisor replacement has been made; m runs over all integers by exact Poisson.

For a pointwise bound sum rapidly decaying kernels in (3) by integer product \(L=jm\), using divisor-many representations of each nonzero L. The zero product and remote signs contribute negligibly because \(x\asymp X_0\), \(x/T\asymp TY\gg1\); the j choice count is polynomial. This gives
\[
 |\mathcal D(x)|\ll_\epsilon X^\epsilon(1+T).           \tag{4}
\]

For its actual mean square, invert the same linear Poisson identity:
\[
 \mathcal D(x)=\frac1K\sum_{j,b} W_{x,j}(b/K)e(x b/j).
\]
The distinct reduced rational frequencies \(b/j\) are separated by
\(\gg(TK)^{-2}\) (with a harmless fixed lower scale when \(TK\asymp1\)).
Their exact pair multiplicity energy is \(O_\epsilon(X^\epsilon TK^2)\):
group by reduced \(b/j=p/q\) and by dyadic integer multiplier g;
\(O(TK^2/g^2)\) reduced pairs each have \(O(g)\) representatives on the fixed comparable intervals. There are \(O(\log X)\) such dyads.

A continuous large-sieve bound for these distinct rational frequencies on any interval of length \(O(X_0)\) has constant
\(O(X_0+(TK)^2)\ll X_0\) since \(Y\gg K^2\). For clarity it follows by bounding the interval integral by a Gaussian on the X_0 scale, whose Fourier kernel has bounded Schur row sum over \((TK)^{-2}\)-separated frequencies because \(X_0/(TK)^2=Y/K^2\gg1\). Summing collisions costs the preceding multiplicity energy bound. The x-dependent coefficient smoothly varies on scale X_0; write it as an endpoint value plus an integral of its derivative against the sum with x beyond the integration point, and apply Minkowski and the same large-sieve bound on subintervals. The derivative integral costs only a bounded finite smooth norm. Hence
\[
 \int_{x\asymp X_0}|\mathcal D(x)|^2\,dx
      \ll_\epsilon X^\epsilon X_0 T .                  \tag{5}
\]
Combining (4),(5) gives the unconditional but not diagonal fourth bound
\[
 \int_{x\asymp X_0}|\mathcal D(x)|^4\,dx
 \ll_\epsilon X^\epsilon X_0T(1+T)^2.
\]
Since \(d\xi\asymp dx/(T\sqrt Y)\), (3) gives
\[
 \int_{\xi\asymp T\sqrt Y}|F(\xi)|^4\,d\xi
 \ll_\epsilon X^\epsilon Y^{5/2}(1+T)^2.                \tag{6}
\]
The stationary error contributes at most \(O(K^4/(T Y^{3/2}))\), negligible here for \(T\gtrsim1/K\) and \(Y\gg K^{3/2}\).

## 5. Partial energy and the missing high-frequency short-divisor fourth moment

Equations (2),(6) prove
\(\int_{t\asymp T}|G_y-G_{0,y}|^2 \ll_\epsilon X^\epsilon Y^2(1+T)^2\).
Summing dyads up to \(T_1\le\sqrt A\), together with the low gap, proves (1). All signed product weights in the root sum were retained, and the only absolute step after the Poisson transforms was the elementary divisor-window pointwise bound (4).

For the complementary Fourier range \(T\gtrsim\sqrt A\), reaching the desired full diagonal scale at balance would follow, for example, from the strictly stronger centered short-product fourth moment
\[
 \int_{x\asymp X_0}|\mathcal D(x)|^4\,dx
      \ll_\epsilon X^\epsilon X_0 T^2,\qquad X_0=T^2Y,\quad T\ge1.  \tag{7}
\]
Indeed this improves (6) to \(O_\epsilon(X^\epsilon TY^{5/2})\), yielding \(O_\epsilon(X^\epsilon T Y^2)\) per dyad and \(O_\epsilon(X^\epsilon A Y^2)\) after summation up to A. The kernel in (3) is already centered exactly, with genuine restricted product factors \(j\asymp TK\) and \(m\asymp TY/K\). At balance on the top dyad \(T=A,Y\asymp AK\), the product scale is \(X_0\asymp A^3K\), and the short window length \(T=A\asymp X_0^{3/10}\). The classical full-divisor short-interval fourth bounds of Ivić (arXiv:0707.1756, stated range \(U\ge X^{3/8}\)) and the Tanigawa–Zhai asymptotic theorem (arXiv:0805.1525, Theorem 1 range \(U\gg X^{3/7}\)) do not supply (7), even before the additional restricted-factor weights here. They are cited only for comparison, not imported as hypotheses or claimed to be optimal current thresholds.

Thus (7) is a precise remaining high-frequency short-divisor fourth moment problem; the unconditional low/intermediate variance obtained here does not close it. No generic far-m covariance, whole centered variance or global upper exponent follows.

Independent mathematical cross-checks: two reviewers verified the low-frequency gap, Fresnel and stationary-phase normalization, completion, rational large sieve, and divisor-window bound. Scope restricted to the low/intermediate range; high weighted fourth moment remains open.
