# C3-86 — Short-v masks: exact two-point relation and the current amplification obstruction

**Scope.** Independently cross-checked algebra and a strict limitation of the existing termwise-absolute cube estimate for sparse masks, not a theorem that all Gowers arguments, signed cube cancellation, or alternative integrated estimates must fail.

At an odd prime \(p\), fix a nonzero low ratio \(\lambda\) with \(1+\lambda\ne0\), and high digits \(i,j\) of the two reciprocal inputs. Write \(x,y=\lambda x\) canonically modulo \(p\), \(h_0=[x+y]_p\), and \(C=(x+y-h_0)/p-xq_x-yq_y\). Here \(q_x=(x[x^{-1}]_p-1)/p\). The exact necessary middle equation determines the residue of the high \(h\) digit \(v\) by
\[
V(x)\equiv C-Lx^2\pmod p,\qquad L=i+j\lambda^2+(1+\lambda^2+(1+\lambda)^2)/2.
\]
Require \(V(x)\) to have its representative in a fixed short interval \(J_V\) of length \(V\asymp p^{1/2}\) and height \(O(V)\) (the notation uses \(V(x)\) for the map, \(V\) for the scale; \(h_0\)-dependent endpoint intervals may be retained by masks).

For an integer multiplier \(t\) write \(x_t=tx-pJ_x\), likewise \(y_t,h_t\), \(b_t=(b+pK_x)/t,c_t=(c+pK_y)/t\), with \(b,c\) the canonical inverses of \(x,y\). The exact cocycle \(q_{tx}=q_x+xK_x-J_x b_t\) and lower-sum carry identity give
\[
V(tx)\equiv tC-tx^2(K_x+\lambda^2K_y+tL)+J_h\pmod p.
\]
For distinct multipliers \(t,s\), if both transported high digits \(v_t,v_s\) lie in \(J_V\), then
\[
s v_t-t v_s-sJ_h(t)+tJ_h(s)\equiv ts\{K_x(s)+\lambda^2K_y(s)+sL-K_x(t)-\lambda^2K_y(t)-tL\}x^2\pmod p.
\]
The LHS lies in an interval of size \(O(RV+R^2)\) for \(t,s\le R\). Thus on each fixed carry mask with nonzero scalar RHS coefficient, \(x^2\) lies in a specified short dilate of an interval. The bound by number of residues is \(O(RV+R^2)\), not square-root cancellation for the remaining high phase. Multiple multipliers give simultaneous residue restrictions; their intersections with genuine carry masks and signs are a possible future target.

For reduced rational multiplier \(t=w/u\), the same formula follows from \(x'=(w x+pA_x)/u\), \(b'=(u b+pB_x)/w\), and bounded integer canonical carries (absolute value at most \(2R\)); \(q'=q+(B_x/u)x+(A_x/w)b\bmod p\), \(u c_0'=wc_0+A_x+A_y-A_h\), where \(c_0=(x+y-h_0)/p\). Thus
\[
u v'-w v+A_h\equiv (w/u)\{(u-w)L-B_x-\lambda^2B_y\}x^2\pmod p.
\]
The left-side height is \(O(RV)\) for \(u,w\le R\) (with \(V\ge1\)). This is a genuine short-range constraint; the carries cannot be dropped from intersection counting.

## 1. Absolute sparse cube bound

For fixed high-pattern phase \(f(x)\) of modulus one multiplied by the genuine mask \(\mathbf1_{V(x)\in J_V}\), put \(M=\#\{\text{active }x\}\). The natural diagnostic scale \(M\asymp p^{1/2}\) is not asserted as a proved uniform count. The existing pointwise inverse-quotient argument averages \(t\in[1,R]\) and uses a cube of order \(r\), \(m=2^r\) vertices, zero-extension to a cyclic group of length \(O_r(R)\). Repeated Cauchy–Schwarz/Jensen bounds the normalized sum by the \(m\)-th root of an average of signed cube correlations. Fully collapsed cubes \(h_1=\cdots=h_r=0\) contribute a nonnegative term of scale \(R^{-r}M/p\) before taking that root, since all vertices coincide and the product is just the mask. Any proof bounding the individual correlations absolutely and retaining this term, even if every other correlation bound were zero, therefore yields an upper bound containing \((R^{-r}M/p)^{1/m}\). At \(M\asymp p^{1/2}\), certifying \(|\sum f|\ll p^{1/2-\delta}\) this way needs
\[
r\log_p R\ \ge (m-1)/2+m\delta.
\]
This contradicts the small carry-completion range \(\log_p R<1/[2J(m+1)]\) for \(J\) quotient coordinates in this argument. This is not a lower bound on the true cube norm, nor an impossibility result for signed cancellation between cubes.

## 2. Fourier marker alone

Expanding the \(v\) indicator by additive Fourier costs normalized \(\ell^1\) norm \(O(\log p)\), not the needed support density \(V/p\asymp p^{-1/2}\). \(\ell^2\) Parseval is insufficient on its own: even if the map \(V(x)\) had collision energy \(O(p^{1+\varepsilon})\) into \(\mathbf F_p\), the resulting elementary Cauchy bound on the signed short sum would be \(O(p^{3/4+\varepsilon})\), above raw \(M\asymp p^{1/2}\). This is a limit of these elementary norm estimates, not a lower bound on the true weighted sum.

## 3. Conditional transport

Try correcting integer high reciprocal digits under \(t\) by
\[
K_x+t i'\equiv i+(1-t)/2,\qquad K_y+t j'\equiv j+(1-t)/2.
\]
This cancels the separate \(x^2,y^2\) terms but leaves
\(v'\equiv t v+J_h+(t-t^2)h_0^2/2\bmod p\).
The quadratic shift need not lie in the window of length \(p^{1/2}\). Further corrections \(\Delta i,\Delta j\) must satisfy
\[
\Delta i+\lambda^2\Delta j\equiv(1-t)(1+\lambda)^2/2,
\]
with two ranges of size \(p^{1/4}\). Their image has only \(O(p^{1/2})\) residues, so cannot supply an arbitrary-uniform transport. This does not exclude favorable shifts of the genuine arithmetic.

**Remaining target:** an integrated weighted estimate on the generic dual-good low-ratio pairs (or a conditional signed estimate on genuine middle-compatible triples) at the raw critical \(p^2\) scale. Neither the uniform fixed-pattern phase result nor these constraints prove it.
