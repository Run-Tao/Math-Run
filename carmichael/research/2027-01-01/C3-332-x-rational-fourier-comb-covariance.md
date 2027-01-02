# C3-332: Rational Fourier-comb covariance for the centered x measure

January 1, 2027. An alternative, direct-frequency chart for C3-323 with a diagonal-order exact dual-frequency sector and a genuine signed cancellation for certain nonresonant cross-label progressions. This is not a bound for the generic x variance. We retain the exact \((1+a^2k)/h-a\) centers and their continuous reference.

## 1. Smooth comb chart

Use the adjacent scales \(A=B\rho\), \(K\), \(H=A^2K/B\), \(P\asymp RH/B\), \(C_0=P/H\asymp R/B\), \(1\lesssim C_0\lesssim\rho^{-1/3}\), and \(\mathcal L=AKH\). All heights are polynomial in \(X\), the scales grow by fixed powers, and \(K\ll B\). Let \(\alpha(a/A,k/K,h/H)\) be a compactly supported smooth normalized weight on positive boxes, including its smooth restriction \(x=(1+a^2k)/h-a\asymp B>0\). The discrete and continuous measures \(\sigma_x,\mu_x\) are exactly those in C3-323. The Schwartz kernel \(\kappa\) has smooth compactly supported Fourier transform, equal to one near zero. Define the normalized smoothed centered function
\[
 F(x)=P^{-1}[(\sigma_x-\mu_x)*\kappa_{1/P}](x),\qquad
 E_x^{\rm cent}=P\int |F(x)|^2dx.
\]
The part outside a fixed enlarged positive \(x\asymp B\) interval is negligible by rapid Schwartz decay and polynomial total variation. Inside use an additional smooth cutoff \(\chi_*(x/B)\) equal to one on that interval, supported in a slightly larger one; it is inserted when integrating covariances.

For fixed \(a,h,x\) put
\[
 k_*=\frac{h(x+a)-1}{a^2},\qquad c_{a,h}=\frac{P a^2}{h}\asymp C_0 A^2,
 \qquad \alpha^*_{a,h}(x)=\alpha(a/A,k_*/K,h/H).
\]
In \(P^{-1}\sigma_x*\kappa_{1/P}\), the normalized smoothing factor for each integer \(k\) is exactly \(\kappa(c_{a,h}(k_*-k))\). We may freeze the smooth weight in \(k\) to \(k_*\) with uniform error
\[
 O\left(\sum_{a,h}\frac{1}{K c_{a,h}}\right)
 =O\left(\frac{H}{K A C_0}\right)=O(\rho/C_0).
 \tag{1}
\]
Indeed the difference of weights is at most a fixed constant times \(|k-k_*|/K\) on their smooth extensions, and the sum of this difference times the Schwartz factor is \(O((Kc_{a,h})^{-1})\), uniformly even if the nearest integer is far outside the effective kernel support. This requires \(c_{a,h}\gg1\), as holds here. The original \(h\)-support is compact so only \(O(AH)\) terms occur. We use the completely extended smooth \(k\)-weight, not a discontinuous residue mask.

Poisson summation in \(k\) gives, after freezing,
\[
 \alpha^*_{a,h}(x)\frac{h}{P a^2}
 \sum_{\ell\in\mathbb Z}\widehat\kappa\!\left(\frac{\ell h}{P a^2}\right)
 e\!\left(\ell\,\frac{h(x+a)-1}{a^2}\right).
\]
For the continuous reference make the same freezing in the \(k\) integral, with an even smaller error \(O((Kc_{a,h}^2)^{-1})\) per \(a,h\), by direct integration. The resulting expression is the integral in \(a,h\) of the zero \(\ell\)-term above, since \(\widehat\kappa(0)=1\). The sum of the zero terms and their corresponding continuous integral differ negligibly by ordinary smooth Poisson summation in the normalized \(a,h\) boxes. Indeed \(k_*/K\) and \(h/(P a^2)\) have the required uniform normalized derivatives on the fixed positive ranges. Thus
\[
 F(x)=\sum_{a,h}\mathcal F_{a,h}(x)+O(\rho/C_0)+O_C(X^{-C}),
 \tag{2}
\]
where, putting \(m=\ell h\), \(\omega=m/a^2\),
\[
 \mathcal F_{a,h}(x)=\alpha^*_{a,h}(x)\frac{h}{P a^2}
 \sum_{\substack{m\ne0\\h\mid m}}
 \widehat\kappa\!\left(\frac{\omega}{P}\right)
 e\!\left(\omega x+\frac{m}{a}-\frac{\omega}{h}\right).
 \tag{3}
\]
All frequencies \(\omega\) satisfy \(|\omega|\ll P\). The factor \(e(-\omega/h)\) is exactly the contribution of the \(+1\) in \(D\); it has not been dropped. The squared mass of the error in (2), multiplied by \(P\), is \(O(PB\rho^2/C_0^2)=O(\mathcal L\,\rho/(K C_0))\), negligible at the target scale. Thus one can use (2) in a variance upper bound via the ordinary norm triangle inequality, without assuming a bound on the unknown main term.

