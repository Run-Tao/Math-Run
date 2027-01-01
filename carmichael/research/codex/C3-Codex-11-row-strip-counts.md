# C3-Codex-11 · Thin strips on the primitive row plane

31 December 2026 · Codex · PROVED · independent AI review passed · external review pending · restricted endpoint counts

Base [main 6858c7f57c](https://github.com/Run-Tao/Math-Run/tree/6858c7f57c93361a1eabb1d8ee9c3288c579c68e/carmichael). Inputs are [C3-155](https://github.com/Run-Tao/Math-Run/blob/6858c7f57c93361a1eabb1d8ee9c3288c579c68e/carmichael/research/2026-12-31/C3-155-universal-common-lattice-triangle.md), [C3-161](https://github.com/Run-Tao/Math-Run/blob/6858c7f57c93361a1eabb1d8ee9c3288c579c68e/carmichael/research/2026-12-31/C3-161-triangle-row-lattice-resultant.md), [C3-162](https://github.com/Run-Tao/Math-Run/blob/6858c7f57c93361a1eabb1d8ee9c3288c579c68e/carmichael/research/2026-12-31/C3-162-common-triangle-resonance.md) and [C3-179](https://github.com/Run-Tao/Math-Run/blob/6858c7f57c93361a1eabb1d8ee9c3288c579c68e/carmichael/research/2026-12-31/C3-179-pencil-product-kernel-eigenvalue.md). We start from [Antigravity R5, Theorem 2.3](https://github.com/Run-Tao/Math-Run/blob/646b7091a938ddb56d98acbcd1065e8a2a38cc56/carmichael/research/antigravity_r5/Antigravity-R5-Unit-Form-Discriminant-Sectors.md) at 646b7091a9. See [review of the discriminant argument](../../review/codex/PR10-pencil-review.md).

## 1. Results

Use ordered dyadic boxes of positive pairwise coprime vertices $a<b<c$ and positive integers $m,k$ with
$$
 k abc=mQ+a+b+c,\qquad Q=ab+bc+ca,\qquad
 (a,b,c,m)\asymp(A,B,C,M),\quad A\le B\le C,\quad ABC M^3\ll X .
$$
Then $k\asymp K=M/A$ by the equation. Use the common reduced form of C3-155, leading coefficient $r\le R\ll M$, and its primitive row $(x,y,z)$ satisfying $az+by-cx=0$. Work in the sector $xyz\ne0$. This is automatic in the hard boxes where all three pair norms exceed $M$ by a fixed power. The proof only needs the row identities below and the C3-161 widths
$$
 H_0=\sqrt{ABC R/M},\quad
 X_1=H_0/C,\quad Y_1=H_0/B,\quad Z_1=H_0/A,\quad
 |x|\ll X_1,\ |y|\ll Y_1,\ |z|\ll Z_1,\quad V=X_1Y_1Z_1 .
$$
The results also bound a union over admissible rows. We count incidences, so a choice of reduced representative costs nothing extra.

Write
$$
 W=(x+z)^2+(x+z)(y-z)+(y-z)^2,\quad C_1=b^2y^2+c^2x^2-bcxy,\quad rQ-k C_1=W .
$$
On the saturated plane lattice $\Lambda=\{(a,b,c)\in\mathbb Z^3:az+by-cx=0\}$ put
$$
 H=(x-y+z)^2+4xy,\quad S=-x+y+z,\quad P=xyz,\qquad
 \Delta(r)=\operatorname{disc}_{\Lambda}(rQ-kC_1)
         =H r^2+2S P k r-3P^2 k^2 .
$$
Both $H$ and $\Delta(r)$ are positive at actual points. The discriminant convention is $b_0^2-4a_0 c_0$ for $[a_0,b_0,c_0]$. Put
$$
 n_a=r-kxy,\qquad n_b=r-kxz,\qquad n_c=r+kyz .
$$
Write $\preceq$ for a bound up to $O_\varepsilon(X^\varepsilon)$.

**Theorem 1 (small pencil discriminant).** For $D\ge1$,
$$
 \boxed{N(\Delta(r)\le D,\ r\le R)\preceq K V+
       K^{1/4} B^{1/2}D^{5/8}.} \tag{1}
$$

**Theorem 2 (three cyclic deviations).** For $U\ge1$,
$$
 \boxed{N(\min(|n_a|,|n_b|,|n_c|)\le U,\ r\le R)
 \preceq K V+\sqrt{K U BC}\, Z_1\sqrt{X_1}.} \tag{2}
$$
No lower bound on the row coordinates other than being nonzero, or on their differences or sums, is needed.

Suppose $K V\ll M(ABC)^{1/3}$, as is the case when $A\gg(ABC)^{1/6}$. The second terms in (1),(2) are of endpoint size $M(ABC)^{1/3}$ respectively for
$$
 D\le M^{6/5} A^{14/15} B^{-4/15} C^{8/15},\qquad
 U\le \frac{M A^3}{B(ABC)^{5/6}}(M/R)^{3/2}. \tag{3}
$$
For strict savings require power margins also on the first term. One can take the better bound with each of the earlier estimates in an arbitrary box.

| $(A,B,C,M)$ in powers of $T$, $R\asymp M$ | $D$ exponent in R5 | $D$ in (3) | $U$ exponent in C3-162 | $U$ in (3) |
| --- | ---: | ---: | ---: | ---: |
| $(3,3,3,4)$ | $41/5$ | $42/5$ | $3/2$ | $5/2$ |
| $(4,5,5,7)$ | $197/15$ | $202/15$ | $5/3$ | $7/3$ |
| $(3-\delta,3,3,4+\delta/3)$ | $41/5-8\delta/15$ | $42/5-8\delta/15$ | $3/2-5\delta/6$ | $5/2-11\delta/6$ |

On the adjacent ray the improvements in the two exponents are $1/5$ and $1-\delta$, both strict for $0<\delta<1$. On the balanced box $BM$ already suffices. The main generic region remains open.

## 2. A counting lemma for a thin indefinite band

Fix a row and $k$. On any affine line in the real plane $\Lambda_{\mathbb R}$ there are $\preceq1$ actual triples. This is the C3-161 argument. A line with at least two such triples has a polynomial-height integral anchor and primitive direction. A line through zero has at most two primitive triples. Otherwise $Q$ on the line is nonconstant with only real roots since the binary restriction of $Q$ has signature $(1,1)$, and the anchor and direction are independent. At every root, the corresponding nonzero real triple has $kabc-(a+b+c)\ne0$. With a zero coordinate the other two have product zero. With no zero coordinate take two of the same sign as $a,b$, then $c=-ab/(a+b)$ and $abc$ and $a+b+c$ have opposite signs. Thus $Q$ at an actual point divides a nonzero integral resultant of polynomial height, leaving divisor-many possibilities and at most two parameters each. The parameter along the primitive integral direction is integral.

In a rank-two sublattice of index $d$ of $\Lambda$, let $F_0$ be a homogeneous binary quadratic on the plane with positive discriminant $\Delta_0$ in a saturated basis. The number of actual triples with
$$
 |F_0|\le L
 \qquad\text{is}\qquad
 \preceq 1+\sqrt{\frac{L}{d\sqrt{\Delta_0}}}. \tag{4}
$$
Here $L\ge1$, the coefficients in a polynomial-height saturated basis have polynomial size and $\Delta_0\gg X^{-O(1)}$. Indeed $F_0=l_1l_2$ with real linear factors and $|\det(l_1,l_2)|=\sqrt{\Delta_0}$. They can be chosen polynomially bounded. For integral coefficients this follows directly from the quadratic formula, swapping or shearing to a nonzero leading coefficient. For real coefficients use orthogonal diagonalization and a difference of squares. A reduced saturated basis of polynomial height exists by C3-161 §2, and the coordinates of actual points in it are polynomially bounded by inversion. The image lattice has covolume $d\sqrt{\Delta_0}$. On the bounded range $|l_i|\le X^{O(1)}$, the condition $|l_1l_2|\le L$ lies in $O(\log X)$ origin-centered rectangles of areas $O(L)$ by dyadic division of $|l_1|$, including one central strip for $|l_1|\le L/X^{O(1)}$ with the upper bound on $|l_2|$ used as denominator. This covers zero values too.

Scale each such rectangle into a bounded square. Its lattice covolume is $\gg d\sqrt{\Delta_0}/L$. A shortest lattice vector has length at most a constant times the square root of the covolume by Minkowski, and the spacing of the parallel lattice lines equals the covolume divided by this length. The number of lines is thus bounded by the right side of (4). Apply the preceding line bound. No rationality of the two linear factors or the rectangle directions is needed.

For comparison the same line argument on the full box gives the C3-161 estimate
$$
 \preceq 1+\sqrt{ABC/(d H_1)},\qquad H_1=\max(A|z|,B|y|,C|x|), \tag{5}
$$
since under scaling by $(1/A,1/B,1/C)$ the two-dimensional covolume is $d\|(Az,By,-Cx)\|/(ABC)$ by the cross product of a basis.

We will use that $W\asymp\max(|x|,|y|,|z|)^2$. In fact $W\asymp(x+z)^2+(y-z)^2$ and $(a+b+c)z=c(x+z)-b(y-z)$. In particular $W\ll BC$ from the widths. For fixed row, $k,r$ there are $\preceq1$ actual triples by C3-162 §4, the divisor bound for the nondegenerate indefinite binary representation $rQ-k C_1=W\ne0$. We use this last fact only in (1).

## 3. Small discriminant by two counts

We prove both theorems with optional additional labels as in C3-162 §6. Choose positive divisors
$$
 g\mid(r,k),\qquad d_i\mid(n_i,i)\ (i=a,b,c),\qquad
 d=d_a d_b d_c,\quad l=\operatorname{lcm}(g,d).
$$
The unlabelled case takes all four divisors equal to one. They all divide $W$ since $rQ=k C_1+W$ and
$$
 C_1=bcxy+a^2z^2=acxz+b^2y^2=-abyz+c^2x^2 .
$$
Thus divisor-many choices suffice at each fixed row. The $d_i$ are pairwise coprime. Their coordinate congruences define a sublattice of index $d$. For instance the image of the $a$ coordinate is $(x,y)\mathbb Z$ by primitivity, coprime in modulus to $d_a$ since $W\equiv z^2\bmod(x,y)$. The analogous statements hold for $b,c$ and CRT combines them. For fixed $k$ and labels, $r$ lies in one class modulo $l$ if any tuple exists, by the cyclic congruences and $g\mid r$. We do not multiply the moduli $g,d$ without accounting for their overlap.

Localize $|x|,|y|,|z|$ to dyadic sizes $I,J,L$ and write
$$
 T_0=\max(I,J,L),\quad P_0=IJL,\quad H_2=\max(C I,B J,A L).
$$
Each nonempty block has $O(P_0)$ rows. There are $O(K/g)$ choices for $k$ per row since $g\mid k$. For fixed row and $k$, the positive $r$ with $0<\Delta(r)\le D$ occupy an interval of length
$$
 \ll U_0=D/(K T_0 P_0).
$$
Indeed the two roots as a function of $r$ are $k(-SP\pm2|P|\sqrt W)/H$, with opposite signs by $3H+S^2=4W$. At $r$ above the positive root the other factor times $H$ is at least $4k|P|\sqrt W$. The fixed-$r$ estimate therefore gives a first count per block
$$
 \preceq K P_0/g + D/(g l T_0). \tag{6}
$$

For a second count take $\Delta(r)\asymp D'$ dyadically with $D'\le D$, using fixed comparison constants, and repeat the length estimate with $D'$ in place of $D$. Denote this length bound by $U_0'$. If $U_0'<1$ use only boundedly many $r$. Otherwise choose an occupied $r_0$ for the given row, $k$ and interval. Every point under consideration satisfies
$$
 |r_0 Q-k C_1|=|W+(r_0-r)Q|\ll BC U_0'.
$$
Use (4) with $\Delta_0=\Delta(r_0)\asymp D'$. The cost per row and $k$ is
$$
 \preceq 1+\frac{(BC)^{1/2}(D')^{1/4}}{(d K T_0 P_0)^{1/2}} .
$$
Here the discriminant is taken in the saturated basis, so no factor of a row coordinate is missing. Summing and using $P_0\le H_2^2 T_0/(BC)$ gives a second block cost
$$
 \preceq K P_0/g + K^{1/2} D^{1/4} H_2/(g\sqrt d)
 \ll K P_0/g + K^{1/2} D^{1/4} B T_0/(g\sqrt d) \tag{7}
$$
up to the same subpower factors. In fact $C|x|\ll A|z|+B|y|$ by the plane identity, even for very unequal side lengths. Taking the geometric mean of the second terms of (6),(7) removes $T_0$. This proves (1) and in addition allows division of its first term by $g$ and its second by
$$
 g\sqrt l\,d^{1/4}. \tag{8}
$$
For a union over labels, one may impose uniform lower bounds on the gains, or perform (6),(7) in dyadic ranges of $g,d,l$ before summing, absorbing the divisor and logarithmic costs. In particular the first term always has the original unlabelled bound.

## 4. Bands at the cyclic values

Take the case $|n_a|\le U$. If $xy>0$, use a fixed reference at $r_0=kxy$. At this reference the form is split:
$$
 r_0Q-k C_1=k a\{xy(b+c)-az^2\}.
$$
Its discriminant on $\Lambda$ is $k^2 x^2 y^2(x+y)^2$ since $\det_\Lambda(a,b+c)=\pm(x+y)$. This also follows by substitution in $\Delta(r_0)$. On actual tuples the absolute value of the reference form is $|W-n_a Q|\ll UBC$. Since $|x+y|\ge\max(|x|,|y|)$, (4) bounds the count per row and $k$ by
$$
 \preceq 1+\sqrt{\frac{U BC}{d K |xy|\max(|x|,|y|)}} . \tag{9}
$$
If $xy<0$, the reference can be degenerate, but then $U\ge k|xy|$. Apply (5) with $H_1\ge A\max(|x|,|y|)$ to obtain (9) again. The same proof for $n_b,n_c$ replaces $xy$ by $xz,-yz$, and the linear determinants by $\pm(x+z),\pm(y-z)$, respectively. Whenever the corresponding reference is positive these sums or differences have magnitude at least the larger absolute coordinate. This deals with all potential zero determinants.

For widths $E\le F$,
$$
 \sum_{1\le i\ll E,\ 1\le j\ll F}
    \frac{1}{\sqrt{ij\max(i,j)}}\ll \sqrt E\log(2+F).
$$
For $j\ge i$ use the harmonic sum in $j$. For $j<i$ sum $j^{-1/2}/i$. Include both signs. Multiplying by the third width gives costs proportional to $Z_1\sqrt{X_1}$, $Y_1\sqrt{X_1}$ or $X_1\sqrt{Y_1}$, each at most $Z_1\sqrt{X_1}$. Summing over $k$ proves (2), with optional gains $g$ on the first term and $g\sqrt d$ on the second, in the same sense as (8).

**General window consequence.** For each row and $k$ choose an arbitrary real reference $r_0$ of polynomial height with $\Delta(r_0)\ge D_0\ge1$. The same calculation gives
$$
 N(|r-r_0|\le U,\ r\le R)\preceq K V(1+\sqrt{U BC}\,D_0^{-1/4}),\qquad U\ge1 .
$$
One may also require $\Delta(r)\ge D_0$ instead, choosing a representative in each occupied window and doubling its length. Thus on the balanced $T^{21}$ scale a single interval per row and $k$ of width $T^{5/2}$ costs $\preceq T^7$ in the region $\Delta(r)\gg T^{11}$. Many such intervals cannot be counted at the cost of one.

## 5. Checks and remaining problem

[Exact tests](check_row_strips.py), [Lean identities](C3RowStrips.lean), [execution record](11-verification.txt), [independent review](../../review/codex/PR7-independent-review.md). The proof of (4) and the asymptotic counts are mathematical arguments. The calculations do not show that most tuples have small discriminant, small deviation, or large congruence labels.

At $A=B=C=T^3,M=T^4$ the generic full $r$ range can have length of order $T^4$. Applying the last bound there with $D_0=T^{11}$ gives $T^{31/4}$, above the endpoint $T^7$. This leaves a precise question about the aggregate occupancy of the shorter windows. No global exponent change follows.
