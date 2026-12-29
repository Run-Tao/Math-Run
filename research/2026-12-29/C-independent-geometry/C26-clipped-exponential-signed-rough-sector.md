# C26. A strictly signed clipped-exponential local test, with no finite-rank assumption

**Status.** A deterministic parity-separating *aggregate divisor statistic on an explicitly marked rough sector*, together with an unconditional single-marker BV cancellation on the larger unselected population. Not an estimate of its sign on the selected population. This upgrades C24's quartic-vs-odd classification to an all-orders sign identity with a uniform gap throughout the sector.

Use physical exponent units \(L=\log N\). Fix \(0<\gamma<\tau,\ 0<\kappa<\gamma\). Suppose a squarefree \(P=r q h\) has distinct given prime factors \(r,q>N^\tau\), all prime factors of \(h>1\) exceed \(N^\gamma\), and
\[
 \gamma<T=\log_N h\le\tau+\gamma-\kappa.
\]
Consequently \(k=\omega(h)\le k_0=\lfloor(\tau+\gamma-\kappa)/\gamma\rfloor\), and every proper divisor of h has logarithmic exponent \(\le\tau-\kappa\). This is not a preselected rank or count of markers of h. Choose fixed K such that \(k_0e^{-K\kappa}\le1/2\) and \(K\tau\ge4\). Define
\[
 g(y)=e^{-K\tau}\{e^{K\min(y,\tau)}-1-K\min(y,\tau)\},\qquad
 W(P)=\sum_{\substack{d\mid P\\d\le N^\tau}}\mu(d)\big[g(\log_N d)-g(\tau)\big].
\]
The summand vanishes above the fixed level \(\tau\). The subtraction of the linear tangent in g makes **\(g'(0)=0\)**, important for the arithmetic calibration.

**Claim.** There is a constant \(c=c(\tau,\gamma,\kappa,K)>0\) such that
\[
 \mu(P) W(P)\ge c
\]
on this entire sector (no ambiguity/zero even at fine odd ranks). A coarse explicit bound may be extremely small; no uniform gap as \(\kappa\downarrow0\) is claimed.

*Proof.* The only visible divisors of P divide h. Since h>1, \(\sum_{d\mid h}\mu(d)=0\). Thus \(W(P)=\sum_{d\mid h}\mu(d)g(\log_N d)\), in which the clipped tail is present through a constant Euler cancellation. If \(k=1\) this is \(-g(T)\le-g(\gamma)<0\). If \(k\ge2\), the constant and affine terms cancel in the full **unclipped** polynomial in the exponent, while the exponential term factors exactly. With coordinates \(x_i=\log_N p_i\) of h and \(\mu(P)=\mu(h)=(-1)^k\), this gives at \(T\le\tau\)
\[
  \mu(P)W(P)=e^{K(T-\tau)}\prod_i(1-e^{-Kx_i})
       \ge e^{K(\gamma-\tau)}(1-e^{-K\gamma})^{k_0}.
\]
If \(T>\tau\), the only altered term in the exponential and affine parts is the top divisor. Hence exactly
\[
 \mu(P)W(P)=1-e^{K(T-\tau)}\big[1-\prod_i(1-e^{-Kx_i})\big]
                 + e^{-K\tau}K(T-\tau) \ge 1-k_0 e^{-K\kappa}\ge1/2 .
\]
The inequality used \(1-\prod(1-z_i)\le\sum z_i\) for \(0\le z_i\le1\). Taking the minimum of the three displayed lower bounds proves the claim.

**Concrete and extended C24 ranges.** With \(\gamma=.037,\tau=.225,\kappa=.022,K=120\) this covers the original \(N^{.270}<r\le N^{.272},q>N^{.490}\) sector since \(T<.240\), and gives strict sign even on ranks not distinguished in (2) of C24 when its parenthesis vanishes. More generally for any fixed \(0<\varepsilon<.01\) take \(\tau=.228-\varepsilon/3,\ \kappa=\varepsilon/3\). If \(q>N^{.465+\varepsilon}\), then \(T<.265-\varepsilon<\tau+\gamma-\kappa\). Both marks exceed \(\tau\), and the single-r analytic budget is \( .272+\tau<.5\). This can apply to other prescribed marker bands by the same inequalities. The two prime marks and rough cofactor condition are required; no method for separating signs from an unrestricted integer is asserted.

**Actual aggregate calibration.** As in [C24 §2](C24-fixed-low-tracers-and-BV.md), for \(r\) in the above band, true prime p in a central interval, unit squarefree \(P=N-p\), the **single-r weighted mean** without requiring q, h or polynomial roughness is
\[
 \sum_p(\log p)\mu^2(P)1_{(P,N)=1}\sum_{r\mid P}W(P)=o(NS/L)
\]
with the r-sum restricted to its band. For completeness the exact kernel representation is
\[
 W(P)=\int_0^\tau g''(v)A_v(P)\,dv-g'(\tau^-)A_\tau(P),\qquad
 A_v(P)=F_{vL}(P)/L .
\]
Integrate twice back from \(\tau\); this yields \(g(y)-g(\tau)\) for each \(y\le\tau\) and zero otherwise. C24's proof of ordinary weighted BV for the linear ramp at every \(v\le\tau\) applies because \(b+\tau<.5\); handle \(vL\le(\log L)^4\) by its stated uniform bound. The common leading coefficient is \(\int_0^\tau g''(v)\,dv-g'(\tau^-)=-g'(0)=0\). Bounds depend on the fixed K; no moving limit in K or levels is taken.

**A checkable target (unproved).** Let a selected subfamily of this sector have true positive weight \(U\gg NS/L\). The sector has \(|W|\le 2^{k_0}\sup|g-g(\tau)|+|g(\tau)|=O(1)\). If the conditional W-mean has an upper bound below the strictly positive even-side threshold \(c\), say \(\sum W\,\log p\le(c-\delta)U\), the original odd subfamily has \(\gg\delta U\) weight. The single-marker cancellation does not establish either condition on this specific sector. In particular a rank-four configuration with all factors at exponents \(>.228\) is invisible to any such low-time test as a function of P alone relative to another all-macro configuration; the large-q plus short residual premise cannot be dropped.
