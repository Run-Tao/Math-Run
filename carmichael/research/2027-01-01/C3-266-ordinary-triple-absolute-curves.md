# C3-266 — Absolute full-k curve restriction on ordinary triple incidences

2027-01-01. This is an exact geometric supplement to the projection and gap-lift route for ordinary repeated triples. It is a fixed-parameter curve bound, not a global moment estimate. All integer coefficient heights are polynomial in X.

## Exact elimination

The notation is as in the ordinary triple projection: a_1<a_2<a_3 comparable to A, a_2−a_1=hx, a_3−a_2=hy, gcd(x,y)=1. Put
    z=gcd(a_1 y,a_2(x+y)), ν=(a_1 y,−a_2(x+y))/z,
    P=h x y(x+y).
For an actual row q=bc, s=b+c, with three neighbors, write D_i=m_i−m_3 and E_i=k_i−k_3 for i=1,2. Let r=ν·D/q (integral by the reciprocal-difference congruence), W=ν·E, and retain r≠0, i.e. the noncollinear sector. If u_i=1/a_i and ξ=s/q, the exact full-k equations give
    E_i=(ξ+u_i)D_i+(u_i−u_3)(m_3+ξ).
The normal ν annihilates (u_1−u_3,u_2−u_3). Thus
    W−s r=[yD_1−(x+y)D_2]/z.
Together with ν·D=q r, this yields
    hxy D_1=−z[r(q+a_2s)−a_2 W],
    hx(x+y) D_2=−z[r(q+a_1s)−a_1 W].
The equation for i=1 consequently becomes
    m_3+ξ = a_1 a_3 E_1/[h(x+y)] +
      z a_3 (q+a_1s)[r(q+a_2s)−a_2 W]/[q hP].
The absolute equation k_3=(ξ+u_3)(m_3+ξ)+1/q−ξ² now gives, after clearing denominators,
    F(q,s,k_3) =
      z(q+a_1s)(q+a_3s)[r(q+a_2s)−a_2W]
      +a_1 hxy q(q+a_3s)E_1
      +hP(q−s²)−hP q²k_3 =0.                          (1)
No pure m-only chart or abstract projected point is being counted.

In particular the second q digit has a simple form. Put C=z a_1a_2a_3. Reduction of (1) mod q gives q | C(rs−W)−hP (already forced by the earlier reciprocal-difference constraints). Define H_0=[C(rs−W)−hP]/q. Reduction mod q² and the first relation show
    q | s² H_0+s² z r a_1a_3
        +s[a_1a_3 hxy E_1 + hP(a_1+a_3)/(a_1a_3)] + hP,
where reciprocals in the bracket are legitimate mod q by the unit masks. This is an additional necessary absolute-level congruence, not asserted sufficient. The exact polynomial (1) is simpler to retain.

## Fixed integer levels: improved uniform curve bound

Fix the labels, r≠0, W, E_1, and the absolute k_3. In (1) substitute q=bc and s=b+c, obtaining a polynomial Φ(b,c) with integer coefficients. Its bidegree is (3,3); its total degree is 6 and the unique degree-six monomial is z r b³c³, with nonzero coefficient. Its cubic coefficient in b when c=c_0 is fixed is z r(c_0+a_1)(c_0+a_2)(c_0+a_3); likewise with b and c exchanged. Therefore no vertical or horizontal component at positive coordinates is possible.

Every irreducible factor over Q has total degree equal to the sum of its two separate degrees. Indeed both separate degrees and total degree are additive over factors, and the total 6 of Φ equals 3+3. Each factor attains the sum upper bound individually.

Consider a factor of bidegree (d,1). Write it as Q_0(b)c−P_0(b), with integer polynomials of bounded degree and gcd(P_0,Q_0)=1 in Q[b]. If Q_0 is constant and P_0 is nonconstant, c=P_0(b)/Q_0 forces both |b|,|c|→∞ as b→∞, which makes q=bc dominate s=b+c. In (1) the term z r q³ then dominates all terms of lower order: every replacement of q by s costs o(1), and the remaining terms have total degree at most two in q,s. This contradicts an identity on such a component. Constant c is a horizontal factor and has no positive point. Thus for a nonconstant contributing linear-in-c factor, Q_0 is nonconstant. For integer b,c, Q_0(b) divides P_0(b) and hence the nonzero integer resultant Res(P_0,Q_0). No point has Q_0(b)=0 since P_0,Q_0 are coprime. For each signed divisor of the resultant there are boundedly many b, as Q_0 is nonconstant. Standard fixed-degree factor height bounds imply the resultant has polynomial height, hence the count is O_ε(X^ε). The same applies to factors linear in b. (A self-contained height check: substitute b=t, c=t^4 into the bounded-bidegree integer factorization; the exponent encoding is injective on monomials of each factor, and classical fixed-degree single-variable integer factor height bounds apply.)

Every remaining factor has both separate degrees at least two, hence total degree at least four. An absolutely irreducible factor then has O_{d,ε}(B^(1/d+ε)) ≤ O_ε(B^(1/4+ε)) integer points in the comparable b,c box, by Bombieri–Pila. A Q-irreducible but not absolutely irreducible factor has only O_d(1) rational points on pairwise distinct conjugate components by Bézout, which is stronger. The number of factors is bounded. Therefore, uniformly for all fixed integer levels as above, the actual row count is
    O_ε(X^ε B^(1/4)).
