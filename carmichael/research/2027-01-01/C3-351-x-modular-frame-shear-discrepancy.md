# Equidistribution of individual modular-frame shears and its limitation in the joint path

January 1, 2027. A test-specific arithmetic lemma toward the deterministic affine-Hecke path problem. It proves modular-inverse shear discrepancy on unmasked one-parameter intervals, not the pair Siegel covariance or the centered x variance.

## Exact modular frame at a center

For an actual center \(x=(1+a^2k)/h-a\), put \(D=1+a^2k\) and initially suppose \((D,h)=1\). Choose \(0\le u<h\) with \(uD\equiv1\pmod h\), and let \(v=(1-Du)/h\). The integer matrix with columns \((h,-D)^{\mathsf T}\) and \((u,v)^{\mathsf T}\) has determinant 1. At this center the ordinary normalized lattice matrix appearing in the Haar calculation is \(G=\operatorname{diag}(a/H,H/a)n(x+a)\). The chosen basis obeys the exact identity
\[
 G\begin{pmatrix}h&u\\-D&v\end{pmatrix}
 =\begin{pmatrix}a h/H&a u/H\\0&H/(a h)\end{pmatrix}.
\]
Thus its modular shear parameter is precisely \(u/h=\overline D_h/h\). This describes a genuine coordinate of the actual path, not a freely randomized shift.

## 1. Varying the label a with fixed h,k

Assume for the following simple uniform formulation that \(h\) is squarefree and \((k,h)=1\). Let \(I\) be any interval of integers of length at most \(O(A)\), and let \(I^*=\{a\in I:(1+ka^2,h)=1\}\). For every interval \(J\subset\mathbb R/\mathbb Z\),
\[
 \left|\#\left\{a\in I^*:
      \overline{1+ka^2}_h/h\in J\right\}
       -|J|\,|I^*|\right|
 \ll_\epsilon X^\epsilon \sqrt h .                     \tag{1}
\]
Completion proves the bound needed for Erdős--Turán. For integer frequencies \(\ell,n\), consider
\[
 S_h(\ell,n)=\sum_{\substack{a\bmod h\\(1+ka^2,h)=1}}
     e_h\!\left(\ell\,\overline{1+ka^2}+n a\right).
\]
At an odd prime \(p\mid h\) with \(p\nmid\ell\), the rational function \(\ell/(1+kX^2)+n X\) has distinct simple poles over the algebraic closure, since \(p\nmid k\); it is not Artin--Schreier-degenerate. The standard Weil bound for rational additive sums therefore gives \(O(\sqrt p)\) uniformly in \(n\). One primary reference is T. Cochrane and C. Pinner, *Using Stepanov's method for exponential sums involving rational functions*, J. Number Theory **116** (2006), 270--292, Theorem 1.1 (author PDF https://www.math.ksu.edu/~cochrane/research/stepmix.pdf). The general theorem applies because the simple pole orders are prime to p, and the number and degrees of all poles, including infinity, are bounded independently of the parameters. If \(p\mid\ell\) use the trivial bound \(p\); the prime 2 costs only an absolute factor. Chinese remainder factorization gives
\[
 |S_h(\ell,n)|\ll_\epsilon X^\epsilon
      \sqrt{h\,(\ell,h)} .
\]
Here the bounded-degree constants to the power \(\omega(h)\) are absorbed in \(X^\epsilon\).

Complete the interval \(I\) modulo \(h\). The sum of absolute Fourier coefficients of an interval of length \(O(A)\) is \(O(h\log(2h))\), using the elementary geometric-series estimate; in adjacent boxes \(A\ll h\). Hence the incomplete nonzero-frequency sum over \(I^*\) obeys the same bound with \(X^\epsilon\) enlarged. Erdős--Turán with cutoff \(h\) yields (1), because
\[
 \sum_{1\le\ell\le h}\frac{\sqrt{(\ell,h)}}{\ell}
 \le \sum_{d\mid h} \sqrt d \sum_{1\le m\le h/d}\frac1{dm}
 \ll_\epsilon X^\epsilon .
\]
The \(|I^*|/h\) term in Erdős--Turán is harmless. If desired, \(|I^*|\) itself is the expected local unit density times \(|I|\) up to divisor-many error, by CRT inclusion-exclusion using at most two excluded roots per odd prime. The density is bounded below by \(X^{-\epsilon}\).

