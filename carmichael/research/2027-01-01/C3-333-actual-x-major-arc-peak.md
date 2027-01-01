# C3-333: Actual coherent Fourier peaks in the centered x measure

January 1, 2027. A diagnostic for the exact smooth C3-323/C3-327 x-side variance. It disproves a uniform pointwise diagonal bound for these actual smooth measures. It does not disprove the integrated centered variance, and no C3 lower bound follows.

## Setup and assertion

Use the exact notation of the independently reviewed direct three-dimensional x stationary chart: \(A=B\rho\), \(J=K\rho^2\), \(H=BJ\), \(P=RK\rho^2\ge cH\), \(\mathcal L=AKH=B^2K^2\rho^3\), with the named adjacent scales \(0\le\delta\le.1\). The Fourier transforms are
\[
 G_x(t)=\sum_{a,k,h}\alpha(a/A,k/K,h/H)e(t((1+a^2k)/h-a)),
 \qquad G_{0,x}(t)=\int\alpha\, e(tx)\,da\,dk\,dh .
\]
We choose one smooth nonnegative normalized weight \(\alpha\), compactly supported on fixed positive comparable boxes, equal to 1 on a smaller fixed interior box, and with the required positive stationary cutoff \(x/B\asymp1\). The choices below can all be made uniformly for \(0<\rho\le1\). There exist fixed constants \(0<c_1<c_2\ll1\) and \(c_3>0\) such that whenever \(s\) is prime and
\[
 c_1 H\leq t_*=s^2\leq c_2 H,
\]
then for all \(|t-t_*|\leq c_3/B\),
\[
 |G_x(t)-G_{0,x}(t)|\gg B^{3/2}K\rho^2
       = \sqrt{\mathcal L}\sqrt A .                     \tag{1}
\]
There is at least one such prime for sufficiently large H by choosing the constants with \(c_2/c_1>4\) and using Bertrand's postulate on the square roots. All these t belong to a central high dyad (\(H/J=B\to\infty\)) below P.

## Proof using the genuine signed stationary coefficients

Recall the exact high expansion from the reviewed C3-327 chart:
\[
 G_x(t)-G_{0,x}(t)
 =e(1/8)\frac{\mathcal L}{(Bt)^{3/2}}
 \sum_{m,\ell,n} W_t(m,\ell,n)
 e\left(-\frac\ell n f_m(t)+\frac{\ell}{a_0^2}\right)
 +O(\sqrt{\mathcal L}X^{-\eta}),
\]
where \(f_m(t)=(t+m)^2/(4t)\), \(a_0=\ell(t+m)/(2nt)\), \(m\asymp t/\rho\), \(\ell\asymp tB/K\), \(n\asymp t/J\), and the smooth finite correction is retained. Here \(W_t\) is the real nonnegative stationary leading amplitude when the original smooth weight is nonnegative: the determinant factor and Jacobian are positive and the common complex signature is the displayed constant. It is uniformly positive when the stationary point lies in the interior where \(\alpha=1\). Smooth support enlargements can also be chosen nonnegative. Let \(\ell_0\asymp tB/K\), \(Q_0=1+t/H\asymp1\), \(\eta_0\asymp Q_0/(B\rho^2)\). The earlier (5) gives, at fixed m, absolute localization of the already signed \(\ell,n\) sum:
\[
 O_\epsilon(X^\epsilon \ell_0 (1+\eta_0^{-1}\|f_m(t)\|)^{-C})       \tag{2}
\]
for any fixed C.

Choose the weight to contain an interior normalized stationary box about, for example, \(a=1.2A,k=1.2K,h=0.4H\). Then \(x/B\asymp1\) is positive uniformly, since its leading value is \(4.32-1.2\rho>3\). The corresponding major dual scales are
\[
 n\approx10.8\,t/J,\qquad j\approx1.2K,\qquad
 \ell\approx3.6\,tB/K .
\]
Indeed these are the leading stationary equations \(\ell=t a^2/h\), \(n=t a^2 k/h^2\), \(j=f_m(t)/n\approx k\). Choose fixed small relative subintervals about these three displayed values. With finite D correction included, the exact stationary point is a uniformly (o(1)) perturbation of the displayed point, by the critical equations of the reviewed stationary chart. It remains in the interior weight-1 box.

At \(t_*=s^2\), take n and j to be positive squares in their chosen subintervals; each is an integer. Put \(r=\sqrt{nj}\in\mathbb N\), \(m=2 s r-s^2\), so
\[
 f_m(t_*)=r^2=nj,qquad \frac{m}{t_*}=2r/s-1\asymp1/\rho
]
with the strict positive-margin support (in the displayed center \(r/s\approx3.6/\rho\)). The number of such pairs \((n,j)\), hence distinct \((m,n)\), is
\[
 \gg \sqrt{t_*/J}\sqrt K=\sqrt{t_*}/\rho .
\]
For each such pair there are \(\gg\ell_0\) integer \(\ell\) in the chosen interior interval, with \(W_t\gg1\) for \(t=t_*\) and for \(|t-t_*|\le c_3/B\), because all normalized perturbations are tiny.

