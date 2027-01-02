# C3-334: Signed far-m covariance as a centered common-residual sum

January 1, 2027. Further exact reduction of the direct x-center stationary chart (C3-323 and the audited spectral-gap/near-m covariance note). This retains signed cancellation on separated dual indices rather than counting absolute overlaps. No estimate for the remaining signed residual sum is claimed.

## 1. Setup and exact product localization

Retain the high t dyad \(t\asymp Z\), \(cJ\lesssim Z\lesssim P\), with \(A,B,K,\rho,J,H,P\) as in the direct x chart, \(\mathcal L=AKH\),
\[
 \ell_0=ZB/K,\qquad n_0=Z/J,\qquad r_0=\ell_0/n_0=B\rho^2,
 \qquad Q=1+Z/H\ll \rho^{-1/3}.
\]
Use the audited stationary formula with \(f_m(t)=(t+m)^2/(4t)\), central \(m\asymp Z/\rho\), margin \(m/t\ge1+c_0\). Fix an arbitrary smooth dyadic nonnegative envelope in t, supported at \(t\asymp Z\); it may be included in the subsequent squared integral to majorize a sharp dyad. Its derivatives in t/Z are uniform.

Apply exact one-dimensional Poisson in the \(\ell\) sum of the main expression. For each \(n\asymp n_0\) and integer \(b\), put \(M=bn\). Taking \(s=\ell/\ell_0\), the \(\ell\)-Poisson contribution is
\[
 \ell_0\,\widehat{U}_{t,m,n}\big(\alpha(f_m(t)-M)r_0\big),
 \qquad \alpha=n_0/n,
 \tag{1}
\]
where \(U_{t,m,n}(s)\) is the normalized smooth weight times the exact finite correction \(e(\ell/a_0^2)\) evaluated at \(\ell=\ell_0s\). It is supported in a fixed positive s interval and its normalized derivatives (including in t/Z) are bounded by \(O_C(Q^C)\) for each fixed order. This uses the explicit critical value \(a_0=\ell(t+m)/(2nt)\). The Fourier convention is \(\widehat U(\xi)=\int U(s)e(-\xi s)ds\). The relevant \(M\) are \(M\asymp Z/\rho^2\) and \(b\asymp K>0\); other modes have power-small tails. Formula (1) is exact for the leading stationary expression, not a positive approximation. The common outside factor is \(C(t)=e(1/8)\mathcal L\ell_0/(Bt)^{3/2}\), of magnitude comparable to \(C_Z=\mathcal L\ell_0/(BZ)^{3/2}\).

In the covariance consider the far band \(d=m'-m\asymp Z/\rho>0\) (the other ordering is its conjugate). We may use smooth weights in the band; positivity of the variance envelope is not used in this signed decomposition.

## 2. Shared exact residual and linearization

Fix \(m,m',n,n',M=bn,M'=b'n'\). On overlapping principal supports, \(|f_m(t)-M|,|f_{m'}(t)-M'|\ll Q/r_0\). For rapid tails one may enlarge this near radius to \(\eta_1=X^\epsilon Q/r_0\), with arbitrarily small fixed \(\epsilon>0\); choose the Fourier decay orders large enough that omitted contributions are arbitrarily power-small. Let
\[
 d=m'-m,\quad r=2(M'-M)-d,\quad
 t_0=d(m+m')/(2r).
\]
In such an overlap \(r\asymp d/\rho>0\), \(t_0\asymp Z\), and
\[
 f_{m'}(t_0)-f_m(t_0)=M'-M,\quad
 r_*:=f_m(t_0)-M=f_{m'}(t_0)-M',\quad
 |r_*|\ll\eta_1,\quad |t-t_0|\ll\eta_1\rho^2 .
 \tag{2}
\]
These follow directly from \(f_{m'}(t)-f_m(t)=d/2+d(m+m')/(4t)\) and its derivative of magnitude comparable to \(d/(Z\rho)\). For far d the last width is \(O(X^\epsilon Q/B)\). The shared residual is exact, not merely comparable.

Put
\[
 \theta=r_0r_*,\quad y=B(t-t_0),\quad
 b_m=-\rho^2 f_m'(t_0)>0,\quad b_{m'}=-\rho^2 f_{m'}'(t_0)>0.
\]
The two \(b\)'s are comparable to one, and \(|b_m-b_{m'}|\asymp d\rho/Z\asymp1\) on this far band. Inside (2), the phases of (1) can be replaced by the linearized arguments
\(\alpha(\theta-b_my)\) and \(\alpha'(\theta-b_{m'}y)\), and their amplitude by its value at \(t_0\). The errors, including freezing the normalized dyadic envelope and the common amplitudes, are \(O(X^{2\epsilon} Q^2/(BZ))\) relative to bounded normalized integral envelopes. Indeed \(f_m''(t)=O(1/(Z\rho^2))\), so multiplying the quadratic Taylor error by \(r_0\) gives \(O(B(t-t_0)^2/Z)\), and the normalized amplitude variation is \(O(Q|t-t_0|/Z)\).