The proof applies equally to an arithmetic progression in a of step coprime to h, since substitution into the rational function preserves simple poles modulo the good primes and interval completion then uses its progression index. Smooth bounded normalized weights in a are allowed by partial summation. With bad primes or prime powers collected into a factor \(h_{\rm bad}\) coprime to the remaining squarefree good part, the same proof using the trivial complete bound on the bad factor gives \(O_\epsilon(X^\epsilon\sqrt{h h_{\rm bad}})\); no power saving is promised when that factor is large.

For adjacent scales the main unmasked squarefree bound is nontrivial by a power, since \(A/\sqrt H=\sqrt{B/K}\gg1\). It is an absolute discrepancy bound, not a claim of uniform positive density on arbitrarily tiny subintervals.

## 2. Varying h with fixed a,k

For any positive integer \(D=1+a^2k\) (not necessarily squarefree), reciprocity gives
\[
 \overline D_h/h\equiv-\overline h_D/D+1/(Dh)\pmod1
 \qquad ((D,h)=1).
\]
Thus over an interval \(h\asymp H\) with unit mask \((h,D)=1\), its shear discrepancy in any circular interval \(J\) is
\[
 O_\epsilon(X^\epsilon\sqrt D).
\]
Indeed complete the ordinary inverse sum modulo D, and use the classical Kloosterman bound valid for arbitrary modulus,
\(|S(m,n;D)|\le\tau(D)\sqrt{D(m,n,D)}\).
For a precise modern primary paper quoting this standard bound in equation (1.2), see *Bounds for Kloosterman sums on GL(n)*, Math. Ann. (https://link.springer.com/article/10.1007/s00208-023-02777-6). The identical divisor-harmonic argument with Erdős--Turán proves the discrepancy for \(-\overline h_D/D\). The correction \(1/(Dh)\) changes a fixed circular interval count by at most \(O(1)\): the inverse residues have spacing \(1/D\), are distinct because the h-interval is shorter than D, and the shift is \(o(1/D)\). Since \(H/\sqrt D\asymp\sqrt K\,\rho\gg1\), this too is a power saving on the full interval. Progression restrictions in h of step coprime to D and slowly varying weights are allowed by the same argument if the resulting interval has useful length.

## 3. Exact joint-test obstruction to a naive transfer

For another label \(a'\), let \(d=a-a'\), \(P_0=D-d h\). A near second center \(D'/h'-a'\) determines the small integer
\[
 \delta=hD'-P_0h',\qquad |\delta|\lesssim H^2/P .
\]
Using \(uD\equiv1\bmod h\) and \(v_0=(D u-1)/h\), its exact parameterization is
\[
 h'=n h-u\delta,\qquad
 D'=P_0 n-(v_0-d u)\delta .
\]
Indeed the first follows from \(\delta\equiv-Dh'\pmod h\); substitution in the exact determinant gives the second. In addition to the positive boxes and the radial signed weight, the second affine lattice requires
\[
 P_0 n-(v_0-d u)\delta\equiv1\pmod{a'^2}.
\]
This explicitly explains why unweighted equidistribution of \(u/h\) does not imply the affine-Hecke path covariance: the second test also uses the integral companion \(v_0\), \(D\), and \(d\) in a congruence modulo \(a'^2\), which is not a bounded-variation test of the single shear on a fixed compact scale. The combined modulus is of order \(h a'^2\) in the generic coprime case, and its square root is far larger than A, so naïve joint completion loses the one-modulus power saving. Freezing the \(D=1+a^2k\) dependence modulo \(a'^2\) locally requires a length scale of order \(A/K\), at which the single-shear discrepancy \(O(\sqrt H)\) already ties the available interval length at balance, because
\[
 \frac{A/K}{\sqrt H}=\frac{\sqrt B}{K^{3/2}} .
\]
Moreover the thin strip width \(\gamma\asymp K/(B C_0)\) is much smaller than macroscopically fixed shear intervals; an error \(O(\sqrt H)\) need not resolve such a rare-event window. These are limitations of direct use of (1), not impossibility statements for more delicate congruence-specific dispersion.

Thus the individual modular-frame distribution has an unconditional power estimate and respects the actual affine chart. The joint weighted path-versus-Haar covariance still needs a different averaged arithmetic cancellation retaining the displayed congruence. No generic centered x variance or global C3 exponent is inferred.


Independent mathematical cross-check passed the exact frame, rational inverse completion, inverse reciprocity and joint congruence. Individual unmasked discrepancy is not a path covariance transfer.
