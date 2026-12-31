# C3-244 — Uniform persistent-curve rigidity for the relaxed high-digit graph

Status: internally cross-audited structural bound for every bounded-degree polynomial-height curve in the fixed-(q,s) relaxed graph. It gives a useful restriction on hypothetical high-multiplicity fibers, but does not yet cover such fibers by a sufficiently small family of curves. The complete proof in Sections 2–5 passed an independent arithmetic-lane audit and the coordinating review. No human peer review. No P_D/E2 or endpoint saving is asserted.

## 1. Statement

Write X=T^21 and use the adjacent hard boxes
    A=T^α, B,C~T^β, K=T^v,
    α=3−δ_box, β=3, v=1+4δ_box/3, 0≤δ_box≤1/100.
Fix coprime positive integers q~B²,s~B. Consider triples
    a~A, k~K, h>0 integer, gcd(a,q)=1,
    h(q+a s)=(1+a² k)s+a.                                  (1)
The q,s labels may be relaxed; no factor-pair relation q=bc,s=b+c is needed. We use K≪q+a s, q>1, and A≤O(B).

Fix any absolutely irreducible curve G(a,k)=0 over Q with bounded total degree d≥1, represented by a primitive integer polynomial whose coefficients have polynomial height in X. Then the number of triples satisfying both (1) and G=0 is
    ≪_ε X^ε K^{1/2}.                                       (2)
The bound is uniform for all such q,s and G with fixed degree and coefficient-height exponent. Once a,k are known, h is uniquely determined. The proof in fact works for a slightly larger range of α,β,v satisfying the explicit inequalities below.

## 2. The compulsory rational basepoint

Put Q=q+a s and β_N=s²−q. As gcd(Q,s)=1, (1) is equivalent to
    Q | q² k+β_N.                                          (3)
Indeed multiply the right side of (1) by s and reduce modulo Q using a s≡−q. Conversely (3) implies the numerator in (1) is divisible by Q. For fixed a, gcd(q²,Q)=1 from gcd(a,q)=gcd(s,q)=1, so there is at most one k in its interval of length O(K)≪Q.

The basepoint in the (a,k) plane is
    a_* = −q/s, k_*=(q−s²)/q².
The fractions are reduced because gcd(q,s)=1. Under the affine rational coordinate transformation
    X_1=q+s a, Y_1=q² k+β_N,
multiply G((X_1−q)/s,(Y_1−β_N)/q²) by fixed powers of s,q to obtain a nonzero integer polynomial G_tilde of polynomial height. At every actual point, (3) says that X_1 divides Y_1, so X_1 divides G_tilde(0,0). If G(a_*,k_*)≠0, this is a fixed nonzero integer and gives divisor-many a, then at most one k per a. It suffices to treat curves passing through the basepoint.

## 3. Curves of k-degree zero or one

Degree zero in k fixes a to finitely many roots. For k-degree one, irreducibility gives
    D(a) k=P(a), gcd(P,D)=1 over Q[a],
with integer coefficients and polynomial heights. At an integral point, D(a)≠0: a common zero of P,D is impossible. If D is nonconstant, D(a) divides P(a), while a fixed integer Bezout/resultant combination of P,D is nonzero. Thus D(a) divides a fixed nonzero polynomial-height integer, giving divisor-many a per fixed degree.

Now suppose D is a nonzero constant d_0. Choose G primitive, so gcd(d_0, all coefficients of P)=1. The basepoint condition is
    d_0(q−s²)/q²=P(−q/s).
Clear denominators in a. Since gcd(q²,(q−s²)s)=1, it follows that q²|d_0. If P is constant, k is fixed and (3) gives divisor-many a, because q²k+β_N>0 at the retained positive k scales.

Let n=deg P≥1. At a prime power p^e||d_0, roots of the primitive polynomial P modulo p^e occupy at most n classes modulo p^ceil(e/n). To see this, if n+1 roots were in distinct such classes, every denominator product in their Lagrange interpolation has p-adic valuation at most n(ceil(e/n)−1)<e. The values are zero modulo p^e, so interpolation would make every coefficient divisible by p, a contradiction. Hence CRT gives at most n^ω(d_0)=X^o(1) classes modulo a step L≥|d_0|^(1/n). This argument includes p=2 and all prime powers.