The product of the smooth weights in any integrated covariance in this chart is
\[
 I_{a,h;a',h'}(\Delta)
 =\int \chi_*(x/B)\alpha^*_{a,h}(x)\overline{\alpha^*_{a',h'}(x)}
 e(\Delta x)\,dx
 \ll_N B(1+B|\Delta|)^{-N}.
 \tag{4}
\]
The estimate is uniform because \(k_*/K\) has \(x\)-derivative \(O(1/B)\); higher normalized derivatives of the weight are bounded. No Fourier approximation of the \(x\) dependence of \(\alpha^*\) is needed.

## 2. Exact dual-frequency coincidences are diagonal order

Group the terms of (3) with fixed \(a,m\) over the positive divisors \(h\sim H\). Their total coefficient has magnitude
\[
 \ll_\epsilon X^\epsilon H/(P A^2),
\]
since \(m\ne0\) is of polynomial height and has divisor-many positive divisors. For a pair \(a,a'\), the common frequencies \(\omega=m/a^2=m'/a'^2\) lie in the grid \(\gcd(a,a')^{-2}\mathbb Z\), of which \(O(P\gcd(a,a')^2)\) have \(|\omega|\ll P\). Also
\[
 \sum_{a,a'\asymp A}\gcd(a,a')^2
 \le \sum_{g\ll A}g^2\,O((A/g)^2)\ll A^3.
\]
Consequently all exact-frequency pair contributions to the squared norm in (2), including the prefactor \(P\) in \(E_x^{\rm cent}\), are bounded absolutely by
\[
 \ll_\epsilon X^\epsilon P B \left(\frac H{P A^2}\right)^2 P A^3
 =X^\epsilon B H^2/A=X^\epsilon AKH .
 \tag{5}
\]
This is a diagonal-order bound for *dual* Fourier-comb coincidences, not the exact equality count of the original rational centers.

## 3. Signed cancellation on nonresonant rational progressions

Fix a small positive \(\zeta\), with \(Z=X^\zeta\ll K\). For unequal frequencies the part \(|\Delta|=|\omega-\omega'|>Z/B\) of the covariance is negligible by (4), since the total number of terms and their heights are polynomial. We study the remaining near unequal frequencies.

For fixed \(a,a',h,h'\), write \(g=(a,a')\), \(a=g u,a'=g v\), \((u,v)=1\). For each integer
\[
 e_0=m v^2-m' u^2\ne0
\]
the frequency difference \(\Delta=e_0/(g^2 u^2 v^2)\) is fixed. Its solutions have the form
\[
 m=m_0+u^2 n,\quad m'=m'_0+v^2 n,\quad n\in\mathbb Z.
\]
The conditions \(h\mid m,h'\mid m'\) give either no solution or one integer progression \(n=n_0+L_0 j\), where
\[
 L_0=\operatorname{lcm}\bigl(h/(h,u^2),\,h'/(h',v^2)\bigr).
\]
In particular if \(h=h'\), then \(L_0=h\) by \((u,v)=1\). The two excluded zero frequencies cannot occur on a near unequal-difference progression: if \(m=0\) and \(m'\ne0\), then \(|\Delta|=|m'|/a'^2\ge h'/a'^2\gg K/B>Z/B\), and likewise with the roles reversed. This observation is needed to extend the progression smoothly without isolated missing terms.

The phase of (3) times its conjugate, excluding the \(x\) covariance in (4), is exactly
\[
 \frac m a-\frac{m'}{a'}-\frac{\omega}{h}+\frac{\omega'}{h'}
 = (a-a'+1/h'-1/h)\omega +(a'-1/h')\Delta .
\]
The terms in (4), and the factor depending on \(\Delta\) here, are constant along the progression. The frequency \(\omega\) changes by \(L_0/g^2\) per integer \(j\). The remaining smooth weight along \(j\) is the product \(\widehat\kappa(\omega/P)\overline{\widehat\kappa(\omega'/P)}\). Its length scale is
\[
 J_0=\frac{P g^2}{L_0}
\]
and all its derivatives on this scale are uniformly bounded. Its exact linear phase step is
\[
 \theta_0=\frac{L_0}{g^2}(a-a'+1/h'-1/h).
\]
If \(J_0\|\theta_0\|\ge X^\eta\) for a fixed \(\eta>0\), then \(J_0\gg1\) and smooth one-dimensional Poisson summation makes the progression sum
\[
 \ll_N J_0(1+J_0\|\theta_0\|)^{-N}
\]
for any prescribed fixed \(N\). The near unequal-frequency contribution of *any union of these full progressions* is therefore arbitrarily power-small after summing the polynomial-height outer parameters. The selection must be by the fixed datum \((a,a',h,h',e_0)\), not by arbitrary subsets of \(n\) or \(j\) inside a progression. This is genuine signed cancellation from the rational twist, not an absolute near-pair estimate.

Two explicit sufficient cases are:

* If \(h=h'\), \(g\nmid h(u-v)\), then \(L_0=h\), \(\theta_0=h(u-v)/g\), and the residue is at distance at least \(1/g\) from any integer. Hence \(J_0\|\theta_0\|\gg (P/H)g\asymp C_0 g\). This is power-large either for power-high \(R/B\), or for a power-large common divisor \(g\) even at bounded \(R/B\).
* More generally suppose \(L_0\le c_* H g\) with \(c_*>0\) sufficiently small (depending only on fixed box constants), and \(g\nmid L_0(u-v)\). The correction \(L_0(1/h'-1/h)/g^2\) is then at most \(1/(2g)\) in magnitude, so \(\|\theta_0\|\ge1/(2g)\). Thus \(J_0\|\theta_0\|\gg P g/L_0\gg C_0\), giving power-saving cancellation for power-high \(R/B\).

These criteria concern the signs of the full dual progressions. The exact frequency sector has already been counted separately in (5).

## 4. Limitation: a generic resonant arithmetic configuration

This identifies why a naive progression argument does not prove the entire variance. If \(g=1\), \((h,a^2)=(h',a'^2)=1\), then \(L_0=\operatorname{lcm}(h,h')\) and
\[
 \theta_0=L_0(a-a')+L_0/h'-L_0/h\in\mathbb Z .
\]
All the progression phases are then coherent, so §3 supplies no cancellation on these generic gcd patterns. For unequal \(h,h'\), \(J_0=P/L_0\) can also be much smaller than one. One would need a distinct averaging estimate across \(e_0,h,h'\) and the two label moduli, with the exact coefficient and phase weights retained.

Equivalently, group (3) over \(h\mid m\) to obtain a truncated divisor coefficient twisted by \(e(-m/(a^2h))\). The remaining cross-label variance is a rationally dilated short-frequency correlation of such coefficients at \(m/a^2\) and \(m'/a'^2\), with the additional twist \(e(m/a-m'/a')\). Treating those divisor weights as independent smooth densities is not justified by this calculation.

Thus (5) and §3 are bounded sectors of a new exact signed representation. They do not cover the coprime resonant covariance, the full \(E_x^{\rm cent}\) bound of C3-323, or any new global C3 exponent. All statements above retain smooth normalized weights; no nonsmooth previous dual masks are mixed in.

Independent mathematical cross-check: two independent reviewers and the coordinating reviewer verified the smooth freezing error, reference cancellation, exact-frequency diagonal and the full nonresonant progression estimates. Generic coprime progressions can be coherent; no full variance estimate.
