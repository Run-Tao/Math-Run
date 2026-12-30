# Dot-C3-37 — A composite-modulus determinant method for balanced lattice cells

30 December 2026. New internally independently reviewed local proof candidate. This note supplies a strict power saving in the remaining critical-box lattice branch of [C3-36](Dot-C3-36-high-carry-lattice-unbalanced.md). It depends on that elementary lattice argument and Pila's uniform integer-point theorem. External mathematical peer review is pending.

## 1. Coordinates in the remaining balanced cells

Use the C3-36 notation, and \(X=T^{169}\). At the central vertex,
\[
(A,B,C,M,H,K)=(T^{18},T^{25},T^{27},T^{33},T^{26},T^{15}).
\]
The high-coordinate lattice has determinant \(a\); in scaled coordinates its covolume is \(a/P\), \(P=CM/A^2\), and \(r_0=(A/P)^{1/3}\asymp T^{-2}\). C3-36 supplies strict power savings for unbalanced cells \(\lambda_1\le r_0T^{-\delta}\), large-gcd cells \(g=(a,s_0)\ge T^\eta\), and the large-support/degenerate line exceptions. Here \(\delta,\eta>0\) will be fixed small numbers. We count the remaining cells.

For each nonempty cell choose an actual solution as affine anchor. There is an integer basis of the homogeneous lattice such that every point in its box has integer basis coordinates \(\ell=(\ell_1,\ell_2,\ell_3)\) of size \(O(\lambda_1^{-1})\). To justify the uniform coordinate bound, choose a primitive shortest vector \(v_1\), project onto its orthogonal complement, and use a Gauss-reduced basis in the projected rank-two lattice. Its minima are \(\gg\lambda_2,\lambda_3\) by the nearest lift argument in C3-36. The projected coordinates are \(O(\lambda_1^{-1})\). Lift each basis vector and subtract a nearest integer multiple of \(v_1\), so its component in that direction is at most \(\lambda_1/2\). The remaining coefficient of \(v_1\) is also \(O(\lambda_1^{-1})\). These vectors form an integer lattice basis since the projection kernel is exactly \(\mathbb Z v_1\). Thus at the vertex \(|\ell_i|\ll T^{2+\delta}\).

In physical coordinates \((b,s,h)\) the map from \(\ell\) is invertible affine linear, whose linear part is \(a\) times an integer matrix of determinant \(\pm a\). The full equation is
\[
k s=R_0(\ell),\qquad R_0(\ell)=\frac{h[(a+b)s-b^2]-s-a}{a^2}.
\]
Here \(R_0\in\mathbb Z[\ell]\) has degree at most three, and every coefficient of degree three is divisible by \(a\): the affine anchor satisfies the necessary congruence modulo \(a^2\), the basis directions satisfy its homogeneous linearized congruence, and terms of degree at least two already contain \(a^2\). This is an integer polynomial, not just an integer-valued function.

If \(g=(a,s_0)\), write \(a'=a/g,\ s'=s/g,\ Y=gk\); then the equation becomes \(Ys'=R_0(\ell)\). The affine function \(s'\) has constant term coprime to \(a'\) and all linear coefficients divisible by \(a'\). This remains true after any integer affine substitution of the coordinates. In particular, the nonprimitive case is included without inverting a nonunit. On any retained solution, \(s'\) is coprime to \(a'\).

## 2. A determinant lemma with a fixed composite modulus

