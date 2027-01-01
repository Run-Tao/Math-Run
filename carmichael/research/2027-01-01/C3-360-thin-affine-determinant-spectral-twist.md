# Exact determinant spectral twist of the thin affine joining

January 1, 2027. This connects the determinant phase used in the all-denominator Kloosterman-sheaf rational arcs to the special-observable Haar formula. A large apparent determinant twist cancels the shear exactly in both archimedean thin coordinates. The Haar-to-continuous Riemann error persists uniformly over the full natural frequency band and arbitrary bounded arc masks. This does not transfer the actual short orbit to Haar, nor identify the original unlocalized sheaf sum with a thin test without an additional argument.

## 1. Exact phase identity

Retain all the labels, affine shifts, smooth positive horizontal supports, and vertical truncations of the reviewed halo note C3-344. Put
\[
 Q=aa',\quad r=a/a',\quad d=a-a',\quad
 L=n(\ell)D_r,\quad \ell=H^2(a'-a)/a'^2,\quad S=|\ell|,
\]
and let \((u,v)\), \((u',v')\) denote the actual first and post-L second thin vector coordinates. Their pre-L determinant is
\[
 \delta=\det((u,v),L^{-1}(u',v'))
 =u v'/r-(\ell u/r+r v)u'.
\]
For a pair with integer matrix determinant \(m\), \(\delta=m/Q\). Direct substitution gives the exact identity
\[
 \boxed{\quad Q\delta-d H^2 u u'=Z,
 \qquad Z=a'^2u v'-a^2 v u'.\quad} \tag{1}
\]
In particular, on the actual common path, with \(D=1+a^2k,D'=1+a'^2k'\),
\[
 u=h/H,\quad v=H((x+a)h-D)/a^2,
 \quad u'=h'/H,\quad v'=H((x+a')h'-D')/a'^2,
\]
the right side equals \(D h'-D'h-dhh'\), the exact physical determinant residual \(z\) in the Kloosterman-sheaf completion. The sign of the integer matrix orientation here is the one yielding \(m=Dh'-D'h\); reversing orientation only reverses the corresponding spectral parameter.

Thus the rational-arc character can be written identically
\[
 e(tz)=e(t m)\,e(-t d H^2 u u')=e(t Z).
\]
The large determinant and horizontal twists cancel, not merely approximately. This is valid for all gcds of the two labels.

## 2. Uniform twisted Haar formula

Let \(F=f(u,v),F'=f'(u',v')\) be the thin tests, with uniform horizontal derivatives and rapid decay in \(v/\gamma,v'/\gamma\), where \(\gamma=H^2/(P A^2)\asymp K/(BC_0)\), \(P\asymp HC_0\). They may be complex valued. Add any fixed smooth \(J_t(u,u')\) with uniformly bounded horizontal derivatives throughout the natural frequency band
\[
 |t|\lesssim P/H^2\asymp C_0/H .
\]
In particular \(J_t(u,u')=uu' W(t H^2 u u'/P)\) has this property for the smooth Fourier weight in the determinant integral. Consider the ordered pair observable
\[
 \mathcal B_t(g)=
 \sum_{\text{affine ordered pairs}}
 F F' J_t(u,u') e(t Z).
\]
Here \((u,v)\) and \((u',v')\) are the first and post-L images under \(g\). The thin support excludes all rank-one pairs exactly, as in C3-344; multiplication by the displayed character does not enlarge the support.

Use the density
\[
 I_t(\delta)=\int_{\mathbb R^2}\int_{\mathbb R}
 \frac{f(u,v)f'(U_\delta,v')J_t(u,U_\delta)
 e(t(a'^2u v'-a^2 v U_\delta))}
 {|\ell u/r+r v|}
 \,dv'\,du\,dv,\qquad
 U_\delta=\frac{u v'/r-\delta}{\ell u/r+r v}.
\]
It is supported in \(|\delta|\asymp S\), away from zero. The denominator has magnitude \(\asymp S\), and \(\partial_\delta U_\delta=O(S^{-1})\). Differentiating the character uses (1):
\[
 \partial_\delta[\,a'^2u v'-a^2v U_\delta\,]
       =-a^2v\partial_\delta U_\delta.
\]
Since \(|t|A^2\gamma\lesssim1\), the differentiated character costs at most \(O((|v|/\gamma)/S)\). Integrating this polynomial factor against the rapid thin envelope in v is harmless. The remaining derivatives follow those in the original untwisted proof. Uniformly over the full t band,
\[
 \|I_t\|_\infty\ll \gamma^2/S,\quad
 \|I_t'\|_\infty\ll \gamma^2/S^2,\quad
 \operatorname{TV}(I_t)\ll\gamma^2/S,\quad
 \int |I_t|\ll\gamma^2. \tag{2}
\]
This proof avoids differentiating the two separated factors \(e(t m)\) and \(e(-t dH^2uu')\); doing so individually would incorrectly introduce a huge cost from the shear.

The exact affine orbit count and Haar normalization in C3-344 apply to this joint pair test as well: the unfolding Jacobian \(1/|\delta|\) depends only on the pair matrix, not on whether its test is separable. Write \(\Pi=\prod_{p\mid Q}(1-p^{-2})\), \(G(m)=\sum_{b\mid |m|,(b,Q)=1}1/b\). Then
\[
 \mathbb E_{\rm Haar}\mathcal B_t
 =\frac1{Q\Pi\zeta(2)}\sum_{m\ne0}G(m)I_t(m/Q).
\]
By (2), the same divisor Riemann-sum argument gives uniformly in t
\[
 \boxed{
 \mathbb E_{\rm Haar}\mathcal B_t
 = \int_{\mathbb R^2}\int_{\mathbb R^2}
       f(u,v)f'(u',v') J_t(u,u')e(tZ)
       \,du\,dv\,du'\,dv'
   +O\!\left(\frac{\gamma^2\log(2SQ)}{SQ}\right). }\tag{3}
\]
The continuous integral is no longer the product of the separate thin means, except at t=0 and \(J_0=1\). It is the correct joint continuous reference for this phase. To verify the main term, integrate \(I_t\) over \(\delta\), changing variables to \(u'=U_\delta\); the denominator is exactly its Jacobian. Formula (3) does not invoke any spectral-gap or orbit-equidistribution theorem.

## 3. Bounded arc masks

Multiply (3) by any measurable mask \(\omega(t)\) of magnitude at most one supported in the natural band and integrate against the natural factor \(H^2/P\). The error is at most
\[
 \ll \frac{H^2}{P}\,|\operatorname{supp}\omega|\,
              \frac{\gamma^2\log(2SQ)}{SQ}.
\]
In particular this recovers the original Haar Riemann scale for the full band. For the nonzero rational arcs of the all-denominator completion, \(H/C_0\lesssim q\lesssim H\), \(0<|p|\lesssim q C_0/H\), \(|t-p/q|\lesssim\Theta/(B H^2)\), there are \(O(C_0H)\) reduced fractions, by simply summing the numerator count over q. Consequently their total length is \(O(\Theta C_0/(BH))\), a relative fraction \(O(\Theta/B)\) of the natural frequency band. For this mask the Haar error in (3), after spectral integration, gains the same factor \(\Theta/B\). The absolute size of the integrated continuous main is also \(O(\gamma^2\Theta/B)\), since both vertical envelope integrals cost \(O(\gamma)\). Sharp or smooth versions of the arc selection are allowed in this Haar argument.

This calculation shows explicitly that the broadened arcs occupy a small fraction of the natural t band, as long as \(\Theta=o(B)\). It is not a positive-majorant claim for the signed actual determinant integrand, nor a claim that most of its mass must lie outside those arcs. It establishes the compatibility of the geometric Haar spectral family with the exact modular determinant phase on the actual path.

The remaining problem is still a test-specific short-orbit spectral restriction, or an equivalent signed estimate for the actual complementary determinant frequencies. The auxiliary observable above inserts the character into a localized thin pair sum; it should not be silently substituted for the full original unlocalized six-variable Fourier sum. No general short-orbit or endpoint statement follows.

Independent mathematical cross-check passed the exact phase identity, uniform derivative and divisor Riemann bounds, and bounded arc mask scale. Actual short-orbit transfer remains open.
