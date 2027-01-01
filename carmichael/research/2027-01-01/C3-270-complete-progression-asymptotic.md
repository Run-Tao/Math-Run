# C3-270 — Complete progression lifts in the prime-free normalized triple model

**Scope.** Count tuples, not distinct values of $n$. Let $1\le a<b<c$ be pairwise coprime integers, $P=abc$, $e_2=ab+ac+bc$, and $e_1=a+b+c$. We allow positive integers $m$ of either parity such that $P$ divides $m e_2+e_1$. This retains the exact integer $k=(m e_2+e_1)/P$ but does not impose primality or squarefreeness of the three factors of $n=(am+1)(bm+1)(cm+1)$.

**Theorem.** The number of these tuples with $n\le X$ and $m\ge P$ is
$$
C X^{1/3}+O\bigl(X^{1/4}(1+\log X)^2\bigr),\qquad
C=\frac16\left[\prod_p\left(1+\frac{3}{p^{4/3}-1}\right)-3\zeta(4/3)+2\right]>0 .
$$
Here and below $X\ge2$. This is an elementary diagnostic for the relaxed model; no novelty or estimate for the full Carmichael count is claimed.

**Proof.** For every prime dividing $P$, exactly one of the three labels is divisible by it. Hence $e_2$ is a unit modulo $P$, so the admissible $m$ form one residue class modulo $P$. Also $P m^3<n\le P(m+1)^3$. Thus $m\ge P$ forces $P\le Y=X^{1/4}$. For a fixed such shape write $T=(X/P)^{1/3}\ge P$. Admissible $m$ lie in $[P,T]$, and every progression element in $[P,T-1]$ qualifies. Counting this progression gives $T/P+O(1)$ uniformly, including $T=P$.

Let $b(P)$ count strictly increasing shapes. We have $b(P)\le d_3(P)$; summing over $uvw\le Y$ directly gives $\sum_{P\le Y}d_3(P)\ll Y(1+\log Y)^2$. Therefore
$$
N=X^{1/3}\sum_{P\le Y}b(P)P^{-4/3}+O\bigl(Y(1+\log Y)^2\bigr).
$$
Dyadic summation gives $\sum_{P>Y}b(P)P^{-4/3}\ll Y^{-1/3}(1+\log Y)^2$; both errors have the stated size. The absolutely convergent Dirichlet series for pairwise coprime **ordered** triples without the distinctness condition, at $s=4/3$, is $\prod_p(1+3/(p^s-1))$: a positive prime power is assigned in its entirety to one of three coordinates. Repeated labels must be $1$. Their total weight is $3\zeta(s)-2$ (three positions for a single nonunit entry, and the single all-unit tuple). After removing these, each strictly increasing shape has six orderings. The coefficient is positive already from shape $(1,2,3)$.

**First-residue consequence.** If $0<m<P$, each shape contributes at most once. Thus the subfamily $P\le X^{1/3}$ contributes at most $O(X^{1/3}(1+\log X)^2)$. A counterexample to $O_\epsilon(X^{1/3+\epsilon})$ in the full relaxed model would have to come from $P>X^{1/3}$ in the first period. There its populated residues $m=m_0(P;a,b,c)$ necessarily satisfy
$$
m/P<X^{1/3}P^{-4/3}<X^{-1/9}.
$$
This is a necessary condition, not an equidistribution result. The theorem does not bound the aggregate of occupied first residues for large $P$.
**Independent review:** Review14 and arithmetic independently passed the unique progression, error bound, Euler factor and repetition correction. Coordinating mathematical review passed. No external novelty or distinct-n count is claimed.

## Addendum: distinct integer values of complete progression lifts

**Model.** A shape is a strictly increasing triple $\mathbf a=(a_1,a_2,a_3)$ of pairwise coprime positive integers. Put $P=a_1a_2a_3$, $F_{\mathbf a}(x)=\prod_i(1+a_i x)$. For each shape the full relaxed integer divisibility equation gives one residue class $m\bmod P$ (see the complete-progression theorem). We allow both parities and impose no primality or squarefreeness condition. Restrict to complete progression lifts $m\ge P$ and $F_{\mathbf a}(m)\le X$. Let $N(X)$ count tuples, $D(X)$ their distinct values, and $C$ be the tuple-count coefficient.

**Theorem.** For $X\ge2$,
$$
0\le N(X)-D(X)\ll_\epsilon X^{4/13+\epsilon}.
$$
Consequently $D(X)=C X^{1/3}+O_\epsilon(X^{4/13+\epsilon})$. In particular the leading coefficient is unaffected by colliding factorizations from different shapes. Neither this estimate nor the previous tuple estimate counts the prime-filtered Carmichael subfamily.

**1. Distinct shapes have no common affine progression identity.** For distinct normalized shapes $\mathbf a,\mathbf b$, the cubic $G(x,y)=F_{\mathbf a}(x)-F_{\mathbf b}(y)$ has no real linear factor. A vertical or horizontal line is impossible because both polynomials are nonconstant. For a line $y=r x+t$, leading terms give $r^3=P_{\mathbf a}/P_{\mathbf b}>0$. Matching roots (order preserved as $r>0$) gives $t+1/b_i=r/a_i>0$ for all $i$. Thus all $1+b_i t$ are positive. As $F_{\mathbf b}(t)=F_{\mathbf a}(0)=1$, we have $t=0$ (all three factors are above one if $t>0$, all below one if $t<0$). Then $a_i=r b_i$ for each $i$, forcing $r=1$ since the two triples have gcd one. This contradicts distinctness. In particular $G$ is absolutely irreducible: a reducible real cubic has a real line factor, and a nonreal linear factor of a real cubic would either be defined over the reals up to scale or give, with its conjugate, a real quadratic factor and hence a real linear cofactor.

