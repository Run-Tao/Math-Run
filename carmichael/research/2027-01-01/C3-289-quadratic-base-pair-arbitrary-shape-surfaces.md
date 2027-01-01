# A conjugate base pair and a uniform bound for arbitrary shape surfaces

Let \(P=abc,\ e_1=a+b+c,\ E=ab+bc+ca\). Count positive pairwise-coprime, sorted distinct labels \(a<b<c\), positive \(m,k\) with \(mE+e_1=kP\), \(m<P\), and \(n=(am+1)(bm+1)(cm+1)\le X\). For each shape there is at most one first residue m, because \((E,P)=1\). An a-vertical component means a whole plane \(a=a_0\).

**Theorem.** Uniformly for every nonzero real shape polynomial \(S(a,b,c)\) of fixed degree at most d, its nonvertical part contributes
\[
 O_{d,\epsilon}(X^{1/4+\epsilon}).
\]
Each a-vertical component contributes \(O_\epsilon(X^{2/7+\epsilon})\), so the uniform whole-surface bound is \(O_{d,\epsilon}(X^{2/7+\epsilon})\). The constants are independent of coefficient height. In a box \(a\asymp A,b\asymp B,c\asymp C,m\asymp M\), \(A\le B\le C\), set \(K=M/A\); the actual box count on a nonvertical surface is at most
\[
 O_{d,\epsilon}\!\left(X^\epsilon A(K+C^{1/3})\right).
\]
In the adjacent hard boxes \(K\gg C^{1/3}\) this is \(O_{d,\epsilon}(M X^\epsilon)\). Thus a cover there by at most \((ABC)^{1/3} X^{o(1)}\) such surfaces of uniformly bounded degree would suffice at the endpoint. Neither this cover nor the endpoint is proved. All the estimates are tuple counts without a primality requirement; in particular they apply to the corresponding actual Carmichael subset. No assertion of literature novelty or external peer review.

**1. Arithmetic base pair, most k.** Fix a and an absolutely irreducible component \(F(b,c)=0\) of the nonzero plane section of S. Ignore the degree-zero case. For a component of degree r with at most \(r^2\) grid points, the count is trivial (even allowing O(K) different k at each point). Otherwise we may normalize F to a primitive integer polynomial of height \(X^{O_d(1)}\) even when S had arbitrary coefficients: form the integer evaluation matrix of all monomials of degree at most r at the grid points. Every nonzero element of its complex nullspace is a multiple of F by Bézout; the nullspace has dimension exactly one, as F has degree r already. A vector of maximal minors of an independent row set provides the desired integer coefficients. The number of relevant components is at most d. The component \(E=0\) has no positive shape and can be discarded. The polynomial E as a polynomial in b,c at fixed \(a>0\) is irreducible since \((a+b)(a+c)=a^2\) is a nondegenerate hyperbola.

Put \(s=b+c,\ q=bc,\ D=1+ka^2,\ h=ka-m\). The exact identity
\[
                   h E=D s+a,\qquad E=q+as
\]
shows \(h>0\); also \((D,E)=1\), because any common divisor divides a and \((a,D)=1\). We obtain \(s\equiv-a/D,\ q\equiv a^2/D\bmod E\). Symmetrize F by writing \(F(b,c)F(c,b)=G(s,q)\), a symmetric-polynomial identity with integer coefficients, bounded degree and height \(X^{O_d(1)}\). The univariate polynomial \(G(s,-as)\) is nonzero. Otherwise \(q+as\) would divide G, and hence, by substitution, irreducible symmetric E would divide F or its transpose, contrary to the removal of this component.

For all but \(O_d(1)\) k, \(G(-a/D,a^2/D)\ne0\), since the exceptional values of \(-a/D\) are distinct roots of \(G(s,-as)\). At every ordinary k, each actual positive E divides the fixed nonzero integer \(D^{\deg G}G(-a/D,a^2/D)\), of polynomial height for fixed d. There are \(O_{d,\epsilon}(X^\epsilon)\) choices of E and each gives divisor-many pairs b,c via \((a+b)(a+c)=a^2+E>0\). This proves an \(O_{d,\epsilon}(K X^\epsilon)\) bound for the ordinary levels. Geometrically the special ordered pair and its conjugate have symmetric coordinates \((-a/D,a^2/D)\); their discriminant \(a^2(1-4D)/D^2\) is negative.

