# C3-253 — Clustered resonance fibers: stronger uniform divisor-class occupancy and pairwise gcd masks

Research proof, 31 December 2026. This is an unconditional arithmetic restriction on the high-degree clustered tuple method, not its missing aggregate high-order bound. It uses the actual m-only congruence and no primality or extra \(k\)-integrality.

## 1. Uniform occupancy of multiples of a given integer in a resonance cell

Use the actual edge \((b,c)\), \(q=bc\asymp Q=BC\), \(s=b+c\asymp B\), \(B\asymp C\). Each neighbor \(a\asymp A\lesssim B\) is a unit modulo \(q\), with one positive \(m\asymp M\ll Q\) satisfying
\[
q h=(am+1)s+a .
\]
Let \(J=AM/Q\gtrsim1\). Its rational resonance coordinate is \(D=a s m/(a+s)\), of size \(O(AM)\). Fix a real cell of \(D\)-width \(O(AM/H)\) and center \(D_*\) for any \(H\ge1\) of polynomial height. Fix a positive integer \(g\) and restrict to neighbors in that cell for which \(g\mid a\). If there are any, \(g\ll A\), \(g\) is a unit modulo \(q\), and we write \(a=g u\), \(u\asymp U=A/g\) (with \(U\gtrsim1\)).

Take the least positive inverse \(t_s=\bar q\bmod s\), an integer \(d_0=(qt_s-1)/s\). Reduction of the exact m-only equation modulo \(s\) gives \(h=t_s a+s j\) for an integer \(j\), and substitution proves
\[
a(m-d_0)=qj-1,\qquad j\equiv\bar q\pmod g .
\tag{1}
\]
Since \(a m=D(a+s)/s\), this is equivalently
\[
qj=(D/s-d_0)g u+D+1.
\]
For the selected resonance cell it follows that
\[
|j-\alpha u-\beta|\ll J/H=:\epsilon_0,\quad
\alpha=g(D_*/s-d_0)/q,\quad\beta=(D_*+1)/q.
\tag{2}
\]
Indeed the discrepancy is \(|D-D_*|(1+a/s)/q=O(AM/(QH))\). The points \((u,j)\) lie in an affine lattice \(u\in\mathbf Z,\ j\equiv\bar q\bmod g\), in a strip of longitudinal \(u\)-length \(O(U)\) and width \(O(\epsilon_0)\). This uses the actual center \(s\), not an uncorrelated substitute.

Make the affine shear and scaling \((u,j)\mapsto(u/U,(j-\alpha u-\beta)/\epsilon_0)\). The resulting affine lattice has difference lattice covolume \(g/(U\epsilon_0)\), and the region fits in a fixed-size rectangle. Let \(\lambda_1\) be a shortest nonzero lattice-vector length. The elementary two-dimensional Minkowski theorem gives
\(\lambda_1\ll\sqrt{g/(U\epsilon_0)}\). The vector is primitive in the difference lattice; parallel lattice lines in this direction have separation \(g/(U\epsilon_0\lambda_1)\). Thus the bounded rectangle meets at most
\[
O(1+U\epsilon_0\lambda_1/g)=O(1+\sqrt{U\epsilon_0/g})
\]
such lines. This also applies if the covolume is large (then the bound is \(O(1)\)); equivalently a rectangle containing no short difference vectors has only a bounded number of lattice points. The affine translate and the real shear do not affect the line-spacing calculation.

Every one of these lines has only divisor-many actual neighbors. For a vertical line the value of \(u\) is fixed, and \(m\) is unique. For any nonvertical line having at least two actual points, take its primitive difference direction \((r,v)\) in the original integer lattice. Then \(0<|r|\ll U<q\) for large hard scales, since this direction divides any nonzero difference along the line. On the line \(r j-v u=K\) is a fixed integer. The original divisibility \(u\mid qj-1\) from (1) gives
\[
u\mid qK-r.
\]
This is a nonzero integer: equality would imply \(q\mid r\), impossible. Its height is polynomial in \(X\), since the line is determined by two actual points of polynomial height and the direction may be taken primitive in the original lattice. Thus there are \(O_\varepsilon(X^\varepsilon)\) possible positive \(u\), and then unique \(m\)'s for each; lines with at most one actual point already satisfy this bound. The argument precisely accounts for the affine \(j\bmod g\) condition and its determinant, not just the area of a strip.

