# Codex 37 · Removing concentrated progressions in the genuine triple moment

2 January 2027. Reduction using the same analytic determinant inputs as [Note 31](https://github.com/Run-Tao/Math-Run/blob/914e14fee30915f6fc8fda9dddc78cf577e356aa/carmichael/research/codex/C3-Codex-31-near-triple-transfer.md). The computation tests the finite inequalities only. Write $X=Z^{99}$ and use $\log Z$ units, with $\preceq$ allowing $Z^\epsilon$ for every $\epsilon>0$.

## 1. Residual estimate

Use [Note 26](https://github.com/Run-Tao/Math-Run/blob/44010337bf3b9ddeb041867914746d82f9b17d6b/carmichael/research/codex/C3-Codex-26-low-gcd-transfer.md), including its prior box reductions. In a surviving box let $a,b,c,m$ have scales $Z^\alpha,Z^\beta,Z^\gamma,Z^\mu$, and $q=bc$, $s=b+c$, $Q_{\rm phys}=BC=Z^{B_0}$, $B_0=\beta+\gamma$. Use genuine neighbours with all actual masks satisfying
$$
      k a q=m(q+a s)+a+s,\qquad (a,q)=(b,c)=1 .
$$
Set $K=\mu-\alpha$, $G$ as in Note 26. Recall the individual deletion $(a,s)\ge Z^{99/39}$. For collinearity use the points $(ak-m,am+1)$ of Note 31.

**Whole-domain reduction.** It suffices to prove
$$
 L_{\rm red}\preceq Z^{99-2B_0},                                      \tag{1}
$$
where $L_{\rm red}$ counts ordered distinct noncollinear triples in a common $(b,c)$ fibre with the individual mask $(a_i,s)<Z^{99/39}$ and
$$
              (a_i,a_j)<\min(G,Z^{108/25})\qquad(i\ne j).
$$
When $G\ge Z^{108/25}$ one can also insist on
$$
 \frac{|a_i-a_j|}{(|a_i-a_j|,s a_i)}>Z^{\alpha-108/25}
                     \quad(i\ne j).                               \tag{2}
$$
The denominator is a gcd. This restriction is used in both orientations. The uniform cutoff in Note 26 was $Z^5$.

**Cap refinement.** At $(13,15,17,18)$ replace $108/25$ in the cutoff and (2) by $47/25$, so the right side of (2) is $Z^{278/25}$. One can additionally require $(a_i,s)< Z^{47/25}$. In particular the remaining estimate has scale $Z^{35}$ and excludes near pairs even when their actual distance greatly exceeds the Note 31 cutoff. This conclusion with the exponent $\alpha-47/25$ in (2) persists in a neighbourhood on the surviving domain. At the precise cap the single mass bound $BM$ already suffices for the counting problem. Neither (1) nor a new global counting exponent is inferred here.

## 2. A bound uniform in the progression through a given label

Fix $b,c$. Through an actual label $a_0$ take a progression
$$
 a=a_0+d x,\quad |x|\ll Z^u,\quad d\ge1,\quad
 (d,q(q+s a_0))=1,\qquad d Z^u\ll Z^\alpha .
$$
Put $D=q^2,E=s^2-q$, $Q_0=q+s a_0$, $L=sd$, $Q=Q_0+Lx$, $R=(qm+s)/a$. The full equation gives integral coordinates satisfying
$$
                 QR=D k+E,\qquad D_0=2B_0,\qquad J=B_0+K .
$$
Here $D\asymp Z^{D_0}$, $Q,Q_0\asymp Z^{B_0}$, $|R|\ll Z^J$, $(L,D)=(Q_0,L)=(E,D)=(Q,D)=1$ and $L Z^u\ll Z^{B_0}$. For a class of multiples $a=dx$ we can also use $a_0=0$, $Q_0=q$, $(d,q)=1$. The scale condition guarantees bounded coefficients in the scaled substitution of [Note 28](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-28-integral-curve-quotient.md). Its coefficient of $R$ at $x=0$ stays bounded away from zero.

Use the transposed surface and refinement of [C3-487](https://github.com/Run-Tao/Math-Run/blob/08714a4ec4a2ef1066f67656501a6cec4f091403/carmichael/research/2027-01-02/C3-487-transposed-fixed-row-integral-quotient-fibre.md) with $\theta=4/5$. In the arithmetic groups $x$ is integral and $L$ remains a unit at primes of $D$. The basepoint is $(-Q_0/L,-E/D)$ in lowest terms. Fixed-$k$ and fixed-$x$ counts are unchanged by restriction. For a polynomial graph the leading coefficient of the numerator is divisible by $L$, which only strengthens the stride bound. A nonconstant denominator still has a nonzero resultant. For $u$ within $\epsilon$ of zero one can count $x$ directly.

The integral quotient of Note 28 with $p=2$ yields the following exponents for an individual block. Write $G_0$ for a primitive persistent factor, $i,j$ for its partial degrees, $r$ for its multiplicity at the basepoint, $\ell=i-r$, $f$ for its specialized $k$-degree at $x=-Q_0/L$. Put
$$
 S(u)=\max(0,(133u+110J-85D_0)/218),
\quad
 P(H)=\frac{(3\ell+4j)u+(\ell+j)J-\ell D_0
                -3[H+(j-r)B_0-jK]}{(\ell+2j)^2}.              \tag{3}
$$
The block cost is $S+\max(S,0,K-\gamma,\max(u,K)/80,\max P(H))$. The tail uses the ordinary fixed-degree cap for total degree at least 80. Test $1\le i<80,2\le j<80,1\le r\le\min(i,j), r\le f\le j$. Valid individual lower bounds for the scaled height are
$$
          iu,\qquad jK+\mathbf1_{f<j}B_0,\qquad
          fK+r D_0-i(B_0-u).                                  \tag{4}
$$
Indeed the first follows by integrality, the second uses the factor $Q$ of the top column when $f<j$. For the third let $P_f=[k^f]G_0$, $n=\deg P_f$. Its specialized value multiplied by $L^n$ is nonzero and divisible by $D^r$. Clearing the denominator costs at most $Z^{n(B_0-u)}$ because $|Q_0|\ll Z^{B_0}$ and $L\ll Z^{B_0-u}$. This uses no equal-degree improvement.

The fourth, averaged, height is independent of $a_0,d$:
$$
                      H_s=iu+r\gamma-j(\gamma-K)/2.             \tag{5}
$$
Assume $0<K<\gamma$ and $\gamma+K<4\beta$ with strict margins. Indeed at primes of $s$, $Q$ is primitive and $-E/D\equiv 1/q\bmod s$. For $T(k)=[x^i]G_0$ the leading-column proof in [Note 30](https://github.com/Run-Tao/Math-Run/blob/914e14fee30915f6fc8fda9dddc78cf577e356aa/carmichael/research/codex/C3-Codex-30-lattice-height-transfer.md) gives $s^{r-h}\mid T^{[h]}(-E/D)$ locally for $h<r$ because $s\mid L$. Use only the lattice $q w\equiv t\bmod s$ of the physical pair, with norm $\max(|w|,Z^K|t|)$. With shortest length $\asymp Z^{(\gamma+K)/2-\Delta}$ there are $\preceq Z^{B_0-2\Delta}$ such pairs. In fact for fixed $b,w,t$ recover $s$ by divisors from $s\mid b^2 w+t$, nonzero by the strict margin in the case of nonzero coordinates. Zero coordinates are handled as in Note 30. A reduced basis gives $H\ge H_s-j\Delta-o(1)$ simultaneously for all these progressions and all factors. The loss in (3) is at most $3j\Delta/(\ell+2j)^2\le\Delta/j$. This is covered when summing over physical pairs, **even for the largest block chosen anywhere in each fibre**. We do not sum over all shifts or steps.

In (3), for every one of (4) and (5) the slope of the numerator in $u$ is at least $4j-3r>0$. All costs after substitution are nondecreasing. For a proposed width $u_0$ always use the actual width
$$
                   u=\min(u_0,\alpha-\log_Z d)
$$
in the determinant. A bounded interval costs $O(1)$. Padding the interval for a very large step before estimating the scaled substitution could violate its hypotheses.

## 3. Exact width checks and the triple transfer

Take $h=108/25$ and $u_0=\alpha-h$. On the part of Note 26 where $G\ge Z^h$ use the following closed enlargement:
$$
 0\le\alpha\le\beta\le\gamma,\quad \mu\ge0,\quad
 \alpha+\beta+\gamma+3\mu\le99,\quad \beta+\mu\ge33,\quad
 \alpha-\beta+2\mu\ge33,\quad \alpha-3\beta+4\gamma+9\mu\ge198,
$$
$$
 2\alpha+\beta+\gamma+\mu\ge66+2h,\quad
 6\alpha+2\mu\ge99+3h\quad\text{or}\quad
 3\alpha+\beta+\gamma+2\mu\ge99+2h .
$$
The first inequality on the second line is mandatory, the choice applies only to the last two. These are exactly the tests from $G_2$ and the two branches of $G_3$.

The [rational program](check_progression_triples.py) enumerates all faces of codimension four by solving sets of four active rows. The branches have 8 and 5 vertices with 11 distinct in their union. It verifies the strict hypotheses of §2, $0<u_0<\alpha$, and $33-B_0>S(u_0)+\max(S(u_0),K-\gamma,\max(u_0,K)/80,P)$ for each type. For $f<j$ weaken $f$ to $r$ in (4). For each of the resulting 331,721 types choose one bound from (4) or (5) that works at every vertex. This proves the inequalities everywhere by convexity. Minimum slack for the curves is $213/49000$, attained on the specialization bound at $(9,5,5,5)$ in this check. Tail slack is $109/10000$. A separate check at the cap with $h=47/25$ gives $u_0=278/25$, $S=1362/2725$, block exponent $2724/2725$, curve slack $929/13625$. All inequalities have strict margins and continue locally. The cap has $G=Z^5$.

Let $U_{bc}$ be the largest actual progression population of §2 for this width rule, including the zero-origin classes. The estimate just proved, the common lattice stratification and logarithmic losses imply
$$
                      \sum_{b,c} U_{bc}\preceq Z^{33}.
$$
At the cap one can also delete $(a,s)\ge Z^h$ by taking the divisor $d=(a,s)$ of $s$ and using at most divisor-many zero-origin classes in each fibre.

Now fix a surviving $a_i$. For a failure of (2) take $d=(|a_i-a_j|,s a_i)$. There are divisor-many choices and $(s a_i,q(q+s a_i))=1$. The neighbour $a_j$ belongs to the corresponding progression through $a_i$ with $|x|\le Z^{u_0}$, also $|x|< Z^\alpha/d$ by the dyadic interval. A pair with $(a_i,a_j)\ge Z^h$ automatically fails (2). Thus each fibre of size $n$ has $\preceq n U_{bc}$ bad ordered pairs. On fibres with a fixed positive fraction of bad pairs this bounds $n$ by $\preceq U_{bc}$, already paid. No unweighted sum over all possible initial labels is required.

If $G<Z^{108/25}$ outside the cap refinement, simply delete heavy pair-gcd fibres by Note 26 and require only its pair cutoff. In either case take the bad-pair fraction threshold $1/20$. Collinear triples cost $\preceq n^2$ per fibre by the line divisor argument of Note 31. Fibres with subpower $n$ at the corresponding divisor threshold cost $\preceq Q_{\rm phys}$, which fits since $B_0\le33$. Otherwise a positive proportion of ordered triples remain, by the union bound on the three pairs (or the six orientations) and collinearity. Hölder yields
$$
   N\preceq Z^{33}+Q_{\rm phys}^{2/3}L_{\rm red}^{1/3}.
$$
This proves the stated reduction. It controls the cost of discarded fibres in the single count. It does not bound the aggregate of all triples containing just one discarded pair, and needs the full graph, unavailable in the weak C3-543 projection.
