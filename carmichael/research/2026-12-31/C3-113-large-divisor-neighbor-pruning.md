# C3-113: Large-divisor repeated-neighbor pruning (extension of C3-111)

**Status:** independently AI-reviewed restricted counting lemma, 31 December 2026. This strengthens [C3-111](C3-111-actual-graph-residue-injectivity.md), not the global \(12/35\) candidate.

## Theorem

In the actual critical box let \(a\asymp A=T^4,\ b,c\asymp C=T^5,\ h\asymp H=T^6,\ k\ll K=T^3\). Fix \(a\) and \(r\mid a\). Consider a \(c\)-vertex possessing distinct actual tuples with the same \((a,b)\), \(c_2-c_1\) a nonzero multiple of \(r\), and \(|c_2-c_1|\le D,\ |h_2-h_1|\le L\). Assume \(U=D/r<a,\ V=L/r,\ C\ge a\); the statement is empty if \(U<1\) or \(V<1\). All quantities have polynomial height in \(X=T^{35}\). Then the number of such \(c_1\) is
\[
 \ll_\varepsilon X^\varepsilon(C/a)\bigl[UV+\min(U,V)\sqrt{2a/r}\bigr]. \tag{1}
\]
All incident actual tuples cost at most \(KX^\varepsilon\) times this bound. The symmetric \(b\)-statement holds.

In particular, take \(D\asymp C,L\asymp H\) to cover the full physical box. For \(r\ge T^{7/2+\delta}\), the cost per \(a\), after summing divisor-many \(r\mid a\), is \(O_\varepsilon(T^{8-2\delta+\varepsilon})\), globally \(O_\varepsilon(T^{12-2\delta+\varepsilon})\). The strict saving persists in a sufficiently small fixed logarithmic neighborhood. No primality, squarefree or smoothness assumption on \(a\).

## Proof

Write \(s=b+c,\ Q=bc+as,\ t=1+a^2k\). The actual equation \(hQ=ts+a\), with pairwise coprimality, gives
\[
 h\equiv b^{-1}+c^{-1}-a(b^{-2}+c^{-2}+b^{-1}c^{-1})\pmod {a^2}.
\]
Write \(c_2=c_1+ru\) with \(u\ne0\). Since \(r\mid a\), reducing modulo \(r\) shows that \(h_2-h_1=rv\) for an integer \(v\). Reduce the displayed difference modulo \(ar\): terms multiplied by \(a\) cancel because their inverse differences are multiples of \(r\), while \(c_2^{-1}-c_1^{-1}=-ru/(c_1c_2)\). Divide by \(r\) to obtain the stronger congruence
\[
 v c_1(c_1+ru)\equiv-u\pmod a. \tag{2}
\]
Since both \(c_i\) are units, \(g=(u,a)=(v,a)\); also \(v\ne0\) since \(0<|u|\le U<a\). Put \(m=a/g,\ u'=u/g,\ v'=v/g\). Both primed variables are units modulo \(m\), so
\[
 c_1^2+rg u'c_1+u'/v'=0\pmod m. \tag{3}
\]

At each odd \(p^e\Vert m\) dividing \(rg\), the discriminant is a unit, so there are at most two roots. At odd \(p\nmid rg\), completing the square bounds the root count by
\[
 2p^{\min(e,v_p((rg)^2u'v'-4))/2}.
\]
At \(2^e\Vert m\), if \(rg\) is odd the derivative is odd and there are at most two roots. If \(4\mid rg\), completing the square with the shift \((rg/2)u'\) gives an odd right-hand side, so there are at most four. If \(v_2(rg)=1\), the same shift yields the square right-hand side
\[
 (u'/v')\big[((rg/2)^2u'v'-1)\big],
\]
and the bound is \(4\cdot2^{\min(e,v_2(((rg/2)^2u'v'-1)))/2}\). These counts follow by separating the valuation of the square from the lifting of unit roots, including the usual \(2\)-adic unit-root bound.

Let \(n\) be the product of the full prime powers of \(m\) at odd primes \(p\nmid rg\), and the full 2-power only in the last case. Then \(n\mid 2a/\operatorname{lcm}(r,g)\), in particular \(n\le2a/r\). CRT bounds the number of roots of (3) modulo \(m\) by \(X^\varepsilon\sqrt{(n,J)}\), where locally \(J=(rg)^2u'v'-4\) or the exceptional even expression. For each \(d\mid n\), the condition \(d\mid J\) fixes \(v'\) in a single class mod \(d\) for fixed \(u'\), because all relevant linear coefficients are units. From \(\sqrt{(n,J)}\le\sum_{d\mid n,\ d\mid J}\sqrt d\) we get
\[
 \sum_{0<|v'|\le V/g}\sqrt{(n,J)}\ll_\varepsilon X^\varepsilon(V/g+\sqrt n).
\]
Each residue modulo \(m\) gives \(O(1+Cg/a)\ll Cg/a\) physical \(c_1\); there are \(O(U/g)\) nonzero choices of \(u'\). Summing over \(g\mid a\) gives \(\ll X^\varepsilon(C/a)(UV+U\sqrt{2a/r})\). The affine divisor condition is symmetric in \(u',v'\), so averaging them in the opposite order gives the same with \(V\) in place of \(U\). This proves (1).

For the full physical windows \(D\asymp C,L\asymp H\), \(V\gg\sqrt{2a/r}\), so (1) is \(O_\varepsilon(X^\varepsilon C^2H/(ar^2))=O_\varepsilon(T^{12+\varepsilon}/r^2)\). For fixed \(a,k,c\), put \(p_0=t-ah\); the positive divisor projection
\[
 (hc-p_0)Q=t c^2+ac+a^2
\]
allows only divisor-many \(b,h,m\) completions. Multiplying the exceptional-vertex bound by \(K\) gives \(O_\varepsilon(T^{15+\varepsilon}/r^2)\). Summing the divisor-many qualifying \(r\) and then the \(O(T^4)\) choices of \(a\) gives the stated savings. Symmetry handles the other coordinate.

## Scope

Only actual repeated-neighbor configurations with large shared divisors of the coordinate differences are deleted. Distinct low-residue configurations can still carry the generic collision energy. No global bound or full analytic Lean formalization is claimed.
