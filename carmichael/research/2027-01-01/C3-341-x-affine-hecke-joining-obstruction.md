# C3-341: Affine Hecke-type joining for x centers: exact tests and a limitation of uniform mixing

January 1, 2027. Structural reformulation of the centered x covariance in C3-323. The joining, congruence-index calculation, finite shift factorization, and generic-test obstruction below are exact. No effective equidistribution theorem for the required thin Siegel tests is asserted.

## 1. Exact affine-lattice tests

Use \(H=A^2K/B\), \(P\asymp H C_0\), \(C_0=R/B\), and let
\[
 \gamma_a=H^2/(P a^2)\asymp\gamma:=K/(B C_0)\ll1.
\]
For fixed \(a\) define
\[
 \tau_a(x)=\frac{x+a}{a^2},\quad \lambda_a=\frac1{a^2},\quad
 n(t)=\begin{pmatrix}1&0\\t&1\end{pmatrix},\quad D_H=\operatorname{diag}(H^{-1},H),
\]
and the affine lattice
\[
 \Lambda_{a,x}
 =D_H n(\tau_a(x))\big(\mathbb Z^2+(0,-\lambda_a)\big).
\]
Its points have coordinates \((u,v)=(h/H,H(\tau_a(x)h-k-\lambda_a))\) for integer \(h,k\). Thus
\[
 P\left(x-\frac{1+a^2k}{h}+a\right)=\frac{v}{\gamma_a u}.
\]
This identity exactly retains the rational affine shift \(1/a^2\), which cannot be discarded by replacing the centers with homogeneous ratios.

For the smooth weight \(\alpha(a/A,k/K,h/H)\) in C3-323 define the test
\[
 f_{a,x}(u,v)=
 \alpha\!\left(\frac aA,
  \frac{\tau_a(x)Hu-\lambda_a-v/H}{K},u\right)
 \kappa\!\left(\frac{v}{\gamma_a u}\right).
\]
The positive \(h\)-box in \(\alpha\) confines \(u\) to a fixed compact interval away from zero, so this is a smooth function, rapidly decreasing in \(v/\gamma_a\). Its Siegel transform on the affine lattice is precisely the normalized smoothed discrete x count at fixed \(a\):
\[
 \widehat f_{a,x}(\Lambda_{a,x})=
 \sum_{h,k}\alpha(a/A,k/K,h/H)\,
       \kappa\left(P\left(x-\frac{1+a^2k}{h}+a\right)\right).
\]
There is no approximation in this formula.

The continuous \(h,k\) integral is exactly \(\int_{\mathbb R^2} f_{a,x}(u,v)\,du\,dv\), by the same affine linear change of coordinates of determinant one in absolute value. Replacing the smooth continuous \(a\)-integral by its integer \(a\)-sum gives a negligible error by uniform smooth Poisson summation. One may also freeze the weight to \(v=0\) as in the reviewed comb note; this introduces its already-controlled error \(O(\rho/C_0)\) after summing \(a,h\). The frozen strip has area mass
\[
 \gamma_a\int u\,\alpha(a/A,(\tau_a(x)H u-\lambda_a)/K,u)\,du
\]
because \(\int\kappa=1\). In either form the signed test is the affine Siegel transform minus its continuous integral. Its \(v\)-derivatives of order \(j\) have the explicit thin-width scale \(O(\gamma_a^{-j})\) on normalized support. It is not a fixed-width test with uniform Sobolev norms independent of \(\gamma\).

