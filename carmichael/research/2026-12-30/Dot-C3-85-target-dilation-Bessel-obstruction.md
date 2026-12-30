# C3-85 — Target dilation quasi-disjointness and the fixed-test Bessel obstruction

**Status.** Exact structural lemma, independently cross-checked by AI reviewers. This is not a Carmichael counting improvement. In particular it does not imply a signed bound for simultaneously transported tests.

Let \(p\) be an odd prime, and work in \(\mathbf Z/p^3\mathbf Z\), with
\[
\psi(b)=b^{-1}-\tfrac p2 b^{-2},\qquad
\phi(h,k)=h+\tfrac p2h^2-p^2kh.
\]
Let \(B\) be the image under \(\psi\) of the units in an integer interval contained in \([1,N]\), with \(p\le N<p^3\).
Let \(A\) be the image under \(\phi\) of
\[
h=h_0+pv,\quad 1\le h_0\le p-1,\quad V\le v<2V,\quad K\le k<2K,
\]
where \(V,K\) are positive integers, \(2V+1<p\) and \(K<p\).
The parametrizations are injective: the difference of the \(\psi\) values factors into the difference of inverses times a unit; and reduction of \(\phi\) modulo \(p^2\) fixes \(h\), since the coefficient of its difference is \(1+p(h+h')/2\), a unit. Then \(k\) is fixed modulo \(p\). Thus \(|A|=(p-1)VK\).

## 1. Reciprocal spacing

C3-84 establishes pairwise disjointness of \(tB\) for \(1\le t\le R<p/2\) when \(10R^2N<p^2\).
Indeed, if \(\psi(b')=(w/u)\psi(b)\) with \(u,w\) positive and at most \(R\), then
\[
4uwb'-4u^2b+2pu(w-u)\equiv p^2(u^2-w^2)b^{-1}\pmod {p^3}.
\]
The left side is divisible by \(p^2\) and has absolute value less than \(p^2\); it vanishes, and \(p\mid u^2-w^2\) gives \(u=w,b=b'\).
See [C3-84](Dot-C3-84-exact-reciprocal-dilation-spacing.md) for the inverse expansion.

## 2. Target quasi-disjointness

For distinct coprime positive integers \(u,w\le R<p/2\), put \(\tau=w/u\) and \(R_t=\max(u,w)\).
Suppose \(\phi(h',k')=\tau\phi(h,k)\). Substitution gives the exact identity
\[
h'\equiv \tau h+\tfrac p2\tau(1-\tau)h^2+
p^2[\tfrac12\tau^2(\tau-1)h^3+\tau(k'-k)h]\pmod {p^3}.
\]
(The same unit-difference argument ensures that the computed \(h'\) is the unique lift for fixed \(k'\).)
Let \(h_0'\) be the canonical nonzero residue of \(w h_0/u\bmod p\), and
\(J=(wh_0-uh_0')/p\), so \(|J|\le R_t\).
Comparing modulo \(p^2\) and dividing by \(p\) gives
\[
2u v'-2w v-2J\equiv w(u-w)u^{-1}h_0^2\pmod p.
\]
The left side lies in an interval of length \(O(R_tV)\), independently of the varying \(J\). The right-hand coefficient is a unit, so only \(O(R_tV)\) values of \(h_0\) occur. For every \(h_0\), \(h_0'\) and \(J\) are fixed. If \(RV=o(p)\), the range of \(u v'-w v\) has length less than \(p\) for all sufficiently large \(p\), hence at most one integer level is allowed. Coprimality gives \(O(1+V/R_t)\) solutions on that integer line.
The lift modulo \(p^3\) determines \(k'-k\bmod p\) for fixed \(h,h'\), with at most \(K\) pairs in the given interval. Consequently
\[
|\tau A\cap A|\ll K(V^2+R_tV)\ll KV^2
\quad (R\le V,\ RV=o(p)).
\]
A ratio of two distinct integer dilates reduces to coprime \(u,w\), so the same estimate applies to their intersections.
At \(V\asymp p^{1/2}\), \(K\asymp p^{3/4}\), this is \(O(p^{7/4})\) versus \(|A|\asymp p^{9/4}\).

A finite exact modular set check for \(p=31,61,127,251\) reported maximum intersections \(241,612,2844,6977\), respectively; these are only diagnostic and not part of the proof.

## 3. Two fixed-test Bessel inequalities do not give a matched-count gain

Use counting measure on \(\mathbf Z/p^3\mathbf Z\).
The normalized indicators \(\mathbf1_{tB}/\sqrt{|B|}\) are orthonormal, so for fixed \(f\),
\[
\sum_{t\le R}|\langle f,\mathbf1_{tB}\rangle|^2\le |B|\|f\|^2.
\]
For \(A\), the normalized Gram matrix has diagonal 1 and off-diagonal entries \(O(V/p)\); its norm is at most \(1+O(RV/p)=O(1)\) by the row-sum bound. Thus also
\[
\sum_{t\le R}|\langle f,\mathbf1_{tA}\rangle|^2\ll |A|\|f\|^2.
\]
Neither estimate uses a different test for each \(t\). The simultaneous matched count
\[
N_t=\langle\mathbf1_{tB}*\mathbf1_{tB},\mathbf1_{tA}\rangle
\]
equals \(N_1\) for every unit \(t\), by the additive group automorphism. Summing unmatched convolutions changes the problem and its size.

Here is an exact abstract countermodel to an inference from even simultaneous exact disjointness. Take \(L=\lfloor p^{5/4}\rfloor\), \(W=\lfloor p^{9/4}\rfloor\ge2L\), \(R=\lfloor p^\epsilon\rfloor\) with \(0<\epsilon<3/8\), and \(M=2RW\). For sufficiently large primes \(5R^2W<p^3\).
Set
\[
B_0=[M,M+L-1],\qquad A_0=[2M,2M+W-1]
\]
in the additive group. No scaled interval wraps; adjacent containing intervals for \(tB_0\) are disjoint by \(M-t(L-1)>0\), and those for \(tA_0\) are disjoint by \(2M-t(W-1)>0\). Both exact dilate families are pairwise disjoint. However \(B_0+B_0\subseteq A_0\) and the matched count is \(L^2\). If multiples of \(p\) are removed from all base sets, the matched count is still \(L^2(1-O(1/p+1/L))\), since for each unit \(x\), at most \(L/p+1\) choices of \(y\) have \(p\mid x+y\).

These intervals are not actual \(\psi,\phi\) images. They refute only a general implication from support disjointness, not the actual arithmetic conjecture. Any application to the critical Carmichael count needs additional signed information on the transported arithmetic factors.
