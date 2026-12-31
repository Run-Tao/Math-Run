# W-adic determinant gain on the common primitive plane

Research note, 31 December 2026. Independently AI-audited PASS by a mathematical reviewer and the root reviewer; external human review pending. This is an exact arithmetic divisibility lemma for the common triangle row. It does not assert the endpoint bound, and does not by itself improve the generic row-lattice count.

## 1. Setup and two resultant identities

Let a,b,c>0 be pairwise coprime, k,m positive integers, and put Q=ab+bc+ca, S=a+b+c, P=abc. Suppose kP=mQ+S. Let (x,y,z) be a nonzero primitive integer row satisfying az=cx−by. Define, on this plane,
 C0=az²+by²+cx²,
 C1=b²y²+c²x²−bcxy,
 W=x²+y²+xy+z²+(x−y)z.
The common triangle identity gives an integer r with rQ=kC1+W; equivalently the lattice form of the previous triangle construction gives such r. The present lemma applies to any integral solutions of these two equations. The polynomial identity C0 Q−S C1=W P holds identically on the plane, so
 G=S r−k C0=−W m.
Indeed substitution gives S r−k C0=[W S−k W P]/Q=−Wm. Write u=x+z, v=y−z. Then W=u²+uv+v²>0 on every nonzero row admitting a positive triple: if u=v=0, the plane equation gives Sz=cu−bv=0, hence x=y=z=0.

Choose an integral basis e,f of the saturated rank-two plane lattice z a+y b−x c=0, oriented so e×f=(z,y,−x). Use coordinates (s,t), with (a,b,c)=s e+t f. Q,C1 then become integral homogeneous quadratics and S,C0 integral homogeneous linears. Let S_s,S_t denote the coefficients of S. Two identities are
 Q(−S_t,S_s)=−W,
 Δ_Q=disc(Q)=(x−y+z)²+4xy.
For the first, the physical vector at (−S_t,S_s) is (e×f)×(1,1,1)=(x+y,−x−z,z−y)=(u+v,−u,−v); its Q value is −W. For the second, the Gram matrix of ab+bc+ca has diagonal zero and off-diagonal 1/2. Its adjugate has diagonal −1/4 and off-diagonal 1/4. The determinant of the restricted Gram matrix is (e×f)^T adj(Gram)(e×f), which after multiplication by −4 gives the displayed discriminant. Equivalently this holds by direct expansion. In particular, with A_0=−x+y+z=v−u+3z,
 3Δ_Q+A_0²=4W.
The restriction S vanishes identically modulo a prime p precisely when the primitive normal (z,y,−x) is proportional modulo p to (1,1,1), which implies p|u,v.

## 2. Exact determinant divisibility

Fix row and k. Put F=rQ−kC1−W. For integers D≥2, E≥1, let V be the polynomial module with monomials s^i t^j r^ell where i+j≤D, 0≤ell≤E. Its dimension is N=(D+1)(D+2)(E+1)/2. The relation F times the corresponding prism of sizes D−2,E−1 has rank K=E D(D−1)/2. Thus the evaluation matrix of V on any collection of actual points has rank ≤n=N−K=(D+1)(D+2)/2+E(2D+1).

Define
 W_good = product of p^e over p^e exactly dividing W with p not dividing 6Δ_Q and S not identically zero modulo p.
Let U=sum_{i=1}^D sum_{ell=1}^E min(i,ell). Exactly,
 U=d(d+1)(3b−d+1)/6, where d=min(D,E), b=max(D,E).
Then every n by n minor of the evaluation matrix is divisible by W_good^U.

Proof: work over R=Z_p for one of the indicated good primes p, writing p^e||W. Since S is primitive over R, a GL_2(R) linear substitution gives coordinates sigma=S and tau0 independent. In these coordinates Q=A sigma²+B sigma tau0+C tau0², with C=−W times a unit, by the first resultant identity. Since p does not divide Δ_Q, B is a unit. Make one further GL_2(R) substitution tau=A sigma+B tau0. Then
 Q ≡ sigma tau (mod p^e).
The identity C0 Q−S C1=W P now implies C1≡C0 tau modulo p^e, by cancelling the polynomial variable sigma (a non-zero-divisor even over R/p^e R). Consequently
 F≡tau G (mod p^e), G=sigma r−k C0.
All these linear coordinate changes act by invertible R matrices on the prism monomials, so it suffices to prove the divisibility for the new coordinates.

The multiplication matrix of F from the relation prism has a K by K unit pivot block over R: choose pivot monomials divisible by sigma tau r. Modulo p, the leading term of F when ordering first by r-degree is sigma tau r with coefficient one; its other terms are entirely of r-degree zero. Each relation source monomial gives a distinct pivot, with lower r-degree terms. The pivot block is triangular modulo p, so its determinant is a p-adic unit. Hence the relation submodule is a direct summand over R, and a quotient basis is given by the complementary monomials: all monomials of r-degree zero, and for ell>0 the monomials sigma^i tau^j r^ell with i=0 or j=0. Their number is n above.

