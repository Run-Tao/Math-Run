# C3-61 — Conditioned affine cells and all-composite common-frequency projection

**Status (2026-12-30):** unconditional restricted Fourier-sector bounds valid for every modulus \(a\), without assuming \(h\) invertible. Independently reconstructed and cross-audited by AI mathematical reviewers. No generic frequency cancellation or new global exponent is proved.

Use C3-58 notation: \(x,y\) units mod \(a\), low \(h_0=x+y\bmod a\); the middle variables \(i,j,v\) have intervals of lengths \(O(R),O(R),O(V)\) with \(1\le R\le V\), and arbitrary affine offset. At critical scales \(a\asymp A=T^4\), \(R\asymp T\), \(V\asymp T^2\), \(K\asymp T^3\), so \(R^2V\asymp a\), \(KR\asymp a\), and \(O(RV)<a\). All constant factors are absolute; exponent-neighborhood versions can keep the explicit scale terms below.

## 1. Conditioned first moment

For \(d\mid a\), count low/middle triples \(N_d\) with \(x+y\equiv0\bmod d\), corresponding to \(d\mid s=b+c\) because \(x,y\) are the inverses of \(b,c\bmod a\). We prove
\[
N_d\ll_\varepsilon X^\varepsilon \left(\frac{a^2}{d}+\frac{aR^2V}{d}+aR\right)
\ll_\varepsilon X^\varepsilon(a^2/d+aR)\quad(R^2V\asymp a).
\]

Anchor each nonempty affine cell and count homogeneous nonzero differences \((I,J,N)\) with coordinate sizes \(O(R),O(R),O(V)\). The case \(I=J=0\) is impossible for a nonzero difference by \(O(V)<a\). The unit squares \(X_1=x^2,Y_1=y^2\) obey \(X_1\equiv Y_1\bmod d\); drop the condition \(x+y=0\bmod d\) after making this necessary reduction, which only enlarges the count. Write \(Y_1=X_1+dZ_1\) with \(X_1\bmod a,\ Z_1\bmod a/d\). The homogeneous congruence is
\[
(I+J)X_1+dJZ_1=-N\bmod a.
\]
The linear map has image of size \(a/g_0\) with \(g_0=(I+J,dJ,a)\); its kernel therefore has size \(a g_0/d\) and consistency requires \(g_0\mid N\). Lifting a pair of unit squares to their unit roots costs \(X^\varepsilon\) (all prime powers by C3-58). Expand \(g_0=\sum_{e\mid g_0}\varphi(e)\). For the upper bound we may replace \(g_0\mid N\) by \(e\mid N\) in the term indexed by \(e\mid a\).

For \(e\ll R\), there are \(O(R/e)\) choices of \(I\) after fixing \(J\) with \(e\mid I+J\), \(O(R(e,d)/e)\) choices of \(J\) with \(e\mid dJ\), and \(O(V/e)\) choices of \(N\). These estimates include endpoints with fixed constants because \(e\ll R\le V\). Multiplying by \(\varphi(e)\le e\) gives \(O(R^2V(e,d)/e^2)\le O(R^2V)\). For \(e\) above twice the maximal horizontal difference bound, \(I+J=0\) exactly. If \(N\ne0\), there are \(O(V/e)\) nonzero multiples, and \(O(1+R(e,d)/e)\) choices of \(J\), giving weighted cost \(O(V(1+R))=O(R^2V)\). In the intermediate constant-factor \(e\asymp R\) range use the same estimates with harmless constant factors. If \(I=-J,N=0\), nonzero difference requires \(J\ne0\), giving \(O(R(e,d)/e)\) nonzero choices and weighted cost \(O(Rd)\). Summing over divisor-many \(e\) yields
\[
\sum_{\text{eligible cells}}\#\{\text{nonzero differences}\}
\ll_\varepsilon X^\varepsilon(a/d)(R^2V+Rd).
\]
The number of possible low cells \(x+y=0\bmod d\) is at most \(a^2/d\). This proves the conditioned first moment.

## 2. Exact projection of both frequencies

