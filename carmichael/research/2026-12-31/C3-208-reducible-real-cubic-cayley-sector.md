# Cayley counting for the reducible real rank-two cubic in the near-Korselt return

Independently AI-audited proof note, 31 December 2026. This is a positive restricted sector of the near-Korselt count, using the rational-root cases of the real determinant comparison. It does not control the generic irreducible cubic.

## 1. Setup and sector

Use \(a\asymp A,b\asymp B,c\asymp C\), \(A\lesssim B\asymp C\), \(k\asymp K\), \(m=n'\asymp kA\), all positive integers of polynomial height in \(X\). Put
\[
 P=abc,\quad Q=ab+bc+ca,\quad S=a+b+c,\quad
 E=kP-mQ,\quad e=E-S,\quad h_u=ku-m.
\]
We count with weight \(1/k\), as in the reviewed jointly stationary mixed B-process. Let \(E_*\) be the upper bound on \(|e|\) in a shell. On the adjacent hard scales, for all shells with \(E_*\ll B^2 T^{1/2}\), one has \(h_a,h_b,h_c>0\): indeed \(h_a bc=ma(b+c)+S+e\), and \(mAB\asymp kA^2B\gg B^2 T^{1/2}\); the other coordinates are analogous. Also \(h_i\ll kB\).

Define the real determinant polynomial
\[
 F(r)=h_a h_b h_c-r^2(h_a+h_b+h_c)-2r^3.
\]
It is the determinant of a real symmetric matrix with these three fixed diagonals and common off-diagonal \(-r\). The earlier structural obstruction showed that on the genuinely near \(|e|\ll B\) regime its positive rational root, if any, must be \(r=m\), equivalent to exact raw homogeneous resonance \(E=0\). Here we do not need that obstruction: we count tuples for which \(F\) has ANY rational root, of either sign. Such a root is exactly the reducible-over-\(\mathbb Q\) case of the cubic.

## 2. Distinct coordinates with a rational root

Suppose \(a,b,c\) are distinct, so \(h_a,h_b,h_c\) are distinct, and let \(r\in\mathbb Q\) satisfy \(F(r)=0\). Since the diagonals are positive, \(r\ne0\). The leading coefficient of \(F\) is \(-2\), so the rational root theorem implies \(2r\in\mathbb Z\). Also \(|r|\ll kB\): if \(|r|\) exceeds a sufficiently large constant times \(kB\), its cubic term dominates both the quadratic and constant terms, whose coefficient sizes are \(O(kB)\) and \(O((kB)^3)\), respectively.

The determinant is that of \(\mathrm{diag}(h_a+r,h_b+r,h_c+r)-r\mathbf1\mathbf1^T\). Thus
\[
 U=(-2r,2(h_a+r),2(h_b+r),2(h_c+r))
\]
is an integer point on Cayley's cubic, \(e_3(U)=0\), by the rank-one determinant expansion (or direct expansion, \(e_3(U)=8F(r)\)). It is outside all nine exceptional lines. The first coordinate is nonzero. If any of the other three coordinates vanishes, the determinant expansion with one zero diagonal in the rank-one presentation forces another to vanish, since \(r\ne0\); this contradicts distinct \(h_i\). Finally any pairing of the four coordinates into two disjoint pairs pairs \(-2r\) with one \(2(h_i+r)\), whose sum is \(2h_i>0\); hence it cannot lie on a paired-sums-zero line. This also handles negative \(r\) without any sign assumption about the other three coordinates.

Write \(U=G v\) with \(G>0\) and \(v\) primitive. Set \(H_v=\max_i|v_i|\). The bound on \(r,h_i\) gives \(G\ll KB/H_v\). For fixed \(v,G\), the numbers \(2r=-Gv_1\) and
\[
 2h_i=G(v_{i+1}+v_1)
\]
are determined. A nonzero difference \(2(h_i-h_j)\) is a nonzero integer and is divisible by \(k\), so there are only \(O(X^\varepsilon)\) possible \(k\). (Parity and other divisibility conditions can simply be retained or ignored for an upper bound.)

For fixed \(h_a,h_b,h_c,k\), any admissible \(m\) has the fixed residue class \(-h_a\bmod k\). The residual is the explicit function of \(m\)
\[
 e(m)=\frac{h_a h_b h_c-(m^2+k)(h_a+h_b+h_c)-2m^3-3mk}{k^2}.
\]
This follows from the cyclic Hermitian determinant identity. It is strictly decreasing for \(m>0\), and on the relevant dyadic scales
\[
 |e'(m)|=\frac{2m(h_a+h_b+h_c)+6m^2+3k}{k^2}
 \gg \frac{mB}{k},
\]
since \(h_b+h_c\asymp kB\) in the near boxes. Two successive admissible \(m\)'s spaced by \(k\) have residual difference \(\gg mB\). Hence the number of \(m\)'s with \(|e(m)|\le E_*\) is
\(O(1+E_* /(KAB))\), uniformly in the polynomial-height scales. For each \(m\), the original \(a,b,c\) are uniquely recovered by \(a=(h_a+m)/k\) and cyclically. On the adjacent ray, \(KAB\asymp T^{7+\delta/3}\gg B^2T^{1/2}\), so the number of \(m\)'s is \(O(1)\) in all the shells under consideration.

Use the upper bound of D.R. Heath-Brown, *The Density of Rational Points on Cayley's Cubic Surface*, [arXiv:math/0210333](https://arxiv.org/pdf/math/0210333), for primitive non-line points of height at most \(H\), namely \(O(H(\log H)^6)\). For each fixed primitive \(v\), summing \(G\ll KB/H_v\), the divisor-many \(k\), and the just-bounded \(m\) with weight \(1/k\ll1/K\) gives at most
\[
 X^\varepsilon B/H_v
\]
in the near shells \(E_*\ll B^2T^{1/2}\). Each primitive height dyadic range contributes \(O(X^\varepsilon B)\) by Heath-Brown, and summing the logarithmically many ranges gives
\[
 M_{\rm distinct,\ rational\ root}(E_*)\ll_\varepsilon X^\varepsilon B. \tag{1}
\]
A tuple with multiple rational roots may be counted more than once; that does not invalidate an upper bound. This estimate uses no primality or coprimality of the original three integers.

## 3. Repeated coordinates and degenerate Cayley points

If a pair of the original coordinates is equal to \(u\), denote the remaining coordinate by \(v\). Then \(u\mid E=kP-mQ\), since both \(P=u^2v\) and \(Q=u^2+2uv\) are divisible by \(u\). The raw residual lies in \(|E|\ll B+E_*\).

For fixed \(u,k,E\), put \(d=ku^2-2mu\). The elementary factor identity is
\[
 dQ=k u^4+2uE.
\]
The right side is nonzero in the shell regime \(E_*\ll B^2T^{1/2}\) on the adjacent ray, since \(k u^3\ge k A^3\gg B+E_*\). Thus a divisor \(d\) determines \(m\) and \(v\) (or use \(dv=mu^2+E\)), giving divisor-many choices.

For \(u\asymp U_0\), the number of possible raw residuals in the interval with \(u\mid E\) is \(O(1+(B+E_*)/U_0)\). Summing \(u\), then \(k\) with weight \(1/k\), yields
\[
 M_{\rm repeated}(E_*)\ll_\varepsilon
 X^\varepsilon(U_0+B+E_*)\ll_\varepsilon X^\varepsilon(B+E_*), \tag{2}
\]
since \(U_0\lesssim B\) in these boxes. Sum over the three possible repeated pairs. This handles all repeated coordinates, whether or not the Cayley construction lies on a line.

Combining (1) and (2), the reducible-rational-root sector of every relevant near shell obeys
\[
 M_{\rm red\ cubic}(E_*)\ll_\varepsilon X^\varepsilon(B+E_*). \tag{3}
\]

## 4. Transfer and scope

On the adjacent ray
\[
 X=T^{21},\quad A=T^{3-\delta},\quad B\asymp C=T^3,\quad
 K=T^{1+4\delta/3},\quad J=T^{3+\delta/2},
\]
use the stationary expansion with dyadic \(j\asymp J_0\), \(N\asymp J_0K\). For endpoint block relative width \(b_0\) and dyadic defect shell \(W\ge1\), its near residual bound is \(E_*\ll W B^2/(b_0J_0)\). On ordinary blocks \(b_0=1\), \(J_0\ge1\); on endpoint blocks \(J_0\asymp J\) and \(b_0\ge1/J\). Thus \(E_*\ll W B^2\). Restrict first to \(W\le T^{1/2}\), so all positivity and divisor nonvanishing conditions above hold for small fixed \(\delta>0\). The omitted shells have arbitrary fixed power decay in \(W\) by the already reviewed stationary radial integration, and their total is polynomially negligible by taking a sufficiently large fixed integration order, since the full label ranges have polynomial height and cardinality.

The prefactor \(N/J\asymp J_0K/J\), the endpoint weight \(b_0^2\), and the rapid decay \(W^{-D}\) multiply (3). Summing the independent constant and linear \(W/b_0\) terms, then summing dyadic \(J_0\), yields
\[
 \text{signed contribution on this sector}
 \ll_\varepsilon X^\varepsilon K(B+B^2/J).
\]
This is far below \(T^7\) on the adjacent ray. It covers exact raw homogeneous resonance, other rational-root cubic cases, and the repeated-coordinate degeneracies. No bound for the generic case where the real cubic \(F\) is irreducible over \(\mathbb Q\), with distinct coordinates, is asserted.

Independent audit: FULL PASS of rational-root scaling, nonline Cayley reduction, divisor recovery, monotone residual spacing, repeated-coordinate case, and Fejér shell transfer. External human peer review pending. Generic irreducible cubic remains open.
