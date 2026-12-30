# Dot-C3-39 — An aggregate reciprocity estimate at the new sparse boundary

30 December 2026. Independently audited elementary/complete-sum estimate. It reaches but does not improve the new \(12/35\) candidate at the sparse boundary.

## 1. The relaxed graph and a positive Fourier majorant

At \(X=T^{35}\), the new boundary has \(A=T^4,\ B=C=T^5,\ M=T^7\); write \(Q=BC=T^{10}\). For coprime \(b\asymp B,c\asymp C\), set \(q=bc,s=b+c\) and count the relaxed congruence
\[
m\equiv-\overline a-\overline s\pmod q,\qquad (a,q)=1,\ a\asymp A,\ m\asymp M.
\]
This includes all actual tuples, but the additional full-equation condition is not imposed. Since \(M<q\) in this box, there is at most one \(m\) per \(a,b,c\). Denote the relaxed count by \(N_{\mathrm w}\).

For \(U\asymp Q/M\) chosen with a sufficiently small absolute constant, a constant multiple of the Fejér kernel divided by \(U\) majorizes the indicator of \(\|(\overline a+\overline s)/q\|\le 2M/Q\). Its Fourier coefficients are \(O(1/U)\), supported on \(|n|\le U\). The zero frequency contributes \(O_\varepsilon(X^\varepsilon AM)\), since \(q\) has divisor-many factorizations. The nonzero frequency sums are
\[
S(n)=\sum_{a,b,c}^{*}e_q\big(n(\bar a+\bar s)\big).
\]
Here \(e_\ell(t)=\exp(2\pi i t/\ell)\), the asterisk indicates the stated unit/coprimality conditions, and inverses belong to the modulus of their term.

By the elementary additive reciprocity of inverses,
\[
e_q(n(\bar a+\bar s))
=e_a(-n\bar q)e_s(n\overline{b^2})\,e(n/(aq)+n/(sq)).
\]
Indeed \(q\equiv-b^2\bmod s\). The last phase can be replaced by \(1\) at cost \(O(n(1+A/C)X^\varepsilon)\) after summing all the terms, and the majorant coefficients make the total correction \(O_\varepsilon(X^\varepsilon U)\). Regroup the remaining terms by \(q\):
\[
S_0(n)=\sum_{q\asymp Q}\alpha_q(n)\sum_{a\asymp A,(a,q)=1}e_a(-n\bar q),\qquad
\alpha_q(n)=\sum_{\substack{bc=q\\b\asymp B,c\asymp C\\(b,c)=1}}e_{b+c}(n\overline{b^2}).
\]
The divisor bound gives \(\sum_q|\alpha_q(n)|^2\ll_\varepsilon X^\varepsilon Q\). No \((a,s)=1\) restriction was required.

## 2. Aggregate squared norm of the a-side sum

Let \(B(q)=\sum_{a\asymp A,(a,q)=1}e_a(-n\bar q)\), with \(0<|n|\le U\). On multiplying out its square, put \(g=(a,a'), a=gu,a'=gv,(u,v)=1,\ \ell=guv\). The phase in \(q\) is \(e_\ell(D\bar q)\) up to the sign convention, where \(D=n(u-v)\); the unit mask is \((q,\ell)=1\). Thus
\[
(\ell,D)\le g(u,n)(v,n).
\]
This also covers the diagonal \(u=v=1,D=0\). Over the complete \(\ell\)-periods the Ramanujan sum contributes at most a constant multiple of \(Q(\ell,D)/\ell\), hence at most \(Q(u,n)(v,n)/(uv)\). Sum over \(g\ll A\) and \(u,v\asymp A/g\); the divisor expansion gives
\(\sum_{u\asymp A/g}(u,n)/u\ll X^\varepsilon\) uniformly. The total full-period contribution is \(O_\varepsilon(X^\varepsilon AQ)\).

Complete the remaining incomplete period with additive Fourier expansion. The classical Kloosterman-Weil bound, valid with the unit mask for composite \(\ell\), gives an incomplete error
\[
\ll_\varepsilon X^\varepsilon\sqrt{\ell(\ell,D)}
\ll_\varepsilon X^\varepsilon A\sqrt{(u,n)(v,n)}.
\]
The logarithmic completion factor is absorbed in \(X^\varepsilon\). The elementary divisor-weight estimate \(\sum_{u\asymp A/g}\sqrt{(u,n)}\ll_\varepsilon X^\varepsilon A/g\) shows the summed incomplete error is \(O_\varepsilon(X^\varepsilon A^3)\). Consequently
\[
\sum_{q\asymp Q}|B(q)|^2\ll_\varepsilon X^\varepsilon(AQ+A^3).
\]
Cauchy--Schwarz, the bound on \(\alpha_q(n)\), and summation of the Fejér coefficients give
\[
\boxed{N_{\mathrm w}\ll_\varepsilon X^\varepsilon
\left(AM+Q\sqrt A+A^{3/2}\sqrt Q+Q/M\right).}
\]
At the new critical box the four terms have exponents \(T^{11},T^{12},T^{11},T^3\). Thus the bound is \(T^{12+\varepsilon}\), not \(T^{12-\delta}\). It is an independently proved alternative to a termwise two-modulus estimate, but the generic Cauchy diagonal \(Q\sqrt A\) exactly reaches the existing bound.

## 3. A precise remaining signed target

The Fourier transform of the unit-mask function \(e_a(-n\bar q)\) is a normalized complete Kloosterman sum. Expanding it in additive frequencies \(r\bmod a\) and using Parseval gives coefficient squared norm \(O(A)\) after summing over \(a\). A sufficient signed dispersion estimate would be
\[
\sum_{1\le n\le U}\sum_{a\asymp A}\sum_{r\bmod a}
\left|\sum_{\substack{b,c\ {\rm in\ boxes}\\(b,c)=1}}
e_{b+c}(n\overline{b^2})\,e_a(rbc)\right|^2
\ll_\varepsilon X^\varepsilon UQ^2 T^{-\delta}
\]
for some \(\delta>0\) (or an appropriately weighted version reflecting the Kloosterman coefficients and nonprimitive frequency factors). If established, Cauchy and the Fejér weights yield a strict power saving at the critical point. This displayed upper bound is an **unproved sufficient target**, not a consequence of the ordinary additive large sieve. It may instead be necessary to exploit the additional full condition \(a\mid(m+h)\), or the coherent common-center phase, in another way.

**Status:** reciprocity, the finite Fourier majorant, Ramanujan main terms, composite-modulus completion and divisor-weighted pair sum were independently reviewed and passed. The remaining dispersion target and any improved exponent are open. External peer review remains pending.
