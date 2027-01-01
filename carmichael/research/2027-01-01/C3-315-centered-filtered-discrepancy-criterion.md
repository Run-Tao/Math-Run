# C3-315: Exact filtered interval-discrepancy criterion for the centered short-product transform

January 1, 2027. Conditional reformulation and a genuine resonance caution; no signed discrepancy estimate is claimed.

## 1. Common dyadic scales and exact centering

Use the independently reviewed joint Poisson formula (r,k) from the preceding note. In a high dyad choose a common \(H_*=BP\), \(h_*=H_*/R\), \(C_*=H_*/N\), and write
\[
 S=\sqrt u+\sqrt v,\quad x=a^2S^2,\quad p=h/h_*,
 \quad z=(hj-x)/C_*.
\]
All smooth support factors can be incorporated into the normalized weights, including \((H_*/H)^{1/2}\) relating \(H=aS\sqrt N\) to \(H_*\). Thus the signed main term before the common \(N/\sqrt{H_*}\) factor is a sum over \(a,u,v,h,j\) of
\[
 e(-aS^2+j/a^2)\,\widehat w_h\big((K/h)(hj-x)\big).
\]
Here \(w_h(\lambda)\) is smooth and compactly supported in a fixed positive \(\lambda\)-interval, depends smoothly on normalized \(a,u,v,h\), and has uniform fixed-order derivatives. This follows from the explicit transverse critical point and weights in the preceding note, provided smooth cutoffs are used in the actual positive Fejér majorant first. One may include smooth compact \(h/h_*\) cutoff equal to one in the stationary range, and extend \(j\) to all integers: outside the fixed central positive range, \(K|j-x/h|\gg H_*\), and rapid Fourier decay gives a negligible bound after summation.

The shift from finite D and the exact \(j/a^2\) phase are not dropped:
\[
 e(j/a^2)=e(S^2/h)e\big(z/(pKa^2)\big),\qquad
 (K/h)(hj-x)=z/p.
\]
Define the normalized test function
\[
 \Omega(a,u,v,p;z)=e\big(z/(pKa^2)\big)\widehat w_h(z/p).
\]
All its derivatives in normalized parameters and \(z\) decay rapidly in \(z\), uniformly. Most importantly its zero integral survives the modulation:
\[
 \int_{\mathbb R}\Omega(a,u,v,p;z)\,dz
       =p\,w_h(1/(Ka^2))=0
\]
because the support of \(w_h\) stays away from zero. The remaining phase \(e(-aS^2+S^2/h)\) will be kept in the discrepancy estimate, avoiding derivative losses from that phase.

## 2. Exact signed interval discrepancy and valid spectral filter

For integer \(h>0\), real \(y\) (possibly negative), and real \(x\), let
\[
 E_h(x;y)=\lfloor(x+y)/h\rfloor-\lfloor x/h\rfloor-y/h.
\]
The floor difference is the signed lattice point count from \(x\) to \(x+y\), with the usual right-continuous convention. Stieltjes integration by parts and the zero integral give
\[
 \sum_{j\in\mathbb Z}\Omega(a,u,v,p;(hj-x)/C_*)
   =-\int_{\mathbb R}\Omega_z(a,u,v,p;z)\,E_h(x;C_*z)\,dz. \tag{1}
\]
There are no boundary terms by rapid decay. The continuous part removed from the counting measure is \(C_*dz/h\); its contribution vanishes exactly.

For precision we must **not** replace the right side by a bound for unfiltered sawtooth discrepancy with arbitrary masks. The sawtooth Fourier identity, valid in the integrated sense in (1), is
\[
 E_h(x;y)=-\sum_{\ell\ne0}
    \frac{1-e(\ell y/h)}{2\pi i\ell}\,e(\ell x/h).
\]
One can justify integrating it by smoothing the sawtooth and using the exact Fourier inversion below. At discontinuities the symmetric Fourier value differs from the right-continuous value: for the \(z\)-dependent term these points are a null set, and for the constant term at \(x/h\in\mathbb Z\) the difference pairs to zero because \(\int\Omega_z=0\). The derivative test has transform
\[
 \int_{\mathbb R}\Omega_z(z)e(\ell C_* z/h)\,dz
       =-\frac{2\pi i\ell}{K}\,
          w_h((\ell+a^{-2})/K).                              \tag{2}
\]
Hence pairing with (1) selects only the complete frequency band occupied by the shifted radial variable \((\ell+a^{-2})/K\).