If n=1 then L≥q²≫A, so divisor-many a. If n≥2, a must also satisfy |P(a)−c|≪|d_0| K for a real center c of its k-interval multiplied by d_0. Factor the polynomial P(z)−c over C with leading coefficient p_n. For each real a obeying this sublevel inequality, some complex root is within O_n((|d_0| K/|p_n|)^(1/n)) of a. Thus these a lie in the union of at most n real intervals of that length, each with O(1+K^(1/n)) points in a progression of step L≥|d_0|^(1/n). Since |p_n|≥1, this proves (2) for k-degree one.

## 4. Two self-contained curve counting tools

We give the determinant ingredients used to handle higher k-degree, to avoid relying on any uniform-in-degree assertion. All degrees and coefficient-height exponents in the following applications are fixed.

### 4.1 Weighted normal monomials

For a nonzero irreducible G in coordinates with widths T^α,T^v, select its leading monomial a^{i_0} k^{j_0} in the order by weight iα+jv, ties lexicographically. Put M_G=i_0 α+j_0 v. For large fixed real D, use all monomials of weight at most D not divisible by this leading monomial. They are linearly independent modulo G, since any nonzero polynomial multiple of G has leading monomial divisible by the leading monomial of G. Directly counting the strips i<i_0 and (i≥i_0,j<j_0) yields
    n=M_G D/(αv)+O_G(1),
    sum of weights=M_G D²/(2αv)+O_G(D).
Let p~T^r. Within a common smooth residue class on G modulo p, one partial derivative is a unit. The other coordinate is a p-adic integral power series in the local parameter by the implicit function theorem, around an anchor point in the class. Expanding all evaluation monomials and using multilinearity (repeated powers of the local parameter give zero determinants) shows that every n by n evaluation determinant is divisible by p^{n(n−1)/2}.

The archimedean absolute value of a determinant is at most a D-dependent constant times T raised to the sum of monomial weights. If r>αv/M_G, choose D sufficiently large but fixed. The p-divisibility exceeds the archimedean bound, so the rank is deficient in each smooth class. A nonzero polynomial in the normal monomial space vanishes on all such points and is not a multiple of G. Bezout bounds their number by a constant depending on the fixed degrees.

