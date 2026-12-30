# C3-56 — Symmetric lower-conductor pruning in the inverse chart

**Status (2026-12-30):** unilateral restricted Fourier-sector estimate, internally cross-checked by independent AI mathematical reviewers. Extends C3-49 after explicit actual-tuple deletions. No generic signed cancellation or global improvement is shown.

Use the critical scales of C3-49 and its notation \(g=(a,s),\ \sigma=s/g,\ \alpha=a/g,\ a_0=a/u,\ (a_0,\sigma)=1,\ L=a_0^2\sigma\). The actual congruence is \(h'=h/g\equiv(\sigma+\alpha)\overline{Q(b)}\pmod L\), with the same unit masks, smooth weights, and completed \(b\)-frequencies \(m\).

Fix small \(\rho>0\), \(Z=G=T^\rho\). Discard actual tuples with \(g>G\), costing \(\ll_\varepsilon MC X^\varepsilon/G\) by fixing \(a,k,s\), and those where the full powerful part of \(a\) exceeds \(Z\). There are \(\ll_\varepsilon X^\varepsilon A Z^{-1/2}\) such \(a\) (sum the reciprocal tail of powerful numbers, written square times cube of a squarefree integer); raw \(KC X^\varepsilon\) candidates per \(a\) therefore cost \(\ll_\varepsilon MC Z^{-1/2}X^\varepsilon\). On the remaining pairs write \(a_0=\beta a_{\rm good}\) with coprime factors, including in \(\beta\) all repeated full prime powers and primes dividing \(2g\). Then \(\beta\le2ZG\), and \(a_{\rm good}\) is odd squarefree, coprime to \(\sigma\).

## Complete a0² factor

For \(p\mid a_{\rm good}\) the numerator \(\sigma+\alpha\) and \(s\) are units mod \(p\), since \(p\nmid g\), \(p\mid a\); \(Q(b)\equiv b(s-b)\pmod p\) has distinct roots. At modulus \(p^2\), for \(p\nmid\nu\) expand \(b=b_0+pj\); the inner \(j\)-sum vanishes unless the modulus-\(p\) stationary polynomial
\[
mQ(b_0)^2-\nu(\sigma+\alpha)Q'(b_0)=0
\]
holds (up to CRT unit scalings). This is a nonzero polynomial of degree at most four: if \(m\ne0\) mod \(p\) the leading term has degree four, otherwise \(Q'\) is nonconstant since \(p\) is odd. It permits at most four residues and gives complete bound \(4p\). For \(p\mid\nu\) but \(p^2\nmid\nu\), reduction mod \(p\) gives zero unless \(p\mid m\), and otherwise \(p\) times a rational one-variable Weil estimate \(O(\sqrt p)\) (distinct simple poles). If \(p^2\mid\nu\) use the trivial bound \(p^2\). Use the trivial bound on \(\beta^2\). CRT gives, uniformly in \(m\),
\[
|S_a(\nu,m)|\ll_\varepsilon X^\varepsilon a_0\beta\sqrt{(\nu,a_{\rm good}^2)}.
\]

## Period and average of the σ factor

For nonzero \(\nu\bmod L\) let \(e=(\nu,\sigma)\). The \(\sigma\)-component rational phase and the unit mask are periodic modulo \(\ell_\sigma=\operatorname{lcm}(\sigma/e,\operatorname{rad}(\sigma))\le\sigma/\sqrt e\), by the same primewise inequality as C3-49. Its complete Fourier transform in \(m\) vanishes off the appropriate multiples; Parseval and Cauchy give average \(\ell^1\) norm at most \(\sqrt{\ell_\sigma}\le\sqrt\sigma/e^{1/4}\).

On the retained critical pairs \(a_0\ge a/g\), so \(a_0^2\gg B\) for sufficiently small \(\rho\). The smooth \(b\)-coefficient mass in each \(m\)-residue modulo \(\sigma\) is \(O((B/L)(1+L/(B\sigma)))=O(1/\sigma)\). Hence the weighted transform cost is \(O(\sqrt\sigma/e^{1/4})\).

Let \(d_{\rm good}\mid(\nu,a_{\rm good}^2)\) arise by expanding the square root of that gcd. The smooth \(h'\)-weight over nonzero frequencies that are multiples of the coprime product \(e d_{\rm good}\) is \(O(1/(e d_{\rm good}))\) by the same geometric decay as C3-49. Thus for \(e\ge D\) the total absolute sector cost at fixed \(a,s\) is
\[
\ll_\varepsilon X^\varepsilon a_0\beta\sqrt\sigma\,D^{-5/4}
\]
after divisor expansion. Sum by \(g\): at most \(O(A/g)\) choices of \(a\), \(O(C/g)\) choices of \(\sigma\), and \(a_0\le2A,\ \beta\le2ZG\), giving
\[
\ll_\varepsilon X^\varepsilon A^2 C^{3/2} ZG D^{-5/4}
\ll_\varepsilon T^{31/2+2\rho+\varepsilon}D^{-5/4}.
\]
Therefore for any fixed \(\delta>0\), \(D\ge T^{14/5+\delta}\) and sufficiently small \(\rho<5\delta/8\), this is a strict power saving below \(T^{12}\) for the stated Fourier sector. The deleted actual tuples are also power-sparse. Combined with C3-49, both high-gcd frequency sides can be pruned after these deletions. Zero mode is separate and generic modes with both gcds smaller than the threshold still require a signed estimate; bounding absolute sector terms is not a count of tuples in those frequency sectors, and no new global exponent is obtained.
