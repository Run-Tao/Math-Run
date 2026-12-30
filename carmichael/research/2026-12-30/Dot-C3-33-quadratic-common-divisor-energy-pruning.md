# Dot-C3-33 — Same-k collision pruning via a quadratic congruence

2026-12-30. Independent arithmetic review completed. A local contribution to the discriminant collision energy, not a bound for its entire generic part.

Use the candidate set of [C3-24](Dot-C3-24-discriminant-collision-transfer.md), restricted by \((a,Q)=(s,Q)=1\), where \(q=Q-as,\ \Delta=s^2-4q>0,\ Q=(ts+a)/h,\ t=1+ka^2\). These restrictions preserve all actual pairwise-coprime triples: \((a,bc)=1\) and \((b+c,bc)=1\). They can be imposed even for the enlarged candidate set where \(\Delta\) need not be a square. Thus no inference about primality from the restriction is used.

## 1. A quadratic determining the possible shared divisors

Modulo any divisor \(r\mid Q\), \(ts\equiv-a\), \(q\equiv-as\); hence \(t\) is a unit and
\[
\Delta t^2\equiv a^2(1-4t)\pmod r.
\]
Writing \(x=a^2\) gives the congruence
\[
F(x)=k(k\Delta+4)x^2+(2k\Delta+3)x+\Delta\equiv0\pmod r.
\]
Its discriminant is \(D=9-4k\Delta\ne0\). All quantities have size bounded by a fixed power of \(X\).

**Root cover.** Fix \(k,\Delta,r\). The unit values of \(a\bmod r\) satisfying \(F(a^2)\equiv0\pmod r\) admit a cover by \(O_\varepsilon(X^\varepsilon)\) residue classes modulo a common effective modulus \(r_{\rm eff}\), with
\[
r_{\rm eff}\mid r,\quad r_{\rm eff}\ge\sqrt{r/3}.
\]
For squarefree \(r\), one can take \(r_{\rm eff}\ge r/3\). For \(r\) coprime to \(6D\), one may take \(r_{\rm eff}=r\).

Proof prime by prime: Write \(U=k(k\Delta+4),V=2k\Delta+3\). If \(p=2\), the derivative of \(F\) is odd, hence at most two initial roots lift uniquely. At an odd \(p\neq3\), if \(p\mid U\), then either \(p\mid k\) and \(V\equiv3\), or \(k\) is a unit, \(k\Delta\equiv-4\), and \(V\equiv-5\). The former is simple; the latter is simple except at \(p=5\), where \(\Delta\) is a unit and there are no roots. At \(p=3\), the exceptional case in which all coefficients are divisible by \(3\) requires \(3\mid k,\Delta\); then \(v_3(V)=1\). Divide the entire polynomial by \(3\) and reduce the exponent of the modulus by one. The resulting polynomial either has unit quadratic coefficient or unit linear coefficient. Otherwise the original polynomial already has unit leading coefficient or simple linear reduction, or has no roots.

For odd prime powers with a unit quadratic coefficient, complete the square. For a modulus \(p^e\), solutions to \(y^2\equiv D\bmod p^e\) lie in at most two classes modulo \(p^{e-\lfloor\min(e,v_p(D))/2\rfloor}\) (if the valuation is odd and below \(e\), there are no roots). The same assertion applies to the discriminant after the possible content division at \(3\). Since \(a\) is a unit, taking square roots of the resulting classes for \(x=a^2\) costs at most two classes for odd primes, at most four at \(2\). Combining by CRT proves the root cover: the effective prime-power modulus is at least the square root of the original, except for the one possible factor of \(3\). At unramified odd primes there is no loss, and for exponent one all odd-prime moduli are retained except the possible content at \(3\). The divisor-factor losses are \(X^\varepsilon\).

Consequently, for fixed \(k,\Delta,r\), the number of admissible \(a\asymp A\) with \(r\mid Q\) is
\[
\ll_\varepsilon X^\varepsilon(1+A/r_{\rm eff}).
\]
For each such \(a\), the fixed-\((a,k,\Delta)\) divisor bound of C3-24 gives at most \(X^\varepsilon\) completions.

## 2. Same-k collision sector

