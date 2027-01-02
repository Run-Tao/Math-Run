# Actual (a,k)-curve boundary and finite conic rigidity

January 2, 2027. Structural low-degree exclusion for the actual rich-fibre matching coordinates a,k at cap. Not an auxiliary cover and not an aggregate pair estimate. The leading linear-k resultant alternative is consistent with the previously reviewed PR14 transposed determinant; the finite cofactor exclusion for nonzero k² coefficient is an extra explicit low-degree statement.

Fix physical q=bc,s=b+c, gcd(b,c)=1, original q-unit a~A, m~M, k~K, M<q, satisfying
\[
 (q+sa) R=q^2 k+E,\qquad R=(qm+s)/a\in\mathbb Z,\quad E=s^2-q.
\]
Put D_a=q+s a. Then \(D_a\asymp q\) on the live boxes and gcd(D_a,q s)=1; also gcd(E,q)=1. The boundary rational point in (a,k) is
\[
 (a_0,k_0)=(-q/s,-E/q^2).
\]

## 1. Persistence at the exact rational boundary

For any nonzero fixed-degree integer polynomial F(a,k) with polynomial X-height, clear denominators at that boundary by \(s^{i}q^{2j} F(a_0,k_0)\in\mathbb Z\), where i,j are its degrees in a,k. At every actual solution of F=0, since \(sa+q=D_a\) and \(q^2k+E=D_a R\), the cleared boundary value is divisible by \(D_a\). This is reduction modulo D_a in the localization at the units s,q, followed by clearing denominators. If the integer boundary value is nonzero, divisor-many D_a, and hence divisor-many a and actual points (a fixes its weak m mod q in M<q). Therefore only curves through (a0,k0) can persist beyond the divisor bound. No uniform curve cover assumed.

## 2. Exclusion of all actual-rich conics

At cap \(A=Z^{13},K=Z^5,q\asymp Z^{32}\), so \(A^4K^2=Z^{62}=o(q^2)\), \(A^3=Z^{39}=o(q^2)\). Let F be primitive irreducible of degree at most two and polynomial X-height,
\[
 F(a,k)=c_{20}a^2+c_{11}ak+c_{02}k^2+c_{10}a+c_{01}k+c_{00}.
\]
If it is not absolutely irreducible, its rational points lie in intersections of distinct conjugate factors, so at most O(1). If degree ≤1 use the linear-k argument below (or a fixed coordinate has O(X^{o(1)}) points).

Assume F is an absolutely irreducible conic with at least five distinct actual points. The evaluation row rank of the six monomials on five such points is five: otherwise there is a second independent polynomial of degree ≤2 through those points, not a multiple of F. Bézout (including a nonzero constant or linear alternative) contradicts ≥5 distinct points. Thus the primitive coefficient vector of F is the primitive signed cofactor vector of the integer five-by-six evaluation matrix. In particular
\[
 |c_{02}|\ll A^{0+1+0+2+1}K^{0+0+1+0+1}=A^4 K^2
\]
by the minor on \(\{1,a,k,a^2,ak\}\) (there is a fixed factorial determinant constant).

If F persists, F(a0,k0)=0. Multiply by \(s^2 q^4\), so modulo q² only \(c_{02}s^2 E^2\) survives:
\[
 q^2\mid c_{02}.
\]
Since s,E are q-units and the cofactor bound is o(q²), this forces \(c_{02}=0\). Thus a persistent conic with ≥5 actual points must be linear in k or independent of k.

Write F as \(B(a)k+C(a)\) with deg B≤1, deg C≤2. If B is nonconstant and F is irreducible, B,C have no common factor over Q, so their integer resultant is nonzero (including a nonzero constant C). At every actual integer solution with B(a)≠0, B(a)|C(a) hence B(a)|Res(B,C); divisor-many a. If B(a)=0 at a solution, then C(a)=0 also, impossible by coprime polynomials. If B constant nonzero, write \(F=c_{01} k+C(a)\). At a0,k0, clearing denominators with \(s^2q^2\), the vanishing boundary value implies \(q^2\mid c_{01}\) since s,E q-units. If degree C≤2 and there are at least three points with distinct a (true on actual rows), the evaluation of \(\{1,a,a^2,k\}\) on those three points has rank three due the Vandermonde determinant on \(\{1,a,a^2\}\). Its kernel is one-dimensional and primitive vector of F, so
\[
 0<|c_{01}|\ll A^3=o(q^2),
\]
a contradiction. The independent-of-k case fixes finitely many a values. Orientation, signs, and possible reducible line factors can be handled by summing the fixed number of irreducible components. All divisor bounds are uniform in polynomial-height coefficients; in the persistent conic cases the needed heights also follow from the evaluated minors themselves.

Thus any bounded-height degree-at-most-two curve in actual (a,k) coordinates has at most X^{o(1)} actual full neighbours in this cap box (or the indicated fixed-degree finite exception). This new finite cofactor exclusion is independent of the Gauss-coordinate primitive tangent curve cap.

An analogous simple exclusion holds for the sparse polynomial support \(\{1,a,a^2,k,k^2,k^3\}\). For an actual irreducible degree-three polynomial F in this support (so its k³ coefficient is nonzero), ≥10 distinct actual points force evaluation rank five: a second independent polynomial in the same support has degree≤3, cannot be a multiple of the degree-three F, and contradicts Bézout. The coefficient of k³ has bound \(A^3 K^3=Z^{54}\) by the primitive cofactor on \(\{1,a,a^2,k,k^2\}\). Persistence at the rational boundary forces it divisible by q², a contradiction. If the k³ coefficient is zero, the polynomial has degree≤2 and is already covered by the conic lemma. This illustrates a finite sparse-support rank obstruction, not an assertion for arbitrary cubics.

## 3. Delimited relevance to rich fibres

The C3-487 near-point deletions leave rich actual rows close to a matching in coarse a,k,m,R bins. The above lemma means that even low-degree conic concentration in the physical a,k coordinates cannot support a rich row. However no bounded-cost auxiliary cover of all actual a,k evaluations by such conics or sparse cubic curves has been established. Generic lattice matchings can avoid conic concentration; the lemma alone imposes no new bound on their total cardinality or averaged n(b,c)^2. Do not multiply a per-curve cap by an unproved count of occupied curves.

Independent mathematical AI review passed the conic lemma and corrected sparse-support cubic statement. No auxiliary cover, aggregate bound or external peer review is claimed.