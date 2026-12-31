Independent AI cross-audit: passed. Scope: restricted local estimate, not a global upper-bound improvement.

# Averaged major-arc pruning of the radial quadratic carrier

This is a restricted positive estimate in the fully radial representation of the compact far-offset weighted reciprocal fourth moment. It removes a whole near-rational carrier family, including the explicit square-near but nonsquare-source obstruction, by averaging over the first radial carrier labels. It does not prove the generic signed moment.

Write \(N\asymp JK,\ L=N/A\ge1,\ N\gg K\), with the balanced/adjacent high-dyad polynomial-height parameters. Work on the compact positive far common-\(t\)-saddle \(h,e\asymp A,|h-e|\asymp A\), after the first two \(m\)-Poisson stationary phases and common \(t\)-stationary phase, whose combined amplitude size is \(A/(N\sqrt{AN})\). Further radial Poisson in \(h\) gives the quadratic carrier
\[
 \lambda=\lambda(p,n)=p-2n-2\sqrt{n(n-p)}
             =(\sqrt{p-n}-\sqrt{-n})^2\asymp N,\qquad
 \Psi=\Psi_{p,n}(q)=\frac{(q-\lambda)^2}{4\lambda}\asymp N,
\]
where \(p,q\asymp N\), \(n\asymp-N\), and \(q>p\) on the \(h>e\) branch. As always, the statement concerns the actual compact stationary support and normalized smooth weights, with the exact shifted-grid transfer for hard original \(j\)-endpoints.

For \(B_0\ge1\), restrict the carrier labels \((p,n)\) to the union of near-rational arcs
\[
 |\lambda-a/b|\le 1/A,\qquad (a,b)=1,\quad 1\le b\le B_0,\quad a\asymp N b .
\]
Then the absolute contribution of this signed transformed sector is bounded by
\[
 \boxed{\quad
 X^\epsilon\,\frac{A^2}{N^2}
       \left(N L^2 B_0^4+N^{3/2}\right).\quad}
\]
In particular it is strictly smaller than \(A^2\) if \(B_0\le(A^2/N)^{1/4}X^{-\eta}\), in any high dyad with a fixed power margin. At balance \(A=T^3,N=T^4\), this is \(B_0\le T^{1/2-\eta}\). On the adjacent top it is \(B_0\le T^{1/2-23\delta/24-\eta}\). We do not impose a squarefree hypothesis on the radicands or rational approximants.

## 1. Exact radial chart and the signed kernel

The common-\(t\)-saddle phase (with the separate grid term \(-p\theta_3+q\theta_2\)) is
\[
 F(P,H)=\frac{p\alpha-q\beta-\sqrt{(\alpha-\beta)(p^2\alpha-q^2\beta)}}2,\qquad
 H=(h-\theta_1+\theta_3,e-\theta_4+\theta_2)^T.
\]
The far compact support gives \(F_{\alpha\alpha}\asymp N/A>0\). Poisson in \(h\), retaining the translated actual grid, gives the stationary integer \(n=F_\alpha<0\), a unique compact saddle, and amplitude \(\asymp\sqrt{A/N}\). Taking enough normalized smooth stationary terms makes the remainders negligible; higher terms have the same form with smaller amplitudes. The exact derivative identities and degree-one homogeneity give \(F-n\alpha=\beta\Psi\) and the displayed \(\lambda,\Psi\). The \(h\)-grid translation contributes \(e(n(-\theta_1+\theta_3))\). Consequently the four theta phase frequencies, after combining the remaining beta shift and grid terms, are
\[
 -n,\quad \Psi+q,\quad n-p,\quad -\Psi.
\]
Every one has absolute size comparable to \(N\) on the actual support. With the earlier amplitude and the new radial factor, the common size is \(A/N^2\).

Apply exact Poisson in the remaining integer offset \(e\) to its normalized smooth cutoff. Its Fourier kernel at mode \(m\) has factor \(A\) and rapid decay in \(A(m-\Psi)\), with all fixed theta seminorms obeying the same decay. This is because the carrier \(\Psi=\Psi_{p,n}(q)\) is independent of theta: the amplitude derivatives in the normalized radial variable and theta commute with the integrations by parts giving Fourier decay. After separating the smooth denominator-mask parameters and Fourier-inverting the remaining theta amplitude, the four actual shifted linear Farey sums are at the above high frequencies plus bounded-mode modulations. The high-frequency \(R_\rho\) estimate gives \(X^\epsilon\), and rapidly decaying Fourier tails are harmless by taking sufficiently many normalized derivatives. Hence, for each fixed \(p,n,q\), the transformed signed contribution is bounded, in absolute value, by
\[
 X^\epsilon\,\frac{A^2}{N^2}\,(1+A\|\Psi\|)^{-M_1}
\]
for any fixed \(M_1\). Nonnearest \(m\)-modes have the same summed rapid decay. The selection by \(\lambda(p,n)\) is independent of these theta and radial Fourier sums. It is legitimate to bound only that subset of the transformed labels.

