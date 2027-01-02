# Uniform shifted reciprocal spacing and a global intermediate band

January 1, 2027. An elementary consequence of the ordinary Robert--Sargos four-root spacing theorem removes the real-modulation loss in the global base-gap separation. This yields the full far-product cutoff on all gaps of the smooth self-dual intermediate determinant band. The generic top product scale, where actual product weights retain the dense term, remains open.

## 1. Shifted reciprocal spacing

For every real \(\theta\) with \(|\theta|\le1\), every \(A\ge2\), and fixed comparable positive intervals \(u_i\asymp A\) staying away from the pole (at bounded A adjust constants), we prove uniformly
\[
 \boxed{
 \#\left\{(u_1,u_2,u_3,u_4)\in\mathbb Z^4:
  \left|\frac1{u_1-\theta}+\frac1{u_2-\theta}
        -\frac1{u_3-\theta}-\frac1{u_4-\theta}\right|
                  \le \frac{\delta}{A}\right\}
 \ll_\epsilon A^\epsilon(A^2+\delta A^4).
 }\tag{1}
\]
Only the known unshifted exponent-1/2 Robert--Sargos spacing theorem
(Theorem 2 of *Three-dimensional exponential sums with monomials*,
J. reine angew. Math. 591 (2006), equations (5.1)--(5.2)) is used.
Its proof is not assumed to apply verbatim to a shifted reciprocal.

Choose a fixed smooth nonnegative \(\omega(u/A)\), supported on a
slightly enlarged compact positive interval and at least one on the
actual intervals. It suffices to prove
\[
 I=\int_{-C A^2}^{C A^2}
  \left|\sum_{u\in\mathbb Z}\omega(u/A)
       e\left(x\frac{A}{u-\theta}\right)\right|^4 dx
 \ll_\epsilon A^{4+\epsilon}                             \tag{2}
\]
for a fixed C. Negative x is conjugate. For \(x\lesssim1\) the trivial
bound suffices. For \(1\lesssim x\le c A\), with c a sufficiently small
fixed constant, the derivative in u has fixed sign, monotone
magnitude \(\asymp x/A\), and stays below \(1/2\). The usual first
derivative estimate and partial summation with \(\omega\) give
\(O(A/x)\); integrating its fourth power costs \(O(A^4)\).

For any dyad \(x\asymp X\) with \(c A\lesssim X\lesssim C A^2\),
put \(L=X/A\). Poisson in the integer u-label, taking negative
dual index \(-l\), gives the exact stationary point and action
\[
 u_*=\theta+\sqrt{xA/l},\qquad
 \frac{xA}{u_*-\theta}+lu_*=2\sqrt{xAl}+l\theta,\qquad l\asymp L>0 .
\]
The stationary parameter in \(u/A\) is \(X\), uniformly since
\(|\theta|\le1\). All fixed normalized derivatives of the phase
are bounded at scale X in the compact positive support. Smooth
stationary phase gives
\[
 S(x)=\frac{A}{\sqrt X} e(1/8)
   \sum_{l\asymp L} b_X(x/X,l/L;\theta/A)e(2\sqrt{xAl}+l\theta)
       +O(X^{-1/2}).                                    \tag{3}
\]
The amplitude and each fixed-order normalized derivative are bounded
uniformly. Indeed \(u_*/A=\theta/A+\sqrt{(x/X)/(l/L)}\), so the
stationary weight and Hessian are smooth in these coordinates.
Extend \(\omega\) smoothly by zero when the stationary point lies
outside its support. The usual stationary expansion has first
error \(O(AX^{-3/2})\) per central l; summing \(O(1+L)=O(L)\)
modes gives the error in (3). Noncentral l have a separated phase
derivative of size \(\gg X\) in the normalized u variable, growing
with remote dual displacement; repeated integration by parts is
summable and power-small. These statements are uniform for
\(|\theta|\le1\), including bounded L.

To bound the fourth moment of the dual sum in (3), put
\(z=2\sqrt{x A L}\), so \(z\asymp X\) and \(dz/dx\asymp1\).
The phase in each term is now \(z\sqrt{l/L}+l\theta\).
Expand the fourth power and majorize the x-dyad by a fixed smooth
cutoff. The four amplitude factors and Jacobian have uniformly
bounded derivatives in \(z/X\), so integration by parts gives the
absolute bound
\[
 \ll_C X\left(1+X\left|
 \sqrt{l_1/L}+\sqrt{l_2/L}-\sqrt{l_3/L}-\sqrt{l_4/L}
 \right|\right)^{-C}
\]
per quadruple. The constant modulation \(e(l\theta)\) has modulus
one. The ordinary Robert--Sargos root-spacing theorem and dyadic
decay now give
\[
 \int_{x\asymp X} |\text{dual sum}|^4 dx
       \ll_\epsilon X^\epsilon(XL^2+L^4)
       \ll_\epsilon X^\epsilon X L^2,
\]
since \(X\lesssim A^2\) entails \(L^2\lesssim X\).
For bounded L the same conclusion is trivial. Multiplying by the
fourth power of the prefactor \(A/\sqrt X\) from (3) yields
\(O_\epsilon(X^\epsilon A^2 X)\ll_\epsilon A^{4+O(\epsilon)}\).
The remainder fourth integral is \(O(X^{-1})\).
Summing logarithmically many dyads proves (2).

