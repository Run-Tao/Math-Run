# Far-saddle angular bilinear reduction and the remaining signed discrepancy

This is a local structural reduction, not a new global fourth-moment estimate. Work in the separated, comparable, positive-offset portion \(h,e\asymp A,\ |h-e|\asymp A\) of the high dyads of the reciprocal transform, with \(N\asymp JK,\ L=N/A\), \(X_0=A^2N\). At balance \(A=T^3,N=T^4,K=T\). All stationary points below are in fixed compact interiors of the positive dyadic supports. Smooth normalized amplitudes, or hard \(j\)-endpoints via the exact shifted-grid Fourier transfer, are allowed.

## 1. The common multiplier obstruction

For clarity take all four Farey shifts zero. This is an actual summand when the original \(k\)-coefficients are positive and unshifted: its weight is \(\sum_{k\sim K}1/k\asymp1\). For \(\alpha=h,\beta=e\), the common \(t\)-saddle has \(w=w_\alpha=w_\beta>0\), with
\[
 p^2=4X_0^2t^2w^3/\alpha+X_0^2t^2w^4,\qquad
 q^2=4X_0^2t^2w^3/\beta+X_0^2t^2w^4.
\]
Choose fixed normalized distinct close positive \(h/A,e/A\), and \(Aw,t\) in compact positive intervals so \(x/A=\sqrt{(h/A)/(Aw)+(h/A)^2/4}\), and the analogous \(y/A\), lie in the interiors of admissible centered \(m\)-supports. Such a choice is possible by choosing the offset and \(m\)-cutoffs. Writing \(\Omega=Aw\), the two displayed equations, divided by \(N^2\), are
\(p^2/N^2=t^2(4\Omega^3/(h/A)+\Omega^4)\), and similarly for \(q\). The ratio of these two expressions varies strictly with \(\Omega\) when \(h\ne e\), while their common scale varies strictly with \(t\). Consequently the map \((\Omega,t)\mapsto(p/N,q/N)\) is locally a diffeomorphism. After shrinking the normalized \(h,e\) boxes, there is a common fixed open normalized rectangle for \(p,q\) whose stationary points remain in the interiors.

There are \(\gg A^2\) coprime integer \(h,e\) in these boxes and, independently, \(\gg N^2\) coprime integer \(p,q\) in that rectangle, by the elementary Möbius count on fixed proportion rectangles. The two \(m\)-stationary amplitudes have product \(\asymp A/N\). The unique \(t\)-saddle has second derivative \(\asymp AN\); take a positive cutoff there. Uniform one-dimensional stationary phase, with the positive leading amplitude and negligible relative error, gives absolute size \(\asymp (A/N)(AN)^{-1/2}\) for each such label integral in the transformed saddle sum. Its total absolute mass over these jointly primitive labels is therefore
\[
 \gg A^2N^2\frac{A}{N\sqrt{AN}}=A^2\sqrt{AN}.
\]
This does not give a lower bound for the signed moment. It shows that summing nontrivial common integer multipliers of \((h,e)\) or \((p,q)\), then taking absolute values on all jointly primitive labels, cannot by itself prove the desired \(A^2\) bound. The obstruction is already present at the zero shifts, before the other Farey labels.

## 2. A bilinear normal form on angular cells

Set \(Q=(AN)^{1/4}\), \(U=N/Q\), \(V=A/Q\). Then \(UV=Q^2\) and \(U/V=L\). Restrict for now to angular cells of width \(cQ^{-2}\), centered at primitive integer direction vectors \(v,w\) of size comparable to \(Q\), for \(p/q\) and \(\alpha/\beta\), respectively. This statement concerns these cells, not a claimed full Farey cover by comparable-denominator directions. At most \(O(Q^4)\) pairs of such directions exist.

For each direction use an integral unimodular complement of size \(O(Q)\), giving matrices \(B_p=(v,v')\), \(B_h=(w,w')\). Put \(P=(p,q)^T=B_px\) and \(H_*=(\alpha,\beta)^T=B_hy\). On the cells, \(x\ll U\), \(y\ll V\), since the determinants measuring transverse displacement are \(\ll QN/Q^2=U\) and \(\ll QA/Q^2=V\). Their normalized radial coordinates are bounded away from zero.

