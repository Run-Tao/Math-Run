# C3-313: Exact dualization of the (r,k) block to a centered short-product sum

January 1, 2027. A structural transformation for the leading high-dual stationary expansion, not an endpoint bound. It treats the original r,k variables jointly instead of separately smoothing n=rk.

## 1. Setup

Use the high adjacent boxes \(a\asymp A\), \(r\asymp R\), \(k\asymp K\), \(B\ll R\ll L\), \(N=RK\), \(P=N\rho^2\), \(\rho=A/B\). Fix \(u,v\asymp P\), \(S=\sqrt u+\sqrt v\), and \(a\). Let
\[
 H=a S\sqrt N\asymp BP,\qquad C_0=H/N\asymp B\rho^2\gg1.
\]
Let \(W(x,y)\) be a uniformly smooth function with compact support in a fixed positive rectangle. It may depend on \(a,u,v\), with all fixed-order derivatives uniformly bounded. The normalized leading stationary weight from C3-307 satisfies this property in \(x=r/R,y=k/K\) on smooth interior high-frequency dyads and smooth \(k\)-boxes, as follows from its explicit formulas (all scaled derivatives of \(D=1+a^2k\), \(P_r=rD/B^2\), the stationary determinant and \(e(ra/E_*)\) are uniform). No assertion about discontinuously masked r,k sums is made. A smooth nonnegative \(a,k\) upper weight may initially be chosen in the full positive Fejér majorant, if this transform is used there. The linear Fejér factor is incorporated on a smooth dyad inside its positive support.

Define the exact exponential sum
\[
 {\cal S}=\sum_{r,k}W(r/R,k/K)
        e\big(2\sqrt{r(1+a^2 k)}\,S-aS^2\big),\quad e(t)=e^{2\pi i t}.
\]
The substitution \(\kappa=k+a^{-2}\) keeps the finite-\(D\) correction exact.

## 2. One transverse stationary phase and one centered radial Fourier transform

There are uniformly smooth functions \(w_h(\lambda)\) in a fixed compact positive interval such that
\[
 {\cal S}=e(-aS^2-1/8)\frac{N}{\sqrt H}
   \sum_{\substack{h\asymp H/R\\j\asymp H/K}}
      e(j/a^2)\widehat w_h\left(K(j-a^2 S^2/h)\right)
  +O_\epsilon(X^\epsilon H^{-1/2}), \tag{1}
\]
where \(\widehat w_h(\xi)=\int w_h(\lambda)e(-\lambda\xi)\,d\lambda\). Both dual index ranges are positive, the constants enclosing them can be fixed uniformly on the named boxes, and all fixed-order derivatives of the functions \(w_h\) are uniformly bounded.

Proof. Apply Poisson summation in r,k, with dual indices \(h,j\). In the integral put \(r=(R/K)\tau^2\kappa\), \(\kappa=K\lambda\). Then the Jacobian is \(2N\tau\lambda\), and the integral equals
\[
 N e(j/a^2-aS^2)\int_{\lambda>0}\int_{\tau>0} f(\tau,\lambda)
 e\left(H\lambda(2\tau-p\tau^2-q)\right)\,d\tau\,d\lambda,
\]
where \(p=hR/H\), \(q=jK/H\), and
\(f(\tau,\lambda)=2\tau\lambda\,W(\tau^2\lambda,\lambda-a^{-2}/K)\).
The support is a uniformly compact subset of the positive quadrant with smooth derivatives. If either \(p,q\) is outside suitable fixed positive compact ranges, one of the gradients in the original \(r/R,k/K\) coordinates is bounded below by \(c(H+|h|R+|j|K)\) whenever the other index is not dominant; if an index is dominant, use that coordinate instead. Repeated integration by parts gives a summable bound \(O_C(N(H+|h|R+|j|K)^{-C})\). Its total over such modes is \(O_C(H^{2-C})\), since \(H/R,H/K\gg1\). For central modes \(p,q\) both positive and comparable to one.