**2. Integer coincidences per shape pair.** For $x,y>0$, the equation $G=0$ is a smooth strictly increasing graph $y=y(x)$ since both derivatives are positive. Inflections occur only where
$$
H(x,y)=F_{\mathbf a}''(x)\,F_{\mathbf b}'(y)^2
       -F_{\mathbf b}''(y)\,F_{\mathbf a}'(x)^2=0.
$$
Here $\deg H\le 5$. It cannot vanish on the entire curve: this would imply $y''=0$ on the positive branch and hence a real line identity. By Bézout the graph can be partitioned into an absolute bounded number of strictly convex or concave arcs and isolated boundary points. This partition is preserved by the positive affine coordinate changes $m=m_0+P j,\ m'=m'_0+P' j'$ to integer progression indices.

Write $L=X^{1/3}P^{-4/3}$ and $L'=X^{1/3}{P'}^{-4/3}$. Active lifts require $P,P'\le X^{1/4}$; for these $L,L'\ge1$. The ranges of $j,j'$ have lengths at most $L,L'$. On each strictly convex or concave arc, list its integer points in increasing order in $j$. Their $d$ consecutive difference vectors have strictly positive integer coordinates, and their slopes are distinct, so the vectors are distinct. Their coordinate sums are at most $L,L'$. At least $d/2$ vectors have first coordinate $\le4L/d$ and simultaneously second coordinate $\le4L'/d$. The number of such positive integer pairs is at most $16LL'/d^2$. Hence the number of coincident values per pair is
$$
O\bigl(1+(LL')^{1/3}\bigr).
$$
Strict monotonicity of each individual cubic implies there is no collision between two parameters of the same shape.

**3. Summation.** Let $Y=X^{1/4}$, $Z=X^{1/13}$. The number of tuples with $Z<P\le Y$ is
$$
\ll X^{1/3}Z^{-1/3}(1+\log X)^2+Y(1+\log X)^2.
$$
This follows by summing the per-shape bound $O(1+X^{1/3}P^{-4/3})$ using $\sum_{P\le v}d_3(P)\ll v(1+\log v)^2$. Deleting these tuples can lower excess multiplicity $N-D$ by at most the number deleted; it is unnecessary to bound the number of large-small collision pairs.

For the truncated count, excess multiplicity is at most the number of unordered colliding pairs. In dyadic shape-product blocks $U\le P<2U$, $V\le P'<2V$, with $P,P'\le Z$, the number of pairs of shapes is $\ll UV(1+\log X)^4$. Since $L,L'\ge1$, the bound for integer coincidences on a shape pair gives a dyadic contribution
$$
\ll X^{2/9}(UV)^{5/9}(1+\log X)^4.
$$
Geometric summation gives $\ll X^{2/9}Z^{10/9}(1+\log X)^4$. At $Z=X^{1/13}$, both $X^{2/9}Z^{10/9}$ and $X^{1/3}Z^{-1/3}$ equal $X^{4/13}$. This proves the stated estimate. No optimality or literature priority is asserted.
**Independent review:** arithmetic independently checked the irreducibility, curvature/convexity lattice count and error truncation; coordinating review passed. The distinct-value extension remains prime-free, not the prime-filtered Carmichael count.

## Prime-free full-cycle asymptotic extends to m≥P^θ

1 January 2027. Exact corollary of the prime-free full-cycle count and distinct-integer collision theorem. No novelty claim, no primality assertion, and no estimate for the remaining hard first-residue sector.

For sorted positive pairwise coprime a<b<c, put P=abc, Q=ab+ac+bc and S=a+b+c. The full integer condition kP=mQ+S gives one residue class of m modulo P. Count only normalized prime-free tuples with n=(am+1)(bm+1)(cm+1)≤X and m≥P^θ, for fixed 2/3<θ≤1.

The extra sector relative to m≥P is P^θ≤m<P. Each fixed denominator shape contributes at most one positive m in this interval. Since n≥P m³≥P^{1+3θ}, all these shapes satisfy P≤Y=X^{1/(1+3θ)}. The number of denominator shapes is at most ∑_{P≤Y}d₃(P)≪Y log²(2Y). Thus the difference between the two tuple counts, or between their two distinct-integer counts, is at most O(Y log²(2Y)); possible collisions only reduce the latter increment. No new collision calculation is needed.

Consequently the previously established asymptotics for m≥P imply for m≥P^θ:
- Tuple count C X^{1/3}+Oε(X^{1/(1+3θ)+ε}).
- Distinct-integer count C X^{1/3}+Oε(X^{max(4/13,1/(1+3θ))+ε}).

Here C=[∏_p(1+3/(p^{4/3}−1))−3ζ(4/3)+2]/6 is the same constant. Since θ>2/3, the errors are lower order, and θ≥3/4 preserves the 4/13 distinct-integer error even though some m<P are included. At θ=2/3 the additional sector can still be bounded by O(X^{1/3}log²(2X)) but does not yield the same asymptotic by this argument.

The corollary is independently checked by the inspiration and coordinating lanes. It does not address the prime-free supercritical sector m<P^{2/3}, nor does it show that the generated factors am+1,bm+1,cm+1 are prime.