More generally for every m with \(f_m(t_*)=M\in\mathbb Z\) and for every n dividing M on stationary support, the leading phase \(-\ell M/n\) is integral. Uniformly there, \(\ell/a_0^2\asymp t_*/H\); choose fixed \(c_2\) sufficiently small so this finite correction stays in a short positive-phase arc. Also \(|f_m(t)-M|\ll c_3/(B\rho^2)\) by the derivative bound \(O(\rho^{-2})\), and \(\ell/n\ll B\rho^2\); choosing fixed \(c_3\) sufficiently small ensures the additional phase stays in the same short arc. Thus all terms with an exactly integral f_m at t_* and dividing n have nonnegative aligned real part after removing \(e(1/8)\). The selected interior terms supply real part \(\gg\ell_0\sqrt{t_*}/\rho\).

The terms with such an M but n not dividing M are negligible. In the proof of (2), smooth Poisson in \(\ell\) localizes to products \(n j\) near \(f_m(t)\) on the scale \(\eta_0\ll1\). For nondivisor n, every integer product differs from M by at least 1, and hence from \(f_m(t)\) by at least 1/2 for large X. The same divisor argument as in (2) makes their total for all central m arbitrarily small relative to the main lower bound.

It remains to bound all m with nonintegral \(f_m(t_*)\). For each write
\[
 z_m=4s^2\|f_m(t_*)\|\in\{1,\dots,2s^2\}.
\]
If \(1\le z<s\), the equation \((m+s^2)^2\equiv\pm z\pmod{4s^2}\) has O(1) roots modulo \(4s^2\). This is because the residue is a unit at the prime s, giving at most two roots modulo \(s^2\) by elementary lifting, and at most four roots modulo 4. In the central m interval of length \(O(t_*/\rho)\) each root class occurs \(O(1/\rho)\) times. On the short t interval, \(\|f_m(t)\|\) differs from \(\|f_m(t_*)\|\) by \(O(\eta_0)\), so their localization factors (2) differ at most by a fixed multiplicative constant. Consequently the total absolute contribution of nonintegral m is bounded by
\[
 \ll_\epsilon X^\epsilon\ell_0\left[
 \rho^{-1}\sum_{1\le z<s}(1+z/(4\eta_0t_*))^{-C}
 + (t_*/\rho)(1+s/(4\eta_0t_*))^{-C}\right].
\]
The sum costs \(O(1+\eta_0t_*)=O(K)\) and the tail is negligible for sufficiently large fixed C: indeed \(s/(\eta_0t_*)\asymp \rho\sqrt{B/K}\) is a fixed positive power of X on all adjacent boxes. Thus the full nonintegral contribution is \(O_\epsilon(X^\epsilon\ell_0K/\rho)\), which is power-smaller than \(\ell_0\sqrt{t_*}/\rho\) on these boxes. Choose a fixed small epsilon accordingly.

The lower bound for the aligned real part now survives all other terms and the reviewed negligible stationary remainder. Multiplying by the common amplitude gives
\[
 \gg \frac{\mathcal L}{(Bt_*)^{3/2}}\ell_0\sqrt{t_*}/\rho
 \asymp \frac{\mathcal L}{\sqrt B K\rho}
 =B^{3/2}K\rho^2,
\]
as claimed.

## Scope

This proves that actual smooth x Fourier transforms have coherent major-arc peaks, not merely that arbitrary per-mode phases could be artificially aligned. In particular a uniform pointwise bound \(|G_x(t)-G_{0,x}(t)|\ll_\epsilon X^\epsilon\sqrt{\mathcal L}\rho^{-1/6}\) cannot establish the required integrated diagonal-scale variance: (1) exceeds it by a fixed power.

However the width of one exhibited peak is only \(O(B^{-1})\). Even summing a lower bound of this size over all possible prime-square t centers in the chosen interval gives no violation of the desired integrated variance (there are at most \(O(\sqrt H)\) such centers, and each exhibited squared-mass lower bound has scale \(\mathcal L\rho\)). No upper bound on all other peaks is asserted. Genuine integrated covariance, which can accommodate sparse major-arc spikes, remains the relevant problem.

Independent mathematical cross-check: independent geometry and coordinating review verified the actual stationary support, alignment and nonintegral leakage bound. It is a pointwise obstruction, not a counterexample to integrated variance.