At fixed \(a,h,k\), write the full congruence polynomial
\[
F(b,c)=hbc+(ah-t)(b+c)-a,\qquad t=1+a^2k,\qquad q_*=a^3.
\]
Use only inputs \(b,c\) that are units modulo \(a\), with the given dyadic intervals in \(b,c,h,k\). Expand the indicator \({\bf1}_{F\equiv0\bmod q_*}\) in a finite two-dimensional additive Fourier series on \(b,c\bmod q_*\). For \(l\mid a\), let \(P_l(b,c)\) be its Fourier projection retaining terms whose frequencies \(m,n\) are both divisible by \(l\). Equivalently,
\[
P_l(b,c)=l^{-2}\sum_{u,v\bmod l}
 {\bf1}_{F(b+(q_*/l)u,\ c+(q_*/l)v)\equiv0\bmod q_*}.
\]
This identity follows from elementary additive orthogonality. The shifts preserve the unit masks since \(q_*/l\) is a multiple of \(a\). The cross term \(h(q_*/l)^2uv\) vanishes modulo \(q_*\) because \(l^2\mid a^2\mid q_*\). If the unshifted \(F\) is not zero modulo \(q_*/l\), the projection is zero. Otherwise at every prime \(p\mid a\), \(F\equiv0\bmod p\) is \(hbc-b-c\equiv0\). As \(b,c\) are units, the partial derivative \(hc-1\equiv c/b\) is a unit (and similarly \(hb-1\)), regardless of whether \(h\) is a unit. After division by \(q_*/l\), the shift condition modulo \(l\) is an affine linear equation with a unit coefficient and has exactly \(l\) solutions. Therefore the exact projection is
\[
P_l(b,c)=l^{-1}{\bf1}_{F\equiv0\bmod a^3/l}.
\]
This derivation includes even composite \(a\) and nonunit \(h\).

## 3. Summing projections and extracting exact common gcd

At the critical box the low congruence \(F\equiv0\bmod a^2\), independent of \(k\), is precisely the affine cell equation of C3-58 with \(h_0=x+y\). For each compatible low triple \(b,c,h\), the remaining condition \(F\equiv0\bmod a^3/l\) is linear in \(k\) since \(F=hQ-s-a-a^2ks\), where \(s=b+c\). It fixes \(k\) in at most one class modulo \((a/l)/(s,a/l)\) if compatible, admitting \(O(1+K l(s,a/l)/a)\) choices.

Consequently summing the nonnegative projected indicator over the original box gives, by the first-moment bound and the preceding conditioned estimate,
\[
\begin{aligned}
\mathcal P_l
&:=\sum_{b,c,h,k}^{*}P_l(b,c)\\
&\ll_\varepsilon X^\varepsilon\frac{a^2}{l}
   +\frac K a\sum_{\text{low triples}}(s,a/l)\\
&=\text{(first bound)}+\frac K a\sum_{d\mid a/l}\varphi(d)N_d\\
&\ll_\varepsilon X^\varepsilon
 \left(\frac{a^2}{l}+aK+\frac{aKR}{l}\right)
\ll_\varepsilon X^\varepsilon(a^2/l+aK).
\end{aligned}
\]
In the last step use \(KR\asymp a\). In particular no additional truncation on \((s,a)\) or unit assumption on \(h\) is needed.

For the Fourier contribution of an exact common gcd \(g=(m,n,a)\), use inclusion-exclusion \(\sum_{e\mid a/g}\mu(e)\mathcal P_{ge}\) after summing the inputs (the \(\mu(e)\) here is the Möbius function). Triangle inequality and divisor counting give total absolute contributions over \(g\ge G\) bounded by
\[
\ll_\varepsilon X^\varepsilon (a^2/G+aK).
\]
At the critical scales, summing over \(a\asymp A=T^4\) gives \(O_\varepsilon(T^\varepsilon(T^{12}/G+T^{11}))\), a strict power saving for \(G=T^\delta\), \(\delta>0\). This is a signed Fourier-sector bound, not a decomposition of actual tuples by their frequencies. The general neighborhood form uses \(R,V,K,a\) as explicitly above and absorbs their small logarithmic scale perturbations into the available saving margin.

The exact low-cell cubic tail of C3-58 also implies an independent actual-tuple deletion: cells with \(n\ge L\) contain at most \(O_\varepsilon(X^\varepsilon a^2/L^2)\) total low triples at fixed \(a\), by dyadic summation. The full equation determines \(k\) uniquely for each actual \(a,b,c,h\), so high-occupancy cells themselves are power-sparse at \(L=T^\ell\). This focuses attention on sparse low cells and cross-cell generic carries.

Neither the projection identity nor these restricted savings controls the generic remaining common-gcd sector \(g<G\). No strengthened unconditional counting exponent is asserted.