For a nonsingular integer point of G, at least one gradient component is a nonzero integer of polynomial height. A fixed pool of sufficiently many distinct primes p~T^r (by Bertrand's postulate, enlarging the interval constant if necessary) ensures some chosen prime avoids that integer at each point. Since G is primitive, its reduction modulo every prime is nonzero; it has O_d(p) residue classes. Singular integer points are O_d(1) by Bezout with a nonzero partial derivative (irreducibility in characteristic zero). Summing over the fixed prime pool and choosing arbitrarily small strict slack in r gives
    # integer points on G ≪_ε X^ε T^{αv/M_G}.               (4)

### 4.2 Ordinary degree with scaled polynomial height

Suppose the maximum coefficient of G(T^α a,T^v k) is at least T^L, up to fixed constants. Then the same method gives
    # integer points on G ≪_ε X^ε T^{max(0,[d(α+v)−L]/d²)}. (5)

Here are the additional algebraic details for (5). Take all monomials of ordinary degree ≤D, and the integer relation matrix B of multiplication of monomials of degree ≤D−d by primitive G, in these columns. Its rank is that row count over Q and over every finite field, because G modulo every prime is nonzero. Hence its maximal minors have gcd one. Let n be the complement rank, n=dD+O_d(1). If n independent evaluation rows exist, their maximal minors are, up to signs, a common rational factor λ times complementary maximal minors of B. The gcd-one property makes λ an integer. If these evaluations lie in one smooth class modulo p, the implicit-series argument just given makes every evaluation minor divisible by p^{n(n−1)/2}; hence the same divisibility holds for λ.

Scale each column indexed by a^i k^j by w_ij=T^{iα+jv}. The normalized evaluation wedge is bounded by a D-dependent constant, and complementary minors give
    |λ| ≪_D (product of all w_ij)/(volume of the row wedge of scaled B).
The latter volume is at least the product of w_ij for the relation monomials times M(G_scaled) raised to the row count, where M denotes the two-variable torus Mahler measure and G_scaled=G(T^α a,T^v k). Indeed apply Gram-Schmidt to the polynomial rows in lexicographic order using the Euclidean coefficient norm, equal to the L2 torus norm. Each distance from a leading monomial multiple of G_scaled to previous monomial multiples is at least M(G_scaled): the difference is G_scaled times a polynomial of lex-leading coefficient one. Such a polynomial has Mahler measure at least one by iterated Jensen, and L2 norm dominates Mahler measure. Mahler measure is multiplicative. The coefficient bound max |coeff G_scaled|≪_d M(G_scaled) follows by the univariate binomial coefficient bound in each variable and integrating the logarithm in the other variable; thus M(G_scaled)≫_d T^L.

The monomial exponent sum differences in the two coordinates are each (d/2)D²+O_d(D), and the relation row count is D²/2+O_d(D). Therefore
    log|λ|≤[d(α+v)−L]D² log T/2+O_d(D log T)+O_D(1).
Choose p~T^r with r>max(0,[d(α+v)−L]/d²), then D sufficiently large fixed. The p-divisibility contradicts this archimedean bound. Rank deficiency gives an auxiliary polynomial not in (G): if an ordinary degree ≤D polynomial is divisible by G, its quotient has degree ≤D−d by degree additivity, so it lies in the relation row space. As above, Bezout per class and the fixed prime pool cover all nonsingular integral points; singular ones are already bounded. This proves (5).

## 5. Apply the tools to all higher-degree curves

Here α≥v and α≤3v on the specified adjacent ray. If d≥6, M_G≥d v because a top total-degree term of degree d is present, whence (4) is at most X^ε T^{α/d}≤X^ε K^1/2.

For the remaining d≤5 let j=deg_k G≥2. If d−j≥2, there exists a degree-d monomial with a-degree at least 2, so M_G≥2α and (4) gives (2).

It remains d−j≤1. Write P_j(a) for the leading coefficient of k^j; its degree is ≤d−j. Let H_G denote the exponent of the maximum scaled coefficient of G.

If P_j(a_*)=0, then the primitive linear polynomial sa+q divides P_j in Z[a] by Gauss's lemma. Its scaled Mahler measure is max(s T^α,q)≫T^{2β}, while the remaining nonzero integer scaled polynomial has Mahler measure ≥1 (again by iterated Jensen on a nonzero leading coefficient). Thus the coefficient-Mahler estimate gives H_G≥2β+jv−O(1/log T).

Otherwise, regard s^d G(a_*,Y) as an integer polynomial in Y with rational root k_*=(q−s²)/q² in lowest terms. The rational-root theorem implies q²|s^d P_j(a_*). Since gcd(q,s)=1 and s^{d−j}P_j(a_*) is an integer, also q²|s^{d−j}P_j(a_*). The latter nonzero integer is bounded by
    O_d(T^{H_G−jv} max(s,q/T^α)^(d−j)).
Here max(s,q/T^α)≪T^{2β−α} because α≤β, and d−j≤1. Therefore H_G≥4β−(2β−α)(d−j)+jv−O(1/log T)≥2β+jv−O(1/log T). So in either case (5) gives the exponent
    max(0,[d(α+v)−2β−jv]/d²).
For d=2,j=2 this is zero. For d=3,4,5 and j≥d−1 it is at most v/2 throughout the stated ray: at δ_box=0 the worst values are respectively 4/9, 7/16, and 10/25, each <1/2, and substituting α=3−δ_box, v=1+4δ_box/3 only decreases these numerators relative to v. This completes every degree case and proves (2).

## 6. Consequence if a new cover is found; current limitation

Any cover of a relaxed fiber by O(X^ε K^{1/2−η}) bounded-degree absolute irreducible polynomial-height curves (plus O(X^ε K^{1−η}) isolated points), for fixed η>0, would imply R(q,s)≪X^ε K^{1−η}. Together with the unconditional first moment ΣR≪X^ε MB this would yield a fixed power saving in E2 over K MB and hence strict adjacent improvement for sufficiently small positive δ_box.

No such cover is established here. The present integral-factorial lower-set graph determinant architecture has a uniform balanced obstruction even when persistent curve costs are optimistically set to zero at the global level, and its evaluation dimensions may already exceed K for the degrees needed. The above curve rigidity is therefore a new uniform ingredient for a different high-fiber coverage or factor-tracing mechanism, not a substitute for that mechanism. The full pair moment remains open.

**Scope:** restricted to the stated adjacent boxes and bounded-degree curves; no fiber cover or global count improvement is claimed.