The exact signed saddle phase, excluding the linear Farey center translations \(-p\theta_3+q\theta_2\), is
\[
 F(P,H_*)=\frac{p\alpha-q\beta-\sigma\sqrt{(\alpha-\beta)(p^2\alpha-q^2\beta)}}{2}.
\]
Here \(\sigma=\operatorname{sgn}(\alpha-\beta)\) and the radicand stays positive with normalized size bounded above and below on the chosen compact far-saddle support. The phase is separately homogeneous of degree one in \(P\) and \(H_*\). Let \(C\) be its mixed Hessian at \((v,w)\). Euler identities give equality of values and both first derivatives between \(F\) and \(P^TC H_*\) at the central directions, also after each positive radial rescaling. Angular Taylor hence gives
\[
 F(P,H_*)=x^TM y+E(x/U,y/V),\qquad M=B_p^TCB_h,
\]
where all fixed-order normalized derivatives of \(E\) are bounded uniformly. Indeed the relative angular deviations and their normalized derivatives are \(O(Q^{-2})\), phase scale \(AN=Q^4\), and the remainder starts at total angular order two. The same holds when the smooth saddle amplitude, including its theta dependence, is inserted. Expand the bounded smooth residual exponential and normalized amplitudes in Fourier series or Fourier integrals in \(x/U,y/V\), the four theta variables, and the denominator-mask parameters as in the actual-weight smoothing theorem. This has summable normalized coefficients. One can retain separate compact cutoffs \(W_1(x/U)\), \(W_2(y/V)\); the latter vanishes near \(y=0\). Polynomial Fourier tails are negligible.

## 3. Poisson in the shifted angular lattice

For each Fourier-separated term, write the actual shifted variables
\[
 (\alpha,\beta)^T=(h,e)^T+s,\qquad s=(-\theta_1+\theta_3,-\theta_4+\theta_2)^T.
\]
Thus \(y=B_h^{-1}(h,e)^T+B_h^{-1}s\) ranges over a translated copy of \(\mathbb Z^2\) since \(B_h\) is unimodular. If the Fourier mode in \(y/V\) is \(\ell\), exact Poisson summation gives
\[
 \sum_y W_2(y/V)e(x^T My+\ell\cdot y/V)
 =V^2\sum_{n\in\mathbb Z^2}
 \widehat W_2(V(n-M^Tx)-\ell)e(n\cdot B_h^{-1}s).
\]
Put \(n_*=(n_1^*,n_2^*)^T=B_h^{-T}n\in\mathbb Z^2\). Combining the last exponential with \(-p\theta_3+q\theta_2\), the four linear theta frequencies are
\[
 -n_1^*,\quad n_2^*+q,\quad n_1^*-p,\quad -n_2^*,
\]
up to their separated Fourier modulations. On the effective support \(n_* = C^TP+O(X^{\epsilon}Q/V)\), all four have size comparable to \(N\). This follows from the actual saddle derivative identities: differentiating the centered pair phases (including their grid terms) with respect to a theta variable gives, in absolute value, \(tX_0/(x\pm\alpha/2)^2\asymp N\), or the corresponding \(y,\beta\) expression. Replacing the true direction derivatives by central derivatives costs \(O(N/Q^2)=O(Q/V)\). The Fourier tails where this approximation leaves that scale can be bounded to any fixed polynomial saving.

Thus the four actual Farey sums factor into linear weighted sums \(R_i\) at those frequencies. The earlier uniform shifted-grid theorem bounds each \(R_i\ll X^\epsilon\), including four different fixed shifts and arbitrary bounded \(k\)-masks, since \(N\gg K\) in these dyads. This argument does not attempt to absorb the theta shifts into a thickened angular cutoff; the translated-lattice Poisson is exact. In the zero modulation unshifted case at integer frequency, \(R_i(n)=\sum_{k\sim K,k\mid n}b_k\).

The residual signed local sum for each separated mode is therefore of form
\[
 V^2 \sum_{x\in\mathbb Z^2}W_1(x/U)e(\xi\cdot x/U)
 \sum_{n\in\mathbb Z^2}\widehat W_2(V(n-M^Tx)-\ell)
 \prod_{i=1}^4 R_i(\text{the above linear labels plus modulations}).
\]
The smooth mode-dependent factors and the overall stationary amplitude \(\asymp A/(NQ^2)\) are understood. Because \(W_2(0)=0\), its Fourier kernel has integral zero. This is a signed lattice discrepancy with the actual restricted divisor weights; it is not a nonnegative modular near-incidence count.

## 4. Why unsigned local counting alone still loses a power

After absolute values and the uniform linear Farey bound, one is led (up to rapid dyadic tails) to \(V^2\) times the count of \(x\ll U\) with
\[
 \|M^Tx-\ell/V\|_{\mathbb T^2}\ll X^\epsilon/V.
\]
Even the equidistribution-size count \(U^2/V^2\) gives local cost \(U^2\), not \(UV=Q^2\). With \(O(Q^4)\) angular-cell pairs and amplitude \(A/(NQ^2)\), the resulting scale is \(AN\), not \(A^2\); the precise leftover factor is \(N/A=L\) (equal to \(K\) at balance). This is only an accounting statement for the angular architecture, not a proof that the actual dyadic labels attain this absolute scale.

