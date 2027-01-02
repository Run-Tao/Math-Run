# C3-344: Exact Haar covariance for distinct-label affine x joinings

January 1, 2027. This theorem is a continuation of the affine Hecke-type joining diagnostic. It gives the Haar-mean side of that proposed strategy for all distinct a,a', with or without common factors. It does NOT estimate the deterministic horocycle path versus Haar. We use a harmless smooth vertical truncation of the thin tests; no integrability assertion for the original untruncated rank-one Haar covariance is required.

## 1. Tests, joining, and truncation

Retain \(a,a'\asymp A\), \(a\ne a'\), and the adjacent scales \(H=A^2K/B\), \(P\asymp H C_0\), \(\gamma_a=H^2/(P a^2)\asymp\gamma=K/(B C_0)\). Define \(r=a/a'\), \(D_r=\operatorname{diag}(r^{-1},r)\), \(\ell=H^2(a'-a)/a'^2\), and
\[
L=n(\ell)D_r,\qquad n(t)=\begin{pmatrix}1&0\\t&1\end{pmatrix}.
\]
The prior affine chart identifies the two tests on the common orbit by \(f(g\Lambda_1^0)\), \(f'(Lg\Lambda_2^0)\) in Siegel-transform notation, where
\[
\Lambda_1^0=\mathbb Z^2+(0,-1/a^2),\qquad
\Lambda_2^0=D_r^{-1}\mathbb Z^2+(0,-1/(aa')).
\]
Here \(f=f_{a,x}\), \(f'=f_{a',x}\) are the exact normalized thin affine tests from that note. In coordinates \((u,v)\), their u-support is a fixed compact interval in \((0,\infty)\); they and each fixed-order u-derivative have uniform decay \(O_M((1+|v|/\gamma_a)^{-M})\) (or with \(a'\)). This follows directly from the smooth normalized \(\alpha\), the Schwartz kernel \(\kappa(v/(\gamma_a u))\), and the compact u-support.

Choose a fixed smooth cutoff equal to one for \(|v|\le \gamma_a X^\zeta\) and zero for \(|v|\ge 2\gamma_a X^\zeta\), where \(\zeta>0\) is sufficiently small and fixed; likewise for \(f'\). Use these compactly supported tests in the rest of the theorem, denoting them again by \(f,f'\). On the actual path and for the continuous reference, this changes the smoothed counts by an arbitrarily power-small error: the number of integer h,k on the original \(\alpha\)-support is polynomial, and the kernel tail has arbitrary power decay. The same applies after summing over all a,a' and multiplying by the polynomial variance normalization. This argument concerns the actual path; we do not claim that the omitted untruncated Haar rank-one contribution is integrable.

Set \(S=|\ell|\asymp H^2|a-a'|/A^2\). Since \(S/\gamma\asymp P|a-a'|\) grows by a fixed power, the truncated vertical support is \(o(S)\). Thus the product tests on any parallel pair of nonzero vectors is identically zero: if \(z=(u,v)\) is in the first support and \(z'=(u',v')\) the second, their pre-left-factor vectors would be \(z\) and
\[
L^{-1}z'=(r u',r^{-1}(v'-\ell u')).
\]
The first slope is \(o(S)\), while the second slope is \(-\ell/r^2+o(S)\); both first coordinates are positive. These vectors cannot be parallel. Neither affine lattice contains the zero vector since a,a' are large.

## 2. Stabilizer and row-lattice orbit counting (all gcds)

Write \(g_0=(a,a')\), \(a=g_0 b_1,a'=g_0 b_2\), \((b_1,b_2)=1\). Put
\[
Q_0=aa',\qquad n_0=\operatorname{lcm}(a^2,a'^2)=Q_0^2/g_0^2,\qquad
\Pi=\prod_{p\mid Q_0}(1-p^{-2}).
\]
For a matrix \(\begin{pmatrix}p&q\\v&s\end{pmatrix}\in SL_2(\mathbb Z)\), preserving both underlying linear lattices requires \(b_1^2\mid q,\ b_2^2\mid v\). Preserving both affine shifts further forces \(a^2\mid q\), \(s\equiv1\bmod a^2\) and \(s\equiv1\bmod a'^2\); these are also sufficient, as follows by applying the matrix to the first shift and \(D_r\gamma D_r^{-1}\) to the second shift in its ordinary lattice coordinates. Consequently the affine stabilizer satisfies
\[
a^2\mid q,\quad b_2^2\mid v,\quad p\equiv s\equiv1\bmod n_0.
\]
The condition on p follows from the determinant, since \(a^2b_2^2=n_0\). Its image modulo \(n_0\) has n0 elements (the upper and lower off-diagonal choices number \(b_2^2,a^2\), respectively). The usual surjectivity of reduction and the prime-power order formula for \(SL_2\) give index \(n_0^2\Pi\).

Represent both affine vectors, using integer coordinates (the signs of k,k' are immaterial), as the columns of
\[
D M\operatorname{diag}(1,r),\qquad
D=\operatorname{diag}(1,1/a^2),\qquad
M=\begin{pmatrix}h&h'\\a^2 k-1&a'^2 k'-1\end{pmatrix}.
\]
Their determinant is \(m/Q_0\) where \(m=\det M\). The action of the affine stabilizer on M is by left multiplication by its conjugate under D, exactly
\[
\Gamma_1(n_0)=\left\{\begin{pmatrix}p&q\\v&s\end{pmatrix}\in SL_2(\mathbb Z):
v\equiv0,\ p\equiv s\equiv1\bmod n_0\right\}.
\]
We count its left orbits on such matrices with any fixed nonzero integer determinant m.

The left \(SL_2(\mathbb Z)\)-orbits of integer matrices of determinant m correspond to row lattices of index \(|m|\), with orientation determined by the sign of m. A positive-orientation representative is the row HNF
\[
M_0=\begin{pmatrix}d&e_0\\0&f_0\end{pmatrix},\qquad d f_0=|m|,\quad 0\le e_0<f_0 .
\]
For negative orientation multiply one row by -1, without affecting the counts below. Each matrix has trivial left stabilizer. Left \(\Gamma_1(n_0)\)-cosets in \(SL_2(\mathbb Z)\) correspond exactly to primitive bottom rows \((r_1,r_2)\bmod n_0\): equality of the bottom rows modulo n0 implies their quotient lies in \(\Gamma_1(n_0)\), and every primitive row extends to a determinant-one matrix modulo n0 and lifts by surjectivity. An orbit in the affine family is permitted precisely when the bottom row of the transformed matrix obeys
\[
r_1 d\equiv -1\bmod a^2,\qquad r_1 e_0+r_2 f_0\equiv -1\bmod a'^2 .
\]
For negative orientation the fixed representative can change equivalent signs of the coefficients, with identical counts. Both displayed congruences are local, and the HNF e0 range has independent residues by CRT modulo the prime powers dividing f0.

Let \(p^t\Vert |m|\), \(e_1=v_p(a^2)\), \(e_2=v_p(a'^2)\), \(e=\max(e_1,e_2)\). If \(e=0\), the local HNF number is \(\sigma(p^t)\). If only \(e_1>0\), then d is a p-unit, \(v_p(f_0)=t\). The first congruence fixes \(r_1\bmod p^e\), \(r_2\) has \(p^e\) choices, and there are \(p^t\) e0 choices, giving \(p^{t+e}\). If only \(e_2>0\), write \(j=v_p(f_0)\). The second column must be primitive modulo p, with \(\varphi(p^j)\) e0 choices for \(j>0\), one at \(j=0\); each allows \(p^e\) primitive row solutions. Summing \(\sum_{j=0}^t\varphi(p^j)=p^t\) again gives \(p^{t+e}\).

If both \(e_1,e_2>0\), d must be a p-unit and \(v_p(f_0)=t\). The first congruence gives \(p^{e-e_1}\) choices of unit \(r_1\bmod p^e\). Put \(j=\min(t,e_2)\). For each such \(r_1\), the second congruence is soluble iff \(r_1e_0\equiv-1\bmod p^j\), giving \(p^{t-j}\) choices for the local e0 residue. There are then \(p^{e-e_2+j}\) lifts of \(r_2\bmod p^e\). The row is primitive automatically because \(r_1\) is a unit. The product count is \(p^{t+2e-e_1-e_2}=p^{t+e-\min(e_1,e_2)}\).

Combining these disjoint local counts proves the exact orbit count
\[
\#\{\Gamma_{\rm aff}\text{-orbits at determinant }m/Q_0\}
=\frac{n_0}{g_0^2}|m|\,G(m),\qquad
G(m)=\sum_{\substack{d\mid |m|\\(d,Q_0)=1}}d^{-1}.
\]
Indeed the extra prime exponent \(e-\min(e_1,e_2)\) over primes dividing Q0 is precisely the exponent in \(n_0/g_0^2\), and \(\sigma(p^t)/p^t=\sum_{j=0}^t p^{-j}\) for other primes. This uses no coprime restriction on a,a'.

## 3. Haar normalization and unfolding

Normalize the (left and right invariant) Haar measure of \(SL_2(\mathbb R)\) in column coordinates
\[
(u,\ t u+u^\perp/|u|^2),\qquad u\in\mathbb R^2\setminus\{0\},\quad t\in\mathbb R,
\]
as \(du\,dt\), with \(u^\perp\) the positive 90-degree rotation. Left multiplication preserves this element, since it preserves du and changes t by a translation depending on u. The volume of \(SL_2(\mathbb R)/SL_2(\mathbb Z)\) is \(\zeta(2)\): write \(u=(r_0\cos\theta,r_0\sin\theta)\); inverting the matrix sends the upper-half-plane coordinate to \(-t+i/r_0^2\). Thus \(du\,dt\) is one-half of hyperbolic area times dtheta, whose fundamental ranges have area \(\pi/3\) and rotational length \(\pi\) (because \(-I\) is in the lattice). This gives \(\pi^2/6\).

For any fixed independent pair of vectors of determinant \(\delta\ne0\), right invariance and the column parameterization give
\[
\int_{SL_2(\mathbb R)} f(gv_0)f'(Lgw_0)\,dg
=\frac1{|\delta|} I(\delta),
\]
where
\[
I(\delta)=\int_{\mathbb R^2}\int_{\mathbb R}
  f(u) f'(L(tu+\delta u^\perp/|u|^2))\,dt\,du.
\]
To verify the factor, right translate the pair matrix by its determinant-one part to reduce it to \(\operatorname{diag}(1,\delta)\); in the column coordinates the second coefficient changes from t0 to \(\delta t_0\). Also
\[
\int_{\mathbb R}I(\delta)\,d\delta=(\int f)(\int f'),
\]
because the map from (t,delta) to the second vector has Jacobian one for each nonzero u, and L has determinant one.

All rank-one products vanish by the support argument. Unfold the independent-vector sum orbit by orbit; each ordered independent pair has trivial stabilizer. Divide by the cover volume \(n_0^2\Pi\zeta(2)\) to obtain the exact pair Haar mean
\[
\mathbb E_{\rm Haar}[\widehat f(g\Lambda_1^0)\widehat f'(Lg\Lambda_2^0)]
=\frac1{Q_0\Pi\zeta(2)}\sum_{m\ne0}G(m)I(m/Q_0).
\]
If the second test is complex-conjugated in the covariance, simply use its conjugate throughout. The prefactor identity here is \((n_0/g_0^2)Q_0/n_0^2=1/Q_0\). Absolute convergence also follows from compact support of I away from zero and the finite orbit counts.

The individual Haar means are exactly \(\int f,\int f'\). For clarity, the single affine shift with denominator q has uniform orbit over primitive residue vectors modulo q, by reduction surjectivity. Its lift average is
\[
\frac1{q^2\prod_{p\mid q}(1-p^{-2})}
\sum_{\substack{z\in\mathbb Z^2\\(\gcd(z_1,z_2),q)=1}} f(g z/q).
\]
Unfolding primitive lattice vectors gives normalized mean \(\zeta(2)^{-1}\int f\): the stabilizer of the first basis vector is the integer upper unipotent, so the column parameter t ranges over an interval of length one. Decomposing z into positive scalar d times a primitive vector and summing \(\sum_{(d,q)=1}d^{-2}=\zeta(2)\prod_{p\mid q}(1-p^{-2})\) proves the claimed affine mean. The pair cover projects to each single-shift cover with normalized Haar pushed forward; for the second projection include right translation by \(D_r^{-1}\) and the fixed determinant-one left factor L. Thus the above pair formula minus the product of continuous integrals is precisely the centered Haar covariance for the truncated tests.

## 4. Riemann estimate of the signed Haar mean

Write \(u=(u_1,v)\), \(z'=(u',v')\). In the support of the two tests
\[
\delta=\det(u,L^{-1}z')=\frac{u_1v'}r-\left(\frac{\ell u_1}r+r v\right)u' .
\]
The coefficient of u' has magnitude comparable to \(S=|\ell|\), since the first coordinates lie in fixed positive intervals and the truncated vertical widths are \(o(S)\). Consequently I has support at \(|\delta|\asymp S\), away from zero, and one can solve for u' in its defining density. The resulting integral is
\[
I(\delta)=\int_{\mathbb R^2}\int_{\mathbb R}
 \frac{f(u_1,v)\,f'(u'(\delta),v')}{|\ell u_1/r+r v|}\,dv'\,du_1\,dv,\quad
u'(\delta)=\frac{u_1v'/r-\delta}{\ell u_1/r+r v}.
\]
All derivatives in the u'-coordinate are bounded with the same rapidly decaying normalized v' envelope. Integrating these envelopes in v,v' costs \(O(\gamma_a\gamma_{a'})=O(\gamma^2)\). The denominator contributes \(S^{-1}\), and differentiating once in delta contributes a further \(S^{-1}\). Thus
\[
\|I\|_\infty\ll \gamma^2/S,\quad
\|I'\|_\infty\ll \gamma^2/S^2,\quad
\operatorname{TV}(I)\ll\gamma^2/S,\quad
\int |I|\ll\gamma^2.
\]

Expand \(G(m)\) by its divisors and use \(I(0)=0\):
\[
\frac1{Q_0}\sum_{m\ne0}G(m)I(m/Q_0)
=\frac1{Q_0}\sum_{\substack{d\ll S Q_0\\(d,Q_0)=1}}\frac1d
       \sum_{j\in\mathbb Z} I(dj/Q_0).
\]
The elementary Riemann estimate gives
\[
\sum_j I(dj/Q_0)=\frac{Q_0}{d}\int I+O(\operatorname{TV}(I)).
\]
The sum of \(d^{-2}\) over all positive d coprime to Q0 is \(\zeta(2)\Pi\); its tail beyond a fixed support cutoff comparable to \(S Q_0\) is \(O((S Q_0)^{-1})\). Summing the Riemann errors harmonically therefore proves
\[
\left|\mathbb E_{\rm Haar}
 [(\widehat f-\int f)(\widehat f'-\int f')]\right|
\ll \frac{\gamma^2\log(2S Q_0)}{S Q_0},
\]
uniformly in the x-parameter and ALL distinct a,a'. The use of complex conjugation on the second factor changes nothing.

Since \(Q_0\asymp A^2\), \(S\gtrsim H^2/A^2\), this Haar covariance is far below the pair budget \(\gamma/A\). Its absolute aggregate over all \(O(A^2)\) distinct pairs and the normalized x integral is at most \(O_\epsilon(X^\epsilon \gamma^2 A^2/H^2)=O_\epsilon(X^\epsilon/(A^2 C_0^2))\), already smaller than the desired \(A\gamma\rho^{-1/3}\). The actual path covariance differs negligibly from that of the truncated tests, as in §1; this does not imply it differs negligibly from their Haar covariance.

The remaining issue in the affine-joining route is a quantitative path-versus-Haar transfer for these special thin tests. The previously established generic-test mixing obstruction still applies; nothing here establishes such transfer. No global C3 exponent is inferred. Independent mathematical cross-check: two independent reviewers and coordinating review verified the all-gcd affine stabilizer, exact local orbit count, Haar measure and unfolding, individual means, shear exclusion, compact truncation and divisor Riemann error. Deterministic short-path transfer is not established.
