# Cyclic Hermitian determinant bridge for the exact and near Korselt equations

Independently AI-audited structural note, 31 December 2026. This is an exact algebraic reformulation, not a new counting bound. It identifies a deformation of the previously established rank-two common Gram geometry that retains the corrected integer residual.

## 1. Universal cyclic matrix identities

Let \(a,b,c,k,m\) be positive integers, and define
\[
 P=abc,\quad Q=ab+bc+ca,\quad S=a+b+c,\quad
 e=kP-mQ-S,\quad D=m^2+k,\quad \Delta=3m^2+4k.
\]
Put \(\tau=\sqrt{\Delta}/2\), \(\omega=(m+i\sqrt{\Delta})/2\), so
\[
 \omega+\bar\omega=m,\quad \omega\bar\omega=D,\quad
 \omega^2=m\omega-D,\quad \omega^3=-k\omega-mD.
\]
In the quadratic order \(\mathbb Z[\omega]\) form the Hermitian cyclic matrix
\[
 {\cal T}=\begin{pmatrix}
 h_a&\omega&\bar\omega\\
 \bar\omega&h_b&\omega\\
 \omega&\bar\omega&h_c
 \end{pmatrix},\qquad h_u=ku-m.
\]
Then, universally,
\[
 \det{\cal T}=k^2e. \tag{1}
\]
Indeed
\[
 \det{\cal T}=h_a h_b h_c-D(h_a+h_b+h_c)+\omega^3+\bar\omega^3,
\]
and \(\omega^3+\bar\omega^3=-km-2mD=-2m^3-3mk\). Expanding the three diagonal products gives (1).

The base \({\cal T}-k\,\mathrm{diag}(a,b,c)\) has row sums zero and other eigenvalues \((-3m\pm\sqrt{3\Delta})/2\). Thus it has rank two, one positive and one negative eigenvalue. If \(\mathbf a=(a,b,c)^T\), then
\[
 {\cal T}\mathbf 1=k\mathbf a. \tag{2}
\]

Define \(d_{ab}=kab-m(a+b)-1\), and cyclically. The adjugate divided by \(k\) is again an integral Hermitian matrix:
\[
 {\cal V}=\frac{\operatorname{adj}{\cal T}}{k}
 =\begin{pmatrix}
 d_{bc}&-(1+c\omega)&-(1+b\bar\omega)\\
 -(1+c\bar\omega)&d_{ac}&-(1+a\omega)\\
 -(1+b\omega)&-(1+a\bar\omega)&d_{ab}
 \end{pmatrix}. \tag{3}
\]
For example the first diagonal cofactor is
\(h_bh_c-D=k d_{bc}\), and the (1,2) adjugate entry is
\(\bar\omega^2-h_c\omega=-k(1+c\omega)\), using
\(\omega+\bar\omega=m\). The other cofactors follow cyclically and by conjugation.

The adjugate identities in dimension three give, including the singular cases,
\[
 {\cal T}{\cal V}=k e I,\quad
 \det{\cal V}=k e^2,\quad
 \operatorname{adj}{\cal V}=e{\cal T},\quad
 {\cal V}\mathbf a=e\mathbf 1. \tag{4}
\]
Here the last equality follows from (2) and the first identity (or directly by multiplying the explicit matrix (3)). No division by \(e\) is required for these formulas.

In particular its principal minors obey the deformed norm identities
\[
 d_{ab}d_{ac}-N(1+a\omega)=e h_a,\qquad
 N(1+a\omega)=1+am+D a^2, \tag{5}
\]
and the analogous cyclic formulas. This is exactly the old divisor-product identity at \(e=0\), with an explicit defect for nonzero \(e\).

## 2. Positivity and spectra in the near-Korselt scales

