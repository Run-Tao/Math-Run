# Paired orientations: all nontrivial polar data and near-square-root Fourier agreement in one model

This strengthens the *selection* in the fixed-prime-subset note. Set \(N_0=2,\ K_j=j+4,\ N_j=N_{j-1}^{K_j}\) for \(j\ge1\); these are powers of 2. Use the same guard \([N_j-N_{j-1},N_j]\), leave single-prime interior orbits untouched, and give the winner of a double-prime orbit weight \(2\log p\). In particular the support is still a fixed density-one prime subset missing all \(N_j\), by the same elementary upper sieve, whose prefix bound is independent of \(N\).

Write \(N=N_j,\ L=N_{j-1},\ M_j=\operatorname{lcm}(1,\ldots,j)\). Within each residue class \(r\bmod M_j\), sort the double-prime orbit representatives \(x=\min(x,N-x)\) in increasing order and pair them consecutively. Give the two orbits in each adjacent pair **opposite signs**, using independent fair signs only from group to group. A final unmatched orbit, if any, gets its own fair sign. These are two-prime or four-prime groups. Every individual paired prime is still retained with probability one half, its expected weight being \(\log p\). Changing the dependence in this way does not undo any target hole.

## Spectral, AP and Mellin-prefix estimates

Let \(D=F-\vartheta_0\), where \(\vartheta_0(n)=(\log n)\mathbf1_{\mathbb P}(n)\). Each independent sign contributes a coefficient of size at most \(4\log N\) against any modulus-one bounded test. For a prefix \(t\) there are at most \(H_N(t)\) contributing groups of interior entries; in a single residue class modulo an arbitrary \(q\) there are also at most \(t/q+1\). A contributing group must contain at least one of the tested entries; distinct groups are disjoint. Therefore the previous grid/union argument (including all characters \(\chi\bmod q\) and all real \(\tau\) in the mixed-twist addendum) applies. Now \(\log N=K_j\log L\le K_j\log t\) and \(K_j\ll\log\log(9t)\), since \(\log L=(\log2)\prod_{i<j}(i+4)\). In the per-block estimates this costs at most a factor \(K_j^{3/2}\). Summing the completed blocks, whose endpoints grow at least as fourth powers, plus one partial block, gives a selection with
\[
 \sup_\alpha\max_{t\le X}\Big|\sum_{n\le t}D(n)\chi(n)n^{i\tau}e(n\alpha)\Big|
 \ll (\log\log(9X))^{5/2}\sqrt{X\log(6Xq(2+|\tau|))}
\]
and
\[
 \sum_{q\le\sqrt X}\max_{a\bmod q}\max_{t\le X}
 \left|\sum_{n\le t,\,n\equiv a(q)}D(n)\right|
 \ll X^{3/4}(\log(3X))^{3/2}(\log\log(9X))^{3/2}.
\]
The deterministic guard is active only when \(t\asymp N\); as \(L=N^{1/K_j}\), it is absorbed in the displayed estimates. The full range of \(q,\tau\) is allowed with the indicated logarithmic complexity term. This selection is independent of the next analytic estimates, which hold for **every** group sign choice.

## Local uniform convergence to the left of the critical line

Fix a character \(\chi\bmod q\) and a compact set \(\mathcal K\subset\{\Re s>0\}\) with \(\Re s\ge\epsilon>0\). Eventually \(q\mid M_j\), so \(\chi(x)\) and \(\chi(N-x)\) are separately constant on each ordered list of representatives. Put \(h_s(u)= (\log u)u^{-s}\). For two consecutive representatives \(x_1,x_2\), their weighted Dirichlet contributions are, up to the common sign,
\[
 \chi(r)(h_s(x_1)-h_s(x_2))-
 \chi(N-r)(h_s(N-x_1)-h_s(N-x_2)).
\]
In each fixed residue class the intervals connecting paired \(x\)'s are disjoint, as are those connecting their reflections. The total absolute value of complete pair differences is bounded by twice the variation of \(h_s\) on \([L,\infty)\):
\[
 \int_L^\infty |h'_s(u)|\,du
 \le\int_L^\infty u^{-1-\epsilon}(1+|s|\log u)\,du
 \ll_{\mathcal K} L^{-\epsilon}\log(3L).
\]
Any prefix endpoint can split at most one adjacent interval on each side in each residue list. The single unmatched orbit and these split terms cost at most a constant times \(\sup_{u\ge L}|h_s(u)|\ll_{\epsilon}L^{-\epsilon}\log(3L)\) per residue. Hence every partial interior block sum costs
\(O_{\mathcal K}(M_jL^{-\epsilon}\log(3L))\), uniformly in its signs. Since \(M_j\le j!=L^{o(1)}\), these bounds are summable over \(j\). The absolute guard contribution per block, including any partial guard, is
\[
 O\big((L+1)\log N\,(N-L)^{-\epsilon}\big)
 \ll_{\epsilon} K_j\log(3L) L^{1-\epsilon K_j},
\]
summable for every fixed \(\epsilon>0\). Finitely many blocks with \(q\nmid M_j\) cause no issue. The **ordinary**, naturally ordered Dirichlet series
\[
 H_\chi(s)=\sum_{n\ge1}D(n)\chi(n)n^{-s}
\]
therefore converges locally uniformly and is holomorphic in the entire open half-plane \(\Re s>0\). The argument also gives \(H_\chi(\sigma+it)\ll_{q,\epsilon,B}(1+|t|)\) on each strip \(\epsilon\le\sigma\le B\). It establishes no continuation on \(\Re s=0\).

## Precise zero-data implication

Restore unchanged proper-prime-power weights by setting \(W=F+\Lambda\,\mathbf1_{\{p^k:k\ge2\}}\). In \(\Re s>1\) the Euler-product identity for the **actual** Dirichlet \(L\)-function gives
\[
 \sum_{n\ge1} W(n)\chi(n)n^{-s}=-\frac{L'}{L}(s,\chi)+H_\chi(s).
\]
Thus the left side has a meromorphic continuation sharing the principal part of the true logarithmic derivative at **every** pole in \(\Re s>0\), including all its nontrivial critical-strip zeros as poles with their proper residues. For \(F\) alone one must separately account for the true prime-power series. The equality does not equip \(W\) with an Euler product, force its holomorphic remainder to vanish, or permit an uncontrolled contour shift or limit near the boundary.

Yet \((F*F)(N_j)=0\), and \((W*W)(N_j)\ll\sqrt{N_j}\log N_j\): every surviving term uses at least one proper prime power. The total such weight to \(N\) is \(\sum_{k\ge2}\vartheta(N^{1/k})\ll\sqrt N\), by the elementary Chebyshev upper bound and the negligible \(k\ge3\) part. All other individual weights are at most \(2\log N\); count both possible positions. This is not a claim about the binary convolution of the actual primes. It isolates information not encoded by these one-variable tests and polar parts alone.