There is a deterministic obstruction to replacing the centered modular-envelope count by a uniformly smaller one. For any real \(2\times2\) matrix \(M\), \(U\gg V\ge1\), map the integer points of \([0,U]^2\) to \(M^Tx\bmod1\), and partition the torus into \(O(V^2)\) squares of side \(O(1/V)\). Cauchy gives \(\gg U^4/V^2\) ordered within-square pairs. Their differences lie in \([-U,U]^2\) and each difference occurs \(O(U^2)\) times. Discarding the zero difference leaves \(\gg U^2/V^2\) distinct nonzero near-zero vectors (for \(U/V\) larger than a fixed constant). Thus no uniform improvement in this size is possible for the centered signed-difference envelope. This does not assert a lower bound in every positive dyadic angular cell, or for the actual signed kernel.

The remaining needed gain is cancellation in the signed \(x,n\) sum of Section 3, or a stronger joint arithmetic treatment of its four restricted-divisor factors. Neither uniform pointwise linear Farey bounds nor a common-multiplier count supplies it.

## 5. Exact mixed Hessian and elementary irrational nonresonance

At a genuine common \(t\)-saddle write
\[
 \lambda=tX_0w^2=\sqrt{\frac{\alpha p^2-\beta q^2}{\alpha-\beta}}>0,\quad
 u=\frac{p}{2\lambda}=\frac{x_{\rm center}}{\alpha}>\tfrac12,\quad
 v=\frac{q}{2\lambda}=\frac{y_{\rm center}}{\beta}>\tfrac12.
\]
Then \(\alpha(u^2-1/4)=\beta(v^2-1/4)=1/w\), and direct differentiation of the exact signed phase gives
\[
 F_\alpha=-\frac{(p-\lambda)^2}{4\lambda},\qquad
 F_\beta=\frac{(q-\lambda)^2}{4\lambda}.
\]
These signs also follow from differentiating the original centered pair phase plus its grid translation: for the \(\alpha\) derivative one obtains \(-tX_0/(x_{\rm center}+\alpha/2)^2\), and conversely for \(\beta\).

With \(\Delta=\alpha-\beta\), the mixed Hessian, in the orientation \(C^T=\partial(F_\alpha,F_\beta)/\partial(p,q)\), is the rank-one perturbation
\[
 C^T=\begin{pmatrix}1/2-u&0\\0&v-1/2\end{pmatrix}
 +rs^T,\quad
 r=\binom{u^2-1/4}{-(v^2-1/4)},\quad
 s=\binom{2\alpha u/\Delta}{-2\beta v/\Delta}.
\]
Since \(\Delta=(v^2-u^2)/(w(u^2-1/4)(v^2-1/4))\), the rank-one determinant lemma simplifies to the exact identity
\[
 \det C=\frac{(u-1/2)^2(v-1/2)^2}{u+v}>0.
\]
It is uniformly bounded away from zero and infinity on the fixed compact far-saddle support. If \(D_0=\operatorname{diag}(1/2,-1/2)\), then \(C^T-D_0=\operatorname{diag}(-u,v)+rs^T\); the rank-one correction after dividing by this last diagonal has square zero since \(s^T\operatorname{diag}(-u,v)^{-1}r=0\). In particular \(\det(C^T-D_0)=-uv\).

At a rational direction center \((p_0,q_0,\alpha_0,\beta_0)\) the number \(\lambda_0^2\) is rational. We have \(C^T=D_0+\lambda_0^{-1} C_1\), with \(C_1\) rational and
\[
 \det C_1=-p_0q_0/4.
\]
When \(\lambda_0\) is irrational, there is therefore no nonzero exact integer resonance \(M^Tx\in\mathbb Z^2\): multiply by the inverse unimodular matrices to get \(C^TP\in\mathbb Z^2\) with \(P\in\mathbb Z^2\), and compare its rational part to the irrational scalar times the nonzero rational vector \(C_1P\). This only excludes exact resonances; the denominators of \(C_1\) can be of size comparable to \(Q^4\), so no quantitative near-resonance or signed discrepancy bound is implied.


Independent mathematical audit: PASS for the exact mixed Hessian, angular Taylor and shifted-lattice Poisson, absolute primitive-saddle mass and centered envelope obstruction within their stated scopes. External human peer review pending. The signed primitive-ratio discrepancy is not proved.