The purely algebraic identities do not require positivity. For the counting interpretation assume \(a\asymp A,b\asymp B,c\asymp C\), \(A\lesssim B\asymp C\), \(m\asymp kA\), and \(|e|\ll B\) in the endpoint boxes, where \(mA\) tends to infinity. Then
\[
 h_a bc=ma(b+c)+S+e,\qquad
 d_{ab}c=mab+a+b+e
\]
and their cyclic analogues. If the fixed bound on \(|e|/B\) is arbitrary, the terms containing \(m\) dominate it on these boxes. All \(h_u,d_{uv}\) are therefore positive. The leading principal minors of \({\cal T}\) are positive, except possibly its determinant. Accordingly it is positive definite for \(e>0\), positive semidefinite rank two for \(e=0\), and has signature \((2,1)\) for \(e<0\).

In these scales the two larger eigenvalues of \({\cal T}\) are \(\asymp kB\). For instance its principal \(b,c\) block has entries \(O(kB)\), positive trace \(\asymp kB\), and determinant \(k d_{bc}\asymp k^2 B^2\), since \(a d_{bc}=mbc+b+c+e\). Thus both eigenvalues of that block are \(\asymp kB\). Cauchy interlacing and the norm bound \(O(kB)\) for the full matrix yield the assertion. Its third eigenvalue has sign \(e\) and magnitude \(\asymp |e|/B^2\) when \(e\ne0\), by (1), and is zero at \(e=0\).

For \(e\ne0\), (4) gives the eigenvalues of \({\cal V}\) as \(ke\) divided by those of \({\cal T}\). Hence \({\cal V}\) has one positive large eigenvalue \(\asymp kB^2\) and two small eigenvalues of sign \(e\), of magnitude \(\asymp |e|/B\). For \(e=0\) it is PSD rank one, with the same large eigenvalue scale by the adjugate formula. Small corrected residual is therefore exactly a thin Hermitian rank-one deformation, rather than a heuristic small determinant.

## 3. Real common Gram and its rational deformation

Write
\[
 {\cal V}=G+i\tau[\mathbf a]_\times,\quad
 [\mathbf a]_\times=\begin{pmatrix}0&-c&b\\c&0&-a\\-b&a&0\end{pmatrix}.
\]
Here \(G\) is the real symmetric matrix with diagonals \(d_{bc},d_{ac},d_{ab}\) and off-diagonals \(G_{12}=-1-mc/2\), \(G_{23}=-1-ma/2\), \(G_{31}=-1-mb/2\). Since \([\mathbf a]_\times\mathbf a=0\), equation (4) gives
\[
 G\mathbf a=e\mathbf1.
\]
For any real symmetric \(3\times3\) matrix \(G\), the determinant identity
\[
 \det(G+i\tau[\mathbf a]_\times)=\det G-\tau^2\mathbf a^T G\mathbf a
\]
follows by orthogonal diagonalization of \(G\) (the cross-product matrix transforms equivariantly, with an immaterial orientation sign) and expansion of the diagonal case. Hence
\[
 \det G=k e^2+\frac{\Delta}{4}eS. \tag{6}
\]

At \(e=0\), \(G\) is positive semidefinite of rank two: it is the real part of a Hermitian rank-one PSD matrix, and its imaginary skew part has rank two, forcing the real and imaginary vectors of a rank-one Gram factorization to be independent over \(\mathbb R\). Its kernel is exactly \(\mathbb R\mathbf a\). Thus it descends to the quotient lattice \(\mathbb Z^3/\mathbb Z(\mathbf a/g)\), where \(g=\gcd(a,b,c)\). Its three cyclic \(2\times2\) real minors have Gram determinants \(\tau^2 a^2,\tau^2 b^2,\tau^2 c^2\) by (5), matching the determinant-area structure of the old common triangle. A direct quotient determinant is computed below.

For all \(e\), restrict to the sum-zero sublattice with basis \(p=(1,0,-1)^T\), \(q=(0,1,-1)^T\). Its real form is
\[
 R_{11}=kb(a+c)-mS,\quad
 R_{22}=ka(b+c)-mS,\quad
 R_{12}=kab-mS/2.
\]
Since \(p\times q=\mathbf1\), Cauchy-Binet and (4) give the determinant of the Hermitian restriction as
\[
 \mathbf1^T\operatorname{adj}({\cal V})\mathbf1
 =e\mathbf1^T{\cal T}\mathbf1=ekS.
\]
Its imaginary off-diagonal is \(-i\tau S\), so
\[
 \det R=\frac{\Delta S^2}{4}+ekS,\quad
 R[x,y]=-k(bx-ay)^2+
 S\{(kb-m)x^2+(ka-m)y^2-mxy\}. \tag{7}
\]
The latter identity also shows the exact rank-one congruence \(R[x,y]\equiv-k(bx-ay)^2\bmod S\), interpreting the form with its integer polynomial coefficients.

