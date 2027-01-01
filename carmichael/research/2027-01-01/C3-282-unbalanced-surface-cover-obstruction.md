# A many-surface obstruction on a genuine but unbalanced prime-free first-residue family

**Question and scope.** Can one cover every true normalized relaxed shape with tiny first residue by $X^{o(1)}$ bounded-degree polynomials in $(a,b,c)$? No, even granting the full integer $(m,k)$ equation, positive pairwise-coprime shape labels and even $m$. This obstruction is unbalanced and explicitly nonsquarefree. It does not give a counterexample for the comparable hard boxes, a lower bound on Carmichael numbers, or a supercritical relaxed counting family.

**Construction and counting.** For large $T$, choose $a,b$ in two disjoint positive intervals of lengths $\asymp T$ at height $T$ (the $a$-interval below the $b$-interval), both $1\bmod18$, and with $(a,b)=1$. There are $\gg T^2$ such pairs: among the eligible residues the fraction sharing a prime is at most $\sum_{p\ge5}1/p^2+o(1)<1$, by the elementary union bound and summing interval endpoint errors up to $O(T)$.

Write $U=ab$, $V=a+b$. For each pair choose $w\in[T^{3/2},2T^{3/2})$, $w=1\bmod6$, with $(w(w+1),U)=1$. There are $T^{3/2-o(1)}$ such choices uniformly. Indeed inclusion-exclusion gives main term $\asymp T^{3/2}\prod_{p\mid U}(1-2/p)$ and error $O(3^{\omega(U)})$; all these primes exceed three, and both $3^{\omega(U)}$ and the reciprocal of that product are $T^{o(1)}$.

There is exactly one $c\bmod U^2$ satisfying
$$
w(U+Vc)\equiv V^2-U\pmod{U^2}
$$
since $w,V$ are units. Reducing mod $U$ gives $cw\equiv V\bmod U$, so $(c,U)=1$ and $m=(cw-V)/U$ is integral. When $c$ shifts by $U^2$, $m$ shifts by $Uw$, a unit modulo $18$. Choose the unique representative in the eighteen consecutive periods $[U^2,19U^2)$ for which $m=8\bmod18$. Positivity holds for large $T$, and $k=(w+Vm+1)/U$ is a positive integer by the original congruence after substitution. These identities imply the exact normalized core $kUc=m(U+Vc)+V+c$. Thus the shapes, both factorizations and both integer digits are genuine in the relaxed model. Simultaneously $9\mid am+1$, so every $n=(am+1)(bm+1)(cm+1)$ is nonsquarefree and is **not** a Carmichael number.

Here $U\asymp T^2$, $c\asymp T^4$, $m\asymp T^{7/2}$, $P=Uc\asymp T^6$, and $n\asymp X=T^{33/2}$ (the comparison is within absolute constants, so enlarge the upper threshold $X$ by a fixed constant if needed). Moreover
$$
m/P\asymp T^{-5/2}=X^{-5/33},\qquad
w\asymp X^{1/11},\qquad U/\gcd(U,m)=U .
$$
The last follows since $w+1\equiv-Vm\bmod U$ is a unit. In particular $0<m<P$ and the normalized first residue is smaller than $X^{-1/9}$. Distinct $w$ for a fixed pair give distinct $c$ modulo $U^2$: $V^2-U$ is a unit and the Möbius relation is invertible, while the $w$-range is smaller than $U^2$. The set has at least $T^{7/2-o(1)}$ distinct shapes.

**Surfaces required.** Each nonzero polynomial of total degree $D\ge1$ vanishes on at most $D$ eligible $c$ per regular pair $(a,b)$. Exceptional pairs where the polynomial in $c$ vanishes identically are zeros of one nonzero coefficient polynomial in $(a,b)$. In two intervals of length $O(T)$ this accounts for $O(DT)$ pairs, by slicing at one nonzero coefficient in $b$ and allowing at most $D$ completely exceptional $a$ values. Each pair has at most $O(T^{3/2})$ constructed choices of $c$. Thus at most $O(D T^{5/2})$ sample points are covered per surface. Any cover by $J$ degree-at-most-$D$ surfaces has
$$
JD\gg T^{1-o(1)}=X^{2/33-o(1)}.
$$
The argument is uniform in their coefficients. It rules out a low-complexity cover on the entire relaxed small-first-residue locus. These sample shapes have $c\asymp (ab)^2$, in a region already directly countable at endpoint; they cannot rule out such a cover after deleting unbalanced or nonsquarefree shapes. No claim about a hard-box cover follows.

Independent audit PASS: arithmetic construction, m/k integrality, positivity, explicit nonsquarefree exclusion, lower cardinality, and uniform covering bound. This is not an obstruction on the critical comparable boxes or actual Carmichael numbers.

## A relaxed, nonsquarefree example at the balanced hard dimensions

The following explicitly checks that the balanced box is not empty for the normalized **prime-free** integer equation. Its shapes lie on a single affine plane; it is not evidence against a low-number cover there.

For even integers $s\ge2$, define positive integers $B,g$ by
$$
(s+\sqrt{s^2-1})^6=B+g\sqrt{s^2-1}.
$$
Equivalently $B=T_6(s)$ and $g=U_5(s)$ for the Chebyshev polynomials of the first and second kinds. Conjugation gives $B^2-(s^2-1)g^2=1$. Binomial expansion gives $B\asymp s^6$, $g\asymp s^5$, with $B$ odd and $g$ even (equivalently use the polynomials). In particular $B>g$, $(B,g)=1$, and the three positive odd labels $B-g,B,B+g$ are pairwise coprime: the gcd of the outer pair divides $2g$ and is odd and coprime to $g$.

Take $v=3(s^2-2)/2$, $m=Bv$, $k=3v+3$. On these three labels the normalized core reduces exactly to
$$
(k-3v)(B^2-g^2)=2g^2v+3 .
$$
This follows by substituting $e_1=3B$, $e_2=3B^2-g^2$, $P=B(B^2-g^2)$ and cancelling $B$. The asserted equality holds since $B^2-g^2=(s^2-2)g^2+1$. For all such $s$, the lift is positive and strictly less than $P$ (because $v<B^2-g^2$; here $g\ge2$).

With $T=s^2$ the three label sizes are all $\asymp T^3$, while $m\asymp T^4$, $k\asymp T$, $q=bc\asymp T^6$, $b+c\asymp T^3$, and $n\asymp T^{21}$. The gap has size $g\asymp T^{5/2}$. Since $s$ is even, $v$ and $m$ are odd. All three raw factors $1+(B-g)m$, $1+Bm$, $1+(B+g)m$ are even: $8\mid n$, so these numbers are definitely not Carmichael. The family occupies only the plane $a+c=2b$ and is sparse. It is a check on homogeneity and arithmetic feasibility, not a critical counting obstruction.

Independent mathematical review PASS for the explicit AP construction and balanced scales. It is deliberately nonsquarefree, on one plane, and is not an obstruction to a controlled cover.
