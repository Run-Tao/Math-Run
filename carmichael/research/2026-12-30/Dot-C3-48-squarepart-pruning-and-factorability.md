# C3-48 — Removing large square parts of h and t

**Status (2026-12-30):** unconditional restricted arithmetic pruning and extension of C3-46; independently reviewed by other AI mathematical agents. External human review pending. The joint rough complement remains open.

At the critical scale \(X=T^{35}\), \(a\asymp A=T^4,k\asymp K=T^3,s\asymp C=T^5,h\asymp H=T^6,t=1+ka^2\asymp T^{11}\). Use the relaxed congruence \(hQ=ts+a\) with positive \(Q\), hence \((h,t)=1\). The raw candidate count is \(\ll_\varepsilon T^{12+\varepsilon}\) by the divisor bound. All range constants are fixed. The following estimates do not assume primality.

## 1. Large square divisor of t

Suppose \(d^2\mid t\), \(d\asymp D\), \(D\ge T^\eta\) for a fixed \(\eta>0\). Then \((a k,d)=1\). For fixed \(d,k\), \(ka^2\equiv-1\bmod d^2\) has \(O_\varepsilon(T^\varepsilon)\) solutions mod \(d^2\) by the bound for unit square roots (including the factor at 2), so the number of pairs \((a,k)\) is
\[
\ll_\varepsilon T^\varepsilon K(D+A/D).
\]
Alternatively put \(n=t/d^2\ll T^{11}/D^2\). For fixed \(k,n>0\), \(nd^2-ka^2=1\) gives \((a,d)=1\) and
\[
a/d=\sqrt{n/k-1/(k d^2)}.
\]
For \(D\le d<2D\), these reduced fractions lie in an interval of length \(O(1/(\sqrt{nk}D^2))=O(D^{-2})\); this follows by rationalizing the difference of the square roots and using \(nd^2=t\ge2\). Distinct reduced fractions with denominator at most \(2D\) are separated by at least \(1/(4D^2)\), so there are \(O(1)\) pairs per \(k,n\). Thus the count is also
\[
\ll K(1+T^{11}/D^2).
\]
Split at \(D=T^{11/3}\), using the first estimate below and the second above. Uniformly for \(D\ge T^\eta\) the count is \(\ll_\varepsilon T^{7-\min(\eta,1/3)+\varepsilon}\) (if the range is empty there is nothing to count). Each \(a,k\) admits at most \(CT^\varepsilon\) raw pairs \(s,h\) by \(h\mid ts+a\). Summing dyadically yields the exceptional candidate count
\[
\ll_\varepsilon T^{12-\min(\eta,1/3)+\varepsilon}.
\]

## 2. Large square divisor of h

Suppose \(d^2\mid h\) with \(d\asymp D\), \(T^\eta\le D\ll T^3\). Since \((t,d)=1\), for fixed \(a,k,d\) the congruence \(d^2\mid ts+a\) restricts \(s\) to one class modulo \(d^2\); each \(a,k,s\) permits divisor-many \(h\). The candidate count for a dyad is
\[
\ll_\varepsilon T^\varepsilon AK(D+C/D)
\ll_\varepsilon T^{12-\min(\eta,2)+\varepsilon}.
\]

## 3. From small powerful parts to ordinary divisor windows

For an integer \(v\in\{h,t\}\) let \(v_{\mathrm{bad}}\) denote the product of the full prime powers in \(v\) with exponent at least 2. If \(d\) is the largest integer with \(d^2\mid v\), then \(v_{\mathrm{bad}}\le d^3\) prime-wise. Outside the preceding exceptional candidates,
\(h_{\mathrm{bad}},t_{\mathrm{bad}}\le T^{3\eta}\).

For any ordinary divisor \(v_0\mid v\), replace it by \(v_1=\operatorname{lcm}(v_0,v_{\mathrm{bad}})\). Then \(v_1\mid v\), \(v_1/v_0\le T^{3\eta}\), and \(v/v_1\) is squarefree and coprime to \(v_1\). For \(t\), C3-46 II already allows a nonsquarefree first periodic factor. For \(h\) we extend C3-46 I: write \(h=d h_1h_2\) with pairwise coprime factors, \(h_1,h_2\) squarefree and \(d=h_{\mathrm{bad}}\). The complete CRT factor on modulus \(d\), divided by \(\sqrt d\), has trivial pointwise bound \(\sqrt d\). Include it in the first periodic factor \(dh_1\), with shifts \(w dh_1\). The generic good-prime correlation over \(h_2\) is unchanged and the reordered average over \(h\) still holds for the bad-prime weights on the squarefree part (the coprime product \(gD\) still divides \(h\)). Thus if \(d\le T^{\delta/10}\) and \(dh_1\asymp T^\kappa,\ \delta\le\kappa\le3-\delta\), the first proof loses at most \(T^{\delta/20}\), while its gain before costs is \(T^{-\zeta}\), \(\zeta\ge\delta/4\). In particular, with \(P=T^{\delta/100}\) it still bounds the definite restricted candidate sector by \(\ll_{\delta,\varepsilon} T^{12-\delta/100+\varepsilon}\). The exceptional frequency lines suffer at most the same factor; the zero mode does not change. The improved probe coefficient from C3-46 II works identically in the first chart, since \(hG_h\) has unit-square leading coefficient when the probe is coprime to \(h\); with it the generic contribution is \(\ll T^{12-\zeta+\delta/20+\varepsilon}w^2\).

For small fixed \(\delta>0\), choose \(\eta>0\) much smaller, e.g. \(3\eta<\delta/10\). Any ordinary divisor of \(h\) in the inner window \([T^{2\delta},T^{3-2\delta}]\) or of \(t\) in \([T^{3+2\delta},T^{4-2\delta}]\) can be enlarged as above while preserving the C3-46 factorization window. Dyadic summation costs only \(T^\varepsilon\).

Therefore squarefullness itself is not the remaining obstruction. Apart from an already power-saved exceptional set, the unresolved joint complement consists of \(h,t\) with no ordinary divisors in these respective interior windows. For instance, if \(0<\delta<1/4\) and \(h\) has no divisor in the inner window, all prime factors are either below \(T^{2\delta}\) or above \(T^{3-2\delta}\). Multiplying small factors greedily shows their product is \(<T^{2\delta}\) (otherwise the first product crossing this threshold is \(<T^{4\delta}<T^{3-2\delta}\)). There can be at most two of the large factors, even counted with multiplicity. This means a small cofactor times one very large prime or two nearly balanced large primes. The analogous t-divisor complement is not automatically empty, e.g. the size of t alone allows five factors each near \(T^{11/5}\).

No power saving for the full joint complement is proved; the estimates remain restricted to the critical scale. They do not establish a new global exponent or convergence to \(1/3\).
