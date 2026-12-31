# C3-125: A quartic basepoint height gap

**Status:** independently cross-audited local curve lemma, 31 December 2026. This is the new arithmetic improvement over the previous generic degree-four, \(y\)-degree-two persistent-curve exponent. It feeds an improved global certificate but is not by itself a global counting theorem.

## Setup and statement

Use the sheared graph and actual rational basepoint of C3-121/C3-123 with physical \(X\)-log exponents \((\alpha,\beta,\gamma,\mu)\), horizontal width \(X^u\), \(K=\mu-\alpha>0\), \(0<u<\gamma\). Fix \(a,b\), an integer center \(s_c\), and \(A_0=a+b,Q_c=A_0s_c-b^2,\ \alpha_N=a^2b^2,\ \beta_N=a^2+ab+b^2\), so \(Q_c\asymp X^{\beta+\gamma}\). An actual projected point \((x,y)\) has
\[
 Q=A_0x+Q_c,\quad QU=\alpha_N y+\beta_N.
\]
All gcd and ordering hypotheses are the actual complete-equation ones; in particular \((A_0,\alpha_N)=1\), \((\alpha_N,\beta_N)=1\). The rational basepoint is \(x_*=-Q_c/A_0,\ y_*=-\beta_N/\alpha_N\).

Let \(G(x,y)\) be a primitive integral absolutely irreducible persistent plane factor of total degree four and \(y\)-degree two, polynomial height, passing through the basepoint (otherwise C3-121's divisor argument suffices). Write its leading \(y^2\) coefficient as \(P_2(x)=p_{22}x^2+p_{12}x+p_{02}\), and let \(H_G\) be its scaled Mahler log exponent in the box \(X^u\times X^K\), equivalently its largest scaled coefficient log exponent up to \(o(1)\).

If \(p_{22}\ne0\), then
\[
 H_G\ \ge\ 2u+2K+\min(\beta+2\alpha-2\gamma,\,\gamma-u)-o(1). \tag{1}
\]
If the minimum is nonpositive one may retain the trivial height \(H_G\ge2u+2K-o(1)\).

Consequently the ordinary height-sensitive curve determinant of C3-121 gives a point-count exponent bounded by the maximum of zero and the two affine forms
\[
 \frac{u+K}{8}-\frac{\beta+2\alpha-2\gamma}{16},
 \qquad
 \frac{u+K}{8}-\frac{\gamma-u}{16}. \tag{2}
\]
For \(p_{22}=0\), some degree-four monomial is \(x^3y\) or \(x^4\). If \(u\ge K\), the old weighted normal-monomial bound gives exponent at most \(uK/(3u+K)\), bounded affinely by
\[
 t^2u+\frac{(1-t)^2}{3}K \quad(0\le t\le1),
\]
e.g. \(u/25+16K/75\) for \(t=1/5\). Without \(u\ge K\), include \(K/4\) and use the corresponding weighted maximum/tangent. These bounds are uniform under fixed positive exponent margins.

## Proof of (1)

By the rational root theorem and the coprimality of \(A_0,\alpha_N,\beta_N\) in the relevant pairs,
\[
 z=\frac{A_0^2P_2(x_*)}{\alpha_N}
   =\frac{p_{22}Q_c^2-p_{12}A_0Q_c+p_{02}A_0^2}{a^2b^2}
 \in\mathbb Z.
\]
The case \(P_2(x_*)=0\) is included with \(z=0\). Since \(Q_c^2\equiv b^4\equiv a^2b^2\bmod A_0\) and the latter integer is a unit modulo \(A_0\), this gives the crucial congruence
\[
 z\equiv p_{22}\pmod {A_0}. \tag{3}
\]

Suppose the scaled height were \(\ll X^{2u+2K+\delta}\), with \(\delta<\beta+2\alpha-2\gamma\) and \(\delta<\gamma-u\) by fixed positive margins. Bounded-degree coefficient–Mahler comparison gives
\[
 |p_{22}|\ll X^\delta,\quad |p_{12}|\ll X^{u+\delta},\quad
 |p_{02}|\ll X^{2u+\delta}.
\]
The exact integer expression for \(z\), using \(A_0\asymp X^\beta,\ Q_c\asymp X^{\beta+\gamma},\ u<\gamma\), implies
\[
 |z|\ll X^{\delta+2(\gamma-\alpha)}.
\]
Thus \(|z-p_{22}|=o(A_0)\) under the first strict inequality, and (3) implies \(z=p_{22}\). Substitution gives
\[
 p_{22}(Q_c^2-a^2b^2)=p_{12}A_0Q_c-p_{02}A_0^2.
\]
The actual \(Q=bc+a(b+c)\) is at least \(3ab\), and the center shift is \(o(BC)\) since \(u<\gamma\). Consequently \(Q_c^2-a^2b^2\gg X^{2(\beta+\gamma)}\). Since \(p_{22}\ne0\) is integral, the left side is at least this size in absolute value. The right is \(O(X^{\delta+u+2\beta+\gamma}+X^{\delta+2u+2\beta})=o(X^{2(\beta+\gamma)})\) by the second inequality. Contradiction. Letting the fixed strict margins shrink into arbitrary exponent loss proves (1). In the zero leading-value case (3) already forces \(A_0\mid p_{22}\), which is compatible with and can strengthen the same bound.

The curve exponent (2) follows from \(\max(0,[4(u+K)-H_G]/16)\) in the reviewed ordinary height-sensitive determinant. The \(p_{22}=0\) bound follows from maximal monomial weight at least \(\min(4u,3u+K)\) and the reviewed weighted normal-monomial exponent \(uK/M_w\). For \(u\ge K\), the affine tangent inequality is the nonnegativity of a completed square.

## Optional weighted height variant

For a primitive absolutely irreducible polynomial of maximal monomial weight \(M_w>0\) with radii \(X^u,X^K\) and scaled Mahler exponent \(H_G\), use all monomials of weight \(\le D\) and the multiplication relation space of weight \(\le D-M_w\). In the ordinary complementary-minor argument the quotient rank is \(M_wD/(uK)+O(1)\), relation rank \(D^2/(2uK)+O(D)\), and weighted exponent difference \(M_wD^2/(uK)+O(D)\). These last identities follow from normal monomial strips and the weight shift by the leading monomial. The scaled Mahler lower bound for multiplication yields archimedean log multiplier coefficient \((2M_w-H_G)D^2/(2uK)\). Smooth one-variable residue classes and a fixed smooth-prime cover, as in C3-121 §5, give the exponent
\[
 \max(0,(2M_w-H_G)uK/M_w^2).
\]
If \(H_G\ge H_0\) and \(H_G\ge M_w-o(1)\), this is at most \(uK/H_0\) up to arbitrary exponent loss (maximize separately \(M_w\le H_0\) and \(M_w\ge H_0\)). Thus (1) can also be used in a weighted alternative. The ordinary affine form (2) is sufficient for the next exact convex global certificate.

## Scope

This arithmetic comes from the exact rational basepoint and actual coefficient heights, not an assumed distribution of curve factors. It treats precisely the hard persistent quartic family from C3-121–124. All congruence, height and exponent arguments were independently checked. No abstract curve bound can be extrapolated to the full endpoint without a new uniform global certificate.