Choose a unimodular integer basis \(U\) with first column \(\mathbf a/g\), possible since that vector is primitive. Write \(\ell_i=\mathbf1^T u_i\) for its two complementary columns, and \(\ell=(\ell_1,\ell_2)^T\). Then \(g\mid e\) directly from the definition of \(e\), and the first column of \(U^T{\cal V}U\) is
\[
 (eS/g^2,\ (e/g)\ell_1,\ (e/g)\ell_2)^T.
\]
Its lower block has real symmetric part \(R_{\rm comp}\) and imaginary skew off-diagonal of magnitude \(\tau g\), because the scalar triple product of \(\mathbf a\) with the two complementary columns is \(\pm g\).

When \(e=0\), the first row and column vanish and the lower Hermitian block has determinant zero. Consequently the quotient real Gram determinant is exactly \(\Delta g^2/4\). The sum-zero sublattice maps injectively to this quotient, with index \(S/g\), because the coordinate-sum homomorphism modulo \(S/g\) is surjective and its kernel is exactly the image of the sum-zero sublattice. This reconciles the two determinants in (7).

When \(e\ne0\), take the Schur complement of the first diagonal entry. Its real part is the rational binary form
\[
 R_{\rm def}=R_{\rm comp}-(e/S)\ell\ell^T.
\]
The imaginary skew part remains of magnitude \(\tau g\). Since \(\det{\cal V}=k e^2\), the Hermitian Schur determinant is \(k e g^2/S\). Hence
\[
 \det R_{\rm def}=g^2\left(\frac\Delta4+\frac{k e}{S}\right). \tag{8}
\]
This is an exact rational deformation of the real quotient form of the common Gram geometry. Its denominator and the residue vector \(\ell\) must be retained; merely replacing it by an integral binary form of determinant \(\Delta g^2/4\) is not justified.

For completeness one may choose the complementary basis with \(\ell=(1,0)\). Since \(U\) is unimodular, \(\gcd(S/g,\ell_1,\ell_2)=1\). A primitive row vector modulo \(S/g\) can be transformed to \((1,0)\) by a matrix of \(\mathrm{SL}_2(\mathbb Z/(S/g)\mathbb Z)\), which lifts to \(\mathrm{SL}_2(\mathbb Z)\). Adding integer multiples of the first basis column to the transformed complementary columns then sets the sums exactly to 1 and 0. If their real lower block is \(\begin{pmatrix}R_0&X_0\\X_0&Y_0\end{pmatrix}\), (8) becomes
\[
 S\left(R_0Y_0-X_0^2-\frac{\Delta g^2}{4}\right)
 =e(Y_0+kg^2).
\]
This identity is not an independent saving: the residue \(Y_0\equiv-kg^2\bmod S\) is already forced by the basis and the rank-one congruence in (7). Indeed the sum-zero column has coordinates \((p_0,q_0,-p_0-q_0)\), and unimodularity with the sum-one column implies \(bp_0-aq_0\equiv\pm g\bmod S\), by expanding the determinant modulo \(S/g\). Apply (7).

## 4. Exact angular formulation

The same order gives the scalar identity
\[
 (1+a\omega)(1+b\omega)(1+c\omega)
 =1-DQ-mDP-e\omega. \tag{9}
\]
It follows by expanding and substituting the quadratic and cubic powers of \(\omega\). At \(e=0\) the right side is negative real. Each factor on the left has strictly positive real and imaginary parts, so the sum of their arguments lies in \((0,3\pi/2)\). It equals \(\pi\) precisely for the exact homogeneous corrected equation \(e=0\), and conversely equality of the argument sum to \(\pi\) forces \(e=0\) by the imaginary part of (9). For the nearby regime in Section 2, the real part remains negative and the imaginary part is \(-e\tau\). In particular the angular defect from \(\pi\) has the same sign as \(e\) and magnitude
\[
 \left|\sum_{u=a,b,c}\arg(1+u\omega)-\pi\right|
 \asymp \frac{|e|}{m^2P}
\]
when \(e\ne0\), since the real part has magnitude \(\asymp mDP\), and the ratio of imaginary part to real part tends to zero in those boxes.