A sufficient average covariance estimate for these exact tests, stronger than any need for sign-insensitive estimates of individual close pairs, is
\[
 \sum_{a,a'}\left|
  \frac1B\int \chi(x/B)
  \left(\widehat f_{a,x}(\Lambda_{a,x})-\int f_{a,x}\right)
  \overline{\left(\widehat f_{a',x}(\Lambda_{a',x})-\int f_{a',x}\right)}
  dx\right|
 \ll_\epsilon X^\epsilon A\gamma\rho^{-1/3}.                   \tag{1}
\]
Here \(\chi\) is the usual fixed smooth cutoff enclosing the x support. Multiplication by \(PB\) converts this to the variance \(O_\epsilon(X^\epsilon AKH\rho^{-1/3})\) in C3-323. At balance \(A=B=T^3,K=T\), the per-distant-pair budget if averaged over all \(A^2\) pairs is \(\gamma/A=K/B^2=T^{-5}\). Thus this is a quantitative sparse-observable covariance problem, not just weak equidistribution.

## 2. Rational joining and exact affine shift data

Restrict in this discussion to \((a,a')=1\), \(a\ne a'\). Put \(r=a/a'\), \(D_r=\operatorname{diag}(r^{-1},r)\), \(c=(a'-a)/a'^2\). The parameter identity
\[
 \tau_{a'}(x)=r^2\tau_a(x)+c
\]
gives, with \(g_a(x)=D_H n(\tau_a(x))\),
\[
 g_{a'}(x)=L g_a(x)D_r^{-1},\qquad
 L=D_H n(c)D_H^{-1}D_r .
\]
For this pair, \(L\) is constant in \(x\). Thus both affine lattices are represented by the *same* linear transformation \(g_a(x)\), acting on two fixed commensurable affine lattices before the fixed left transformation \(L\):
\[
 \Lambda_1^0=\mathbb Z^2+(0,-1/a^2),\qquad
 \Lambda_2^0=D_r^{-1}\mathbb Z^2+(0,-1/(aa')).
\]
The two underlying linear lattices have common intersection \(\operatorname{diag}(a,a')\mathbb Z^2\) of index \(aa'\) in each. Their affine translates are disjoint: equality of second coordinates would imply
\(a^2a'n-a'=aa'^2m-a\) for integers \(m,n\), hence \(aa'\mid(a'-a)\), impossible for distinct comparable coprime labels. Parallel vectors are nevertheless possible. In the original indices their determinant is, up to the nonzero factor \(1/(aa')\),
\[
 h(a'^2 k'-1)-h'(a^2 k-1)
\]
if the base integer coordinates use \(+k,+k'\). Our original sign convention used \(-k,-k'\) in the second coordinates; with that convention the expression is the negative of \(h(1+a'^2 k')-h'(1+a^2 k)\). The left transformation \(L\) must still be included when evaluating the second test; one must not identify those parallel pairs before \(L\) with equality of the two shifted x centers.

Let
\[
 \Gamma_{\rm lin}
 =\{\gamma\in SL_2(\mathbb Z):D_r\gamma D_r^{-1}\in SL_2(\mathbb Z)\}.
\]
Writing \(\gamma=\begin{pmatrix}p&q\\ v&s\end{pmatrix}\), this is exactly
\[
 q\equiv0\bmod a^2,\qquad v\equiv0\bmod a'^2.
\]
The affine pair stabilizer is obtained by adding \(s\equiv1\bmod a^2a'^2\) (then \(p\equiv1\bmod a^2a'^2\) follows from the determinant condition):
\[
 \Gamma_{\rm aff}
 =\{\gamma\in\Gamma_{\rm lin}:s\equiv1\bmod a^2a'^2\}.
\]
Indeed \(\gamma\) maps the first affine shift modulo \(\mathbb Z^2\) to \((0,-s/a^2)\); in second-lattice coordinates, \(D_r\gamma D_r^{-1}\) maps the shift to \((0,-s/a'^2)\). This proves both necessity and sufficiency of the stabilizer condition.

Thus the pair test, with fixed left \(L\), is a well-defined function on the finite congruence cover \(SL_2(\mathbb R)/\Gamma_{\rm aff}\). The cover sizes can be computed exactly. Reduction of \(SL_2(\mathbb Z)\) onto \(SL_2(\mathbb Z/n\mathbb Z)\) is surjective (elementary generators over prime powers and CRT). For \(n=a^2a'^2\), the image of \(\Gamma_{\rm lin}\) is the product of lower and upper triangular groups modulo \(a^2,a'^2\), of size \(n\varphi(n)\). The image of \(\Gamma_{\rm aff}\) is the product of the lower and upper unipotent groups, of size \(n\). Consequently
\[
 [SL_2(\mathbb Z):\Gamma_{\rm lin}]
   =n\prod_{p\mid n}(1+1/p),\qquad
 I:=[SL_2(\mathbb Z):\Gamma_{\rm aff}]
   =n^2\prod_{p\mid n}(1-p^{-2})\asymp A^8 .
\]
Here \(|SL_2(\mathbb Z/n\mathbb Z)|=n^3\prod_{p\mid n}(1-p^{-2})\), obtained by the prime-power counting formula.

There is a precise finite-grid aspect to the affine joining. Over a fiber of the affine cover onto the linear cover, the possible shift parameters \(s\bmod a^2\) and \(s\bmod a'^2\) range independently over the respective unit groups, by CRT and the preceding reduction surjectivity. Thus the fiber-average of a product of the two lattice tests factors into their respective primitive *vertical* shift averages, not uniform averages over all two-dimensional affine shifts. For a fixed lattice \(g\mathbb Z^2\) and Schwartz test \(f\), the one-grid average has the exact Fourier formula
\[
 \frac1{\varphi(q)}\sum_{s\bmod q}^{*}
 \widehat f\big(g(\mathbb Z^2+(0,-s/q))\big)
 =\sum_{m\in\mathbb Z^2}\widehat f(g^{-\mathsf T} m)
       \frac{c_q(m_2)}{\varphi(q)} .
\]
On the right \(\widehat f\) now denotes the ordinary Euclidean Fourier transform, and \(c_q\) is the Ramanujan sum. This follows by ordinary lattice Poisson and finite residue orthogonality. For \(q=a^2\), \(c_q(m_2)=0\) unless \(q/(q,m_2)\) is squarefree; equivalently \(a^2/\operatorname{rad}(a)\mid m_2\). Thus many low vertical Fourier modes disappear in an actual cover-fiber average. It is not justified to replace the actual fixed shift \(s=1\) by this average without an effective equidistribution theorem.

## 3. A rigorous obstruction to level-uniform arbitrary-test mixing

As \(x\) varies over an interval of length \(B\), the common lattice path is
\[
 g_a(x)=n\!\left(\frac{H^2}{a^2}(x-x_0)\right)g_a(x_0),
\]
of effective horocycle length
\[
 \mathscr T\asymp B H^2/A^2\asymp B K^2\rho^2 .
\]
In particular \(\mathscr T\ll I\asymp A^8\) by a fixed large power in all the adjacent boxes. One cannot use a level-uniform equidistribution assertion for arbitrary smooth observables of fixed derivative norms on this affine congruence cover at such segment lengths. Here is a direct geometric obstruction, independent of any unproved spectral-gap assertion.

Equip \(SL_2(\mathbb R)\) with a fixed right-invariant Riemannian metric and each right quotient with its quotient metric; the right-invariant metric makes the upper/lower unipotent trajectory above have speed bounded by an absolute constant. A fixed-radius ball in the quotient is the projection of a fixed-radius ball in the group, of normalized Haar volume at most a constant divided by \(I\). This upper bound holds also near the cusp, since multiple coverings cannot increase the image volume. Cover the entire lifted segment by \(O(1+\mathscr T)\) such balls, by sampling at bounded arclength intervals. Its fixed-width tube therefore has normalized Haar measure \(O((1+\mathscr T)/I)=o(1)\).

Choose a bounded Lipschitz function on the cover, equal to 1 on a small fixed tube about the path and 0 outside a slightly larger tube, using the metric distance to the path. Smooth it by convolution with a fixed compactly supported smooth approximate identity acting by left translation, of support small enough that the smoothed function is still identically 1 on the path. Left multiplication by an element near the identity moves every point of the right quotient by at most the corresponding metric distance in the group, because the metric is right-invariant. Thus the support stays within a fixed enlargement of the tube. Differentiating the smoothing kernel gives bounded derivatives of every fixed order along the left-action vector fields, uniformly in \(I,\mathscr T\), since the kernel is fixed and the unsmoothed function is bounded by one. We have constructed smooth tests of fixed uniform amplitude and derivative bounds whose path average equals one but whose cover-average is \(o(1)\). Therefore a generic claim of level-uniform equidistribution for all such smooth tests along these segment lengths is false.

This does not show that the special thin Siegel covariance test fails to equidistribute. Its arithmetic structure could be much better than arbitrary cover-dependent tests. It shows only that one cannot deduce the needed pair estimate from an abstract spectral gap plus an unspecified level-uniform mixing statement at this path length.

## 4. Concrete requirement for a joining-based proof

Let \(M_{a,a'}(x)\) be the Haar average on the indicated affine congruence cover of the product of the two centered Siegel tests in §1, with left factor \(L\) retained. A sufficient strategy would prove both
\[
 \sum_{a\ne a'} \frac1B\int|\chi(x/B)M_{a,a'}(x)|\,dx
       \ll_\epsilon X^\epsilon A\gamma\rho^{-1/3}
\]
and the same bound for the sum of the path-versus-Haar covariance errors (absolute at the pair level suffices), together with the already-controlled diagonal sectors and a corresponding treatment of noncoprime labels. The fiber calculation provides an exact starting point for the Haar mean: one must still bound the primitive vertical-grid averages against one another over the linear cover, with the fixed \(L\) and the thin width \(\gamma\). The orbit transfer must be *test-specific*, taking advantage of these Fourier cancellations, the affine shifts, and the actual scales, since the generic-test estimate is ruled out by §3. Standard qualitative ergodicity by itself supplies neither bound.

No such quantitative mean or path-error theorem is established here. This diagnostic neither disproves the desired centered covariance nor implies a global C3 endpoint.

Independent arithmetic and coordinating review verified the affine stabilizer, finite cover index, the primitive vertical shift averaging and arbitrary-observable mixing obstruction. No test-specific equidistribution bound.
