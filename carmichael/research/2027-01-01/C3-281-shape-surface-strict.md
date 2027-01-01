# Strict saving for first residues on each proper shape surface

**Theorem.** Under the definitions of the shape-surface endpoint note, fix an integer $D\ge1$. Uniformly for every nonzero real polynomial $S(a,b,c)$ of degree at most $D$, the number of positive, pairwise-coprime normalized first-residue tuples on $S=0$ with $n\le X$ is
$$
O_{D,\epsilon}\bigl(X^{\,1/3-1/150+\epsilon}\bigr).
$$
The constants are independent of polynomial coefficients, so $S$ can change with $X$ or with a dyadic box. The improvement is **not** asserted for the complete lifts $m\ge abc$, nor for an uncontrolled union of surfaces. The numerical choice $1/150$ is convenient, not optimal.

Use sorted dyadic labels $A\le B\le C$, lift $m\asymp M$ and $ABC M^3\le X$. The previously proved elementary completion bounds give $k\ll M/A$, $1\le h=ak-m\ll AM/B$, divisor-many completions when $(a,m,k)$ or $(a,b,k)$ or $(a,b,h)$ is fixed. Fixed triplet $(a,b,c)$ has at most one first $m$. We suppress $O_{D,\epsilon}(X^\epsilon)$ factors.

**1. Exceptional pairs of labels.** Choose a nonzero coefficient $T(a,b)$ of $S$ in coordinate $c$. On exceptional pairs $S(a,b,\cdot)\equiv0$ one has $T(a,b)=0$. Apart from $O_D(1)$ fixed values of $a$, at most $D$ choices of $b$ occur per $a$. Completing from $(a,b,k)$ gives a bound $\ll M$; trivially the number of shapes is $\ll ABC$, so their minimum is $\le X^{1/4}$.

For each of the $O_D(1)$ leftover fixed $a$ values, completing from $(a,b,k)$ gives $\ll BM/A$. Alternatively, $(a,b,h)$ gives $b+c\mid a+h b^2>0$, followed by unique $m,k$, costing $\ll B(AM/B)=AM$. The first-residue shape count is at most $BC$. Hence with $V=BC$ this entire slice costs
$$
\ll \min\{V,M\min(A,B/A)\}\le\min\{V,M\sqrt B\}
\le\min\{V,X^{1/3}V^{-1/12}\}\le X^{4/13}.
$$
Here $M\le(X/V)^{1/3}$ and $B\le V^{1/2}$.

**2. Where the regular projection bound nearly ties.** On regular pairs the shape-only cap is $D AB$, and the $(a,m,k)$-completion cap is $X^\epsilon M^2$. Set $\delta=1/150$. Factor out the harmless fixed-degree and divisor factors. Unless both $M^2,AB\ge X^{1/3-\delta}$, these caps suffice. Otherwise $C\ge\sqrt{AB}$ and $ABC M^3\le X$ give
$$
X^{1/6-\delta/2}\le M\le X^{1/6+\delta/2},\quad
C\le X^{1/6+5\delta/2},\quad
A\ge X^{1/6-7\delta/2},\quad k\ll X^{4\delta}.
$$

**3. Curves at a single $(m,k)$ level.** Regard the core as the cubic
$$
G_{m,k}(a,b,c)=\bigl((ka-m)b-ma-1\bigr)c-\bigl((ma+1)b+a\bigr).
$$
It is absolutely irreducible: the two affine-in-$b$ coefficients have nonzero resultant in $\mathbb C(a)$, up to sign $(k+m^2)a^2+ma+1$. An $a$-only common factor is impossible because the coefficients $ma+1$ and $a$ of the second polynomial are coprime. Thus the expression is primitive and linear in $c$. Distinct positive pairs $(m,k)$ give nonassociated polynomials (the coefficients of $a+b+c$ are fixed). Consequently only $O_D(1)$ levels divide $S$. For these levels the divisor completion over the $O(A)$ possible $a$ values suffices.

Otherwise $G_{m,k}=S=0$ consists of curves of bounded total degree $\le 3D$, apart from harmless boundedly many isolated components if one works set-theoretically. This is the usual degree bound from Bézout for intersection of surfaces without a common surface component. There is no affine line in $G_{m,k}=0$ through any positive integral solution: substituting a line in the degree-three term $kabc$ forces one of its three coordinates to be constant. For example at constant $a$ through that point, $h=ak-m>0$ and the section is a nondegenerate hyperbola,
$$
(hb-am-1)(hc-am-1)=(am+1)^2+ah>0 .
$$
It has no complex line component. Permute the coordinates for the other two cases.

Each nonlinear irreducible space-curve component has a nonlinear projection on some coordinate plane: pick a varying coordinate; if both of its pair projections were lines, the other coordinates would be affine functions of it and the original curve would be a line. The projected curve has degree bounded by the original degree, and every point in its image has boundedly many preimages because the coordinate fiber is a line and the component is not a line. Rational integer points project to rational integer points in a box of diameter $O(C)$.