## Scope

The exact \(e=0\) real quotient is the common triangle Gram structure already present in the C3 lattice/ideal calculations, and (5) is their norm-product identity. The cyclic Hermitian matrix packages these facts and gives an exact deformation, (1)-(8), for the nonzero corrected residual of the mixed B-process. This is different from the real ternary matrix \(k\,\mathrm{diag}(a,b,c)-m\mathbf1\mathbf1^T\), whose determinant is the raw residual \(k^2(kP-mQ)\). No uniform count of the Hermitian or rational binary deformations is proved. In particular the small determinant \(ke^2\) alone does not yield a count: reduction must control the residue-dependent rational form and the actual three vectors, not only its determinant or abstract class.

Independent audit: FULL PASS of the determinant, adjugate, positivity/spectral bounds, real Gram and rational Schur deformation, and angular identity. External human peer review pending. No analytic counting theorem is asserted.


**Formal algebra verification.** [C3CyclicHermitian.lean](C3CyclicHermitian.lean) contains 18 universal integer pair-polynomial identities (quadratic order multiplication/conjugation, cyclic determinant, adjugate entries, row sum, V times a, products TV, determinant and adjugate of V, angular product). Actual Lean 4.19.0 kernel compilation exited 0 without warnings or output; no `sorry`. This covers the algebraic statements, not the analytic or spectral/counting arguments.


## 5. Real equal-diagonal Cayley comparison

For a direct comparison with the real equal-diagonal rank-two matrices arising in the root-cone duality, retain the diagonals \(h_a,h_b,h_c\) of \({\cal T}\) but replace its cyclic off-diagonal entries by \(-\sqrt D\), obtaining a real symmetric matrix \(T_{\rm R}\). Define
\[
 \rho=\frac{2}{k^2}\left(D^{3/2}-m^3-\frac32 mk\right),\qquad
 \epsilon_0=\frac{\sqrt D-m}{k}=\frac1{\sqrt D+m}.
\]
Strict convexity of \((1+x)^{3/2}\) gives \(\rho>0\) for \(k>0\), and the Taylor formula for \(k/m^2=o(1)\) gives
\[
 \rho=\frac{3}{4m}+O(k/m^3).
\]
Comparing the cubic determinant expansions directly,
\[
 \det T_{\rm R}=k^2(e-\rho),\qquad
 T_{\rm R}=k\,\mathrm{diag}(a+\epsilon_0,b+\epsilon_0,c+\epsilon_0)
             -\sqrt D\,\mathbf1\mathbf1^T.
\]
By the rank-one determinant lemma, putting
\[
 P_{\epsilon_0}=\prod_{u=a,b,c}(u+\epsilon_0),\quad
 Q_{\epsilon_0}=\sum_{u<v}(u+\epsilon_0)(v+\epsilon_0),
\]
one obtains the exact common-shift reciprocal equation
\[
 e-\rho=kP_{\epsilon_0}-\sqrt D\,Q_{\epsilon_0}. \tag{10}
\]
Over the positive diagonal regime of Section 2, normalize \(T_{\rm R}\) on both sides by the inverse square roots of its diagonal entries. The resulting real correlation matrix has equal diagonal entries 1 and off-diagonal entries
\[
 x=-\frac{\sqrt D}{\sqrt{h_a h_b}},\quad
 y=-\frac{\sqrt D}{\sqrt{h_b h_c}},\quad
 z=-\frac{\sqrt D}{\sqrt{h_c h_a}}.
\]
Its Cayley cubic determinant is
\[
 1+2xyz-x^2-y^2-z^2=\frac{k^2(e-\rho)}{h_a h_b h_c}. \tag{11}
\]
Thus the exact corrected equation \(e=0\) is a specific negative perturbation of the real rank-two equal-diagonal Cayley surface. The perturbation is not zero. These off-diagonal coordinates are not the rational linear labels in the separate root-cone derivation; the square-root normalization is a substantive arithmetic difference.

