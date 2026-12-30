# Other-vertex common-edge divisors: a square-modulus lift-line estimate

**Scope.** A restricted, actual-point deletion at the hard box, using an additional square-modulus congruence and two-dimensional affine lift lattices. It extends the common-edge pruning at the *other* two vertices, where the earlier direct primitive-lattice estimate only reached the existing exponent at the top. It does not control the case of a common factor of order C having no medium-sized divisors, nor the generic critical energy.

## 1. Statement

Use the normalized identity
\[
m(ab+bc+ca)+a+b+c=kabc,
\qquad h=ak-m>0,\quad p_0=am+1,\quad t=1+a^2k,
\]
where a,b,c are positive pairwise coprime and a<b<c. Write s=b+c,Q=bc+as, so that hQ=ts+a and hbc=p0 s+a. Define the symmetric positive edge factors
\[
U_{ab}=kab-m(a+b)-1=h(a+b)-t=hb-p_0,
\qquad U_{ac}=hc-p_0,
\]
and similarly U_bc. At the critical wing X=T^35,
\[
(A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3).
\]
As usual all widths stand for fixed dyadic dilations.

Let g_b=(U_ab,U_bc) and g_c=(U_ac,U_bc). For G0>=1, count actual tuples with a positive witness G comparable to G0 dividing g_b (not necessarily the entire gcd). Then
\[
\boxed{N_b(G_0)\ll_\varepsilon X^\varepsilon AK
       \left(G_0+\sqrt{BH/G_0}\right).}
\tag{1}
\]
For witnesses dividing g_c, replace B by C in the square root. Consequently for critical G0=T^gamma the exponent in T is
\[
\max(7+\gamma,12.5-\gamma/2),
\]
strictly below 12 for every fixed 1<gamma<5. By continuity these strict margins also hold on a sufficiently small neighborhood of the hard exponent box.

## 2. Exact congruences and the low residue cells

For any vertex x define h_x=kx-m and p_x=mx+1. The product of the two incident edge factors is
\[
P(x)=p_x^2+xh_x=(m^2+k)x^2+mx+1.
\]
These follow directly from the full normalization, as do positivity of the edge factors and (h_x,p_x)=1: their common divisor would divide x, contradicting p_x=1 mod x. Hence P(x) is coprime to x and h_x. In particular any G|g_b divides both P(a),P(b), and is coprime to a,b,h. The difference U_bc-U_ab=h_b(c-a) and gcd(G,h_b)=1 give G|c-a.

From s U_ab = h b^2+a, we obtain the congruences
\[
U_{ab}=h(a+b)-t\equiv0\pmod G,
\qquad h b^2+a\equiv0\pmod G.
\tag{2}
\]
Eliminating h gives
\[
t b^2+a b+a^2\equiv0\pmod G,
\qquad h_0\equiv-a b_0^{-2}\pmod G.
\tag{3}
\]
For fixed a,k,G, each unit root b0 modulo G fixes h0. Use canonical representatives for these low residues. We will bound actual points in each affine low cell, not merely the solutions of (3).

The key extra congruence comes from the full equation c U_ab=p0 b+a. Since G|U_ab and G|c-a,
\[
\begin{split}
(c-a)U_{ab}
&=b(p_0-ah)+a(p_0+1)\\
&=t(a+b)+a-a(2b+a)h\equiv0\pmod{G^2}.
\end{split}
\tag{4}
\]
Write b=b0+G j,h=h0+G n. In the cell (3), reduction of (4) yields an affine linear congruence on j,n modulo G, since its cross term contains G^2. Its homogeneous difference lattice is
\[
\Lambda=\{(d,e)\in\mathbb Z^2:
 (t-2ah_0)d-a(2b_0+a)e\equiv0\pmod G\}.
\tag{5}
\]
The coefficient gcd with G is at most 3. Indeed (2) gives t congruent to h0(a+b0), so the first coefficient is congruent to h0(b0-a). Both a and h0 are units modulo G; thus
\[
(G,t-2ah_0,a(2b_0+a))
=(G,b_0-a,2b_0+a)\mid3.
\]
Consequently the index of Lambda is between G/3 and G. On scaling j,n by widths comparable to B/G,H/G, respectively, the lattice has covolume comparable to G^3/(BH). All actual points in the cell lie in the resulting bounded-size translated box.

## 3. Number of lines, and the actual divisor estimate per line

Choose a shortest nonzero vector of the scaled homogeneous lattice; it is primitive in that lattice. The perpendicular projection is a rank-one discrete lattice with spacing equal to the covolume divided by the shortest-vector length. Minkowski's first theorem gives shortest-vector length O(covolume^1/2), so projection spacing is bounded below by a constant times covolume^1/2. Therefore the number of parallel lattice lines meeting the box is
\[
O\left(1+\sqrt{BH/G^3}\right).
\tag{6}
\]
This counts only projection points in a bounded interval; no assumption of a populated rank-two box or a well-rounded lattice is needed.

