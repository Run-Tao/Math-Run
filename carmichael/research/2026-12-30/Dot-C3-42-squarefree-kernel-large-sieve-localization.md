# Dot-C3-42 — Quadratic large-sieve localization to small squarefree kernels

30 December 2026. Independently reviewed high-kernel saving and precise circularity obstruction at the new critical box, not an improvement of the unconditional candidate.

At \(X=T^{35}\), \(A=T^4,B=C=T^5,M=T^7\). Let \(w(\Delta)\) count the positive-discriminant relaxed candidates as in C3-24/C3-41. We have proved \(w(\Delta)\ll X^\varepsilon M\), \(\sum_\Delta w(\Delta)\ll X^\varepsilon MC\), and \(0<\Delta\ll C^2\). Write \(\Delta=dv^2\) with \(d\) positive squarefree and define \(N_d=\sum_v w(dv^2)\).

For \(d\asymp D\),
\[
N_d\ll_\varepsilon X^\varepsilon MC/\sqrt D,\qquad
E_{\rm sf}(D)=\sum_{d\asymp D}N_d^2
\ll_\varepsilon X^\varepsilon(MC/\sqrt D)\sum_{d\asymp D}N_d
\ll_\varepsilon X^\varepsilon T^{24}/\sqrt D .
\]
Here these are **squarefree-kernel** weights, not the distinct-discriminant energy of C3-24. In particular the previously established upper bound \(\sum_\Delta w(\Delta)^2\ll M^2C X^\varepsilon\) cannot simply be inserted in the quadratic large sieve with the same value after collapsing the square factors.

Let \(P\asymp A=T^4\), and \(\mathcal P\) be odd prime probes in \([P,2P]\). For a positive discriminant, \(\chi_{pr}(h^2\Delta)\) equals \(\chi_{pr}(d)\) except when \(p\) or \(r\) divides \(hv\); each candidate has at most \(O(\log X/\log P)\) such probes. After summing all ordered pairs and dividing by \(|\mathcal P|^2\), the replacement costs at most \(X^\varepsilon MC/P\). This covers also the convention excluding probes that divide \(2h\).

Use [D. R. Heath-Brown, *A mean value estimate for real character sums*, Acta Arithmetica 72 (1995), Theorem 1](https://doi.org/10.4064/aa-72-3-235-275), the quadratic large sieve for squarefree arguments and squarefree odd moduli. Separate odd \(d\) and \(d=2d'\); the factor \((2/pr)\) has modulus one. The ordered modulus products \(pr,\ p\ne r\) have multiplicity two. Cauchy--Schwarz and the prime-probe count therefore give
\[
\frac1{|\mathcal P|^2}\sum_{p\ne r\in\mathcal P}
\left|\sum_{d\asymp D} N_d\chi_{pr}(d)\right|
\ll_\varepsilon X^\varepsilon
\sqrt{\left(1+\frac{D}{P^2}\right)E_{\rm sf}(D)}.
\]
At the critical box this is
\[
\ll_\varepsilon X^\varepsilon
\begin{cases}
T^{12}D^{-1/4},&1\le D\le T^8,\\
T^8D^{1/4},&T^8\le D\ll T^{10}.
\end{cases}
\]
Hence every fixed power range \(d\ge T^\delta\), \(\delta>0\), has a strict power saving in the normalized signed average, after dyadic summation. If negative \(\Delta\) is retained, split off its sign as another unit factor in the Jacobi character; zero discriminants have zero character. The positivity-truncated calculation above suffices for an upper sieve restricted to positive discriminants.

**The remaining obstruction is the small squarefree-kernel mass.** In particular \(N_1\) counts positive square discriminants in the relaxed candidate set and bounds the desired actual count. A quadratic large-sieve bound for the nonsquare kernels alone gives no power saving for \(N_1\): in the square sieve the \(d=1\) contribution has essentially the same coefficient as the square count on the left. Removing it from the right simply cancels the term one wants to bound. A further argument using the actual Korselt arithmetic (not just the raw candidate mass or distinct-discriminant energy) is needed.

For a local signed-average saving \(T^{-4\eta}\) with \(0<\eta\le3/8\), the above high-kernel bound can handle \(D\ge T^{16\eta}\); it would then suffice to bound the remaining low-kernel energy by \(X^\varepsilon T^{24-8\eta}\) when the cutoff is at most \(T^8\). For the local endpoint at this box one only needs \(\eta=1/12\); this is in the stated range. The displayed large-sieve bound by itself does not give a saving exceeding \(T^{3/2}\) across the whole high-kernel range. Such an estimate already implies \(N_1\ll X^\varepsilon T^{12-4\eta}\), so it is not a weaker unproved input to be assumed casually. No positive uniform \(\eta\) or smaller global exponent is proved by this localization. Internal independent review completed.