Let \(w_k(\Delta)\) be the weights in this restricted candidate set. The total weight is \(O_\varepsilon(X^\varepsilon MC)\). Count ordered candidate pairs having the same \(k,\Delta\), with a common divisor \(r\mid Q,Q'\) whose effective modulus is at least \(R_0\). For each first candidate there are only \(X^\varepsilon\) choices of a divisor \(r\mid Q\); fixing it and applying the root cover bounds the number of partners by \(X^\varepsilon(1+A/R_0)\). Therefore this contribution to \(\sum_{k,\Delta}w_k(\Delta)^2\) is
\[
\boxed{\ll_\varepsilon X^\varepsilon MC(1+A/R_0).}
\]
At \(X=T^{169}\), \(A=T^{18},M=T^{33},C=T^{27},K=T^{15}\). Choosing \(R_0\ge T^{4+\delta}\) gives a power saving below \(T^{74}\). In particular this includes a common divisor \(r\ge T^{8+2\delta}\) even with ramification; for squarefree \(r\), or \(r\) coprime to \(6D\), the threshold is \(r\ge T^{4+\delta}\) up to constants.

The inequality \(\sum_\Delta (\sum_k w_k(\Delta))^2\ll K\sum_{k,\Delta}w_k(\Delta)^2\) applies to the **whole** same-\(k\) energy. Thus the above sector costs strictly less than \(T^{89}\) in that approach. It does not separately bound arbitrary cross-\(k\) pairs with large common divisors. The complementary near-coprime effective-modulus sector in the same-\(k\) energy remains unproved at the required scale.

## 3. Further independently checked exceptional factors

Fix \(k,\Delta\) and \(L=6k\Delta|9-4k\Delta|\ne0\). Let \(Q_{\rm bad}\) denote the largest divisor of \(Q\) supported on the primes of \(L\). The number of integers \(r\le X^{O(1)}\) supported on these primes is \(O_\varepsilon(X^\varepsilon)\), uniformly in \(k,\Delta\). Indeed, Rankin's bound with a small positive exponent \(u\) is \(X^{O(u)}\prod_{p\mid L}(1-p^{-u})^{-1}\); the logarithm of the product is \(O_u(\omega(L))=o(\log X)\). For \(Q_{\rm bad}\ge R\), sum the root cover over such divisors to get \(w_k^{\rm bad}(\Delta)\ll_\varepsilon X^\varepsilon(1+A/\sqrt R)\). Thus same-\(k\) collisions with at least one bad endpoint again contribute \(\ll_\varepsilon X^\varepsilon MC(1+A/\sqrt R)\).

If \(r^2\mid Q\), \((r,L)=1\), and \(D_1\le r\le D_2\), the root cover has full modulus \(r^2\). Summing over \(r\) gives \(w_k^{\rm med}(\Delta)\ll_\varepsilon X^\varepsilon(A/D_1+D_2)\) and hence the corresponding same-\(k\) collision bound \(X^\varepsilon MC(A/D_1+D_2)\). At the critical point take \(D_1=T^{4+\delta}\), \(D_2=T^{14-\delta}\), with \(0<\delta<1/2\), to obtain a strict saving relative to \(T^{74}\).

For completeness, if a good-prime square divisor has square root exceeding \(D_2\) but no divisor in \([D_1,D_2]\), it must contain a prime \(p>D_2\): otherwise a prime in the interval already suffices, or multiplying primes at most \(D_1\) up to the first product exceeding \(D_1\) produces a divisor at most \(D_1^2<D_2\). Here \(p^2>C\) by a fixed power. For \(D_2<p\le T^{23-\delta}\) and fixed \((a,k,p)\), \(p^2\mid Q\) implies \(p^2\mid ts+a\); since \(t\) is a unit, there is at most one relevant \(s\) modulo \(p^2\) in its interval (up to dyadic constants). Each such \(s\) has divisor-many \(h\). The total weight is therefore \(\ll_\varepsilon X^\varepsilon M T^{23-\delta}\). Using the trivial fixed-\((k,\Delta)\) cap \(X^\varepsilon A\) yields same-\(k\) collision energy below \(T^{74}\) by a power. For \(p>T^{23-\delta}\), \(j=Q/p^2\ll T^{6+2\delta}\), and the second square identity is
\[
(s+2a)^2-4jp^2=\Delta+4a^2.
\]
No sufficient uniform bound for this leftover sector is claimed here. All these energy bounds are applied before the global Cauchy--Schwarz in \(k\).

**Status:** rigorous exceptional-sector bound, independently checked, no new global exponent or external peer review asserted.
