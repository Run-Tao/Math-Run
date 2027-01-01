# Uniform endpoint for normalized tuples on proper algebraic shape surfaces

**Theorem.** Let $S(a,b,c)$ be any nonzero polynomial with real coefficients and total degree at most $D$. Let $a,b,c,m,k$ be positive integer tuples satisfying pairwise coprimality and distinctness of $a,b,c$ and
$$
kabc=m(ab+bc+ca)+a+b+c,\qquad n=(am+1)(bm+1)(cm+1)\le X.
$$
The number of **first-residue** tuples ($0<m<abc$) with $S(a,b,c)=0$ is $O_{D,\epsilon}(X^{1/3+\epsilon})$. Constants do not depend on the coefficients of $S$. The separate all-shapes complete-lift bound supplies the same upper bound if $m\ge abc$ is included. Primality is not used. This does not assert a surface cover of the full population.

Sort the labels by allowing six permutations of $S$. Write the dyadic sizes of $a\le b\le c$ as $A\le B\le C$ and $m\asymp M$, so $A B C M^3\le X$ with dyadic lower endpoints. Logs for all boxes are harmless. Write $U=ab,V=a+b$ and
$$
h=ak-m=\frac{(am+1)(b+c)+a}{bc}\in\mathbb Z_{>0}.
$$
Thus $h\ll AM/B$; the expression is positive integral, so $AM/B\gg1$ in an occupied box. Also $k=m\sum_i1/a_i+\sum_{i<j}1/(a_i a_j)\ge1$ gives $m\gg a$ (for $a\ge3$ use $\sum_{i<j}1/(a_i a_j)\le3/a^2$, otherwise use $m\ge1$). Hence $k\ll M/A$.

**Elementary completion facts.** Fixing $(a,m,k)$, or $(a,m,h)$, gives divisor-many choices for $b,c$:
$$
(hb-am-1)(hc-am-1)=(am+1)^2+ah>0.
$$
Fixing $(a,b,k)$ also gives divisor-many choices for $(c,m)$:
$$
U+Vc\ \mid\ k U^2+V^2-U>0 .
$$
Indeed $kUc=m(U+Vc)+V+c$; multiply by $V$ and reduce modulo $U+Vc$. The nonzero dividend has polynomial height and each positive divisor determines at most one $c$. Finally $(a,b,h)$ determines $b+c$ up to divisors of $a+h b^2>0$, by reducing $hbc=(am+1)(b+c)+a$ modulo $b+c$. In this last case each $c$ determines $m$. All divisor bounds here cost $O_\epsilon(X^\epsilon)$.

**Regular pairs.** For pairs $(a,b)$ such that $S(a,b,z)$ is not identically zero, there are at most $D$ eligible $c$ values. Each shape contributes at most one first $m$: $ab+bc+ca$ is a unit modulo $abc$. This gives $O_D(AB)$ tuples. Independently the $(a,m,k)$ completion gives $O_\epsilon(X^\epsilon M^2)$, without the surface condition. Therefore the box contribution is bounded, up to $O_{D,\epsilon}(X^\epsilon)$, by
$$
\min(M^2,AB)\le M\sqrt{AB}\le M(ABC)^{1/3}.
$$

**Exceptional pairs.** Choose a nonzero coefficient polynomial $T(a,b)$ of $S(a,b,z)$ in $z$. Each exceptional pair has $T(a,b)=0$. Unless $T(a,b)$ is identically zero in $b$ for that $a$, there are at most $D$ choices of $b$ per $a$. Using the $(a,b,k)$ completion costs $O_{D,\epsilon}(X^\epsilon A(M/A))=O_{D,\epsilon}(X^\epsilon M)$.

At most $D$ exceptional values of $a$ remain, being roots of any nonzero coefficient of $T(a,b)$ as a polynomial in $b$. For each fixed $a$ the three bounds
$$
BC,\qquad AM^2/B,\qquad BM/A
$$
come respectively from counting first-residue shapes, fixing $(m,h)$ and completing, and fixing $(b,k)$ and completing. If $AC\le B^2$, the geometric mean of the first two is $M\sqrt{AC}\le M(ABC)^{1/3}$. If $B^2<AC$, use $B/A\le(ABC)^{1/3}$ and the third bound. This accounts for all exceptional pairs. Summing boxes proves the theorem.

**What this does and does not remove.** In particular, a uniformly bounded-degree surface may change with $X$ or from box to box; the theorem is coefficient-uniform. A subpower-size list of bounded-degree surfaces would also be endpoint-compatible. The exact normalized core itself is a surface *after fixing $m,k$*, which can require polynomially many separate surfaces; this is not such a cover. No literature priority is claimed.

## Independent audit
Two independent mathematical reviewers and the coordinating lane checked the exact divisor completions, box estimates, regular and exceptional projections, fixed-coordinate cases and coefficient uniformity. PASS. This is a uniform proper-surface theorem, not a covering theorem or a global exponent improvement.