Combining these estimates proves the uniform clustered class bound
\[
\boxed{\quad
\#\{a:\ g\mid a,\ D\text{ in the fixed cell},\ a\text{ actual neighbor}\}
\ll_\varepsilon X^\varepsilon\left(1+\frac{\sqrt{AJ/H}}{g}\right).
\quad}
\tag{3}
\]
No distribution of the lattice slope or shifts is assumed.

## 2. High-degree clustered p-tuples with stronger gcd masks

Fix \(\eta>0\) and any fixed positive integer tuple order \(p\ge2\). Consider fibers of degree \(R\ge JX^\eta\) (after the desired earlier representative selections, if any), and put
\[
H=\lceil JX^{\eta/2}\rceil,\qquad
G_0=\max(2,\sqrt A\,X^{-\eta/2}).
\]
Partition the total possible \(D=O(AM)\) range into at most \(C H\) cells of width \(O(AM/H)\), with fixed \(C\). Cells having degree smaller than \(R/(2C H)\) together account for at most half of the neighbors. Each remaining large cell has degree \(r\gg R/H\gg X^{\eta/2}\).

For any fixed neighbor \(a_0\) in such a cell, the number of other neighbors \(a\) with \(\gcd(a,a_0)\ge G_0\) is bounded by summing (3) over divisor labels \(g\mid a_0,\ g\ge G_0\). This gives
\[
\ll_\varepsilon X^\varepsilon\left(1+\frac{\sqrt{AJ/H}}{G_0}\right)
\ll_\varepsilon X^\varepsilon(1+X^{\eta/4}).
\tag{4}
\]
Here all divisor-count losses are absorbed into an arbitrarily small exponent. Likewise the number of neighbors in the cell with \(\gcd(a,s)\ge G_0\) obeys (4), by summing over divisors of the fixed \(s\). No global independence of gcd events is used.

For fixed \(p\), choose the intermediate exponent much smaller than \(\eta/4\). Delete the neighbors with \(\gcd(a,s)\ge G_0\), and greedily select ordered distinct neighbors within the remaining cell, each time excluding those sharing gcd \(\ge G_0\) with a previously chosen neighbor. Since \(p\) is fixed and (4) is \(o(r)\), there are \(\gg_p r^p\) such ordered \(p\)-tuples for each large cell. All the \(p+1\) labels (the \(p\) chosen \(a_i\)'s and the same \(s\)) have pairwise gcd \(<G_0\). By Hölder on the at most \(C H\) large cells and their at least half mass, the fiber contains
\[
\boxed{\gg_p R^p/H^{p-1}}
\tag{5}
\]
ordered clustered tuples with these stronger gcd masks.

At balance \(A\asymp B\), the new mask is essentially \(G_0=B^{1/2}X^{-\eta/2}\), in place of the older aggregate-heavy-fiber threshold \(Q/M\asymp B^{2/3}\). The truncation at 2 permits the coprime case if the expression is very small. In the high-fiber situation \(R\le O(A)\) in any case constrains \(A\gtrsim JX^\eta\); no nonempty cell is assumed when these scales are impossible.

This is compatible with the independently developed clustered-rank-compression lemma, since (5) retains the same D-cell condition and abundance while adding gcd restrictions on every label. It does not by itself estimate the aggregate of these high-order tuples over distinct actual fibers; that is the remaining problem.

**Internal review:** affine-lattice occupancy, line divisor count, and the high-degree greedy gcd masks passed independent geometry and coordinating checks. No external human peer review. The aggregate clustered moment remains open.