When \(D=m^2+k\) is nonsquare, the algebraic norm of \(\det T_{\rm R}\) in \(\mathbb Q(\sqrt D)\) is also exact. Indeed
\[
 \det T_{\rm R}=k^2 e+2m^3+3mk-2D^{3/2},
\]
so squaring the rational part and subtracting \(4D^3\) gives
\[
 N_{\mathbb Q(\sqrt D)/\mathbb Q}(\det T_{\rm R})
 =k^2[k^2 e^2+2m(2m^2+3k)e-\Delta].
\]
This comparison gives a precise structural relation to real equal-diagonal determinants and common shifts, without asserting an arithmetic counting transfer.

Independent mathematical audit of Section 5: PASS. The real normalization introduces algebraic square roots and is not a rational-label count.

## 6. Obstruction to a short sum-zero congruence basis

This subsection proves a deterministic obstruction in the near-Korselt hard boxes, not an equidistribution conjecture. In particular the rational quotient cannot generally be reduced while retaining complementary sums exactly \((1,0)\).

Use the scales of Section 2. Write \(G_0=G-(e/S)\mathbf1\mathbf1^T\), so \(G_0\mathbf a=0\). On the sum-zero subspace its form is exactly \(R\) from (7). Its determinant satisfies \(\det R\asymp k^2 A^2 B^2\), since \(\Delta\asymp m^2\asymp k^2 A^2\), \(S\asymp B\), and \(|ekS|\ll k B^2\) is negligible. Also
\[
 R_{22}=h_a S-ka^2
 =\frac{ka^2(b^2+bc+c^2)+S(S+e)}{Q}\asymp kA^2.
\]
Here the exact equality follows from \(h_a Q=ka^2(b+c)+S+e\), and the second term is \(O(1)\). All entries of \(R\) have magnitude \(O(kB^2)\). It follows from the determinant and positive diagonal entry that \(R\) is positive definite, and its smaller eigenvalue is \(\gg kA^2\). The integer vector \((0,1)\) has norm \(R_{22}\ll kA^2\). Thus the minimum on the sum-zero integer sublattice is
\[
 \min_{0\ne u\in \mathbb Z^3,\,\mathbf1^Tu=0} G[u]
 \asymp kA^2\asymp mA. \tag{12}
\]
This already rules out a sum-zero primitive vector of norm \(O(m)\) at growing \(A\), uniformly over all such tuples. Since \(G_0\mathbf a=0\) and its restriction to the sum-zero plane is positive definite, \(G_0\) itself is PSD rank two for either sign of the near residual. Its real quotient form is exactly \(R_{\rm def}\), positive definite with determinant (8).

There is a stronger obstruction for the special complementary basis with sums \((1,0)\) described in Section 3. Suppose the common gcd \(g\) is at most a sufficiently small fixed multiple of \(A\). Let \(u_2,u_3\in\mathbb Z^3\) be any complementary columns such that \((\mathbf a/g,u_2,u_3)\) is unimodular and their sums are \(1,0\). Let \(Y\) be the quotient norm of \(u_3\), equal to \(G[u_3]\) since its sum is zero.

In this quotient basis \((\bar u_2,\bar u_3)\), the images \(v_b,v_c\) of the standard \(b,c\) coordinate vectors have integer first coordinates \(P_b,P_c\) satisfying
\[
 P_b\equiv P_c\equiv1\pmod{S/g}.
\]
This follows by applying the coordinate-sum functional to their representatives in the unimodular basis. Their quotient determinant is \(\pm a/g\), because it is the determinant of the three original integer columns \((\mathbf a/g,e_b,e_c)\). Their norms satisfy
\[
 Q_{\rm def}(v_b)=d_{ac}-e/S\ll mA,\qquad
 Q_{\rm def}(v_c)=d_{ab}-e/S\ll mA,
\]
using the exact cyclic identities \(b d_{ac}=mac+a+c+e\) and \(c d_{ab}=mab+a+b+e\).

