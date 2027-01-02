# Exact centered determinant-frequency partition and negligible zero arc

January 1, 2027. With the removal of the arithmetic masks in the rational-arc theorem, all four centered terms can now be decomposed with the exact same determinant t-frequency cutoff. This proves a negligible centered zero-frequency neighborhood in that chart and validates termwise continuous-reference deletion on the selected nonzero arcs. It does not prove the intermediate or minor-arc estimates.

## 1. Exact common partition for all four terms

Use the established smooth normalized x-center list on positive boxes,
\[
x(a,k,h)=\frac{1+a^2k}{h}-a\asymp B,\quad
H=A^2K/B,\quad P\asymp H C_0.
\]
Let \(\sigma_x\) be the weighted discrete pushforward and \(\mu_x\) the continuous pushforward with the same compact smooth weight \(\alpha(a/A,k/K,h/H)\). Define \(\mathcal D\) to act on one triple of label variables by its weighted sum of integer labels minus the corresponding weighted integral; equivalently retain \(\alpha\) in the integrand and use the unweighted sum-minus-integral operation.

For \(\kappa_{1/P}(x)=P\kappa(Px)\), Plancherel gives the centered energy as the tensor difference on two triples:
\[
E_x^{\rm cent}=\frac1P\|(\sigma_x-\mu_x)*\kappa_{1/P}\|_2^2
=\mathcal D\otimes\overline{\mathcal D}\,
   \int W(\tau)e(\tau P(x-x'))\,d\tau,
\]
with \(W=|\widehat\kappa|^2\), up to harmless Fourier sign convention. Here and below the normalized weights \(\alpha,\overline{\alpha'}\) are included exactly once.

In each of the four discrete/continuous terms, define \(d=a-a'\), \(D=1+a^2k\), \(D'=1+a'^2k'\) and
\[
z=Dh'-D'h-dhh',\qquad x-x'=z/(hh').
\]
These identities hold also for all continuous labels. The change of integration variable \(t=P\tau/(hh')\) is valid in every term, since h,h' stay positive and all original integrals are absolutely convergent. Thus the exact centered energy can be written as the same tensor difference applied to
\[
 \frac{hh'}P\int W(t hh'/P)e(tz)\,dt .
\]
In particular, any partition by measurable t-regions, or bounded t-only multipliers, can be used identically in all four terms after this variable change. This is a common partition in the determinant t coordinate, not an assertion that an arbitrary mask on discrete labels corresponds termwise to a mask in the continuous reference. The all-denominator rational-arc theorem is now unmasked in all six labels, so this common partition applies to its selected arcs.

## 2. The centered zero-frequency neighborhood

There is a fixed sufficiently small \(c>0\) such that the signed centered contribution with \(|t|\le c/(BH)\) is arbitrarily power-small. For clarity write \(\Theta_0=|t|BH^2\).

First restrict \(\Theta_0\le X^\zeta\) with fixed sufficiently small \(\zeta>0\) (all label scales grow by fixed powers and the smallest is K in the adjacent boxes). For each t, after factoring out \(H^2/P\), the six-variable integrand
\[
 \alpha\overline{\alpha'}(hh'/H^2)W(t hh'/P)e(tz)
\]
is compactly supported in a fixed normalized product box. Its derivatives of order j in normalized coordinates are \(O_j((1+\Theta_0)^j)\). This follows from the bounded derivatives of the normalized polynomial \(z/(BH^2)\); the W argument and its derivatives are uniformly bounded here, since \(|t|H^2/P=\Theta_0/(BP)\ll1\).

In any of the three terms containing discrete labels, apply ordinary Poisson summation in precisely those discrete coordinates, keeping the other variables integrated over their normalized compact support. The zero dual frequency is the fully continuous term; all nonzero dual frequencies contribute an arbitrarily power-small error uniformly in this t interval. Indeed after normalization their Fourier frequencies have magnitude at least the minimum label scale K, and repeated integration by parts bounds the transformed integrand by \(O_N((1+|\xi|/(1+\Theta_0))^{-N})\). Taking \(\zeta\) smaller than a fixed power in the growth of K and N arbitrarily large makes the sum over nonzero integer dual indices, even after the polynomial scale prefactors, power-small. Thus the tensor difference cancels its continuous zero terms exactly. Integrating over this finite polynomial-height interval preserves the negligible error.

Next take \(X^\zeta\le\Theta_0\le cH\), which covers the rest of the prescribed zero neighborhood. Fix the five variables other than \(h'\) (regardless of whether discrete or continuous). The phase \(tz\) is exactly linear in \(h'\) with coefficient \(t P_0\), where
\[
P_0=D-dh=h(x+a')\asymp BH>0.
\]
This is independent of \(h'\), and the bound holds whenever the original smooth label supports can be occupied. If these supports are empty the contribution is zero. Choose c sufficiently small that \(|tP_0|\le1/4\) uniformly. After factoring out \(H^2/P\) and the phase independent of \(h'\), the remaining normalized smooth amplitude \(w(h'/H)\) has uniformly bounded derivatives of every fixed order. In particular the W derivatives cost \(|t| H^2/P\ll H/(BP)=o(1)\).

If \(h'\) is discrete, exactly
\[
\sum_{h'} w(h'/H)e(t P_0 h')
 =H\sum_{\ell\in\mathbb Z}\widehat w(H(\ell-tP_0)).
\]
The nonzero dual terms are bounded by \(O_N(H^{-N})\) after raising the fixed decay order, since \(|\ell-tP_0|\ge3|\ell|/4\). The zero term has magnitude
\(O_N(H(1+\Theta_0)^{-N})\), since \(H|tP_0|\asymp\Theta_0\). If \(h'\) is continuous, its integral is precisely the same zero term. Thus each of the four discrete/continuous terms is arbitrarily power-small in this second t range after summing/integrating the other five coordinates and restoring polynomial scale prefactors. This proves the claimed negligible centered zero-region bound.

This is consistent with the earlier low-x spectral gap in the original Fourier variable, but supplies it inside the exact determinant frequency partition. It does not claim that uncentered terms at arbitrarily tiny t are individually negligible.

## 3. Continuous terms on the nonzero rational arcs

For a selected arc centered at reduced nonzero \(p/q\) with \(q\lesssim H\), width \(\Theta/(BH^2)=o(H^{-2})\) as in the power-broadened theorem, every t in the arc satisfies \(|t|\gg 1/H\). In any term involving a continuous label triple, integrate in its continuous k or k' coordinate first. The phase is exactly linear in that variable, with respective derivative \(t a^2h'\) or \(-t a'^2h\); in the normalized coordinate divided by K the magnitude is comparable to \(|t|A^2 KH=|t|BH^2\gg BH\). The prefactor \(hh'/P\) and the frequency weight \(W(t hh'/P)\) are independent of k,k', and the original normalized weight is smooth compactly supported in the continuous k-range. Thus repeated integration by parts in that coordinate gives arbitrary power decay uniformly over the selected nonzero arcs (all remaining heights, label counts and integration lengths are polynomial).

Consequently, for the exact unmasked common t partition, the reviewed all-denominator signed discrete rational-arc contribution equals the corresponding centered arc contribution up to negligible error: each of the mixed continuous and fully continuous terms is negligible on that region. This is a legitimate termwise statement because no integer gcd or transformed carrier mask is inserted in those t arcs.

The remaining intermediate region \(c/(BH)<|t|\ll H^{-1}\) and the broad/minor-arc parts outside the proven nonzero rational neighborhoods remain unresolved. No full x variance or global C3 exponent is inferred. Two independent internal mathematical cross-checks passed the exact common determinant coordinate, tiny-frequency zero-mode cancellation, fixed h-prime nonstationary estimate, and mixed continuous deletion on the unmasked nonzero arcs. Intermediate and complementary frequencies remain open.