Complete the square in \(\tau\):
\[
 2\tau-p\tau^2-q=p^{-1}-q-p(\tau-p^{-1})^2,\qquad
 H(p^{-1}-q)=K(a^2S^2/h-j).
\]
For each \(\lambda\) the transverse stationary point \(\tau_*=p^{-1}\) is unique. Extending the smooth amplitude by zero, the ordinary quadratic Fresnel expansion gives
\[
 \int f(\tau,\lambda)e(-H\lambda p(\tau-\tau_*)^2)\,d\tau
 =\frac{e(-1/8)}{\sqrt{2H\lambda p}}
     \sum_{\ell=0}^{2} c_\ell(H\lambda p)^{-\ell}
                  \partial_\tau^{2\ell} f(\tau_*,\lambda)
      +O(H^{-7/2}),
 \quad c_0=1 .
\]
The error is uniform, even if the point falls outside the initial support. For example Fourier inversion of the compact smooth translated amplitude and the one-dimensional Fresnel integral show this directly by the Taylor expansion of its Fourier multiplier in \((H\lambda p)^{-1}\); the sixth Fourier moment is uniformly integrable. The signed Gaussian signature is negative, giving \(e(-1/8)\). The coefficients are smooth in \(\lambda\) with uniform derivatives. Define
\(w_{h,\ell}(\lambda)=c_\ell(2\lambda p)^{-1/2}(\lambda p)^{-\ell}
 \partial_\tau^{2\ell} f(p^{-1},\lambda)\), so \(w_h=w_{h,0}\).
Integrating in \(\lambda\) gives the right side of (1), plus the similarly shaped two higher terms with factors \(H^{-1},H^{-2}\). The summed error from the transverse stationary expansions is at most
\(O((H^2/N)NH^{-7/2})=O(H^{-3/2})\).

It remains to dispose absolutely of the higher terms. Each transform \(\widehat w_{h,\ell}\) decays uniformly to arbitrary fixed order in
\[
 \xi=K(j-a^2S^2/h)=\frac{K}{h}(m-a^2S^2),\qquad m=hj.
\]
Here \(K/h\asymp C_0^{-1}\). In a dyadic width \(2^b C_0\) around \(a^2S^2\) there are \(O(1+2^b C_0)\) possible integers m, and divisor-many h,j per m. Thus the absolute normalized sum of any such rapidly decreasing transform is \(O_\epsilon(X^\epsilon C_0)\). Multiplying by \(NH^{-1/2-\ell}\) shows that the two higher terms cost \(O_\epsilon(X^\epsilon H^{-1/2})\) in total, proving (1).

## 3. Exact centering and remaining short-product estimate

Every \(w_h\) is smoothly supported away from \(\lambda=0\); Fourier inversion therefore gives
\[
 \int_\mathbb R \widehat w_h(\xi)\,d\xi=w_h(0)=0.
\]
Thus the main term in (1) is an exactly centered short-product sum: \(m=hj\) lies up to rapidly decaying tails in a window
\[
 |m-a^2 S^2|\ll C_0\asymp B\rho^2.
\]
At balance \(R\asymp B,\ P\asymp BK,\ h\asymp BK,\ j\asymp B^2,\ m\asymp B^3K\).
The identity
\[
 e(-aS^2)e(j/a^2)=
 e(-m/a)\,e((m-a^2S^2)/a+j/a^2)
\]
retains all phase corrections, suggesting a signed short-product/divisor distribution problem with an oscillation modulo a, rather than an uncentered upper bound on the number of nearby products. The latter would only give \(O_\epsilon(X^\epsilon \sqrt H)\) for (1), far too large.

In the initial high-dual normalization, the necessary further estimate on this smooth leading mean is of order \(X^\epsilon ANP\rho^{1/3}\) before the common factor \(B/(PL)\). Formula (1) turns it (with uniformly bounded smooth amplitude normalizations) into a signed short-product estimate at scale \(X^\epsilon AP\sqrt H\rho^{1/3}\) for the sum over \(a,u,v,h,j\), with explicit weight \(\widehat w_h((K/h)(hj-a^2S^2))\) and phase above. No such estimate is established here. In particular a continuous density main term cancels, but this does not justify replacing actual restricted divisor multiplicities by their mean. The finite-\(D\) shift is exact. This chart is different from Poisson summation in \((a,r)\), and does not remove generic rank-four squareclasses by itself. No new endpoint or global exponent is claimed.

Independent mathematical cross-check: the transverse stationary expansion, finite shift, centered transform, remainder estimates and stated scope passed separate review and coordinating review. The remaining signed estimate is not proved.
