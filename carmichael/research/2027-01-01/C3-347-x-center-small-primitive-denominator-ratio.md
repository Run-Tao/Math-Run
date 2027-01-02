# Exact divisor control of near x-center pairs with small primitive denominator ratio

January 1, 2027. A direct positive near-pair bound in the original relaxed x-center list, retaining the finite +1 and the actual second-square congruence. It handles all gcds and distinct a,a', including bounded high dyad factor. It is not a bound for the generic small common divisor of h,h'.

Use adjacent \(A\asymp T^{3-\delta},B=T^3,K=T^{1+4\delta/3},\rho=A/B,H=A^2K/B=AK\rho,P\asymp H C_0\), \(1\lesssim C_0\lesssim\rho^{-1/3}\). Write \(D=1+a^2k\), \(x=D/h-a\asymp B>0\), and similarly primed labels. All variables are actual positive integers in their boxes.

## 1. Divisor theorem retaining the second square condition

Fix \(a'=a+\Delta\ne a\), taking \(\Delta>0\) by symmetry. Write \(h=r u,h'=r v\) with \((u,v)=1\), \(u,v\asymp J\) on a common primitive-denominator dyad. If
\[
|x-x'|\le L_0/P,\qquad L_0\ge1,
\]
then the exact integer residual
\[
e=v D-uD'+r u v\Delta
\]
obeys \(|e|\ll L_0 J/C_0\), because \(r u v\asymp HJ\). In particular,
\[
e\equiv vD\pmod u,\qquad
\Delta\mid F:=a^2(vk-u k')+(v-u)-e .
\]
The first congruence follows directly from the exact residual. The second uses \(a'^2\equiv a^2\bmod\Delta\); it crucially retains the true squared label.

Enumerate \(a,k,u,v\) first. The interval for e and its residue modulo \(u\asymp J\) leave only \(O(1+L_0/C_0)\) choices. Then enumerate \(k'\asymp K\). If \(F\ne0\), there are divisor-many possible positive \(\Delta\), since F has polynomial integer height. For each, \(a'=a+\Delta\) and D' are fixed, and the exact residual determines r uniquely. Thus the whole count for this dyad is at most
\[
O_\epsilon\bigl(X^\epsilon A K^2 J^2(1+L_0/C_0)\bigr).
\]

The possible zero \(F=0\) is excluded on these positive boxes when \(J(1+L_0/C_0)\ll A^2\). Indeed it forces \(vk=uk'\) and \(e=v-u\), since the integer \(a^2(vk-u k')\) has absolute value \(o(a^2)\). Coprimality of u,v then gives \(k=u t,k'=v t\) with positive integer t. Substitution into the exact residual yields
\[
e=(v-u)+u v\Delta\bigl(r-(a+a')t\bigr),
\]
so \(r=(a+a')t\), and \(h=(a+a')k\). But this implies
\[
x=\frac{1+a^2k}{(a+a')k}-a
=\frac{1/k-aa'}{a+a'}<0,
\]
contradicting the occupied support. This obstruction includes the same-denominator case \(u=v=1\). No coprimality of \(a,a'\) or any h-related unit hypothesis is assumed.

Let \(J_{\max}\ll \sqrt{A\rho}\), and choose a sufficiently small fixed \(\zeta>0\). On \(L_0\le X^\zeta\) and \(J\le O(J_{\max})\), the zero exclusion condition holds uniformly. Summation over primitive dyads therefore gives
\[
\#\{(a,k,h),(a',k',h'):\ a\ne a',\
  \max(h,h')/(h,h')\le J_{\max},\
  |x-x'|\le L_0/P\}
\ll_\epsilon X^\epsilon A K^2 J_{\max}^2(1+L_0/C_0).
\]
Since \(K^2 J_{\max}^2\ll K H\), this is at most the desired diagonal-order count up to the smoothing factor. At balance \(J_{\max}\asymp\sqrt A\), i.e. this treats common denominator gcd \((h,h')\gtrsim H/\sqrt A=B^{5/6}\), not merely nearly equal denominators.

## 2. Centered covariance on the same fixed-label mask

For the smooth normalized weights of the x variance, at each fixed discrete \(a,h\) write
\[
\sigma_{a,h}(y)=\sum_k\alpha(a/A,k/K,h/H)\kappa(P(y-x(a,k,h))),
\]
and let \(\mu_{a,h}(y)\) be the same expression integrated over real k. These are the normalized smoothing functions, without an additional P. The centered x energy equals
\[
P\int\left|\sum_{a,h}(\sigma_{a,h}-\mu_{a,h})(y)\right|^2dy
\]
up to the already-controlled smooth a,h quadrature error for the continuous reference (as in the rational Fourier-comb chart). The h-label mask here is independent of k, so it selects terms of this same centered expansion.

For discrete-discrete products, uniformly
\[
P\int|\kappa(P(y-x))\kappa(P(y-x'))|\,dy
\ll_N(1+P|x-x'|)^{-N}.
\]
Apply §1 on smoothing dyads \(L_0\le X^\zeta\), with rapid tails outside this range (all label counts are polynomial), to bound the absolute sum of these terms over the stated distinct-label mask by \(O_\epsilon(X^\epsilon A K H)\).

For the other three centered expansion terms, \(\|\sigma_{a,h}\|_1,\|\mu_{a,h}\|_1\ll K/P\), and \(\|\mu_{a,h}\|_\infty\ll H/(P A^2)\), by changing the real k variable in the linear x center. Thus each integrated cross term with at least one continuous-k factor has magnitude at most
\[
P(K/P)(H/(P A^2))\ll K/(C_0 A^2).
\]
The number of h,h' with primitive ratio bound is \(O(HJ_{\max})\): each dyad has \(O(J^2)\) u,v choices and \(O(H/J)\) positive r choices. Summing over \(O(A^2)\) label pairs gives \(O(K H J_{\max}/C_0)\ll AKH\). This proves that the complete centered covariance selected by this original discrete (a,h),(a',h') mask is bounded in absolute total at diagonal order. The same-a terms may be handled separately by their known diagonal theorem.

The mask depends only on the original denominator labels, not transformed radical or radial Fourier carriers. No union with a differently transformed mask or generic small-gcd estimate is inferred. Independent mathematical cross-check passed the near-pair divisor argument, zero exclusion, centered fixed-label mask, nonzero-residual restricted count and exact equality bound. All scopes retained.


## 3. Small nonzero residual and full exact equality (discrete terms)

There is a different restricted improvement if the actual integer residual e itself is small. This is a mask on discrete pair terms, not necessarily on their continuous-k centered counterparts.

For any fixed \(e\ne0\), enumerate \(a,k,e\) first. From \(e\equiv vD\bmod u\) and \((u,v)=1\), one has \((D,u)=(e,u)\). For each \(u\asymp J\), solutions \(v\asymp J\) lie in a single residue class modulo \(u/(D,u)\), if any, so their number is \(O((e,u))\). The mean over u obeys
\[
\sum_{u\asymp J}(e,u)
\le \sum_{\substack{d\mid |e|\\d\ll J}} d\,O(J/d)
\ll_\epsilon X^\epsilon J.
\]
Here the \(+1\) in counting multiples is harmless because the involved divisors d are \(O(J)\). Enumerating \(k'\) and using the same nonzero-F divisor argument as in §1 shows
\[
\#\{\text{distinct-label pairs on primitive dyad J with }0<|e|\le E\}
\ll_\epsilon X^\epsilon A K^2 J E.
\]
This requires \(E+J\ll A^2\) for the prior F=0 exclusion, which holds in the near shells under discussion with sufficiently small smoothing exponent. At \(J E\ll A\rho\) the positive discrete term count is therefore within diagonal order, even if \(J>\sqrt{A\rho}\). This residual-dependent mask is not automatically a centered continuous-term decomposition.

The exact residual \(e=0\) can in fact be treated at diagonal order for ALL primitive denominator dyads, including adjacent \(\rho<1\). In this case the congruences \(e\equiv vD\bmod u\), \(e\equiv-uD'\bmod v\) give \(u\mid D,v\mid D'\). Fix \(a,k,u\mid D,r\asymp H/J,k'\). Let
\[
c=D/u-r a=(D-ah)/u=r x>0.
\]
The equality \(e=0\) rewrites exactly as
\[
D'=v(r a'+c).
\]
Since \(D'=1+a'^2k'\), the positive integer \(r a'+c\) divides
\[
r^2+k'c^2,
\]
by multiplying \(D'\) by \(r^2\) and reducing \(r a'\equiv-c\). This is a fixed nonzero positive integer of polynomial height in the enumerated parameters. Hence there are divisor-many possibilities for \(r a'+c\), thus for \(a'\), and v is then uniquely determined. There are divisor-many u, \(O(H/J)\) r, \(O(AK)\) a,k, and \(O(K)\) k'. Total count on this dyad is
\[
\ll_\epsilon X^\epsilon A K^2 H/J.
\]
For \(J\ge K\) this is within \(O_\epsilon(X^\epsilon AKH)\). For \(J<K\), use the already-proved near-pair bound of §1 (since \(K\ll\sqrt{A\rho}\) on the adjacent scales). Summing the logarithmically many dyads proves that all exact equality \(x=x'\) pairs with distinct a,a' are within diagonal order, with no gcd restrictions. The same-a sector is established separately. This theorem retains the finite \(+1\) exactly; no homogeneous denominator equality is assumed.

The small nonzero-e and exact-e statements concern actual discrete pair terms and do not require Haar averaging or arbitrary Fourier mask transfers. The generic nonzero residual with large primitive denominator ratio remains open. Independent mathematical cross-check passed the near-pair divisor argument, zero exclusion, centered fixed-label mask, nonzero-residual restricted count and exact equality bound. All scopes retained.