For each complementary monomial sigma^i r^ell with i,ell>0, replace it by
 sigma^(i−h) r^(ell−h) G^h, h=min(i,ell).
This polynomial lies in the same prism and has leading term sigma^i r^ell; all other terms have strictly smaller r-degree. When reducing those terms modulo the relation submodule over F_p using F≡tau G, any pivot elimination strictly lowers r-degree. Thus modulo p the transformation on the quotient basis is unitriangular in the r-degree order, with determinant one. The transformed family is therefore again a basis over R. At every actual point G=−Wm is a multiple of p^e, so the new column is divisible by p^(e h). Factoring those powers from the determinant gives valuation at least eU. Every n-minor in the original prism, for any selection of n rows, is an R-linear combination of determinants on this basis, since the relations vanish at all points. Thus every such minor has valuation at least eU. Multiplying over the good primes proves the stated integer divisibility. No hypothesis of squarefree W, coprimality of Q and W at the points, or primitivity of the binary form F is needed; the local unit pivot is enough.

The exact formula for U follows by summing ell(i) over the rectangle: for E≤D,
 U= sum_{ell=1}^E [ell(ell+1)/2+(D−ell)ell]=E(E+1)(3D−E+1)/6,
 and symmetry gives the other case. In the usual scale E=theta D+O(1), U/D³ tends to theta²/2−theta³/6 for 0≤theta≤1, or theta/2−1/6 for theta≥1.

The same factor applies to the primitive Hodge complementary-minor scalar if that method is used: at every good p the multiplication-relation pivot is a unit, so the scalar differs from a complementary evaluation determinant by a local unit. Alternatively, the statement above avoids any Hodge normalization and simply gives divisibility of every maximal-size minor.

## 3. Bad-prime row sparsity

Assume x,y,z have absolute value at most constant times L, where L≥1 and L is of polynomial height in the ambient counting parameter X. There is a uniform bound
 # exceptional rows with W/W_good > 6 J^4
   ≪_epsilon X^epsilon (L³/J+L²),    1≤J≤L,
 with the convention W>0. This counts arbitrary integral rows in the box, hence also the primitive admissible rows.

First let squarepart-root(W)=product p^floor(e_p/2). If it exceeds J, some integer d>J has d²|W. Since W≪L², the number of possible positive W values is ≪ sum_{d>J} L²/d²≪L²/J. Each W is represented by u²+uv+v² in O_epsilon(X^epsilon) pairs (u,v), by the standard divisor bound for the Eisenstein norm (the Eisenstein integer ring is Euclidean). There are O(L) choices of z, and x=u−z,y=v+z. Thus these rows cost ≪X^epsilon L³/J. Outside them the powerful part product_{e_p≥2} p^e_p is ≤squarepart-root(W)^3≤J³.

Now consider p^1||W that is bad and p not in {2,3}. Such p cannot have S restriction identically zero, which would force p²|W. Hence p|Δ_Q, and the second discriminant identity implies p|A_0. Let d be the squarefree product of these primes; d|W,A_0, and for every p|d the pair (u,v) is not identically zero modulo p. If d>J and d≤L, sum over all such d. The number of residue pairs (u,v) mod p satisfying W=0 and not both zero is at most 2p (v must be nonzero, and u/v satisfies a degree-two equation); by CRT there are at most d times 2^omega(d) pairs modulo d. For each such pair, A_0=v−u+3z=0 gives a unique z residue modulo d, since gcd(d,3)=1. The row-box count for fixed d≤L is ≪ X^epsilon L³/d². Summing d>J gives ≪ X^epsilon L³/J. If d>L, choose u,v first (O(L²) pairs, W positive), then d among divisors of W (O_epsilon(X^epsilon)), then z in an O(L) interval of one progression modulo d, giving O(1) choices. This costs ≪X^epsilon L².

Outside these two exceptional sets both the powerful bad-prime contribution and the bad squarefree contribution are bounded by J³ and J, respectively. Primes 2 and 3 of exponent one contribute at most 6, proving W/W_good≤6J^4. At an actual positive triple the plane identity also gives Sz=cu−bv, so |z|≤|u|+|v|, and the entire row norm is comparable to sqrt(W). In the balanced high-minimum range A~B~C, r~M, the positive triangle identity therefore implies W~A, i.e. W~T³ at the balanced T21 scales.

## 4. Limit of this particular application