On an occupied line choose an actual anchor. The physical b,h coordinates are real affine linear polynomials in an integer parameter j, with integer coefficients of polynomial height in X. There is no need to count all lattice points on the line: the full equation supplies
\[
U(j)=h(j)(a+b(j))-t>0,\qquad
V(j)=(t-ah(j))b(j)+a=c(j)U(j),\qquad c(j)>0.
\tag{7}
\]
We claim U,V have no common complex root, and U is nonconstant. If b is constant, h is nonconstant and
\[
(a+b)V+abU=t b^2+a(a+b)>0
\]
is a fixed nonzero integer. In particular U takes positive divisor values of this integer and is linear.

If b varies, at a common complex root U=V=0 one has h(a+b)=t, so a+b is nonzero, and substitution into V=0 gives
\[
t b^2+a b+a^2=0.
\]
This polynomial has strictly negative discriminant a^2(1-4t), because t>=2. Its roots are nonreal; b(j) is real affine linear with nonzero slope, so any common root j is nonreal and its conjugate is another distinct common root. Both U and V have degree at most two. If either is of degree less than two, such a pair of common roots is impossible (U is not the zero polynomial at an actual anchor; nor is V). Otherwise both are proportional because they share these two roots. Their quadratic leading coefficients are respectively h' b' and -a h' b', nonzero here, so V=-a U identically. This contradicts c=V/U>0 at any occupied actual point. Finally U is nonconstant: if h varies with b nonconstant, its quadratic coefficient is nonzero; if h is constant it has a positive value at the anchor and the linear b slope is nonzero. Thus the resultant is a nonzero integer of polynomial height. The Sylvester determinant identity expresses it as an integer-polynomial combination of U,V; consequently every positive U(j) at an actual point divides this fixed integer. Divisor counting yields O_epsilon(X^epsilon) positive values, each giving at most two integer parameters.

This proves the claimed divisor-many actual points on each occupied line. Each actual b,h determines c from (7), and m from m=ak-h; no multiplicity is lost. The hypotheses also cover vertical or horizontal affine lines. Combining with (6) gives the actual cell bound
\[
O_\varepsilon\left(X^\varepsilon(1+\sqrt{BH/G^3})\right).
\tag{8}
\]

## 4. Averaged quadratic root count over the divisor witness

Since a is a unit modulo G, put w=b0/a modulo G in (3). The root equation is
\[
t w^2+w+1=0\pmod G.
\]
For an odd prime p dividing G, if p divides t the polynomial is a simple linear root modulo p, which lifts uniquely. Otherwise completing the square modulo p^e||G shows that the number of roots is at most 2 sqrt(gcd(p^e,4t-1)); this follows immediately by separating the valuation of a root, with any insufficient odd valuation forbidding solutions. At p=2 the derivative 2t w+1 is always odd, so each root modulo two lifts uniquely; allowing two roots is sufficient. Restricting to unit w cannot increase the count.

The CRT therefore bounds the number of low roots by
\[
O_\varepsilon(X^\varepsilon \sqrt{(G,4t-1)}).
\]
For fixed a,k, expand sqrt(gcd) using the upper bound by the sum of sqrt(d) over all positive common divisors d. Counting positive multiples of d gives
\[
\sum_{G\sim G_0}\sqrt{(G,4t-1)}
\le O(G_0)\sum_{d\mid(4t-1)}d^{-1/2}
\ll_\varepsilon X^\varepsilon G_0.
\]
Indeed 4t-1 is positive and of polynomial size, and the multiple count is O(G0/d) without an additive error for the positive range G<=const G0. Multiplying by O(AK) possibilities for a,k, and by the cell bound (8), proves (1).

## 5. Consequences and remaining top sector

The proof is symmetric in b,c with a still the distinguished smallest vertex: for g_c, fix a,k,G, replace b by c, require G|b-a, and recover b from the analogue of (7). The same coefficient-gcd, line resultant and quadratic root proofs hold. This is not a switch to the larger auxiliary h_b or h_c, and that distinction is why the scale in (1) is H rather than the larger H_b or H_c.

For a fixed 0<delta<1, summing (1) across dyadic witnesses in
\[
T^{1+\delta}\le G\le T^{5-\delta}
\]
gives an unconditional strict power-saving deletion. This includes the entire middle range for g_b,g_c as well as those larger gcds having a divisor in the displayed interval.

In particular, if a surviving g_b or g_c is at least T^{1+delta} but has no witness in this interval, it has a prime factor exceeding T^{5-delta} and a remaining cofactor O(T^delta). Indeed, if it has a prime factor in the interval that is already a witness. Otherwise, if all prime factors are smaller than T^{1+delta}, multiply factors, with multiplicity, until their product first reaches that threshold; the product is less than T^{2+2delta}<T^{5-delta}. Thus the only large surviving gcds are near-prime top-sized ones. The case G comparable to T^5 itself is not strictly bounded by (1); its term AK G still ties T^12. No prime distribution or square-root heuristics have been used.

**Relation to earlier work.** The already proved first-vertex gcd overlap uses a different primitive-lattice bound, and fully removes large first-edge common factors. The present argument instead exploits (4), whose extra modulus arises from the *other* vertex's relation G|c-a (or G|b-a), with a fixed smaller vertex throughout. It is an additional arithmetic deletion, not an extrapolation of the first-vertex scale and not a global new exponent.