Finally use the positive triangular Fourier kernel: a positive
multiple of
\(\delta\int_{|x|\le c/\delta}(1-\delta|x|/c)|S(x)|^4\,dx\)
majorizes the count (1), for sufficiently small fixed c, since its
inverse transform is a nonnegative squared sinc uniformly bounded
below on the normalized differences of size at most \(\delta\).
The coefficients \(\omega\) are nonnegative and at least one on
the counted ranges. At \(\delta=A^{-2}\) apply (2) to obtain the
diagonal bound \(A^{2+\epsilon}\). For smaller \(\delta\) use
monotonicity, and for larger \(\delta\) the same integral is bounded
by \(\delta I\ll_\epsilon \delta A^{4+\epsilon}\).
This proves (1) for all \(\delta>0\). Different fixed comparable
intervals are included by the enlarged cutoff.

## 2. Ordinary fourth with unrestricted small real shifts

In the global base-gap separation, a separated ordinary root factor
has the form
\[
 F_m(\tau)=\sum_{j\asymp N}\chi(j/N)
       e(A\sqrt N\,\tau\sqrt j+mj/N),
 \qquad \tau\asymp1,\quad |m|\lesssim D X^\zeta/e_0.
\]
The exact ordinary B-process already proved in the mixed fourth
note has phase \(A^2N\tau^2/[4(u-\theta)]\) at \(u\asymp A\),
where \(\theta=m/N\), and amplitude
\(\asymp \sqrt{N/A}\) with uniform normalized τ derivatives.
On the high product range \(N/A\gg D X^\zeta\) and \(e_0\ge1/A\),
\(|\theta|\le D X^\zeta/(e_0N)=o(1)\); thus (1) applies.
After fourth expansion, smooth τ integration tests the difference
of four shifted reciprocals at tolerance \(1/(A^2N)\) with
rapid dyadic expansions. In (1) this is normalized
\(\delta=1/(AN)\). The count is
\(O_\epsilon(X^\epsilon(A^2+A^3/N))\).
The same bound with a dyadic factor handles smooth tails.
Multiply by \((N/A)^2\) to obtain
\[
 \boxed{\int|F_m(\tau)|^4\,d\tau
         \ll_\epsilon X^\epsilon N^2(1+A/N).}            \tag{4}
\]
In particular the ordinary fourth is diagonal at the high product
scale \emph{without} the earlier modulation penalty \(1+|m|A/N\).
No such bound is inferred for actual product weights; they still
have the proven \(O_\epsilon(X^\epsilon N^2(1+N/A))\) fourth bound.

## 3. Full all-gap smooth intermediate product threshold

Retain the exact global base-gap Fourier separation and refined
self-dual derivative budget \(D=\rho^{-1}\), factorization derivative
scale one, from the independently reviewed bridge note. Its weight
separation has absolute coefficient sum \(O_\epsilon(X^\epsilon D^{5/2})\).
It uses ordinary real modulations precisely of the size in §2,
including at small G. Apply (4) instead of widening the shifted
reciprocal tolerance to an unshifted one. Mixed Hölder now gives
the factor \(\sqrt{(1+y)(1+1/y)}\), \(y=N/A\), not
\(\sqrt{(1+y)(1+D/(e_0y))}\). Thus throughout the high product
range the normalized mixed ratio in the actual centered
determinant expression is
\[
 \ll_\epsilon X^\epsilon
 \rho^{-19/6}(P'/P)\sqrt y
 \asymp X^\epsilon\,(y/y_*)^{3/2},\quad
 y_*=K^{2/3}\rho^{13/9}C_0^{2/3}.
\]
This holds on ALL gap dyads without the previous small/large-gap
bridge; it uses only the refined smooth global separation and the
ordinary shifted theorem just proved. The lower product, equal
labels and stationary remainders are exactly the already reviewed
self-dual pieces, so the combined smooth intermediate band is
\[
 \boxed{
 U=tBH\lesssim B K^{-1/3}\rho^{22/9}C_0^{2/3}.
 }\tag{5}
\]
Uniformly over the adjacent outer dyads (using \(C_0\gtrsim1\)),
this is \(U\lesssim T^{8/3-26\delta/9}\). It is the full earlier
far-product scale with the refined derivative budget, now on
all gaps. At balance it agrees with the previous bridge cutoff,
while on skewed dyads it removes the extra bridge restriction.

The proof concerns smooth common t dyads and actual factorization
weights only. It does not control the highest determinant product
scale \(U\asymp B\), whose dense term from the actual product
fourths remains. In particular (1) is a uniform theorem for a
single common real shift of ordinary integer reciprocal labels,
not for the divisor-weighted Farey list with many different
simultaneous shifts.

Independent mathematical cross-check passed the shifted reciprocal Poisson action, uniform stationary error, ordinary root spacing, positive sinc transfer and same-shift fourth estimate. Internal AI review, not human peer review.
