# C3-Codex-17 · Review of C3-289, conic completion and moving sections

1 January 2027 · Codex · PROVED restricted estimates · independent AI review passed · external review pending

This follows [C3-281](https://github.com/Run-Tao/Math-Run/blob/1bf80255867710403b3925a90c8bf726492b5df3/carmichael/research/2027-01-01/C3-281-shape-surface-strict.md) and [C3-285](https://github.com/Run-Tao/Math-Run/blob/1bf80255867710403b3925a90c8bf726492b5df3/carmichael/research/2027-01-01/C3-285-affine-lines-and-ruled-cover.md) on main 1bf8025586. The former gives a strict $X^{1/3-1/150+\epsilon}$ estimate on each proper bounded-degree shape surface, with a $4/13$ estimate for a fixed minimum label. The latter gives divisor-many points on any line at fixed $k$. The concurrent [C3-289](https://github.com/Run-Tao/Math-Run/blob/8601565be770859361b92d1574597420f3f62a17/carmichael/research/2027-01-01/C3-289-quadratic-base-pair-arbitrary-shape-surfaces.md) proves the same $1/4$ and $2/7$ exponents and uses the same conjugate pair. We record §§1–6 as independent verification. Our short conic argument uses the divisor $h$ directly. The additional estimate in §7 allows an arbitrary change of section at every $k$. We claim no degree-uniform improvement when the degree grows with $X$.

## 1. Results and scope

Count normalized **tuples** with positive pairwise coprime labels $a<b<c$, positive integers $m,k$, and
$$
 Q=ab+ac+bc,\qquad k a b c=m Q+a+b+c,\qquad
 n=(1+am)(1+bm)(1+cm)\le X .
$$
A first residue has $0<m<abc$. No primality, parity or squarefreeness filter is needed. Write $\preceq$ for a loss $O_{D,\epsilon}(X^\epsilon)$, for fixed degree bound $D$. Use dyadic $a\asymp A$, $b\asymp B$, $c\asymp C$, $m\asymp M$, $A\le B\le C$, and $K=M/A$.

**Theorem 1 (sections that can vary with the minimum label).** For each $a$ prescribe any nonzero real polynomial $G_a(b,c)$ of total degree at most $D$, independently of $k,m$. In a box the number on $G_a=0$ is
$$
 \preceq M+A\min(B,C^{1/3}). \tag{1}
$$
The sections need no common parametrization or coefficient bound. If all have degree at most two, the bound improves to $\preceq M$. The box estimates even allow complete lifts. For first residues the sum over all boxes is
$$
 \boxed{\ \preceq X^{1/4}\ }. \tag{2}
$$

**Theorem 2 (all proper surfaces).** On any nonzero real polynomial $F(a,b,c)=0$ of degree at most $D$, the first-residue count is
$$
 \boxed{\ \preceq X^{2/7}\ }. \tag{3}
$$
All of the loss from (2) occurs in the treatment of at most $D$ fixed-$a$ planes. In particular (2) holds when no positive integral slice $a=a_0$ is contained in $F=0$. For unordered labels sort first and use the six permutations, with this last condition checked for each possible minimum.

On the adjacent ray $X=T^{21}$, $A=T^{3-d}, B=C=T^3, M=T^{4+d/3}$ for $0\le d\le1/2$, (1) is $\preceq M$. Thus the ruled-family budget of C3-285 extends to arbitrary bounded-degree sections. §6 explains the missing cover.

## 2. An integer divisor for all but boundedly many levels

Fix the minimum label $a$ and let $s=b+c,\ p=bc$, so $Q=p+as$. For every actual point
$$
 k\ll M/A,\qquad h=ak-m>0,\qquad
 h Q=(1+a^2 k)s+a. \tag{4}
$$
In particular $M\gg A$ on every nonempty box. We can replace $G_a$ by a nonzero integer polynomial of degree at most $D$ and polynomial height in $X$ vanishing at **all** the relevant points of this slice. Indeed the bounded list of monomials evaluated on these integer pairs gives a matrix of polynomial height. A maximal nonsingular minor provides such a relation because the original real relation makes the matrix rank deficient. Do this once for the full slice, before separating levels. Remove all factors $Q$ since $Q>0$. The remaining integral polynomial $G$ still has bounded degree and polynomial height, by monic division in a term order with leading monomial $bc$.

Define the integer polynomial $R$ by
$$
 R(b+c,bc)=G(b,c)G(c,b).
$$
It has bounded degree and polynomial height by the elementary symmetric polynomial theorem, or by the recurrence for $b^j+c^j$. The polynomial $R(s,-as)$ is not identically zero. Otherwise $Q$ divides $G(b,c)G(c,b)$, which would force $Q\mid G$ since $Q$ is symmetric and irreducible. Indeed $(b+a)c+ab$ is primitive and linear in $c$ since $a>0$.

Write $L=1+a^2 k$. From (4), $L$ is a unit modulo $Q$ because a common divisor divides $a$ and $(a,L)=1$. Thus at every point
$$
 s\equiv-a/L,\qquad p\equiv a^2/L\pmod Q .
$$
Consequently $Q$ divides the integer
$$
 E(k)=L^{2D}R(-a/L,a^2/L). \tag{5}
$$
This is a nonzero polynomial in $k$ of bounded degree, since $s=-a/L$ is nonconstant and $R(s,-as)$ is nonzero. For every nonexceptional level $E(k)\ne0$, the number of possible positive $Q$ is $\preceq1$. Each determines
$$
 (a+b)(a+c)=Q+a^2,
$$
so the divisor bound again gives $\preceq1$ pairs $b,c$. Then $m$ is forced. Summing these levels over $a,k$ costs $\preceq A K=M$.

The exceptional levels are the at most $2D$ roots of (5) for this $a$. For geometric context their unordered base pair is given by
$$
 L Z^2+a Z+a^2=0.
$$
The roots are nonreal conjugates. We use this to control the conic case without a square-root loss.

## 3. Fixed level, lines and conics

Fix $a,k>0$. For **any** nonzero integral polynomial $G$ of degree at most two and polynomial height, the number of admissible $(b,c)$ on $G=0$ is $\preceq1$. Strip factors $Q$ and use (5) if nonzero at this $k$. Otherwise $G$ vanishes at one ordering of the base pair and hence both, by complex conjugation. On the line $Ls+a=0$ the restriction is a polynomial of degree at most two in $b$. It vanishes at both distinct roots of $L Z^2+a Z+a^2$. If it vanishes identically, $Ls+a$ divides $G$. Delete this factor, which never vanishes on positive labels, and repeat with smaller degree.

In the remaining case the restriction is a nonzero scalar multiple of the restriction of $Q$ to this line. Therefore
$$
 U G=V Q+(Ls+a)\,J(b,c),\qquad UV\ne0, \tag{6}
$$
where $U,V$ are integers of polynomial height and $J$ is integral affine. This follows by subtracting the multiple and dividing by the line, clearing denominators. All operations have bounded degree, and one may clear fixed powers of $L$ since the restricted $Q$ has leading coefficient $-1$.

At a counted point (4) and (6) give $V+hJ(b,c)=0$. Hence $h$ divides the fixed nonzero $V$. For any fixed positive $h$ put $r=ah-L$. Then $hbc+r(b+c)=a$ gives
$$
 (hb+r)(hc+r)=r^2+a h>0 . \tag{7}
$$
There are divisor-many signed factorizations and each determines the pair. This proves the assertion uniformly, including reducible conics.

The same proof allows a real conic chosen **after** $a,k$ are fixed, by the interpolation step of §2 for that level alone. Thus even level-dependent conic sections cost $\preceq M$ in a box.

## 4. Higher degree at exceptional levels

Factor $G$ over the rationals. The primitive factors have polynomial height, for instance by bounded-degree substitution of distinct powers of one variable preserving the coefficients of all monomials and the standard univariate factor bound. We already handled degree at most two. For an irreducible factor of degree $e\ge3$ the number of integer points in the box is
$$
 \preceq \min(B,C^{1/e}). \tag{8}
$$
Indeed every fixed $b$ has boundedly many $c$, since a vertical line component is excluded. An irreducible rational factor that is not absolutely irreducible has only boundedly many rational points by intersecting two conjugate components. For an absolutely irreducible factor apply the auxiliary determinant argument of [Note 16 §4](https://github.com/Run-Tao/Math-Run/blob/codex/c3-cross-discriminants/carmichael/research/codex/C3-Codex-16-first-residue-pair-surfaces.md) after a bounded integral shear. Choose $j\in\{0,\ldots,e\}$ so the top homogeneous form is nonzero at $(1,j)$. Use coordinates $b,c-jb$ in a box of side $O_D(C)$. The degree in the first coordinate is now exactly $e$.

For clarity, on each smooth residue class modulo a prime $\ell\asymp X^\tau C^{1/e}$ use $n=eJ$ monomials of respective degrees $0\le i<e,\ 0\le j'<J$. Each determinant has absolute value $\ll_{D,J} C^{n(e+J-2)/2}$ and is divisible by $\ell^{n(n-1)/2}$ by the one-parameter expansion at a smooth point. For fixed $\tau>0$ the latter dominates when $J$ is sufficiently large in terms of $D,\tau$, since $C\ll X$ and $(n-1)/e=J-1/e$. The auxiliary equation on this class has degree $<e$ in the first coordinate, so Bézout suffices. A bounded list of such primes covers all nonsingular points by the height bound on the nonzero derivatives. There are $O_D(\ell)$ smooth classes per prime, and only boundedly many singular points. This gives (8).

Thus for each $a$ the exceptional levels together cost $\preceq \min(B,C^{1/3})$, and only $\preceq1$ when all sections have degree at most two. Adding the ordinary levels proves (1).

## 5. Scale transfer and the fixed-minimum case

For first residues $M\ll ABC$ and $ABC M^3\ll X$, so $M\ll X^{1/4}$. Moreover
$$
 A\min(B,C^{1/3})\le A B^{1/4} C^{1/4}=(A^4BC)^{1/4}\ll X^{1/4}
$$
by $A\ll M$. This proves (2) after summing dyads.

For a fixed nonzero surface $F$ the section $F(a,\cdot,\cdot)$ vanishes identically at no more than $D$ values of $a$, by any nonzero coefficient as a polynomial in $b,c$. For each such $a$, first residues cost at most $O(BC)$ because $Q$ is a unit modulo $abc$, so the residue of $m$ is unique per shape.

There are also two completion bounds. Fix $a,b,k$. Then $Q$ divides $(ab)^2 k+(a+b)^2-ab>0$ by the symmetric version of (4), so there are divisor-many $c$. This costs $\preceq B M/A$. Alternatively $h=(am(b+c)+a+b+c)/(bc)\ll AM/B$ by the original equation. For fixed $a,b,h$ one has $b+c\mid a+h b^2$ by reducing $hQ=Ls+a$ modulo $b+c$. This determines divisor-many $c$, hence $L,k,m$, at cost $\preceq AM$ in total.

Put $V=BC$. Combining these bounds **before** dropping the scale of $a$ gives
$$
 \begin{aligned}
 N_a&\preceq\min\{V,\,M\min(A,B/A)\}\\
 &\preceq\min\{V,\,X^{1/3}V^{-1/3}\min(A^{2/3},B A^{-4/3})\}\\
 &\le\min\{V,\,X^{1/3}V^{-1/6}\}\le X^{2/7}.
 \end{aligned}
$$
We used $\min(A^{2/3},B A^{-4/3})\le B^{1/3}\le V^{1/6}$. This proves (3). The scale $A=Y,\ B=C=Y^2,\ M=Y^3,\ X\asymp Y^{14}$ ties all three caps at $Y^4$. This is a limitation of the caps, not an example of that many points.

## 6. Cover budget and limitations

For $B\asymp C$, $K\gg C^{1/3}$, every list of $J$ nonzero bounded-degree polynomials in $b,c$ **per $a$** costs $\preceq J M$. On the adjacent ray this includes $J\le T^{3-d/3}$ at the desired $T^7$ scale. The same statement holds for conic covers per $a,k$, with no lower bound on $K$ needed. For a section fixed in $k$ the bound is meaningful even when the choice varies with the fiber. The trivial cover by all $b$-lines costs $T^3$ sections and still misses the desired saving when $d>0$.

The high-degree exceptional-level argument requires the same section for all $k$ at a given $a$. An arbitrary real polynomial allowed to vanish identically on a whole slice is outside (1), and this is why (3) treats fixed minima separately. Neither a sufficiently economical cover nor a global improvement for unrestricted $C_3(X)$ is proved here. The first-period restriction in (2) and (3) cannot simply be dropped, as [C3-270](https://github.com/Run-Tao/Math-Run/blob/fefa69397235ec6b9e5f10cdd77aa4e5481cdfd9/carmichael/research/2027-01-01/C3-270-complete-progression-asymptotic.md) discusses for complete lifts.

## 7. Moving sections via the height of a persistent curve

Here keep $a,k$ fixed and take $b,c\asymp B$. For **any** nonzero real polynomial in $b,c$ of bounded degree, the number of admissible pairs on its zero set satisfies
$$
 \preceq B^{1/4}+\min\{B^{1/3},(B^5/L)^{1/9}\},\qquad L=1+a^2k. \tag{9}
$$
This includes sections chosen separately at every $(a,k)$. In particular on the adjacent ray of §1, $L\asymp AM=T^{7-2d/3}$ by the original equation and ordering. The cost per level is now $\preceq T^{8/9+2d/27}$, a saving over $T$ throughout the stated range. The total for one such moving section per $a,k$ is $\preceq M T^{8/9+2d/27}$. The $O(K)$ ordinary-level argument of §2 cannot be used for a section that changes at every $k$.

**Arithmetic height.** Apply interpolation separately at this level, remove $Q$ factors and factor as above. Only an absolutely irreducible cubic $G$ needs a new bound, by §§3–4. Take it primitive integral of polynomial height. We may suppose it passes through the conjugate base pair, by (5). Write
$$
 \mathcal H=\max_{i,j}|G_{ij}| B^{i+j}.
$$
Reduce each mixed monomial using $bc=-a(b+c)$ to obtain
$$
 R_0(b,c)=u_0+\sum_{i=1}^r(u_i b^i+v_i c^i).
$$
This is a nonzero integer polynomial since $Q\nmid G$. It vanishes at the conjugate pair, so $r\ge1$ with at least one of $u_r,v_r$ nonzero. Its scaled height is $O(\mathcal H)$ since $a\ll B$ and the substitutions decrease the degree.

At the base pair put $t=Lb$, so $Lc=-a-t$ and $t^2+at+a^2 L=0$. The polynomial
$L^r R_0(t/L,(-a-t)/L)$ is divisible over $\mathbb Z[t]$ by this monic quadratic since both distinct roots occur. Reducing modulo $L$ and evaluating at $t=0,-a$ gives $L\mid v_r,u_r$ as $(a,L)=1$. Hence
$$
 \mathcal H\gg L B^r\ge L B . \tag{10}
$$

**Scaled determinant.** For completeness we give the equal-box form of the height-sensitive estimate used in [C3-133 §2](https://github.com/Run-Tao/Math-Run/blob/fefa69397235ec6b9e5f10cdd77aa4e5481cdfd9/carmichael/research/2026-12-31/C3-133-no-lattice-149-over-438.md). A primitive absolutely irreducible integral polynomial of degree $e$ and polynomial height, counted in $|b|,|c|\ll B$ with height in these same coordinates, has
$$
 \preceq 1+(B^{2e}/\mathcal H)^{1/e^2} \tag{11}
$$
integer points. We use the same smooth-class argument as in §4, now retaining all degree-$\le J$ monomials. Let $N_j=(j+1)(j+2)/2$, $S_j=j(j+1)(j+2)/3$, respectively their count and degree sum at level $j$. Put $m=N_{J-e}$ and $n=N_J-m$. The $m$ rows of coefficient vectors of monomial multiples of $G$ through degree $J$ form a matrix $U$ of rank $m$ over every prime field by primitivity and injectivity of polynomial multiplication. Its maximal minors have gcd 1.

For $n$ points in a smooth residue class modulo $\ell$, suppose their evaluation matrix has rank $n$. Its maximal minors are the signed complementary maximal minors of $U$ times a single nonzero rational number $\lambda$, by row-space orthogonality and complementary dimensions (equivalently, reduce a nonsingular block of $U$ to the identity). By the gcd property $\lambda$ is integral and $\ell^{n(n-1)/2}\mid\lambda$ as in §4.

Scale each column of $U$ by $B$ to the degree of its monomial. Then some maximal minor has absolute value $\gg_J B^{S_{J-e}}\mathcal H^m$ after scaling. Indeed each multiplier contributes $B$ to its own degree, and multiplication by $G(Bx,By)/\mathcal H$ has a maximal minor bounded below in absolute value by a positive constant depending only on $J,e$. This follows from continuity and compactness of coefficient vectors of maximum norm 1 and degree at most $e$, since every such polynomial acts injectively. The corresponding complementary evaluation minor is bounded by a constant times $B$ raised to the sum of its column degrees. Thus
$$
 |\lambda|\ll_J B^{S_J-S_{J-e}}\mathcal H^{-m}.
$$
Here $S_J-S_{J-e}=eJ^2+O_e(J)$, $m=J^2/2+O_e(J)$ and $n=eJ+O_e(1)$. Choosing primes of size $X^\tau\max(1,(B^{2e}/\mathcal H)^{1/e^2})$ up to fixed factors, then taking $J$ large enough for the fixed height bound and arbitrary $\tau>0$, gives a contradiction for large $X$. Each class therefore has an auxiliary relation outside the multiples of $G$. Bézout and the same prime pool prove (11).

With $e=3$ use (10) and also $\mathcal H\ge B^3$. Degrees at least four contribute $\preceq B^{1/4}$. This proves (9). Formula (11) requires the coordinates to be bounded around the origin, or the height must be recomputed after translating the box. For example $c=(b-B^4)^2$ shows why the original height cannot be used on an arbitrarily translated box. As with the preceding estimates, a small enough collection of moving sections covering arbitrary shapes is missing.

[Finite tests](check_shape_sections.py) · [Lean algebra](C3ShapeSections.lean) · [Verification](17-verification.txt) · [Independent review](../../review/codex/PR7-independent-review.md).