**2. Exceptional k.** There are at most \(O_d(1)\) per component per a. If \(r\ge3\), [Bombieri–Pila, *The number of integral points on arcs and ovals*, Duke Math. J. 59 (1989), Theorem 5](https://people.maths.ox.ac.uk/pila/Ovals.pdf) gives \(O_{d,\epsilon}(C^{1/r+\epsilon})\) grid points in the containing square of side \(O(C)\), uniformly in coefficients. Equivalently see [J. Pila's explicit uniform bound, *Density of integer points on plane algebraic curves*](https://people.maths.ox.ac.uk/pila/alcurves.pdf). At \(r=1\) the all-line result applies directly. The following arithmetic refinement treats \(r=2\), where the plane curve bound alone is insufficient.

Write a primitive recovered conic in coordinates x,y as \(A_0x^2+B_0xy+C_0y^2+D_1x+E_1y+F_0=0\), with all coefficients polynomial-height. After a fixed unimodular change we can suppose \(A_0\ne0\) (try horizontal, vertical, then diagonal direction); original b,c are inverse integer linear functions of x,y. Set
\[
 z=2A_0x+B_0y+D_1,\quad
 \delta=B_0^2-4A_0C_0,\quad
 \lambda=B_0D_1-2A_0E_1,\quad \nu=D_1^2-4A_0F_0 .
\]
Then \(z^2=\delta y^2+2\lambda y+\nu\). If \(\delta\ne0\), this gives
\[
          (\delta y+\lambda)^2-\delta z^2=\lambda^2-\delta\nu\ne0 .
\]
A zero right-hand side would split the conic over the complex numbers. When \(\delta\) is a positive square this is an ordinary divisor factorization. Otherwise embed \((\delta y+\lambda)+z\sqrt{\delta}\) into the maximal order of the quadratic field \(\mathbb Q(\sqrt\delta)\). Its norm is a fixed nonzero integer \(J\) of polynomial height. Its principal ideal divides \((|J|)\); each rational prime has at most two primes above it, with ramification at most two, so the number of possible ideals is at most \(\tau(|J|^2)^2=X^{o_d(1)}\). In an imaginary field there are at most six units. In a real field one ideal accounts for \(O_d(\log(2X))\) possibilities inside our height range: both embeddings have polynomial size and, since their product is nonzero, reciprocal polynomial lower bounds; the logs of absolute values of units have uniformly positive spacing (a real quadratic unit of absolute value >1 is at least the golden ratio). Each pair of transformed variables determines at most one integral point. This is \(O_{d,\epsilon}(X^\epsilon)\).

When \(\delta=0\), irreducibility requires \(\lambda\ne0\). Now \(y=(z^2-\nu)/(2\lambda)\) and \(x=(z-B_0y-D_1)/(2A_0)\), so the original b,c are rational polynomials in the *integer parameter* z, of degree at most two, polynomial-height after clearing denominators. If either is constant, the line theorem suffices. Otherwise \(\deg (bc+a(b+c))=\deg b+\deg c>\deg(D(b+c)+a)\). The numerator in h is not identically zero on any component containing an actual point, because it is positive there. Reduce this univariate rational function to a ratio of coprime integer polynomials, incorporating all scalar denominators. The remaining denominator has positive degree, and at any actual parameter divides the numerator. Their nonzero integer resultant bounds the eligible denominator values by its divisors, hence the possible integer z by \(O_{d,\epsilon}(X^\epsilon)\). Polynomial height of the reduced coefficients follows from fixed-degree polynomial division or subresultants. Vanishing denominator at an actual point is impossible since E is positive there. This completes the exceptional levels, of total size \(O_{d,\epsilon}(X^\epsilon(1+C^{1/3}))\) per a. Nonempty boxes have \(M\gg A\) and \(1\le k\ll K\): use \(k=m(1/a+1/b+1/c)+e_1/P\), \(e_1/P\ll A^{-2}\); bounded A is harmless. The dyadic assertion follows.

**3. Global summation.** First residues satisfy \(m^4<Pm^3<n\le X\), hence \(M\ll X^{1/4}\). Once whole a-planes have been removed, S is nonzero at every a as a polynomial in b,c. For each a remove the at most d values of b for which the c-polynomial vanishes identically: those are vertical lines and cost \(O_{d,\epsilon}(AK X^\epsilon)=O_{d,\epsilon}(M X^\epsilon)\) in total by the fixed-k line result. On the rest we also have a shape projection bound \(O_d(AB)\) since each pair has at most d possible c and at most one first m per shape. Thus the cost in a box is
\[
 O_{d,\epsilon}\!\left(X^\epsilon(M+\min(AB,AC^{1/3}))\right).
\]
Since \(ABC M^3\ll X,\ M\gg A\), \(A C^{1/3}\ll X^{1/3}(AB)^{-1/3}\). The minimum with AB is at most a constant times \(X^{1/4}\).

On a whole plane \(a=a_0\) the earlier elementary caps are \(O_\epsilon(X^\epsilon\min(BC,AM,BM/A))\). For completeness, fixing b and k makes E divide the nonzero number \(ka^2b^2+a^2+ab+b^2\); fixing b and \(1\le h=ak-m\ll AM/B\) forces \(b+c\mid hb^2+a\) and then determines c,m,k up to divisor multiplicity. Finally each b,c supports at most one first m. Since \(\min(A,B/A)\le(AB)^{1/3}\), the second combined bound is at most \(X^{1/3} C^{-1/3}\le X^{1/3}(BC)^{-1/6}\). Its minimum with BC is \(O(X^{2/7})\). There are at most d such planes. Dyadic logarithms are absorbed into \(X^\epsilon\).

**Uniformity caveat.** The surface may vary with X and can have huge original coefficients. However the divisor estimates on recovered heights \(X^{O_d(1)}\), and the analytic plane-curve estimates, are stated for fixed d: no simple polynomial-in-d constant is claimed for this improved theorem, and no bounds are asserted for rapidly growing degree. The previous explicit fourth-power degree-budget theorem remains separate.

## Fiberwise cover consequence
The box proof is entirely fiberwise in a. If for each a all relevant (b,c) shapes lie in at most J fixed-degree curves, chosen arbitrarily as a varies but independent of k, their count is O_{d,ε}(X^ε J A(K+C^{1/3})). No polynomial dependence on a is required. In the adjacent boxes where K≫C^{1/3}, this permits J up to (ABC)^{1/3} at the target budget. The existence of such a cover remains unproved.

Independent mathematical review PASS: the arithmetic and coordinating lanes checked the base-pair divisor identity, coefficient recovery, exceptional k, conics (including the parabolic case), uniform fixed-degree curve estimate, and both global exponents with the vertical-component distinction. No human review or global exponent improvement is asserted.

## Transposed covers and completely independent cellwise conics

Use the notation of the quadratic-base-pair theorem. Two additional ways of varying covers follow from its proof; they are distinct from merely choosing one global list of surfaces.

**Transposition.** For each k allow up to J different real shape polynomials \(S_k(a,b,c)\) of fixed degree at most d. Require each to have no full a-vertical plane component and not to contain the complex curve
\[
       \mathcal B_k:\quad ab+bc+ca=0,\qquad kabc=a+b+c.
\]
Then the number of actual tuples in these covers in the dyadic box is
\[
 O_{d,\epsilon}(X^\epsilon J K(A+C^{1/3})),\qquad K=M/A.
\]
Thus the cost is again \(O_{d,\epsilon}(X^\epsilon J M)\) if \(A\gg C^{1/3}\), as on the adjacent boxes. The chosen surfaces may vary with k, unlike the earlier fiberwise cover which varied arbitrarily with a. This statement does *not* cover a nonempty surface containing \(\mathcal B_k\); a whole a-plane at fixed k separately costs \(O_\epsilon(BX^\epsilon)\).

To prove the assertion, symmetrize S in b,c to obtain the polynomial \(G_k(a,s,q)=S_k(a,b,c)S_k(a,c,b)\). With \(D=1+ka^2\), substitute \((s,q)=(-a/D,a^2/D)\) and clear the denominator \(D^{2d}\). The resulting polynomial in a has bounded degree and is not identically zero. Indeed \(\mathcal B_k\) is irreducible over the complex numbers: away from \(a=0\) it has the two conjugate coordinates which are roots of \(D z^2+a z+a^2\); the discriminant \(a^2(-3-4ka^2)\) is nonsquare in \(\mathbb C(a)\) as \(k>0\). There is no component at \(D=0\) (the sum equation would require \(a=0\)), while \(a=0\) gives only the origin, which is approached on the generic branch. Thus the symmetrized evaluation vanishes identically precisely if S contains this base curve. It follows that at all but \(O_d(1)\) integer a's, no component of the sliced S vanishes at either member of the ordered conjugate base pair. At each good a, the polynomial-height curve recovery and divisor argument from the main theorem give \(O_{d,\epsilon}(X^\epsilon)\) points. At each bad a the section is still a nonzero plane curve. The exceptional-level argument (lines, conics, Bombieri–Pila for degrees at least three) gives \(O_{d,\epsilon}(X^\epsilon C^{1/3})\). Summing establishes the estimate. No claim is made that naturally produced determinant-method surfaces avoid the base curve.

**Degree-two cell covers.** For each cell (a,k), one can choose an entirely independent list of at most J arbitrary real conics or lines in the (b,c)-plane. Even a curve *through* the conjugate base pair contributes \(O_\epsilon(X^\epsilon)\), by the line theorem and the norm-form or integral-parametrized parabola cases of the main theorem. Reducible conics are covered by the line cases, and components not definable over \(\mathbb Q\) with too few grid points are harmless by the coefficient-recovery lemma. Hence at most \(O_\epsilon(X^\epsilon J A K)\) actual tuples lie in these cellwise covers, without any compatibility across either a or k. The same fixed-cell proof applies to polynomially parametrized curves when admissible integral points admit integer parameters, both coordinates are nonconstant rational polynomials of uniformly bounded degree and polynomial height, and no unbounded-denominator lifts are being assumed. This is a sufficient criterion for a potentially adaptive cover, not a construction of one.

Review14 independently verified the transposed argument, including irreducibility and vertical exceptions.

**Fixed-surface qualification.** If the polynomial itself is fixed as X varies and the constant may depend on it, there are only finitely many positive integer vertical plane locations. Each costs O_ε(X^ε a_0 M) = O_{S,ε}(X^(1/4+ε)), so every single fixed surface has the 1/4 bound with coefficient-dependent constants. The 2/7 statement is the uniform one allowing the plane position to grow with X.

Independent audit PASS (arithmetic and review14) for both added cover criteria. Standard clearing of m=(kP−e1)/E in an auxiliary polynomial of positive m-degree automatically produces a polynomial vanishing on the base curve before any saturation; the transposed nonvanishing requirement cannot be assumed from ordinary elimination.