**Elementary curve bound used here.** A nonlinear irreducible plane curve of bounded degree has $O_D(1+C^{2/3})$ integral points in such a box, uniformly in coefficients. If the complex curve is not real, its real points lie in its intersection with its distinct conjugate, a bounded finite set. For a real absolutely irreducible curve with polynomial $H(x,y)$, singular and horizontal/vertical tangent points are bounded by Bézout with its partial derivatives (no horizontal/vertical line factor). At a regular point with $H_y\ne0$, the curvature numerator is
$$
H_{xx}H_y^2-2H_{xy}H_xH_y+H_{yy}H_x^2 .
$$
If this vanishes identically on a real smooth arc, implicit differentiation makes that arc part of a line, contradicting nonlinear irreducibility. Otherwise its zeros are bounded by Bézout. Treat a curve with no regular real arc by its bounded singular set. Cut the $x$-axis at the boundedly many exceptional abscissae just listed, at the roots of the leading coefficient in $y$ (to avoid branches going to infinity at a finite abscissa), and at intersections with the boundary of the box. On each remaining strip, $H(x,\cdot)$ has simple distinct roots with no escape to infinity; at most $D$ real branches are smooth graphs, with fixed derivative and curvature signs. The remaining cut vertical lines contribute only boundedly many points. Thus we have $O_D(1)$ monotone strictly convex/concave arcs. On an arc, consecutive integer point differences in increasing $x$ have positive $\Delta x$, positive $|\Delta y|$, and distinct slopes. For $N$ such differences each coordinate sum is $O(C)$; at least $N/2$ vectors have both coordinates $O(C/N)$. Counting these distinct positive integer pairs gives $N\ll1+(C/N)^2$, hence $N\ll1+C^{2/3}$. This proves the bound without invoking a conjecture on rational points.

**4. Summation.** There are $O(M X^{4\delta})$ possible positive levels in the nearly balanced boxes of Section 2. The nonexceptional levels together give
$$
\ll_{D,\epsilon} X^{\,1/6+\delta/2+4\delta+(2/3)(1/6+5\delta/2)+\epsilon}
= X^{\,5/18+(37/6)\delta+\epsilon}.
$$
For any fixed $\delta<1/129$, this exponent before $\epsilon$ is below $1/3-\delta$; $1/150$ also leaves room above $4/13$ and $1/4$ in Section 1. Exceptional levels of Section 3 cost $O_{D,\epsilon}(A X^\epsilon)$, which is smaller in these boxes. The dyadic partition is subpower, proving the result.

**Interpretation.** On the first-residue count, every fixed bounded-degree shape surface is strictly sparse even if chosen differently at each scale. The assertion says a small number of such surfaces would suffice for the endpoint. It says neither that a small cover exists on the hard boxes nor that actual Carmichael prime patterns populate any particular surface.
## Independent audit
Arithmetic reviewer and the coordinating lane independently checked the exceptional projection bounds, nearly balanced scales, absolute irreducibility, lack of lines through positive solutions, bounded-degree projections, elementary convex-arc count and exponent summation. PASS. No uniform small surface cover has been proved.

## Degree budget for the shape-surface saving

This is a quantitative appendix to the fixed-surface first-residue theorem. For a nonzero real polynomial of degree at most D with no restriction on coefficient height, the uniform bound is
\[
O_\epsilon((1+D)^4 X^{1/3-1/150+\epsilon}).
\]
No extra factor depending on D is hidden. A family of polynomials varying with X can therefore be summed: a cover of the outstanding first-residue shapes with total cost \(\sum_i (1+D_i)^4\le X^{1/150+o(1)}\) would suffice for the endpoint. This is a sufficient budget, not a construction of such a cover.

**Degree tracking.** The coefficient projections cost at most D choices of b per ordinary a and at most D exceptional a. There are at most D/3 exceptional distinct irreducible cubic levels. At a nonexceptional level the two surfaces have no common component over the complex numbers. All irreducible components of their affine intersection have dimension exactly one (codimension at most two by the height theorem, at least two by coprimality). Homogenizing to their actual degrees does not introduce a common factor supported at infinity. The sum of component degrees is at most 3D by Bézout.

For a space component of degree e choose one of the nonlinear coordinate-plane images from the theorem, of degree d at most e. Each fiber has at most e points, by intersection with a plane through the fiber line but not containing the whole component. No affine line component can contain a positive solution, as proved in the main statement. For an absolutely irreducible real plane curve defining this image, the exceptional abscissae from the partial derivatives, curvature numerator (degree at most 3d−4), leading coefficient in the chosen ordinate and box boundary number \(O(d^2)\). A vertical line at such an abscissa has at most d points; each complementary strip has at most d monotone arcs of constant strict curvature. The proof by counting distinct consecutive integer chord vectors gives \(O(1+C^{2/3})\) points per such arc in a box of diameter \(O(C)\). If the complex curve is not real, intersect it with its conjugate for \(O(d^2)\) real points instead. Thus this component costs \(O(e\,d^3(1+C^{2/3}))\). Sum using \(\sum e^4\le(\sum e)^4\le(3D)^4\). Every other degree cost in the earlier proof is bounded above by \((1+D)^4\); factor this out before comparing the scale caps \(AB,M^2\). This keeps the critical interval independent of D. The divisor errors concern only polynomial-height arithmetic invariants of the original tuple, and are coefficient-independent. Independently audited by Review15 and the coordinating researcher.
