# Dot-C3-38 — Global transfer of the balanced determinant method to 12/35

30 December 2026. **Unconditional upper-bound proof candidate**
\[
\boxed{ C_3(X)\ll_\varepsilon X^{12/35+\varepsilon}. }
\]
This is a new internally cross-reviewed candidate, not an externally peer-reviewed result. No prime-distribution conjecture, RH, GRH, or unproved short-arc estimate is used. It builds on the previously reviewed V2.1 counting argument, the adaptive lattice conditions checked in the independent Codex contribution, and the new composite-modulus determinant method in C3-37.

## 1. Live exponent region

Use \(A=X^\alpha,B=X^\beta,C=X^\gamma,M=X^\mu\), with \(0\le\alpha\le\beta\le\gamma,\ \mu\ge0\) and \(Y_0=\alpha+\beta+\gamma+3\mu\le1\). Write
\[
\begin{gathered}
F=\gamma+\mu,\quad B_1=\beta+\mu,\ B_2=\alpha-\beta+2\mu,\quad
U=2\alpha+2\mu/3,\quad V=\alpha+(\beta+\gamma)/3+2\mu/3,\\
R=\alpha/6-\beta/2+2\gamma/3+3\mu/2,\quad E=\alpha/2-3\beta/2+5\mu/2,\quad
L_1=3\alpha,\quad L_2=\alpha+2F/3.
\end{gathered}
\]
Put \(z_0=12/35\). As in [C3-27](Dot-C3-27-localized-improvement-criterion.md) and the independent [Codex-04 technical range audit](https://github.com/Run-Tao/Math-Run/blob/9099df9b5be3b5a4796e78201c9f562a786a2583/carmichael/research/codex/C3-Codex-04-conditional-arc-transfer.md), dispose of the old divisor-bound sectors \(M\ge BC\), the \(BC\) term, and boxes where either \(B_1\), \(B_2\), or \(\max(U,V)\) is at most \(z_0\). The old square-sieve chart (C3-14/C3-25) supplies \(R\) on the remaining relevant boxes, with raw \(F\) fallback if \(E\ge F\); we may assume \(R,F>z_0\).

The exact identities
\[
18R=24Y_0-45B_1-7L_1-12(\gamma-\beta)
=24Y_0-31B_1-21V-5(\gamma-\beta)
\]
imply \(L_1,V\le z_0\) when \(R,B_1\ge z_0\); hence \(U\ge z_0\) in the live region. The independent Codex-04 audit established the full original lattice argument at this lower target, with adaptive cutoffs
\[
G_0=X^{B_2-z_0+1/1000},\qquad S_0=X^{2(F-z_0)+1/1000}.
\]
Specifically, on \(\min(B_1,B_2,U,R)\ge z_0\) the original width, minor, horizontal CRT, vertical uniqueness and zero-resultant margins are respectively at least \(1/35,1/70,3/70,1/70,14/225\); the CRT cutoff loss is only \(5/2000\). The two deleted sectors have bounds \(X^{z_0-1/1000+\varepsilon},X^{z_0-1/2000+\varepsilon}\). Thus the old lattice terms \(L_1,L_2\) are valid at \(z_0\). If \(L_2\le z_0\) there is nothing left. The raw branch \(E\ge F\) with \(L_2\ge z_0\) is also already disposed of by \(16F=24Y_0-33B_1-21L_2-6(E-F)\).

It remains to work on the compact five-vertex polytope
\[
\mathcal P=\{\min(B_1,B_2,U,R,L_2)\ge z_0,\ 0\le\alpha\le\beta\le\gamma,\ \mu\ge0,\ Y_0\le1\}.
\]
The strict technical margins here do **not** follow from merely extrapolating the old \(58/169\) proof. They were independently checked down to \(z_0\) in Codex-04 (its short-arc hypothesis is unrelated to and not used in the new determinant proof).

## 2. Subdivision of a full-rank cell

Use the affine lattice of [C3-36](Dot-C3-36-high-carry-lattice-unbalanced.md), or equivalently the original \((b,c,h)\) coordinate version in V2.1 (the change \((b,c,h)\leftrightarrow(b,b+c,h)\) is unimodular before scaling and has uniformly bounded scaled distortion because \(B\le C\)). Retain the original line exceptions and large-support deletions with the preceding adaptive cutoffs.

Put
\[
Z=\frac{CM}{A^3}=X^{F-3\alpha},\qquad r_0=Z^{-1/3},\qquad L=Z^{1/4}.
\]
On \(\mathcal P\) one has \(Z\ge1\). The second-minimum estimate in V2.1/C3-36 remains valid and gives \(\sum_{\rm cells}\lambda_2^{-1}\ll_\varepsilon X^\varepsilon A^3 Z^{1/3}\). Here the scaled affine boxes have uniformly bounded diameter. Let \(R_i=\lambda_i^{-1}\), sorted with \(R_1\ge R_2\ge R_3\); by Minkowski's successive-minima theorem \(R_1R_2R_3\asymp Z\). The shortest lattice vector is primitive in the lattice. Projecting perpendicular to it and using a reduced rank-two basis, then lifting by subtracting nearest multiples, gives an integer basis whose point coordinates relative to an occupied anchor lie in intervals of lengths \(O(R_1),O(R_2),O(R_3)\) separately (see C3-37 for the basis construction). The projected coordinate estimates are \(O(R_2),O(R_3)\); the shortest-vector coordinate is \(O(R_1)\) after the nearest-multiple lifts.

The original line estimates (after the already counted exceptional sectors are deleted) bound the occupied points by
\[
X^\varepsilon(1+R_2+R_2R_3).
\]
This estimate also handles cells where one or more minima exceed the scaled box diameter. In particular the first two terms, summed over all cells, cost \(X^\varepsilon A^3(1+Z^{1/3})\).

If \(R_3<L\), then \(R_2R_3\ll\sqrt{Z\,R_3}\ll Z^{5/8}\), because \(R_1\ge R_2\) and their product with \(R_3\) is \(\asymp Z\). So these cells are covered by the original line proof.

If \(R_3\ge L\) (and hence all \(R_i\ge L\ge1\)), subdivide each of the three integer coordinate intervals into intervals of length \(O(L)\), obtaining \(O(Z/L^3)\) subboxes. In each nonempty subbox choose an actual anchor and translate the integer coordinates to it; this preserves the lattice, the integer polynomial \(R_0=(hQ-s-a)/a^2\), its cubic coefficient divisibility by \(a\), and \(s\bmod a\). Each subbox satisfies precisely the hypotheses of C3-37 with coordinate size \(O(L)\), instead of the whole-cell longest scale. Under the finite determinant margins checked below, each subbox costs \(O_\varepsilon(L^{3/2+\varepsilon})\). Thus its entire cell costs \(X^\varepsilon Z/L^{3/2}=X^\varepsilon Z^{5/8}\).

The two cases are exhaustive, including \(Z\asymp1\); constants and integer interval endpoints are harmless. Since \(Z^{1/3}\le Z^{5/8}\), the global contribution of the first two line terms is also absorbed in \(X^\varepsilon A^3 Z^{5/8}\).

## 3. Large gcd and constant-s support

Let \(g=(a,s_0)\), constant in a residue cell. Choose \(G=X^{1/500}\). The cells with \(g>G\) number at most \(X^\varepsilon A^3/G\): for each \(a\) and unit \(b_0\bmod a\), count \(s_0\) divisible by some divisor \(d\mid a,\ d>G\); the number is at most \(a\tau(a)/G\). The third term in the old line budget \(R_2R_3\ll Z^{2/3}\) follows from \(R_1\ge R_2\ge R_3\). Thus large-gcd cells cost \(X^\varepsilon A^3Z^{2/3}/G\) in addition to the already controlled \(1+R_2\) terms. No asymptotic small-gcd assumption about actual triples is needed.

For small-gcd cells, the C3-37 variable \(Y=gk\) and modulus \(a'=a/g\) satisfy modulus exponent at least \(\theta=\alpha-1/500\) and extra-coordinate exponent at most \(\kappa=\mu-\alpha+1/500\). The coordinate size exponent in a subbox is \(\lambda=(F-3\alpha)/4\). These are the precise determinant comparison parameters in Section 2 of C3-37.

The constant-s plane determinant in C3-37 needs primes coprime to \(a\). The original line proof retains
\[
s_*\ =\prod_{\substack{p\parallel s\\p\nmid a}}p\ \gg\ s/(G_0 S_0^{3/2}).
\]
We can use just this squarefree support in the constant-plane determinant, which already suffices; there is no need to retain the larger full prime-power support of C3-36. Its logarithmic exponent is at least
\[
\zeta_*=\gamma-B_2-3F+4z_0-5/2000.
\]
Use the degree-ten constant-plane determinant, whose total degree sum is 440 and whose valuation is 54 per modulus exponent. The strict inequality \(54\zeta_*>440\lambda\) is checked below. Thus neither nonprimitive residue cells nor constant-s plane factors require an unverified density condition.

## 4. Exact global certificate

The three new counting terms have normalized exponents
\[
B_{\rm new}=3\alpha+\tfrac58(F-3\alpha)=\frac{9\alpha+5F}{8},
\qquad B_{\rm rank}=2\alpha+F/3,\qquad B_{\rm gcd}=L_2-1/500.
\]
All are at most \(z_0\) on \(\mathcal P\). For example, the exact identity
\(72B_{\rm new}=96Y_0-133B_1-3L_2-72R-(\gamma-\beta)\)
implies \(B_{\rm new}\le12/35\) immediately; the finite vertex certificate also checks the other two terms. In particular \(L_2\le542/1575\), so \(L_2-1/500<z_0\).

The exact five vertices of \(\mathcal P\) are
\[
(4/35,1/7,1/7,1/5),\quad(26/245,36/245,39/245,48/245),\quad
(8/75,26/175,17/105,34/175),
\]
\[
(42/395,82/553,63/395,108/553),\quad
(108/1015,30/203,162/1015,198/1015).
\]
The companion [exact rational Python certificate](C3-Balanced-Subdivision-Certificate.py) enumerates all four-active-constraint choices and tests the inequalities at these vertices. It also calculates the monomial totals of C3-37 from scratch, with no floating-point operations.

The minimum strict log-exponent margins for the dimension-three \(D=200\), dimension-two \(D=10\), and constant-plane \(D=10\) determinant comparisons on this polytope are, respectively,
\[
\frac{3983493446}{6125}>0,\quad \frac{409}{196}>0,\quad \frac{19557}{9800}>0.
\]
These finite-degree inequalities suffice, so no use of asymptotic monomial-density constants is required. Here the dimensional determinant parameters are exactly \((\lambda,\kappa,\theta)\) from Section 3. Equality in the final maximum occurs at \((4,5,5,7)/35\), where \(Z\asymp1\); the determinant subboxing formula still gives \(O(1)\) points per retained cell plus the original rank and exceptional terms.

The certificate was independently recomputed in two implementations and the published Python source was actually run successfully by the coordinating reviewer. Its SHA-256 is \(\texttt{6bb7fbc5f1f29bcfcfda9aa7e923eaffb198d04b89639426396999dec73294a9}\). This is a finite arithmetic check, not a machine-formalization of the analytic proof.

## 5. Conclusion and limitations

Adding the old deleted sectors, all lattice cases, and the previously disposed divisor/sieve branches gives \(O_\varepsilon(X^{12/35+\varepsilon})\) on every relevant dyadic box. The usual logarithmic number of boxes is absorbed in \(\varepsilon\). Consequently the candidate improves \(58/169\) to \(12/35\), approximately \(0.342857142857\).

The new argument does not assume the unproved short-arc estimate of Codex-03/04; it reaches the same exponent by the determinant method. The boundary point above remains a genuine next obstruction: \(12/35-1/3=1/105\), and the current subdivision does not improve that boundary or establish the full endpoint. No result on infinitude follows from this upper bound.

**Review status:** the local determinant construction, basis and subdivision, prime-power and plane issues, old lattice range, and global rational transfer have received independent internal mathematical cross-checks by multiple AI reviewers. The candidate requires external expert review. No claim of journal publication or formal Lean verification of the analytic theorem is made.