The W-adic factor is an exact new arithmetic restriction on the row determinant, not an independent random congruence or a claim of endpoint control. In the balanced T21 scales with a reasonably balanced primitive basis, the plane coordinates have width T^(9/4), r width T^4, and the scaled F height is at least of order T^10. The usual prism archimedean exponent for this graph is (3/4+3theta/2+4theta²)D³ log T. When W_good~T³ up to small powers and theta≤1, subtracting the established factor gives (3/4+3theta/2+5theta²/2+theta³/2)D³ log T. This strictly improves the determinant numerator, but the ordinary two-dimensional p-adic subdivision still does not reach the precision T^(3/4) needed for a T^(3/2) per-row,k budget. No global improvement or treatment of the generic cross-row occupancy is claimed.

## 5. Arbitrary downward-closed degree supports

Let (mathcal B) be a finite subset of nonnegative pairs (d,ell), downward-closed coordinatewise. Use every monomial s^i t^j r^ell such that i+j=d and (d,ell) lies in (mathcal B). This support is invariant under GL_2 changes of plane coordinates (and affine plane changes and independent r translations, by downward closure). The relation source support consists of all plane-degree d, r-degree ell with (d+2,ell+1) in (mathcal B): all terms of F times such a source monomial remain in the evaluation support, since their bidegrees do not exceed (2,1). The multiplication source and the pivot monomials divisible by sigma tau r have exactly the same cardinality, by subtracting (1,1,1) from the latter exponents. The proof of the unit-pivot quotient basis is identical, because F mod p has leading r-term sigma tau r and lower r-degree terms. Downward closure guarantees all pivot reductions stay in the support. Thus the normal quotient size is
 n=# {monomials in support not divisible by sigma tau r},
 and every n by n minor has the factor W_good^U where
 U=sum_{i,ell>0: (i,ell) in (mathcal B)} min(i,ell).
Indeed the G-power replacement uses the same or smaller plane degree and no larger r-degree; its leading term is the original sigma^i r^ell, and all residual terms have strictly smaller r-degree. The same unitriangular argument applies. This includes ordinary or weighted total-degree filtrations. For ordinary total degree at most D, U is asymptotic to D³/12.

The statement does not include arbitrary supports that omit some monomials within a plane-degree shell, since those need not be preserved by the local GL_2 coordinate changes.

## 6. Homogeneous shells and simultaneous A-adic/G-adic factors

There is also a useful variant with no quotient or exact relation removed. Put A=rQ−kC1, homogeneous of plane degree two, with actual value W. Keep G=Sr−kC0, homogeneous of plane degree one, with actual value −Wm. For all good p, A≡tau G modulo p^e after the local linear coordinate changes above. Its leading term in the r-degree order modulo p is sigma tau r, while G has leading term sigma r.

Take the complete shell of monomials sigma^i tau^j r^ell with i+j=d, 0≤ell≤E. For each monomial let h=min(i,j,ell); set (i',j',ell')=(i−h,j−h,ell−h). If j'=0 set v=min(i',ell'), otherwise set v=0. Replace the monomial by
 A^h G^v sigma^(i'−v) tau^j' r^(ell'−v).
It has exactly plane degree d and r-degree at most ell. Modulo p the replacement has the original monomial as its sole leading term of that r-degree; other terms have strictly smaller r-degree. Thus the replacements form an R-basis of the entire shell, with unit transition determinant. Their actual values are divisible by p^(e(h+v)). Every square evaluation determinant on the complete shell (d+1)(E+1) columns therefore has the integer factor W_good^(H+V), with exact
 H=sum_{h=1}^{min(floor(d/2),E)} (d−2h+1)(E−h+1),
 V=sum_{h=0}^{min(floor(d/2),E)} sum_{ell=1}^{E−h} min(d−2h,ell).
For H, the number of triples with original minimum at least h is the count of nonnegative residual exponents of plane degree d−2h and r-degree at most E−h. For V, each residual normal monomial with tau-exponent zero and r-degree ell>0 is sigma^(d−2h)r^ell; its unique original monomial is obtained by adding h to each of the three exponents. The result extends blockwise to any union of complete homogeneous plane-degree shells (with independent r-degree limits), if the chosen square determinant uses all those columns.

This separates a possible archimedean A-adic basis from the W-adic gain, without assuming their normal blocks align. For example, in real coordinates with a nonzero s² coefficient q_s in Q, one can use the triangular A-adic replacements with h_real=min(floor(i/2),ell) and pivot s²r. Their total sum h_real equals the same H, because there are (d−2h+1)(E−h+1) monomials with h_real≥h. The triangular transition has determinant q_s^H. Since actual A=W, an upper bound derived by factoring W^H from this real-basis determinant must be compared to the lower bound W_good^(H+V), not multiplied by an unproved second W^H factor. When W_good≈W up to controlled powers, the extra V is a genuine additional arithmetic saving. More precisely the comparison pays (W/W_good)^H and keeps W_good^V. This is a statement about the same entire shell determinant; a determinant supported on only selected normal blocks or incomplete shells is not covered automatically.


Sections 5–6 passed independent mathematical AI audit. No additional archimedean estimate or endpoint is asserted.