If both first coordinates are one, then their difference in quotient coordinates is \((0,\pm a/g)\). Therefore
\[
 Y(a/g)^2=Q_{\rm def}(v_b-v_c)
 =G[e_b-e_c]=R_{22}\ll mA.
\]
This would give \(Y\ll m g^2/A\), contradicting (12) for \(g\le c_* A\) with sufficiently small fixed \(c_*>0\). Hence at least one of \(P_b,P_c\) differs from one. By the residue condition its magnitude is at least \(S/g-1\ge S/(2g)\) (here \(S/g\ge2\), ensured by the small-g condition).

A positive definite binary Gram of determinant \(\delta_0\), whose second diagonal entry is \(Y\), bounds the norm of a vector with first coordinate \(P\) below by \(\delta_0 P^2/Y\), by completing the square in the second coordinate. In the present quotient \(\delta_0\asymp m^2 g^2\) by (8). Applying this to the chosen image and using its upper norm \(O(mA)\) proves
\[
 Y\gg \frac{m^2g^2(S/g)^2}{mA}=\frac{m S^2}{A}\asymp kB^2. \tag{13}
\]
Thus for the generic small-common-gcd sector the basis with complementary sums exactly \((1,0)\) cannot attain even the shortest sum-zero norm scale \(mA\). Its sum-zero coefficient is necessarily at least the larger scale \(mS^2/A\), which is \(mS\) times a factor comparable to \(B/A\). Consequently the special congruence \(Y\equiv-kg^2\bmod S\) does not yield a short diagonal coefficient of size \(m\); using such a basis after reduction without tracking the cost would be invalid. This is a structural obstruction only, not a new count of all near residuals.

## 7. Nonzero near residual necessarily changes the quadratic field

This exact arithmetic obstruction was derived independently by the review lane. Let the integer discriminant corresponding to (7) be
\[
 \Delta'=\Delta S^2+4ekS>0.
\]
Its squarefree kernel is also that of the rational quotient discriminant, since the two positive quantities differ by a rational square \(S^2/g^2\). Suppose \(\Delta\) and \(\Delta'\) have the same squarefree kernel \(d_0>0\), and write \(\Delta=d_0 f^2,\ \Delta'=d_0 z^2\) with positive integers \(f,z\). If \(e\ne0\), the integer \(j=z-fS\) is nonzero. The discriminant identity gives
\[
 d_0 j(2fS+j)=4ekS.
\]
In particular \(S\mid d_0 j^2\), hence \(S\le d_0 j^2\). But
\[
 |j|=\frac{4|e|kS}{d_0(z+fS)}
       \le\frac{4|e|k}{d_0f}.
\]
Combining the two bounds,
\[
 |e|\ge \frac{\sqrt{\Delta S}}{4k}\asymp A\sqrt B.
\]
At the near-Korselt scales \(|e|\ll B\ll A\sqrt B\) on the hard ray, this is impossible for every nonzero \(e\), with no restriction on the size of the squarefree kernel \(d_0\).

Consequently the genuine quadratic field of the positive real quotient form at a nonzero near residual is different from the exact-common-Gram field \(\mathbb Q(\sqrt{-\Delta})\), despite the small rational determinant perturbation. This is an exact obstruction to keeping the same ideal class field in a perturbative proof; it is not an estimate for the near-Korselt number of solutions.



Independent mathematical checks: PASS of the sum-zero minimum, special congruence-basis lower bound and the same-squarefree-field obstruction. These show why retaining the exact ideal field or a norm-O(m) basis in the nonzero residual is invalid, not a generic counting theorem.

**Extended formal certificate:** [C3CyclicHermitianExtended.lean](C3CyclicHermitianExtended.lean) includes the original 18 declarations and four additional polynomial identities: doubled real Gram determinant, doubled sum-zero determinant, sum-zero rank-one congruence polynomial, and the real comparison norm. Actual Lean 4.19.0 kernel compilation exited 0 with no warnings/output; all 22 declarations are proved, no `sorry`. This does not formalize the analytic bounds or the field-change theorem's divisibility argument.


