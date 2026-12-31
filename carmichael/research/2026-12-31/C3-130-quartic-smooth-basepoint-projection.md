# C3-130: Projecting a smooth opposite basepoint lowers the persistent quartic cost

**Status:** independently cross-audited actual-curve counting lemma, 31 December 2026. This improves the principal degree-four, \(y\)-degree-two obstruction in the recentered prism. Several independent AI reviewers checked all exceptional algebra, rational-root and weighted determinant cases. It is not by itself a global upper-bound theorem.

## 1. Recentered graph and statement

Use the graph of C3-121 at arbitrary physical \(X\)-log exponents \((\alpha,\beta,\gamma,\mu)\), horizontal width \(X^u\), \(K=\mu-\alpha>0\), and shear width \(W=K+\max(0,u+2\alpha-2\gamma)\). Put
\[
 A_0=a+b,\quad Q=Q_c+A_0x,\quad s=s_c+x,\quad N=s+a,\quad
 J=a^2s-\ell Q,\qquad Qw=Jy+N.
\]
Here \(Q_c\asymp X^{\beta+\gamma}\), \(\ell\) is the integer shear coefficient, and \(|x|\ll X^u,|w|\ll X^W,|y|\ll X^K\). Use the complete-equation positive/unit conditions of C3-121. In particular \(\gcd(A_0,a^2b^2)=1,\ (A_0,Q_c)=1,\ (Q,a^2s)=1\), and provided the checked \(h=o(a^2s)\) condition holds, a fixed \(Q\) allows at most one actual \(h,k\).

Let a primitive absolutely irreducible quartic persistent factor \(G(x,y)=P_2(x)y^2+P_1(x)y+P_0(x)\) pass through the rational basepoint
\[
 x_*=-Q_c/A_0,\qquad y_*=-\beta_N/\alpha_N,\quad
 \alpha_N=a^2b^2,\ \beta_N=a^2+ab+b^2.
\]
Here \(\deg P_2\le2,\deg P_1\le3,\deg P_0\le4\). If it does not pass through the basepoint, the fixed-divisor argument of C3-121 gives only divisor-many actual points. Write \(p_{22}=[x^2]P_2(x)\).

The persistent count exponent for this degree-four family is bounded by the maximum of zero and the four expressions
\[
 \frac{4u+2K-\beta-\gamma}{16},\quad
 \frac{3u+2K-2\alpha-\beta+\gamma}{16},\quad
 \frac{32u+27W-12\beta}{289},\quad
 \frac{2u+2K-4\alpha-2\beta+2\gamma}{16}. \tag{1}
\]
No assumption \(u\ge K\) is required. In the region \(u+2\alpha-2\gamma>0\) and \(u<\gamma\), the first two reduce to the first. The maximum in (1) is convex in the logarithmic coordinates and \(u\), including the max in \(W\).

## 2. Vanishing or low-degree leading coefficient

If \(P_2(x_*)=0\), its scaled Mahler height gives \(H_G\ge\beta+\gamma+2K\) by the primitive factor \(A_0x+Q_c\), exactly as C3-121. If \(p_{22}=0\) and \(P_2(x_*)\ne0\), \(\deg P_2\le1\) and the rational-root argument yields \(H_G\ge2\alpha+\beta-\gamma+u+2K\). The ordinary degree-four height-sensitive curve estimate gives the first two terms of (1), as in C3-127. It remains only \(p_{22}\ne0,P_2(x_*)\ne0\), so \(\deg P_2=2\).

## 3. Smooth basepoint: a new quintic with high leading coefficient

Solve \(y=(Qw-N)/J\) and substitute in \(G\) after clearing denominators:
\[
 \mathcal P(x,w)=P_2(x)(Qw-N)^2+
                 P_1(x)(Qw-N)J+P_0(x)J^2. \tag{2}
\]
We may alter the integer shear \(\ell\) by one of \(0,1,2\) for each persistent curve (not for the original global prism argument). This only changes \(w\) by a bounded multiple of \(y\), preserving its width since \(W\ge K\). The three linear functions \(J=a^2s-(\ell+i)Q\), \(i=0,1,2\), have distinct roots and do not share the root of \(Q\). Their slopes are nonzero because \((a^2,A_0)=1\), \(A_0>1\). Distinctness follows from the nonzero determinant of the linear forms \(s\) and \(Q=A_0s-b^2\). Since \(P_2\) has at most two roots, choose a shear with \(P_2\) nonzero at the root of \(J\). Thus \(J\) does not divide (2): at \(J=0\) the remaining term \(P_2(Qw-N)^2\) is a nonzero polynomial in \(w\). Any actual point at the exceptional \(J=0\) has a fixed \(x,Q\), hence only \(O(1)\) lifts by full-modulus uniqueness.