It remains to count these labels in dyadic near-kernel shells \(\|\Psi\|\le H/A\), \(1\le H\ll A\); the factor \(H^{-M_1}\) lets us absorb fixed polynomial \(H\)-losses. This is an unsigned count after all the preceding signed transforms.

## 2. An elementary quadratic congruence count

Let \(\kappa(a)=\prod_{\ell^e\parallel a}\ell^{\lfloor e/2\rfloor}\). The roots of \(x^2\equiv0\pmod a\) number exactly \(\kappa(a)\). For nonzero \(z\), the number of roots of \(x^2\equiv z\pmod a\) is
\(\ll X^\epsilon\sqrt{\gcd(z,a)}\), uniformly at polynomial heights. This follows prime-power by prime-power: a nonzero local valuation below the modulus exponent must be even, after dividing its square factor there are \(O(1)\) unit roots (at most four for the prime two), and the remaining lifts contribute its square-root gcd. Chinese remainder and the divisor bound absorb the fixed multiplicative root factors. For an interval of length \(O(N)\le O(a)\), each residue has \(O(1)\) representatives.

For fixed reduced \(a/b\asymp N\), put \(u=p-n>0,v=-n>0\), and \(s_*=u+v\), \(p=u-v\). Since \(\lambda\) is a root of \(\lambda^2-2s_*\lambda+p^2=0\), the near-arc condition gives the integer
\[
 z_1=a^2-2s_*a b+p^2 b^2,\qquad |z_1|\ll N b^2/A=L b^2.
\]
It satisfies \(z_1\equiv a^2\pmod b\) and \(b^2p^2\equiv z_1\pmod a\). For \(b>1\), \(z_1\ne0\), by coprimality. For each fixed \(z_1\), the congruence on \(p\) has at most the above square-root-gcd bound, because \(b\) is a unit modulo \(a\); \(s_*\), hence \(u,v,n\), are then uniquely determined by the equality.

To sum the nonzero residuals, use
\[
 \sum_{\substack{0<|z|\ll L b^2\\ z\equiv a^2\ (b)}}\sqrt{\gcd(z,a)}
 \le \sum_{\substack{d\mid a\\d\ll L b^2}}\sqrt d\,
                 O(L b/d+1)
 \ll X^\epsilon(Lb+\sqrt L\,b)
 \ll X^\epsilon Lb.
\]
The CRT progression has modulus \(bd\) since \((a,b)=1\), and \(d\ll Lb^2\) uses the nonzero residual. This proves at most \(X^\epsilon Lb\) pairs \((p,n)\) for each \(a,b>1\). For \(b=1\), the zero residual is allowed and contributes \(O(\kappa(a))\); thus the bound is \(X^\epsilon(L+\kappa(a))\).

Similarly fix such a carrier pair and suppose \(\|\Psi\|\le H/A\) for \(H\ge1\). The function \((q-\lambda)^2/(4\lambda)\) has uniformly bounded derivative in \(\lambda\) when \(q,\lambda\asymp N\), so for an integer \(m_*\),
\[
 \left|\frac{(bq-a)^2}{4ab}-m_*\right|\ll H/A.
\]
The integer residual
\[
 z_2=(bq-a)^2-4abm_*
\]
has size \(O(H L b^2)\), satisfies \(z_2\equiv a^2\pmod b\), and \(b^2q^2\equiv z_2\pmod a\). The identical root/CRT sum proves at most \(X^\epsilon H Lb\) possible \(q\) for \(b>1\); for \(b=1\) it proves \(X^\epsilon(H L+\kappa(a))\). The integer \(m_*\) is determined by \(q,z_2\). In particular the same bound applies to the count of labels without including \(m_*\) as a variable.

## 3. Summing rational arcs and the kernel

For fixed reduced \(a,b>1\) the near-kernel count of triples \((p,n,q)\) is consequently
\(X^\epsilon H L^2 b^2\).
Summing \(O(Nb)\) possible numerators for each \(b\le B_0\) gives \(X^\epsilon H N L^2 B_0^4\). This overcounts any overlaps of near arcs, which is harmless for an upper bound.

For the integer arcs \(b=1\), summing gives
\[
 X^\epsilon\sum_{a\asymp N}(L+\kappa(a))(H L+\kappa(a))
 \ll X^\epsilon H(N L^2+N^{3/2}).
\]
Indeed \(\kappa(a)\le\sum_{d^2\mid a}d\) and \(\kappa(a)^2\le\sum_{d^2\mid a}d^2\), giving \(\sum_{a\asymp N}\kappa(a)\ll N\log(2N)\) and \(\sum\kappa(a)^2\ll N^{3/2}\). The cross term is absorbed as \(L,H\ge1\).

Finally sum the dyadic kernels in \(H\) against the arbitrary decay \(H^{-M_1}\), and multiply the common \(A^2/N^2\) from Section 1. This proves the stated estimate. The near-square integer family of the prior obstruction is thus not a barrier *after this averaging*, although a pointwise fixed-\((p,n)\) bound fails badly. No analogous uniform signed or unsigned gain is proved here on the generic complementary irrational carrier arcs.