This conclusion does not require pairwise coprime denominator labels. The original unit and distinct-label constraints remain part of the set-up. Bombieri–Pila primary source: E. Bombieri and J. Pila, “The Number of Integral Points on Arcs and Ovals”, Duke Math. J. 59 (1989), 337–357, author PDF https://people.maths.ox.ac.uk/pila/Ovals.pdf , §3, DOI 10.1215/S0012-7094-89-05915-2.

## Scope and partial audit

The bound is independently rooted in exact full-k incidence and actual q=bc, s=b+c, with the leading-degree and rational-factor proof avoiding all affine line and bidegree-one degeneracies. It bounds a fixed (labels,r,W,E_1,k_3) cell, not all occurrences at fixed r,W or all triples. If primitive ν has max coordinate greater than constants times K, E_1,E_2 are unique for W whenever they exist (integer kernel steps have sup norm max|ν_i|). Otherwise the separate E choices cannot simply be dropped. Summing K possible absolute k_3 values gives X^ε B^(1/4)K even in the unique E regime; this alone is insufficient in the difficult overall repeated-triple aggregate. The first factor classification (excluding line and quadratic bad components) passed independent inspirer review; the stronger linear-in-one-variable/divisor argument is being sent for independent review. No claim of a global exponent change.
## Stronger irreducibility for all overlaps in one dyadic A interval

Assume all a_i lie in the same [A,2A) (as in a dyadic a-box), and fix all three positive k_i, equivalently E_1,E_2,k_3 (W is then determined). Write d_i=q+a_i s and T=hP=h²xy(x+y). The homogeneous degree-three part of F in (q,s) is z r d_1d_2d_3. Direct substitution, using the definitions of E_i,W, gives a symmetric exact restriction for each of the three labels:
    F(-a_i s,s) = -T s[a_i+(1+a_i² k_i)s].           (2)
For i=3 this is immediate from (1); for i=1 the term involving E_1 supplements k_3 to k_1; for i=2 use zW−a_1 y E_1=−a_2(x+y)E_2. Since the leading homogeneous factors are distinct rational linear forms, any rational line factor of the cubic must have form d_i=t with rational constant t. Equation (2) rules out t=0. Intersect this line with d_j=0 for j≠i: the intersection has s=t/(a_i−a_j)≠0, and hence (2) forces
    t=−a_j(a_i−a_j)/(1+a_j² k_j)                   (3)
for both other j. The middle i=2 is impossible by opposite signs of the two required t.

For i=1, equality in (3) implies
    a_2 x(1+a_3² k_3)=a_3(x+y)(1+a_2² k_2).
Let g=gcd(a_2,a_3), v=a_2/g, w=a_3/g. Modulo v and w respectively and using their coprimality gives x+y=v n, x=w p for positive integers n,p. The equality reduces to p(1+g²w² k_3)=n(1+g²v² k_2), so g² divides p−n. But both p=x/w and n=(x+y)/v are less than g: the original label gaps are less than A, h≥1, and v,w≥A/g. Also n>p since x+y>x and v<w. This is impossible.

For i=3 the analogous equality is
    a_1(x+y)(1+a_2² k_2)=a_2 y(1+a_1² k_1).
Now let g=gcd(a_1,a_2), v=a_1/g, w=a_2/g. Reducing gives y=v p, x+y=w n. The reduced equality n(1+g²w² k_2)=p(1+g²v² k_1) again forces g²|p−n and both p,n<g. Hence p=n. Then x:y=(w−v):v=(a_2−a_1):a_1. By x:y=(a_2−a_1):(a_3−a_2) and distinctness, this would give a_3=a_1+a_2≥2A, impossible. This excludes rational line factors for all denominator overlap patterns; a reducible cubic over Q necessarily has a rational linear factor. Thus F is Q-irreducible.

Let C_0=Q[q,s]/(F), a domain, with fraction field K_0. The symmetric pullback ring is C_0[B_0]/(B_0²−sB_0+q), identified by B_0=b and c=s−b with Q[b,c]/(Φ). It is free of rank two over C_0, hence injects into its generic fiber. Since F is an irreducible cubic, the discriminant s²−4q is nonzero in K_0. If the generic quadratic is irreducible, the pullback is a domain and Φ is Q-irreducible of degree six. Otherwise it splits into two distinct field factors. The two projection kernels in the torsion-free subring are prime and have intersection zero; they are different (clear a denominator in a generic idempotent to find an element in just one kernel). These are exactly its minimal primes, since their product is zero. Swapping b,c exchanges them. Thus Φ has precisely two irreducible factors, exchanged under b↔c, each total degree three, and no repeated factors (the ring embeds in a reduced generic fiber). The bidegree additivity from above implies each factor has min separate degree≤1, so its positive integer points are divisor-many by the rational-factor argument already proved.

It follows that in a single dyadic a-box, the all-overlap fixed-level bound strengthens to O_ε(X^ε B^(1/6)): apply Bombieri–Pila to Q-irreducible degree-six Φ if absolutely irreducible, Bézout if not absolutely irreducible, or the divisor-many bound in the split case. This is uniform over all labels and levels with r≠0 and positive k_i. It remains a fixed-parameter estimate, and does not remove the need to count the levels.

**Independent review:** Review15 independently checked the absolute polynomial, rational bidegree-one components, all-overlap cubic irreducibility and finite-free quadratic pullback. Coordinating mathematical review passed. This gives a fixed-level count only, not a bound for their aggregate or a new global exponent.