At \(x=x_*\) with \(Q=0\), \(J\ne0\) and \(y=(Qw-N)/J\) equals the opposite rational basepoint \(y_*\) identically in \(w\). Hence \(Q\mid\mathcal P\) over \(\mathbb Q[x,w]\), and integrally since \(Q\) is primitive. If this basepoint is smooth on \(G\), the multiplicity of \(Q\) is exactly one: expanding \(y\) to first order at \(x_*\) gives a linear polynomial in \(w\) with nonzero slope \(A_0/J_*\). The linear-in-\(x-x_*\) Taylor coefficient of \(G(x,y(x,w))\) is \(G_x(x_*,y_*)+G_y(x_*,y_*)y_x(x_*,w)\). It is a nonzero polynomial because at least one partial derivative is nonzero and the slope is nonzero. Therefore no second \(Q\) factor occurs.

On the open subset \(QJ\ne0\), the transformations \(y=(Qw-N)/J\) and \(w=(Jy+N)/Q\) are inverse, so the rational coordinate rings localized at \(QJ\) are isomorphic. Absolute irreducibility of \(G\) gives absolute irreducibility of the residual \(\mathcal P/Q\) after removing all possible \(Q,J\) factors. There are no such remaining factors by the preceding arguments. A factor not meeting the open set would have to divide \(QJ\). Thus the primitive residual polynomial \(G'(x,w)\) is absolutely irreducible; actual points with \(QJ\ne0\) lift/project injectively.

Its total degree is at most five and \(w\)-degree two. The \(w^2\) coefficient of \(\mathcal P/Q\) is precisely \(P_2Q\), with \(x^3w^2\)-coefficient \(p_{22}A_0\ne0\). Thus its total degree is exactly five. The integral content of \(\mathcal P/Q\) divides the content of \(P_2Q\), equal to the content of \(P_2\) by primitivity of \(Q\) and Gauss lemma, and hence divides \(p_{22}\). Consequently the absolute value of the corresponding primitive \(x^3w^2\) coefficient is at least \(A_0\asymp X^\beta\). The scaled Mahler log height in the \(X^u\times X^W\) box obeys
\[
 H_{G'}\ge3u+2W+\beta-o(1). \tag{3}
\]

Use a weighted degree filtration \(3i+4j\le D\) for monomials \(x^iw^j\), independent of the physical log weights \(u,W\). The leading monomial is uniquely \(x^3w^2\) with filtration weight 17, since total degree is five and \(w\)-degree at most two. The quotient normal monomials are the strips \(i<3\) or \(i\ge3,j<2\), giving
\[
 n=17D/12+O(1),\quad \sum_{\rm normal}i=D^2/9+O(D),
 \quad \sum_{\rm normal}j=3D^2/32+O(D).
\]
The multiplication relation rank is \(D^2/24+O(D)\). The full-minus-multiplier exponent sums are the normal sums plus \((3,2)\) times that rank, by the leading-monomial shift. Primitive complementary minors and the scaled Mahler Gram bound therefore give Archimedean log multiplier coefficient, after (3),
\[
 (u/9+3W/32-\beta/24)D^2\log X.
\]
The one-variable smooth-class determinant valuation is \(n(n-1)/2=289D^2/288+O(D)\). The same smooth prime-pool argument as C3-121 gives actual projected point exponent
\[
 \max(0,(32u+27W-12\beta)/289)+\varepsilon.
\]
This is the third term of (1). The argument uses an actual new primitive coefficient height and exact birational transformation, not just a resized box or a guessed saving.

## 4. Singular basepoint

If \(P_*=(x_*,y_*)\) is singular and \(P_2(x_*)\ne0\), its \(y\)-derivative is zero, so \(y_*\) is a double rational root of the quadratic \(G(x_*,Y)\). Clearing the \(x_*\) denominator by \(A_0^4\) gives an integer polynomial, divisible by the primitive \((\alpha_NY+\beta_N)^2\) by Gauss lemma. Thus \(\alpha_N^2\mid A_0^4P_2(x_*)\). Because \((A_0,\alpha_N)=1\) and \(A_0^2P_2(x_*)\) is integral, we conclude
\[
 \alpha_N^2\mid A_0^2P_2(x_*)\ne0.
\]
The cleared leading-coefficient evaluation is bounded by \(O(X^{H_G-2K+2(\beta+\gamma-u)})\), while \(\alpha_N^2\asymp X^{4(\alpha+\beta)}\). Hence
\[
 H_G\ge4\alpha+2\beta-2\gamma+2u+2K-o(1).
\]
The ordinary degree-four height-sensitive determinant gives the last term of (1). This handles the potentially repeated \(Q\)-factor branch separately; no claim of exactly one \(Q\) division is made for singular basepoints.

All possible \(p_{22}\) and leading-value cases are now covered. The result is uniform under the usual fixed strict margins of the actual-count graph construction. No global exponent or external peer-reviewed claim follows until the full parameter transfer is certified.