Here is an aggregate justification. On fixed m,m' in the far band, the previously proved positive overlap bound at enlarged radius \(C\eta_1\) is \(O(Z\eta_1)\), since \(d\asymp Z/\rho\). For every reconstructed \(t_0\) with residual of size \(O(\eta_1)\), a neighborhood of length \(\asymp \eta_1\rho^2\) lies in an expanded simultaneous near window and an enlarged dyadic t interval. Enlarging the fixed margin for the smooth support is harmless. Distinct M,M' windows are disjoint at each t, since \(\eta_1=o(1)\). The product representations introduce at most divisor losses. Summing over \(O((Z/\rho)^2)\) ordered pairs m,m' bounds their pair-count times this interval length by \(X^\epsilon Z^3\eta_1/\rho^2\). This also bounds all the needed frozen-weight contributions. The rough positive integrated covariance before linearization can therefore exceed the desired scale \(Z\mathcal L Q\) by at most \(X^{O(\epsilon)} Z/\rho\), using the common \(C_Z^2\). Multiplying by the error \(O(X^{2\epsilon}Q^2/(BZ))\) makes the total error power-smaller than \(Z\mathcal L Q\), because \(Q^2/(B\rho)\) is power-small uniformly in the adjacent boxes. Choosing \(\epsilon\) sufficiently small preserves this saving.

