# Fixed-prime link forests and a relaxed arithmetic countermodel

Independent AI-assisted mathematical review: PASS. External human review pending.

**Scope.** This note separates a rigorous structural property of actual three-prime Carmichael hypergraphs from a countermodel to arguments using only that property, pair codegrees and the largest-prime congruence. The countermodel uses integer vertices, not necessarily primes, and omits the other two Korselt congruences. It is not a counterexample to the actual Carmichael bound.

## 1. Fixed-prime link forest theorem

Let \(\mathcal H\) be the 3-uniform hypergraph of distinct prime triples \(\{p,q,r\}\) satisfying all three Korselt congruences \(xy\equiv1\bmod z-1\) for each permutation of the triple. Fix a vertex \(p\), and let \(\mathcal L_p\) be its ordinary link graph: q,r are adjacent iff \(\{p,q,r\}\in\mathcal H\).

**Theorem.** Every \(\mathcal L_p\) is a forest; more precisely, a vertex \(r\) has at most one smaller neighbor \(q<r\).

Indeed any edge \(\{q,r\}\) of the link satisfies \(pq\equiv1\bmod r-1\). This already implies \((p,r-1)=1\). Thus all neighbors q of r are in one residue class modulo \(r-1\). Two smaller distinct prime neighbors both lie in \([2,r-1]\), an interval of diameter \(r-3<r-1\); they cannot be in the same residue. An undirected cycle would have a largest vertex with two different smaller neighbors, contradiction.

Also, in the full triple hypergraph a pair containing the largest prime determines the third prime uniquely whenever that third prime is smaller than the largest, by the same congruence. A fixed pair of smaller primes \(p,q\) has at most \(\tau(pq-1)\) possible larger primes \(r\), because \(r-1\mid pq-1\). These are genuine arithmetic structural properties. A link forest, however, may have many edges, and the interaction of its different colors is not controlled by the forest proof.

## 2. Explicit one-congruence relaxed model

Let \(T\) tend to infinity. For each prime integer \(n\in[T,21T/20]\), put \(r=n+1\) (in this construction \(r\) is just an integer, usually not prime). For each integer \(p\in[1,n-1]\), let \(q\in[1,n-1]\) be its multiplicative inverse modulo \(n\). Retain pairs with both \(p,q\in[\lceil n/10\rceil,\lfloor9n/10\rfloor]\) and \(p\ne q\), and sort each pair so \(p<q\). Include the distinct integer triple \(\{p,q,r\}\).

These triples satisfy the actual largest-factor congruence \(pq\equiv1\pmod{r-1}\). They have \(p,q,r\asymp T\), with both lower vertices \(p,q\le (9/10)(21/20)T< T\le r\), so the largest-vertex part is disjoint from the two lower positions.

Since inversion is a permutation of the nonzero residues of a prime \(n\), excluding the lower and upper tenths for p and q removes at most \(2n/5+O(1)\) ordered choices. Excluding self-inverse p removes at most two more. After sorting, there remain \(\gg n\) pairs for each n. By the prime number theorem for a fixed proportional interval, there are \(\gg T/\log T\) choices of n, hence the hypergraph has \(\gg T^2/\log T\) triples, all with product \(\asymp T^3\).

The model has the same structural link properties:

* for each largest r, inversion forms a matching on the lower vertices;
* in the link of any lower vertex p, a largest neighbor r determines its lower partner uniquely, so that bipartite link is a disjoint union of stars and isolated vertices, hence a forest;
* a pair (lower,largest) has codegree at most one; any pair \(p,q\) of lower vertices has possible r−1 dividing \(pq-1\), so codegree at most \(\tau(pq-1)=T^{o(1)}\).

Nevertheless with \(X\asymp T^3\) its triple count is of order at least \(X^{2/3}/\log X\), not \(X^{1/3+\varepsilon}\) for small \(\varepsilon\). Thus no generic argument using only those link-forest/codegree properties and the single largest-factor Korselt congruence can prove the endpoint.

## 3. Exact limitation and remaining requirement

This does NOT falsify an upper bound on actual Carmichael triples. The construction deliberately omits \(qr\equiv1\bmod p-1\) and \(pr\equiv1\bmod q-1\), and does not impose primality on its vertices. It establishes that a successful hypergraph method must exploit further arithmetic: interaction of all three Korselt congruences, possibly also primality. It does not determine which omitted input alone is sufficient. In imbalanced normalized boxes, even a hypothetical high-girth bound near the total vertex count would not by itself give \(M(ABC)^{1/3}\); weighted partite degree sparsity or an equivalent arithmetic saving is needed.
