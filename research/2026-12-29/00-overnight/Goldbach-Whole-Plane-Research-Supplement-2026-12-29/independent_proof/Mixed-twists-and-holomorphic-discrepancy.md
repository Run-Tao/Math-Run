# Mixed character, Mellin and additive twists

This addendum strengthens the sign selection of the fixed density-one prime subset proof. The strengthened existential choice need not be the particular finite demonstration sign vector in the accompanying numerical report.

Write \(D=F-\vartheta_0\) as in the main note. The **same single set and weight can be chosen** so that for every integer \(q\ge1\), every Dirichlet character \(\chi\pmod q\), every \(\tau\in\mathbb R\) and \(X\ge3\),
\[
 \sup_\alpha\max_{t\le X}\left|\sum_{n\le t}D(n)\chi(n)n^{i\tau}e(n\alpha)\right|
 \ll \sqrt{X\log(6Xq(2+|\tau|))}\,\log\log(9X).
\]
In particular, any fixed polynomial ranges for conductor/modulus and archimedean height preserve the original square-root scale and logarithmic powers (changing the constant).

**Proof.** In the proof's block \(N=L^4\), use the same grid \(h/N^3\) for \(\alpha\) and the additional grid \(k/N^3\) for \(\tau\), with **every integer \(k\)**. Multiply individual summands by \(\chi(n)n^{ik/N^3}\). This changes neither the unit magnitude bound nor the count of at most \(H_N(t)\) active two-prime orbits. In the complex Hoeffding inequality allocate per-test failure probability
\[
 cN^{-6}(1+q)^{-4}(1+|k|)^{-2}.
\]
There are \(O(N^4)\) pairs of prefixes and additive grid positions and at most \(q\) characters at modulus \(q\). Summing the displayed allocation over these and all \(q,k\) gives probability \(<1/8\) for sufficiently small absolute \(c\). Leave another \(1/8\) for the AP prefix tests in the main proof. The permitted error threshold is a constant times
\[
 \log N\sqrt{H_N(t)(\log(3N)+\log(2q)+\log(2+|k|))}.
\]
The deterministic derivatives in the two frequencies are \(O(N^2\log N)\) and \(O(N\log^2N)\), respectively. Passing to arbitrary real frequencies adds \(O(\log^2N/N)\). For a nearest grid numerator \(k\), \(\log(2+|k|)\ll\log(3N)+\log(2+|\tau|)\). Use (1) of the main note, \(\log N\le4\log t\), and the same negligible guard. In the summation over completed blocks the logarithmic factor is nondecreasing with the endpoint; square roots of their endpoints form a rapidly decreasing sequence backwards. This gives the stated uniform bound, including maxima over earlier prefixes.

**Holomorphic discrepancy.** For each character, \(H_\chi(s)=\sum_{n\ge1}D(n)\chi(n)n^{-s}\) is holomorphic in \(\Re s>1/2\), by Abel summation and locally uniform convergence there. To bound a vertical line, use the twisted prefix bound with \(\alpha=0,\tau=-\Im s\), and Abel-integrate only the real kernel \(x^{-\Re s}\). For \(\Re s\ge1/2+\epsilon\) this gives
\[
 H_\chi(s)\ll_\epsilon 1+\sqrt{\log(2q(2+|\Im s|))}.
\]
Uniformity follows by the integral of \(x^{-\sigma-1/2}\sqrt{\log(6xq(2+|\Im s|))}\log\log(9x)\) times \(\sigma\) for \(\sigma\in[1/2+\epsilon,2]\); for larger \(\sigma\) use absolute convergence. The proper-prime-power series for \(-L'/L(s,\chi)\) is absolutely locally convergent on this same open half-plane, bounded for \(\Re s\ge1/2+\epsilon\). Consequently the weighted Dirichlet series of \(F\), initially absolutely convergent at \(\Re s>1\), continues meromorphically as \(-L'/L(s,\chi)+G_\chi(s)\), with \(G_\chi\) holomorphic in \(\Re s>1/2\) and bounded there away from the boundary as above. All poles and residues strictly to the right of the critical line coincide. This conclusion is about singular parts, not equality of functions, Euler products, critical-line residues, or the complete explicit formula.
