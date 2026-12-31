# Far-offset rational-direction tubes by exact homogeneous radial Legendre transform

This is a restricted signed estimate for the compact far common-\(t\)-saddle of the actual weighted reciprocal fourth moment (including the exact shifted Farey grids for hard original \(j\)-endpoints). Write \(A,N,K,L=N/A\ge1\) as before; \(N\gg K\), and the two \(m\)-stationary factors and the first \(t\)-stationary factor have common amplitude size \(A/(N\sqrt{AN})\). We use positive comparable offsets \(h,e\asymp A,\ |h-e|\asymp A\) and \(p,q\asymp N\). All amplitudes are smooth normalized compact supports in the saddle interiors, as in the previous actual-weight theorem.

Let \(w=(r,s)^T\) be a primitive rational direction, \(r,s,|r-s|\asymp R\), \(r>s>0\). Restrict the integer offsets to a tube
\[
 |\det(w,(h,e)^T)|\le W .
\]
Choose an integral unimodular complement \(w'\) with \(\det(w,w')=1\), \(|w'|\ll R\), so \(h,e\) can be written uniquely as \(d w+jw'\), \(d,j\in\mathbb Z\), \(|j|\le W\). Let \(D=A/R\), and suppose
\[
 W/(AR)\ll1,\qquad D\gg L(1+W/R)^2
\]
with the constants sufficiently separated (or a fixed power margin), and \(D\) polynomially large. The first condition is the small angular tube condition. The summed signed contributions over the \(O(R^2)\) directions and their lattice lines satisfy
\[
 \boxed{\quad X^\epsilon
 \begin{cases}
 (W+1)(AR/\sqrt L+NR^3),&0\le W\le R,\\
 AR^2/\sqrt L+NR^2W^2,&W\ge R .
 \end{cases}\quad}
\]
This is a bound for the sum of absolute values of the separately signed line contributions, and hence for their labelled aggregate. In the strict ranges below, comparable-height direction tubes are disjoint (their angular width is \(O(W/(AR))\), whereas distinct primitive directions of height \(\asymp R\) are separated by \(\gg R^{-2}\)). Smooth radial cutoffs are retained within the lines.

At balance \(A=T^3,N=T^4,L=T\), the first case gives in particular the strict sector \(W\asymp R\le T^{1/2-\eta}\), and the second gives strict \(R W\le T^{1-\eta}\), \(W\ge R\). These are near-rational direction tubes, not only exact large-gcd offsets. The theorem remains far from covering generic primitive ratios.

## 1. Exact radial Poisson and phase homogeneity

Use
\[
 F(P,H)=\frac{p\alpha-q\beta-\sqrt{(\alpha-\beta)(p^2\alpha-q^2\beta)}}2,\qquad
 H=(\alpha,\beta)^T=(h-\theta_1+\theta_3,e-\theta_4+\theta_2)^T,
\]
plus the center-grid phase \(-p\theta_3+q\theta_2\). Assume the stated far-saddle compact interior. At the center direction \(w\), the radicand remains positive, uniformly \(\asymp N^2 R^2\), since the tube angle is small.