Suppose in \(p\) integer coordinates \(z\) (we use \(p=3\) and \(p=2\)) we have a polynomial \(R_0(z)\in\mathbb Z[z]\) of degree at most three, with degree-three coefficients divisible by \(a'\), and \(s'(z)=c+a' L_0(z)\) affine with \((c,a')=1\). Consider points satisfying
\[
Ys'(z)=R_0(z),\qquad |z_i|\ll T^\lambda,\quad |Y|\ll T^\kappa,\quad a'\gg T^\theta .
\]
Assume \(s'\) is nonconstant and \((R_0,s')=1\) over \(\mathbb Q[z]\). Reorder the coordinates so the coefficient of \(z_p\) in \(s'\) is nonzero.

For each fixed integer cutoff \(D\), select the monomials
\[
z^\alpha\quad(|\alpha|\le D),\qquad
Y^j z_1^{\alpha_1}\cdots z_{p-1}^{\alpha_{p-1}}
\quad(j\ge1,\ |\alpha|+\tfrac52j\le D).
\]
They are linearly independent modulo \(Ys'-R_0\): in lexicographic order with \(Y\) first and \(z_p\) next, the leading monomial of this polynomial is \(Yz_p\); none of the selected monomials is divisible by it. Since the polynomial is primitive and linear in \(Y\) with coprime coefficients, it is irreducible over \(\mathbb Q\). In particular this monomial set cannot produce a spurious auxiliary relation that is just a multiple of the defining equation.

Let \(N\) be the number of selected monomials, \(S=\sum|\alpha|\), \(J_1=\sum j\) over them, and \(B_0\) the smallest possible sum of total degrees of \(N\) distinct monomials in \(p\) variables. Every \(N\times N\) evaluation determinant at \(N\) solutions is divisible by
\[
(a')^{V_0},\qquad V_0=B_0-S-2J_1.
\tag{1}
\]
This assertion does not require \(a'\) to be prime. Work over the localization of the integers obtained by allowing denominators coprime to \(a'\). Expand \(1/s'\) as a sufficiently long finite geometric series modulo \((a')^E\) for any fixed exponent \(E\). Because the degree-three coefficients of \(R_0\) are multiples of \(a'\), the coefficient of \(z^\beta\) in \(R_0/s'\) is divisible by \((a')^{\max(0,|\beta|-2)}\) in this localization. Consequently the coefficient of \(z^\beta\) in a monomial \(Y^j z^\alpha\) after this substitution is divisible by \((a')^{\max(0,|\beta|-|\alpha|-2j)}\). The case of pure monomials satisfies the same assertion. Expand the determinant by multilinearity; terms with any repeated ordinary monomial column disappear. Each surviving term is divisible by \((a')^{\sum|\beta|-S-2J_1}\), at least the power in (1). Finite truncation at \(E>V_0\) justifies the expansion, and divisibility of the original integer determinant follows, since the localization denominators are coprime to \(a'\).

On the other hand the absolute determinant is \(O_D(T^{\lambda S+\kappa J_1})\), with constants independent of the equation's coefficients. Therefore if
\[
\theta V_0>\lambda S+\kappa J_1
\tag{2}
\]
with a uniform positive margin, every such determinant is zero for sufficiently large \(T\). If there are fewer than \(N\) points the same rank conclusion is automatic. Linear dependence of the evaluation columns yields a nonzero polynomial \(G(Y,z)\) supported on the selected monomials, vanishing at all points, not divisible by \(Ys'-R_0\). Eliminating \(Y\) gives a nonzero polynomial in \(z\) alone of bounded degree: multiply \(G(R_0/s',z)\) by a sufficiently high power of \(s'\). It is nonzero by the coprimality/irreducibility and monomial independence just proved. Denominators at the actual points are nonzero.

All constants may depend on the fixed \(D\); they are uniform as \(T\) grows. No bound on the height of the auxiliary coefficients is needed in the ensuing uniform point estimates.

## 3. Finite arithmetic certificate

For the monomial set above, put \(r_j=\lfloor D-5j/2\rfloor\), sum over \(1\le j\le\lfloor2D/5\rfloor\), and use
\[
\begin{aligned}
N&=\binom{D+p}{p}+\sum_j\binom{r_j+p-1}{p-1},\\
S&=p\binom{D+p}{p+1}+(p-1)\sum_j\binom{r_j+p-1}{p},\\
J_1&=\sum_j j\binom{r_j+p-1}{p-1}.
\end{aligned}
\]
Let \(d\) be the least integer with \(\binom{d+p}{p}\ge N\); then
\(B_0=p\binom{d-1+p}{p+1}+d(N-\binom{d-1+p}{p})\).
These follow by summing ordinary monomial degrees and selecting the \(N\) lowest degrees for the determinant valuation.

| dimension | \(D\) | \(N\) | \(S\) | \(J_1\) | \(B_0\) | \(V_0\) | \(18V_0-2S-15J_1\) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 200 | 1,906,981 | 258,845,870 | 10,933,840 | 319,429,544 | 38,715,994 | 15,188,552 |
| 2 | 10 | 84 | 486 | 33 | 644 | 92 | 189 |

These integer sums were independently recomputed. In particular the inequalities have strict margins at the central scale, even after the small fixed balance/gcd losses in the coordinate bounds. These are finite-degree certificates, not an asymptotic approximation of the determinant.

## 4. Counting points on the projected auxiliary surface

In dimension three the defining polynomial in Section 1 has the required coprimality: on \(s'=0\), \(a^2R_0=-hb^2-a\), a nonzero polynomial in the independent affine coordinates \(b,h\). Thus the determinant constructs a nonzero polynomial \(P_0(\ell)\) of bounded degree on each balanced cell.

Factor over \(\mathbb Q\). For any nonlinear irreducible surface component of degree \(d\ge2\), the uniform affine integer-point theorem of Pila gives
\[
O_{d,\varepsilon}(L^{1+1/d+\varepsilon})\ll_{d,\varepsilon} L^{3/2+\varepsilon}
\]
points in a three-dimensional integer box of side \(O(L)\), \(L=T^\lambda\).
References: [J. Pila, *Density of integral and rational points on varieties*, Astérisque 228 (1995), Theorem A](https://www.numdam.org/item/AST_1995__228__183_0.pdf), and the irreducible-over-\(\mathbb Q\) uniform affine formulation in [*Sharp bounds for the number of rational points on algebraic curves and dimension growth, over all global fields*, Proc. LMS, Theorems 2–3](https://doi.org/10.1112/plms.70016). Alternatively, a non-geometrically-irreducible rational factor's rational points lie in intersections of conjugate components of dimension at most one, with bounded degree, and satisfy the elementary \(O_d(L)\) bound. The theorem used here does not assume bounded coefficients of the surface.

The remaining factors are planes, not automatically covered by the saving. A plane with fewer than three affinely independent integer points in the box contains \(O(L)\) such points. Otherwise it is rational and its integer points are an affine translate of a saturated rank-two sublattice of \(\mathbb Z^3\). Choose an integer anchor and Gauss-reduced basis of that lattice. Each basis vector has length at least one and the angle is bounded away from zero, so the two integer coordinates on the plane have size \(O(L)\). The physical coordinates remain affine integral functions of these two variables.

### 4.1 A plane with varying s

The affine line cut out by \(s=0\) in the plane maps to a nonconstant affine line in \((b,h)\), since the full physical coordinate map is invertible. The identity \(hb^2=-a\) cannot hold identically on that line: the product of the nonzero affine polynomials has nonzero constant value, forcing both to be constant. Thus the restricted \(R_0,s'\) are again coprime, with \(s'\) nonconstant. The determinant lemma in dimension two applies after the affine integral substitution, with the same divisibility and size hypotheses. It produces a nonzero polynomial of bounded degree in the two integer plane coordinates, whose zeros in the box number \(O_D(L)\) by elementary slicing. Thus this plane contributes only \(O_D(L)\).

### 4.2 A plane with constant s

Use C3-36's support deletion: we may assume \(s_{\rm good}\), the full prime-power part of \(s\) coprime to \(a\), is at least \(C/T^{2+\delta}\) up to constants. For any prime \(p\mid s_{\rm good}\), the physical coordinate map has invertible linear part modulo \(p\), because its determinant is \(\pm a^4\). The saturated integer plane-direction lattice reduces to rank two modulo \(p\), and its physical image is the full kernel of the nonzero \(s\)-direction row. Therefore \(b,h\) have independent linear parts modulo \(p\) in the two plane coordinates. The cubic top part of \(F_0=hb^2+a\) is a nonzero polynomial modulo \(p\).

We give a separate modular determinant argument that includes powers of every such prime. Select all monomials of total degree at most \(D=10\) in the two plane coordinates. For each \(p^e\mid s_{\rm good}\), choose a degree-three leading monomial \(M_p\) of \(F_0\bmod p\) in a graded monomial order. Write each selected monomial as \(M_p^r\gamma\), with \(r\) maximal; replace its column by \(F_0^r\gamma\). The linear transformation of the polynomial coefficient basis is triangular modulo \(p\), with unit diagonal, because the leading monomial of the replacement is exactly \(M_p^r\gamma\) times a unit. It thus has determinant coprime to \(p\). At every actual point \(s\mid F_0\), so the replaced evaluation column is divisible by \(p^{er}\). The original evaluation determinant is therefore divisible by \(p^{e\sum r}\).

The exponent \(\sum r=\sum_{j\ge1,\,3j\le D}\binom{D-3j+2}{2}\) depends only on the degree of \(M_p\), not on its shape. It is 54 for \(D=10\). Combining prime powers, the determinant is divisible by \(s_{\rm good}^{54}\); meanwhile the archimedean bound is \(O(T^{440\lambda})\), since the total degree sum of the selected monomials is \(2\binom{12}{3}=440\). At the central scale \(s_{\rm good}\gg T^{25-\delta}\), \(\lambda=2+\delta\), and \(54(25-\delta)>440(2+\delta)\) for sufficiently small \(\delta>0\). Hence the determinant vanishes. The resulting nonzero polynomial in two coordinates bounds the number of points by \(O_D(L)\), as in the varying-\(s\) plane case. This uses composite prime powers directly; there is no assumption that \(s\) or \(a\) is squarefree.

Combining the nonlinear components and planes, every retained balanced cell has at most \(O_\varepsilon(L^{3/2+\varepsilon})\) actual points. There are \(O(A^3)\) cells in total, hence at the central critical scale the balanced contribution is \(O_\varepsilon(T^{57+(3/2)\delta+\varepsilon})\).

## 5. Local consequence and status

For sufficiently small fixed positive \(\delta,\eta\), Sections 2–4 have strict uniform determinant margins. C3-36's unbalanced, large-gcd, large-support and degenerate-line estimates handle all the omitted actual tuples with strict power savings below \(T^{58}\). All hypotheses and strict comparisons persist in a fixed open neighborhood of the critical point. Hence this argument gives a **new locally power-saving counting proof candidate** below \(T^{58}\) in that whole neighborhood, not just an isolated dyadic box. In combination with the old global localization of [C3-27](Dot-C3-27-localized-improvement-criterion.md), this yields a strict improvement of the previous internally reviewed \(58/169\) bound, subject to the complete analytic arguments and technical range of that manuscript. A separate quantitative global transfer and revision of the manuscript are in preparation.

**Review status:** the monomial independence, composite-modulus divisibility, finite degree counts, affine lattice basis bounds, nonlinear Pila bound, varying-s and constant-s plane arguments, and nonprimitive gcd handling were independently checked by multiple internal AI reviewers. This is not an external peer-reviewed theorem, is not a proof of the \(1/3\) endpoint, and says nothing about infinitude of three-prime Carmichael numbers. The determinant proof is mathematical rather than a finite numerical simulation.