The same rapid Fourier tails justify extending the linearized t integral to the whole line. Indeed for fixed moderate \(\theta\), outside \(|y|\ll X^\epsilon Q\) the two linearized arguments grow; and for \(|\theta|\) beyond a sufficiently large multiple of \(X^\epsilon Q\), both arguments cannot simultaneously be small, since \(|b_m-b_{m'}|\asymp1\). The sum over all possible parameter/product tuples is polynomial bounded, so decay orders can be fixed large enough to discard those tails. One may include tuples with \(t_0\) in fixed enlarged positive support, with frozen weights identically zero elsewhere. Equations (1)–(2) also show \(j n\) representations are retained throughout.

## 3. The signed kernel and its exact zero integral

Let \(U=U_{t_0,m,n}\), \(V=U_{t_0,m',n'}\), \(\alpha=n_0/n\), \(\alpha'=n_0/n'\). Omitting only the already bounded errors, the t integral of this far covariance tuple, before its common \(|C(t_0)|^2/B\) scale and smooth dyadic envelope, is the following explicit kernel in the shared scaled residual:
\[
 \begin{aligned}
 \mathcal K(\theta)
 &=\int_{\mathbb R}
       \widehat U(\alpha(\theta-b_m y))\,
       \overline{\widehat V(\alpha'(\theta-b_{m'}y))}\,dy\\
 &=\frac1{\alpha' b_{m'}}
      \int U(s)\,
      \overline{V\left(\frac{\alpha b_m}{\alpha'b_{m'}}s\right)}
       e\left(-\alpha s(1-b_m/b_{m'})\theta\right)\,ds .
 \end{aligned}                                                     \tag{3}
\]
The equality follows by Plancherel or a linear change and Fourier inversion, with factor \(1/(\alpha'b_{m'})\). The support of s lies in a fixed positive interval. Since \(|1-b_m/b_{m'}|\asymp1\), the Fourier transform of \(\mathcal K\) as a function of \(\theta\) has compact support separated from zero. Consequently
\[
 \int_{\mathbb R}\mathcal K(\theta)\,d\theta=0
\]
**exactly**. Its fixed-order derivative and decay norms are polynomial in \(Q\), retaining all finite-D correction phases in U,V. This is the signed cancellation structure of the far covariance; treating (3) solely by its absolute value would throw it away.

## 4. Exact arithmetic form of the remaining common-residual discrepancy

Reduce \(t_0=u/v\) with positive coprime integers u,v. Define the common integer
\[
 j=(u+mv)^2-4uvM=(u+m'v)^2-4uvM',
 \qquad r_*=\frac{j}{4uv}.
\]
Thus the zero-integral kernel (3) is sampled at \(\theta=r_0j/(4uv)\). The exact constraints include
\[
 u\mid (m'^2-m^2),\quad j\equiv u^2\pmod v,\quad
 m^2v^2\equiv j\pmod u,\quad
 M\equiv0\pmod n,\quad M'\equiv0\pmod{n'} .
\]
All congruences come from the shared residual identity and the actual products; no independent random samples replace them.

There is also an exact Fourier representation retaining the product masks. For fixed \(u,v,m,m',n,n'\) with
\(\Delta M=f_{m'}(u/v)-f_m(u/v)\in\mathbb Z\), the allowed first labels M form one progression \(M\equiv M_0\pmod{l}\), \(l=\operatorname{lcm}(n,n')\), if \(\gcd(n,n')\mid\Delta M\); otherwise none. The kernel (3) at the frozen \(t_0\) is independent of the particular M other than through its residual. Summing over this progression is exactly
\[
 \sum_{M\equiv M_0\bmod l}
       \mathcal K(r_0(f_m(t_0)-M))
    =\frac1{r_0 l}\sum_{\ell\in\mathbb Z}
       \widehat{\mathcal K}\left(\frac{\ell}{r_0l}\right)
         e\left(\frac{\ell(f_m(t_0)-M_0)}l\right).
\]
The zero Fourier term vanishes exactly, and the occupied \(\ell\)'s have magnitude comparable to \(r_0l\). The original \(\ell\)-Poisson sum already runs over all \(b,b'\in\mathbb Z\). The positive central product ranges \(M/n,M'/n'\asymp K\) only identify the principal support; values outside it have rapidly negligible tails. Thus the displayed periodization keeps every progression point and introduces no additional \(M\)-dependent smooth or sharp cutoff. This is a possible route to CRT-weighted signed quadratic congruence sums, not a result estimating them.

At balance \(r_0=B\), the generic residual distribution has enough positive mass that counting all the near pairs at \(|j|\lesssim Q uv/r_0\) cannot by itself yield the centered variance. The signed expression (3) keeps its zero mean. The required remaining normalized signed estimate is of order \(X^\epsilon Z^2 Q/\rho^3\) for the sum of these kernels with the actual weights and arithmetic constraints, since multiplying by \(|C_Z|^2/B\) gives \(Z\mathcal L Q\), the target t-dyad variance. Equivalent smooth dyadic weights in \(t_0/Z\) are harmless. No such general signed discrepancy estimate is proved here; earlier small rational denominator and close-m absolute sectors can be separately controlled but do not cover the generic residuals. No larger global theorem follows.

Independent mathematical cross-check: energy and coordinating review verified the aggregate linearization error, exact zero-integral kernel, progression Fourier identity and conditional normalization. No general signed residual estimate is claimed.