Write \(v_\perp\) for the unit transverse vector with \(\det(w,v_\perp)=|w|\), \(a=(w\cdot w')/|w|^2\), \(s_\theta=(-\theta_1+\theta_3,-\theta_4+\theta_2)^T\). Then exactly
\[
 H=\widetilde d\, w+\eta v_\perp,\quad
 \widetilde d=d+aj+\rho_\theta,\quad
 \rho_\theta=(w\cdot s_\theta)/|w|^2,\quad
 \eta=j/|w|+v_\perp\cdot s_\theta .
\]
The effective radial coordinate \(\widetilde d/D\) lies in a fixed compact subinterval of \((0,\infty)\). Poisson summation over the translated radial lattice \(\widetilde d\in\mathbb Z+aj+\rho_\theta\) gives integer modes \(n\) and integrals
\[
 D e(n(aj+\rho_\theta))\int W_*(\tau,\theta)
 e\big(F(P,D\tau w+\eta v_\perp)-nD\tau\big)\,d\tau,\qquad \tau=\widetilde d/D .
\]
This translation formula retains the actual theta dependence; the amplitude has uniformly bounded normalized derivatives. The shift \(\rho_\theta/D=O(1/A)\) is harmless for those derivatives.

Let \(F_0=F(P,w)\), \(\ell_\perp=\nabla_H F(P,w)\cdot v_\perp\), and \(B=D(F_0-n)\). Separate degree-one homogeneity in \(H\), together with the positive transverse Hessian computed in the previous note, gives the exact representation
\[
 F(P,D\tau w+\eta v_\perp)-nD\tau
 =B\tau+\eta\ell_\perp+ L\,\eta^2 \tau^{-1}
       g\!\left(\eta/(A\tau)\right).
\]
Here \(g\) depends also on the fixed normalized \(P,w\); it is smooth and \(\asymp1\) with bounded derivatives on the small angular tube. This follows by the second-order Taylor integral defining \(g\), not by discarding any remainder at large \(\eta\). For a sufficiently small fixed tube angle, \(g+\xi g'\asymp1\) and \(2g+4\xi g'+\xi^2 g''\asymp1\); these inequalities also follow from the exact positive Hessian. Thus the radial derivative after subtraction of \(\eta\ell_\perp\) is \(B-L\eta^2\tau^{-2}(g+\xi g')\), and its second derivative in \(\tau\) is \(\asymp L\eta^2\) on the relevant support.

For a stationary mode the exact Legendre phase is linear in eta on each sign. Indeed solve the radial stationary equation before normalized rescaling:
\(\partial_{\widetilde d}F(P,\widetilde d w+\eta v_\perp)=n\).
By homogeneity this depends only on \(\eta/\widetilde d\), so for each eta sign its unique positive stationary radius is \(\widetilde d_s=|\eta|a_n\), where \(a_n\) is independent of eta. As a result
\[
 F(P,\widetilde d_s w+\eta v_\perp)-n\widetilde d_s
 =|\eta|\Psi_n
\]
exactly, with \(\Psi_n\) independent of eta. No high-order Taylor approximation in the lattice line offset is required.

## 2. Uniform Fourier estimates for each line

For \(|j|\ll R\), eta stays bounded. The same radial Fourier bounds as the second-saddle theorem hold: after extracting the linear theta phases, theta Fourier \(L^1\) is \(O(D(1+|B|)^{-1/2})\) for \(|B|\ll L\), with rapid decay \(O_M(D(1+|B|)^{-M})\) past a sufficiently large multiple of \(L\). Here is the exact homogeneous proof, also useful for larger eta. At \(|B|\le1\) rescale \(\eta=L^{-1/2} z\); on bounded \(z\) the exact normalized phase and its derivatives are bounded, and the large-\(z\) dyads are nonstationary with derivative \(\asymp z^2\). At \(1<|B|\ll L\), rescale \(\eta=\sqrt{|B|/L}\,z\). The exact phase after the fixed linear transverse term is \(|B|\) times a smooth normalized phase, uniformly nonstationary for the wrong sign of \(B\), or sufficiently small or large \(|z|\). On the relevant fixed annulus of \(z\), its stationary point is unique and its second derivative in \(\tau\) after normalization is bounded above and below. By the exact homogeneity identity, its stationary value is linear in \(z\) separately on each sign. Remove this linear phase. A parameter-dependent one-dimensional Morse change in a fixed neighborhood of the saddle makes the residual phase exactly \(|B|u^2\), with uniformly smooth derivatives. Differentiating the smooth changed amplitude gives \(O(|B|^{-1/2})\) by the elementary quadratic integral estimate in every fixed normalized parameter derivative. Stationary transitions across the original smooth \(\tau\) support cause no problem: use a fixed enlarged compact radial range for the Morse change and retain the original smooth amplitude there; outside it the phase is nonstationary. On all nonstationary dyads, normalized integration by parts to sufficiently high order proves rapid Fourier \(L^1\) decay. The theta coordinate change and the affine scale in eta preserve Fourier \(L^1\). A bounded translation of eta by \(j/|w|\) likewise preserves the estimates.

For \(|j|\gg R\), put \(J=|j|/R\gg1\), so \(|\eta|\asymp J\) with constant sign. Relevant stationary modes have positive \(B\asymp B_0=LJ^2\). Scale \(\eta=J z\); the exact normalized phase and its \(\tau\) Hessian have the preceding uniform bounds, because \(J/A\) is a small angle. Remove the exact linear Legendre value; the residual smooth theta amplitude has Fourier \(L^1\ll D/\sqrt{B_0}\). For this last estimate keep the original theta variables as parameters: the cutoff need not have bounded derivatives after expanding its shrinking support in \(z\), but \(\partial_\theta z=O(1/J)\), so the normalized phase and Morse-coordinate derivatives and the original theta-amplitude derivatives are uniformly bounded. The original-theta Sobolev estimate then gives the asserted Fourier \(L^1\) bound directly. Outside the comparable \(B_0\) range, the radial phase derivative is \(\gg |B|+B_0\), so the theta Fourier \(L^1\) is \(O_M(D(1+|B|+B_0)^{-M})\), with polynomial tails after differentiation.

The linear theta frequencies remain comparable to \(N\). In the stationary part this is exact: by the envelope theorem the derivative of the radial Legendre phase plus its theta lattice translation is the original \(F\) derivative at the radial stationary \(H\), and combining with \(-p\theta_3+q\theta_2\) gives the same four original theta frequencies \(\asymp N\). For the nonstationary regions and small \(B\), the frozen linear frequency differs from the central true one by \(O(N|\eta|/A)+O(|B|/A)\), small on the near-mode tube. Far-mode tails can be estimated to any polynomial accuracy before applying the theta theorem. After removing the stationary linear phase the inverse transverse Fourier scale is at most \(O(\sqrt L)\) in the small-eta case; in the large-eta case it is \(O(1)\). Thus Fourier modulations do not disturb the high frequencies except on rapidly negligible tails. The actual shifted-grid \(R_\rho\) bound applies to all four factors, with the same independent smooth denominator-weight separation as before. This proves the claimed radial Fourier estimates after theta summation.

The condition \(D\gg L(1+W/R)^2\) ensures at most one near Poisson integer, with all others rapidly negligible on these polynomial ranges. For the nearest one, \(|B|=D\|F_0\|\) and the preceding Fourier estimates apply.

## 3. Summing directions and lines

For each fixed \(w=(r,s)\), the same elementary imaginary-quadratic norm count as in the previous theorem gives, for \(\delta\le1\),
\[
 \#\{p,q\asymp N:\|F(P,w)\|\le\delta\}
 \ll X^\epsilon N(1+NR\delta).
\]
It depends only on \(w\), not the transverse line.

For small \(|j|\ll R\), the preceding \(B\)-dyadic sum gives \(X^\epsilon(ND+N^2R\sqrt L)\) before the common saddle amplitude. Multiplying by \(A/(N\sqrt{AN})\) yields the per-line bound \(X^\epsilon(A/(R\sqrt L)+NR)\).

For \(|j|\gg R\), the \(B\asymp B_0=LJ^2\) modes are bounded by
\[
 X^\epsilon \frac{D}{\sqrt{B_0}}\,
       N(1+NR B_0/D)
 =X^\epsilon(ND/(\sqrt L J)+N^2R\sqrt L J).
\]
The near and far nonstationary tails are absorbed by the same estimate using the norm count in \(B\)-dyadic shells and arbitrary decay. After the common amplitude, this is
\(X^\epsilon(A/(LRJ)+NRJ)\).

There are \(O(W+1)\) small lines when \(W\le R\). For \(W\ge R\), summing \(O(R)\) small lines costs \(X^\epsilon(A/\sqrt L+NR^2)\); the larger lines cost \(X^\epsilon(A/L\log(2W)+NW^2)\), since \(J\asymp |j|/R\). Multiplication by the \(O(R^2)\) directions proves the displayed theorem. The exchange/conjugation handles \(r<s\).

In the stated strict ranges, \(D\gg L(1+W/R)^2\) and the small angular condition follow directly. For example if \(W\ge R\) and \(RW\le A/\sqrt N\,X^{-\eta}\), then \(L W^2/(AR)\le X^{-2\eta}/R^3\). This also shows the theorem requires no Taylor-error cutoff on the transverse line size. All conclusions are local direction-tube estimates, not an unrestricted moment bound.


Independent mathematical audit: FULL PASS of the unimodular line decomposition, translated radial Poisson, exact linear Legendre value, normalized stationary transition estimates and signed line aggregation. External human peer review pending. This remains a local direction-tube bound.