## 8. The nearby affine cubic is three-nodal, not Cayley itself

A further structural distinction makes the arithmetic issue explicit. In the integer shifted coordinates
\[
 x=ka-m,\qquad y=kb-m,\qquad z=kc-m,
\]
the corrected equation is the cubic
\[
 xyz-D(x+y+z)=C_0,\qquad
 C_0=2m^3+3mk+k^2e.
\]
Its projective homogenization is
\[
 xyz-D(x+y+z)t^2-C_0t^3=0. \tag{14}
\]
The three coordinate points in the plane \(t=0\) are ordinary double points: for example at \(x=1,y=z=t=0\), the leading quadratic form is \(yz-Dt^2\), which is nondegenerate. In the affine chart \(t=1\), a singularity must satisfy \(yz=xz=xy=D\), hence \(x=y=z=\pm\sqrt D\). Such a point lies on (14) exactly when \(C_0=\mp2D^{3/2}\). This condition also makes the homogeneous derivative in \(t\) vanish. On the positive near-Korselt hard boxes, the only possible sign is \(C_0=2D^{3/2}\), equivalent to \(e=\rho\) from Section 5. Since \(0<\rho<1\) there and \(e\) is an integer, no fourth singularity occurs. Thus the corrected cubic in these boxes is three-nodal, approaching but not equal to the four-nodal Cayley cubic.

By contrast the raw homogeneous equation \(kP=mQ\) yields the same form of (14) with \(D=m^2,C_0=2m^3\), for which the fourth node at \(x=y=z=-m,t=1\) is rational. This is consistent with the direct Cayley counting theorem for the exact homogeneous sector.

For fixed \(x\), the two remaining coordinates obey the exact divisor factorization
\[
 (xy-D)(xz-D)=D x^2+C_0 x+D^2.
\]
The discriminant of the quadratic on the right is
\[
 C_0^2-4D^3=k^2\{k^2e^2+2m(2m^2+3k)e-\Delta\},
\]
the same polynomial as the algebraic norm of the real determinant in Section 5. For the raw homogeneous cubic it is zero, whereas for the corrected near family it is generally nonzero. Hence the singularity and perfect-square factorization that underpin the exact Cayley argument do not persist merely because the corrected residual is small. This is another exact structural distinction, not a uniform counting result for the three-nodal family.

There is also a direct rationality obstruction for a real rank-two matrix with the same integer diagonals. Keeping \(h_a,h_b,h_c>0\), let \(r>0\) be the unique constant magnitude of negative real off-diagonals giving determinant zero. It solves
\[
 F(r)=h_a h_b h_c-r^2(h_a+h_b+h_c)-2r^3=0.
\]
Existence and uniqueness follow from \(F(0)>0\), \(F(r)\to-\infty\), and strict decrease for \(r>0\). Write \(E=kP-mQ=S+e\) for the raw homogeneous residual. Then
\[
 F(m)=k^2 E.
\]
In the near boxes of Section 2, \(|F(m)|=O(k^2 B)\), while each change from \(m\) to \(m\pm1/2\) has magnitude \(\gg m kB\) by the derivative \(F'(r)=-2r(h_a+h_b+h_c)-6r^2\). Since \(m/k\asymp A\to\infty\), the unique root lies strictly between \(m-1/2\) and \(m+1/2\). The rational root theorem for this integral cubic says that a rational root has denominator dividing 2, so the only possible rational value in that interval is \(m\). It occurs precisely when \(E=0\).

Consequently, except for the exact raw homogeneous resonance, a near-Korselt tuple in these boxes cannot be made an exact real rational rank-two matrix by keeping its three integer diagonals and choosing a common rational negative off-diagonal. This obstruction is independent of approximation accuracy and is narrower than a claim about all possible rational changes of coordinates. It further prevents a direct exact-Cayley transfer from the real comparison (11).

Independent audit: PASS for the three-nodal comparison and fixed-diagonal rational root obstruction. The rational-root subregion is counted separately in [C3-208](C3-208-reducible-real-cubic-cayley-sector.md).