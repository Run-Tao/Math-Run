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