In fact the original stationary support has
\[
 \frac{a(\ell+a^{-2})}{h}
      =\frac{\sqrt{r(\ell+a^{-2})}}{S}\ge1+c_0
\]
whenever the coefficient in (2) is nonzero, with a fixed \(c_0>0\). This is the strict stationary support inequality \(\sqrt n-S\asymp\sqrt n>0\), with the tiny finite-D correction harmless for the fixed margin. The ratio is also bounded above by a fixed constant times \(1/\rho\), and \(\ell\asymp K>0\). Choose a smooth bounded cutoff \(\chi_{a,h}(\ell)\) supported on a slightly enlarged band with \(\ell\asymp K\), \(a(\ell+a^{-2})/h\ge1+c_0/2\), and equal to one whenever (2) is nonzero. This is possible uniformly in \(u,v\), since the displayed inequality has a uniform margin. Set
\[
 E^\chi_{a,h}(x;z)=-
 \sum_{\ell\ne0}\chi_{a,h}(\ell)
    \frac{1-e(\ell C_*z/h)}{2\pi i\ell}\,e(\ell x/h).            \tag{3}
\]
This finite trigonometric sum can replace \(E_h(x;C_*z)\) in (1) **exactly**: the omitted terms pair to zero by (2) and \(\int\Omega_z=0\). Notice that the term \(e(-aS^2+S^2/h)\) converts the Fourier carriers in (3) into the exact phase
\[
 e\left(\left(\frac{1+a^2\ell}{h}-a\right) S^2\right).
\]
No approximation of the numerator \(1+a^2\ell\) is made.

## 3. A sufficient signed discrepancy estimate with explicit scale

For any product of subintervals \({\cal B}\) of the common comparable boxes in \(a,u,v,h\), define
\[
 \Delta_{\cal B}(z)=\sum_{(a,u,v,h)\in{\cal B}}
             e(-aS^2+S^2/h)\,E^\chi_{a,h}(a^2S^2;z).
\]
The weights \(w_h\) from the joint stationary transform are not used in the definition of \(\Delta_{\cal B}\); all carriers and the stationary spectral filter are retained. A sufficient input is
\[
 \int_{\mathbb R}(1+|z|)^{-C}
         \sup_{\cal B}|\Delta_{\cal B}(z)|\,dz
       \ll_\epsilon X^\epsilon AP\sqrt{H_*}\rho^{1/3}          \tag{4}
\]
for some fixed sufficiently large \(C\). Indeed, multidimensional partial summation on the four normalized parameter intervals expresses the weighted sum in (1) as integrals of these rectangular sums against bounded first and mixed derivatives of \(\Omega_z\), all bounded by \(O_C((1+|z|)^{-C})\). Boundary terms have the same bound. Thus (4) proves the required normalized signed main term, since its common factor \(N/\sqrt{H_*}\) gives \(ANP\rho^{1/3}\), and the original stationary/Fejér common factor \(B/(PL)\) gives \(MB\rho^{1/3}\). The stationary errors were already accounted for in the first transform and are negligible here.

Condition (4) is an explicit sufficient *filtered signed discrepancy* problem. It may be stronger than necessary because of the supremum over rectangles, but it does not impose unrelated forbidden resonances or replace any fluctuating density by a constant. One could alternatively test the signed discrepancy only against the actual smooth \(\Omega_z\); this is exactly the original remaining signed mean by (1)–(3). The exact zero integral is not itself a discrepancy bound.

## 4. Why the spectral filtering is essential

At balance take \(A\asymp B\), \(P\asymp BK\), \(H_*\asymp BP\). In the unfiltered rational-carrier formulation, the subfamily \(h=a\ell\) has coefficient \((1+a^2\ell)/h-a=1/h\). Consider its isolated sum with nonnegative uniformly smooth weights supported in small fixed normalized boxes around positive scales \(h\asymp aK\), \(\ell\asymp K\), \(u,v\asymp P\):
\[
 \mathcal R=\frac1K\sum_{\substack{a,h,\ell,u,v\\h=a\ell}}
        W(a/A,h/P,\ell/K,u/P,v/P)
             e(S^2/h).
\]
We can choose the boxes small enough that \(S^2/h\) stays in a fixed short real interval on support; after a constant phase rotation all terms therefore have positive real part bounded below, wherever \(W\ge1\). There are \(\asymp AKP^2\) choices, so
\[
 |\mathcal R|\gg AP^2.
\]
This exceeds the needed scale \(AP\sqrt{BP}\) by the factor \(\sqrt{P/B}\asymp\sqrt K\). The resonance is **not** part of the actual dual stationary support, because \(a\ell/h=1\) violates its strict margin. This example rules out a proof that attempts to bound every unfiltered masked rational-carrier subfamily by the target scale. It is not a counterexample to the actual filtered signed mean and does not assert a lower bound for the full unfiltered sum (other sectors might cancel this isolated resonance). It shows exactly why (3), or equivalent support-preserving cancellation, is needed before asking for a discrepancy estimate like (4).

The remaining analytic task is (4), or an adequate bound tested directly against the actual smooth derivative weights. No proof of such an estimate for generic large independent squareclasses is currently supplied by this note. Independent mathematical cross-check: separate review and coordinating review verified the exact Stieltjes and Fourier identities, the stationary filter, the conditional normalization, and the isolated unfiltered resonance. No proof of the discrepancy estimate is claimed.