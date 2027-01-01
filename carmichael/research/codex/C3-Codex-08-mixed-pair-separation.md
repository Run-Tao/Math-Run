# C3-Codex-08 · Mixed pair separation by a global modular determinant

31 December 2026 · Codex · PROVED · independently checked by an AI reviewer · critical neighborhood and restricted moments

Base [C3-100](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-100-aggregate-moments-repeated-pair-absorption.md), [C3-106](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-106-large-divisor-determinant-pair-absorption.md) at 089d90749c. The comparison is with [Antigravity R3, Track A, Lemma 2.1 and Theorem A1](https://github.com/Run-Tao/Math-Run/blob/41306cbe5321635869aac0f77eb292f60dd39e26/carmichael/research/antigravity_r3/Antigravity-R3-Separated-Energy.md) at 41306cbe53. We use its height-sensitive curve idea and first-moment absorption. We replace its real subdivision by a global determinant with a refinement argument from [Codex-05, §4](C3-Codex-05-global-graph-determinant.md). This lets one count persistent factors over the whole rectangle. We also include the second modulus, allow different signs at every prime and handle quartic factors separately.

## 1. Statement

Use $X=T^{35}$ and $A=T^4$. In the critical box $a\asymp A$, $b,c,s=b+c\asymp C=A^{5/4}$, $h=ak-m\asymp A^{3/2}$, $k\ll A^{3/4}$. The vertices are positive and pairwise coprime. Actual tuples satisfy
$$
 hQ(b)=(1+a^2 k)s+a,\qquad Q(B)=B(s-B)+as .
$$
Enlarge the $b$ interval symmetrically under $b\mapsto s-b$ inside $[1,s-1]$ if needed. For $t$ the largest divisor of $s$ coprime to $a$, use the canonical residues
$$
 H=H(b)=[-a/b^2]_t,\quad f(b)=[(s+a)/Q(b)]_{a^2},\quad
 z=z_s(b)=[(f(b)-H(b))/t]_{a^2}.
$$
All modular divisions are by units. In particular the full congruence is
$$
 \mathcal G(b,H)=(H+tz)Q(b)-(s+a)\equiv0\pmod{a^2t}. \tag{1}
$$
For actual tuples $z=(h-H)/t$ since the quotient lies in $[0,a^2)$. Fixed $a,s,b$ give at most one actual tuple, with a consistent choice of order.

Fix $\xi>0$, choose $0<\nu\le\min(10^{-5},\xi/1000)$ and retain only
$$
 a/\operatorname{rad}(a),\quad s/\operatorname{rad}(s),\quad (a,s)\ \le A^\nu. \tag{2}
$$
The cost in the actual count is $O_\varepsilon(A^{3-\nu/2+\varepsilon})$. Indeed if $n/\operatorname{rad}(n)>A^\nu$, the maximal $d$ with $d^2\mid n$ exceeds $A^{\nu/2}$. Sum the multiples of those squares for $a$ or $s$. For fixed $a$ count multiples of divisors of $a$ larger than $A^\nu$ for the third deletion. For each $a,k,s$ the positive $h$ divides $(1+a^2 k)s+a$, fixing $Q$ and at most two $b$ per $h$. All moment statements below are on retained sets.

At fixed $a$, let $E_j$ be the sum of the $j$th powers of the multiplicities of $(s,z)$ in the relaxed chart. Use $E_j^{\rm act}$ for the actual subcollection. For two entries of the same bin write
$$
 D_{12}=Q(b_1)-Q(b_2)=(b_1-b_2)(s-b_1-b_2),\qquad
 R=(D_{12},a),\quad S=(D_{12},s).
$$
A moment with subscript $\mathrm{sep}(q)$ keeps the ordered tuples with distinct entries and
$$
 \boxed{R^7 S^5 < A^{17/4-3q+\xi}} \tag{3}
$$
for **every** pair. It also excludes exact mirror pairs. Gcd's are positive, with $(0,n)=n$.

**Theorem.** With $\nu$ fixed as above there is a fixed $\delta>0$ such that uniformly in the retained $a$,
$$
 E_4\le 2 E_{4,\mathrm{sep}(1/3)}+O_\varepsilon(A^{7/2-\delta+\varepsilon}), \tag{4}
$$
and for every fixed integer $j\ge2$,
$$
 E_j^{\rm act}\le 2 E_{j,\mathrm{sep}(1/2)}^{\rm act}
             +O_{\varepsilon,j}(A^{(j+3)/2-\delta+\varepsilon}). \tag{5}
$$
The coefficient 2 in (5) can be replaced by 1 for $j=2$. The strict savings persist in a sufficiently small logarithmic neighborhood, for fixed $j,\xi$. Thus the pure $a$ thresholds, up to an arbitrary positive slack, go from $61/120$ to $13/28$ in (4) and from $101/232$ to $11/28$ in (5). The pure $s$ thresholds are respectively $13/20$ and $11/20$. These use gcd's of a product of two signed differences. For example if the least prime divisor of $a$ is $\ge A^{11/28+\xi}$, actual separated pairs have $(D_{12},a)=1$. No bound for the separated contribution is assumed.

## 2. Fixing a residue class

Use $q\in\{1/3,1/2\}$. Given the first entry of a pair violating (3), let
$$
 a_*=\operatorname{rad}(a)/(\operatorname{rad}(a),s),\quad t_*=\operatorname{rad}(t),\quad
 r=(D_{12},a_*),\quad d=(D_{12},t_*).
$$
Then $a_*\gg A^{1-2\nu},\ t_*\gg A^{5/4-2\nu}$, $R/r,S/d\le A^{2\nu}$ by (2). Write $r=A^\beta,d=A^\gamma$. Hence
$$
 7\beta+5\gamma\ge 17/4-3q+\xi-24\nu. \tag{6}
$$
These divisors have only $A^{o(1)}$ choices. For each prime of $rd$ the second entry is congruent to either $b_1$ or $s-b_1$. Thus $A^{o(1)}$ classes modulo $rd$ suffice, with no global choice of sign required.

Fix any one class of $B=b$ modulo $n=rd$ in a fixed $(a,s,z)$ bin. We prove uniformly under (6) that its population is
$$
 \ll_\varepsilon A^{q-\nu+\varepsilon}. \tag{7}
$$
On the class $H$ is fixed modulo $r$ by (1) and modulo $d$ by its definition. Take an occupied point $(B_*,H_*)$ as anchor. Write $(B,H)=(B_*,H_*)+n(i,j)$. Expanding (1) modulo $r^2$, cancelling $rd$ (with $(d,r)=1$) yields
$$
 j\equiv - (H_*+tz)(s-2B_*)Q(B_*)^{-1}\,i \pmod r. \tag{8}
$$
Take a reduced basis $v_1,v_2$ of this index-$r$ lattice with $\|v_1\|_\infty=A^\lambda$, $\|v_2\|_\infty\asymp r/A^\lambda$, $\lambda\ge0$, $\lambda\le\beta/2+O(1/\log A)$. This follows by taking a shortest Euclidean vector and reducing the projection of the complementary basis vector. Use $(i,j)=v_1 x+v_2 y$, writing the two rows as $L_B(x,y),L_H(x,y)$. Set
$$
 l=5/4-\beta-\gamma,\quad \theta=l-\beta,\quad
 u=l-\lambda,\quad v=\theta+\lambda,\quad w=u+v=5/2-3\beta-2\gamma .
$$
The coordinates satisfy $|x|\ll A^u$, $|y|\ll A^v$ by inversion. Here and below $O(1/\log A)$ exponent errors from fixed constants cost only bounded factors.

The residual moduli are
$$
 M=(a_*/r)^2(t_*/d)\gg A^{m-6\nu},\quad m=13/4-2\beta-\gamma,
 \qquad M_1=\operatorname{rad}(M)\gg A^{1+l-4\nu}.
$$
They are coprime to $rd$. For every $p\mid M_1$ the affine map to $(B,H)$ is invertible modulo $p$, with determinant $\pm n^2r$. The reduction of $\mathcal G$ is an absolutely irreducible cubic. At $p\mid t_*$ it is $-HB^2-a$. At $p\mid a_*$ it is $(H+tz)B(s-B)-s$. In each case the two coefficients in $H$ are coprime over the algebraic closure. Thus every row $y=\mathrm{const}$ has at most three roots modulo each prime. CRT and $M_1\gg A^{1+l-4\nu}\gg A^u$ give $O_\varepsilon(A^\varepsilon)$ points per row. This proves (7) for $v\le q-\nu$. Thereafter
$$
 u\ge v-O(1/\log A),\qquad w\ge 2q-2\nu-O(1/\log A),\qquad
 \theta\ge 5/4-\tfrac23(5/2-w)>0.
$$
The last inequality holds even for $q=1/3$. Fix box radii $U\asymp A^u,\ V\asymp A^v$ covering all points.

## 3. A global modular determinant

For clarity we give the growing-degree argument. Put
$$
 \kappa=w-m/3=17/12-(7\beta+5\gamma)/3,\qquad
 \alpha=\tfrac12\max(0,\kappa)+10\nu .
$$
By (6), $2\alpha+\nu\le q-5\nu$. For integer $P$ coprime to $M$ with $1\le P\ll A^\alpha$, consider one residue class of $(x,y)\bmod P$. There is a nonzero polynomial of total degree $\le D$ vanishing on its points for
$$
 D=\max(D_0,\lceil A^\alpha/P\rceil),
$$
where $D_0$ depends only on $\nu$. For bounded $D$ we can use polynomially bounded integer coefficients.

Indeed take all monomials of degree $\le D$ and any square evaluation minor $\Delta$ of full column size $N(D)=\binom{D+2}2$. With $B_D=\binom{D+2}3$,
$$
 |\Delta|\le N(D)!(UV)^{B_D},\qquad M^{S_D}\mid\Delta,\quad
 S_D=\sum_{i=1}^{\lfloor D/3\rfloor}N(D-3i)=D^3/18+O(D^2). \tag{9}
$$
For the divisibility, work one prime power $p^e\Vert M$ at a time. In graded lexicographic order let $m_p$ be the degree-three leading monomial of the transformed $\mathcal G$ modulo $p$. Replace the largest power $m_p^i$ dividing each column monomial by $\mathcal G^i$. This basis change is triangular with nonzero diagonal entries modulo $p$. The replaced columns on the points contribute $p^{ei}$ by (1), giving (9).

A second divisor comes from ordinary integer interpolation. In our class put $x=x_0+PX$, $y=y_0+PY$. Change columns to
$$
 \prod_{h=0}^{i-1}(x-x_0-hP)\prod_{h=0}^{j-1}(y-y_0-hP)
 \qquad(i+j\le D).
$$
This is integral triangular with diagonal 1, so $P^{2B_D}\prod_{i+j\le D}i!j!$ divides $\Delta$. In the factorial part omit all primes of $M$. The remaining log contribution is
$$
 \ge 2B_D\log D-O(D^3\log\log(3A)).
$$
In fact $\log(i!)=i\log D+O(D)$ uniformly over $0\le i\le D$. The omitted cost is at most $2B_D\sum_{p\mid M}(\log p)/(p-1)\ll B_D\log\log(3A)$, by the elementary Chebyshev bound up to $(\log A)^2$ and $\log M=O(\log A)$ thereafter. The two divisibilities now multiply. The factorial divisor may share primes with $P$, as both already occur in the same column product.

If $\Delta\ne0$, division by $B_D\log A$ therefore yields
$$
 w\ge (m-6\nu)/3+2\log_A(DP)-O(1/D+\log\log(3A)/\log A).
$$
This contradicts $2\alpha\ge\kappa+20\nu$ for sufficiently large fixed $D_0$ and then large $A$. The same rank deficit is automatic for fewer rows. Solve by minors to obtain the polynomial, of height $A^{O_\nu(1)}$ when $D$ is bounded.

**Refinement.** Choose $J=\lceil\alpha/\nu\rceil$, $\sigma=\alpha/J$. Take $J$ distinct primes of size $\asymp_\nu A^\sigma$ avoiding $M$. Repeated Bertrand intervals suffice since $\sigma\gg\nu$ and $M$ has only $O_\nu(1)$ primes that large. At level $i$ use their first $i$ factors as $P_i$, starting with $P_0=1$. In each occupied class take the preceding polynomial of degree $O_\nu(A^{\alpha-i\sigma})$. At a point trace one vanishing absolute factor of its bounded-degree leaf polynomial towards the root. If it first fails to divide a parent at the transition from child level $i$, charge that point to this child. The product of all distinct child factors absent from the parent shares no component with the parent. Plane Bézout, summed over at most $P_i^2$ classes, charges
$$
 \ll_\nu A^{2i\sigma+\alpha-i\sigma+\alpha-(i-1)\sigma}=A^{2\alpha+\sigma}
$$
points per level. This fits (7). Every remaining point is on one of $O_\nu(A^\alpha)$ bounded-degree root factors occurring also at a leaf. Each is counted once on the **full** rectangle. A factor not defined over $\mathbb Q$ has only $O_\nu(1)$ rational points by intersecting a distinct conjugate. A rational factor can be taken primitive integral of height $A^{O_\nu(1)}$ by factoring the bounded-degree leaf polynomial. For instance substitute $x=z,\ y=z^L$ for fixed $L$ exceeding its degree, then apply the univariate root bound to the product and use Gauss's lemma.

## 4. Bounding a persistent factor

For an absolutely irreducible primitive integral factor $F$ of fixed degree $e$, let $\mathcal H=\max|F_{ij}|U^i V^j$. We use
$$
 \#\{F=0,\ |x|\le U,\ |y|\le V\}
 \ll_\varepsilon A^\varepsilon(1+(UV)^{1/e}\mathcal H^{-1/e^2}) \quad(e\ge3). \tag{10}
$$
Here the count is on the integer lattice and the constant can depend on the fixed degree and height exponent. See the proof in §6 below.

For each prime of $M_1$ where the transformed $\mathcal G$ does not divide $F$ modulo that prime, there are at most $3e$ common zeros by Bézout. Let $M_g$ be their prime product, $M_b=M_1/M_g$. If $M_g\ge V$, CRT gives only $A^{o(1)}$ possible $y$'s. The **global** row bound in §2 then finishes this factor. This handles $e\le2$ since $F$ stays nonzero modulo every prime and $M_1\gg V$. Otherwise
$$
 M_b\gg A^{1+l-v-4\nu}\gg A^{1+\beta/2-4\nu}. \tag{11}
$$
For $e\ge5$, (10) with $\mathcal H\gg V^e$ costs at most $A^{l/5+\varepsilon}$ up to constants. We give the extra arguments for $e=3,4$.

Write $L_B=v_{11}x+v_{21}y$, $L_H=v_{12}x+v_{22}y$ and $\epsilon_0=\det[v_1,v_2]/r$. For the homogeneous part $F_j$ of degree $j$ form the binary polynomial
$$
 P_j(I,J)=F_j\big(\epsilon_0(v_{22} I-v_{21}J),\epsilon_0(-v_{12} I+v_{11}J)\big).
$$
Each coefficient has size
$$
 \ll_e\mathcal H\max\big((r/A^\lambda)/U,\ A^\lambda/V\big)^j
 \ll_e\mathcal H A^{-j\theta}. \tag{12}
$$
At every $p\mid M_b$, changing to variables $(I,J)=(L_B,L_H)$ and using the invertibility of $r$ gives $I^2J\mid P_e\bmod p$ from the top term $-n^3 I^2J$ of the cubic in (1). For $e=3$ the two cubics are proportional modulo $p$, so $[J^2]P_2$ also vanishes there since (1) is linear in $H$. The anchor is kept inside $\mathcal G$ and the inverse transformation on $F$ is homogeneous.

* **Cubics.** If $P_3$ has any nonzero coefficient off $I^2J$, or if $[J^2]P_2\ne0$, (11)–(12) imply $\mathcal H\gg A^{1+\beta/2+2\theta-4\nu}$ using $\theta>0$. Otherwise $r^3 F$ in $(I,J)$ is $L_1(I)J+L_0(I)$, with $\deg L_1=2$. The two coefficients are coprime over $\mathbb Q$ by irreducibility. Their nonzero integral resultant is polynomially bounded. Every integral solution has $0\ne L_1(I)$ dividing that resultant, so there are $A^{o(1)}$ possible $I$ and then a unique $J$ each.
* **Quartics.** If $I^2J\nmid P_4$ over $\mathbb Z$, an offending coefficient gives $\mathcal H\gg A^{1+\beta/2+4\theta-4\nu}$. Otherwise $L_B^2$ divides $F_4$ over $\mathbb Q$. The form $L_B$ is primitive, since the projection of (8) onto $i$ is onto. Hence $F_4=L_B^2 W_2$ with $W_2$ a nonzero integral quadratic by Gauss. The norm of $L_B(Ux,Vy)$ is $\gg A^l$. Indeed $|v_{11}v_{22}-v_{21}v_{12}|=r$ implies either $|v_{11}|\gg A^\lambda$ or $|v_{21}|\gg r/A^\lambda$. Also $\|W_2(Ux,Vy)\|_\infty\gg V^2$. For fixed degrees the coefficient sup norm of a product is bounded below by a constant times the product of the norms, by compactness of the two unit spheres and absence of zero divisors. Thus $\mathcal H\gg A^{2l+2v}$ in this case.

By (10), the per-factor exponent is bounded by the maximum of 0 and
$$
 \frac l5,\qquad \frac{2w-1+\beta/2+4\nu}{9},\qquad
 \frac{2w-1+3\beta/2+4\nu}{16},\qquad \frac w8. \tag{13}
$$
For the last use $(4w-2l-2v)/16\le w/8$ since $u\le l$. All four are at most $q/2-2\nu$ under (6). Here is the zero-loss check. The expressions decrease with both variables, so take the larger value at the two intercepts of $7\beta+5\gamma=17/4-3q$.

| $q$ | $l/5$ | cubic | quartic, coefficient | quartic, exact factor |
| --- | --- | --- | --- | --- |
| $1/3$ | $11/70$ | $9/56$ | $107/896$ | $3/20$ |
| $1/2$ | $6/35$ | $103/504$ | $125/896$ | $7/40$ |

The smallest gap to $q/2$ is $1/168$. Hence even allowing $4\nu$ in the two numerators gives the claimed margins. Summing the persistent terms over $O_\nu(A^\alpha)$ factors proves (7).

## 5. Absorption and scope

In any bin of population $N$, every first entry has $\ll_\varepsilon A^{q-\nu+\varepsilon}$ partners violating (3), by (7) and divisor bounds. Exact repetitions and mirrors add at most two choices even for very large $\xi$. A union bound over pairs in an ordered $j$-tuple costs
$$
 \ll_{\varepsilon,j} A^{q-\nu+\varepsilon} E_{j-1}
 \le O_{\varepsilon,j}(A^{q-\nu+\varepsilon}) E_1^{1/(j-1)}E_j^{(j-2)/(j-1)}
$$
with moments in the chosen collection. Young's inequality absorbs half of $E_j$, leaving $O_{\varepsilon,j}(A^{(j-1)(q-\nu)+\varepsilon}E_1)$. At $j=2$ use the first bound directly. Use $E_1\ll C^2=A^{5/2}$ in (4), and $E_1^{\rm act}\ll_\varepsilon A^{2+\varepsilon}$ by the $k,s$ divisor argument in (5). This proves the claims with $\delta=\nu$ at the central scales.

For a neighborhood, if all box exponents in base $A$ vary by at most $\omega$ including those for $a,s,h,k$, keep the cutoffs (2), (3) fixed. The same proof has errors $O(\omega)$ in $l,w,m$ and in the lower bound for $\log_A(M_1)$. One can take $C=A^{5/4+\omega}$ as the upper bound in both coordinate lengths and subtract $3\omega$ in the exponent lower bound for $M$. This changes $w-m/3$ by at most $3\omega$. Keep $\alpha$ as in §3 and take $\omega$ small compared with $\nu$ so the determinant contradiction and the strict bounds in §4 persist. The first moment costs increase by at most $2\omega$, the preliminary deletions by at most $3\omega$. Shrinking $\delta$ and the neighborhood proves persistence.

For instance there are $O(A^{3/2+2\nu})$ actual bins, since $t\gg A^{5/4-2\nu}$. A separated-moment saving must dominate the bin loss to transfer by Hölder. The parameter $\nu$ in (2) may be made arbitrarily smaller than its stated upper bound, and the fibre saving need not shrink with it. Indeed keep the original $\nu$ throughout the proof of (7) while tightening (2). A uniform estimate $E_{j,\mathrm{sep}(1/2)}^{\rm act}\ll_\varepsilon A^{(j+3)/2-\delta'+\varepsilon}$ with fixed $\delta'>0$ for sufficiently tight deletions would therefore save a power on the actual count, by taking the new deletion exponent below $\min(\nu,\delta')/(2(j-1))$. No such separated estimate is proved here. In particular a tuple of coprime differences can have $R=S=1$, where (6) is unavailable. The global $12/35$ candidate is unchanged.

## 6. Height bound used in (10)

We record the argument to make this independent of a moving branch. It follows the complementary-minor and Mahler-measure proof in Antigravity R3, Lemma 2.1. All heights and variables are polynomially bounded in $A$. Fix a large integer $E\ge e$, depending only on $\varepsilon$, degree and the height bounds. Use the monomials of degree $\le E$, in number $N=N(E)$, and the $K=N(E-e)$ rows $x^i y^j F$ with $i+j\le E-e$ as a matrix $B$. Its maximal minors have gcd 1 because multiplication by $F$ stays injective over every prime field. Write $n=N-K=eE+O_e(1)$.

Consider integral points reducing to a single smooth point modulo a prime $p$. If their evaluation matrix has rank $n$, choose $n$ independent rows $L$. Since $LB^{\mathsf T}=0$, complementary maximal minors agree up to sign and a common rational multiplier $\Lambda$, with $L$ on the left. This follows by taking exterior products of bases of two orthogonal complementary subspaces. Every maximal minor of $L$ is divisible by $p^{\binom n2}$. In fact, after interchanging variables if needed, a partial $F_y$ is a unit. Around an integral lift on the curve, recursively solve $F=0$ as a power series for the dependent coordinate in the increment of the other, with coefficients in $\mathbb Z_p$ by division by this unit. All points in the class satisfy the series by uniqueness modulo successive powers. Expand the evaluation rows modulo any sufficiently large power of $p$. Repeated orders in the independent increment give proportional coefficient rows, so a surviving determinant uses orders of sum at least $\binom n2$. The gcd assertion on $B$ now gives $|\Lambda|\ge p^{\binom n2}$.

Scale the evaluation columns by $U^{-i}V^{-j}$ and the multiplication columns reciprocally. Factoring $U^iV^j$ from each multiplication row leaves the multiplication matrix $B'$ for $F(Ux,Vy)$. Squaring the complementary-minor identities and summing, Cauchy–Binet and Hadamard give
$$
 N^{n/2}\ge |\Lambda|(UV)^{-B_E+B_{E-e}}\det(B'B'^{\mathsf T})^{1/2}.
$$
The last factor is at least $(2^{-2e}\mathcal H)^K$. To see this, use the monomial orthonormal basis on the complex unit two-torus with normalized Haar measure. Each lexicographic Gram–Schmidt distance is the minimum of the $L^2$ norm of $F(Ux,Vy)$ times a monomial with leading coefficient one plus earlier monomials. The norm dominates the geometric mean of the absolute value. The geometric mean is multiplicative, and for the monic lexicographic factor it is at least one by univariate Jensen first in $x$ then in $y$ on its leading coefficient. For the scaled polynomial, each coefficient has absolute value at most $2^{2e}$ times its geometric mean by applying the univariate coefficient bound successively to the variables. That bound follows by expanding in roots and using the univariate Jensen formula. Zero specializations of nonzero polynomials have measure zero in these applications.

Now $\binom n2=e^2E^2/2+O_e(E)$, $B_E-B_{E-e}=e E^2/2+O_e(E)$, $K=E^2/2+O_e(E)$. Taking $E$ sufficiently large and then $A$ large forces a rank deficit whenever
$$
 p\ge A^{\varepsilon/2}\max(1,(UV)^{1/e}\mathcal H^{-1/e^2}).
$$
This supplies a vanishing polynomial of degree at most $E$ outside the multiples of $F$. Each smooth class thus has at most $eE$ points by Bézout. Use $O(\log A)$ distinct primes between the displayed lower bound and twice that bound, by the prime number theorem. Each rational smooth point is smooth at one of them since a nonzero partial has polynomial size. There are at most $ep$ affine classes per prime by the polynomial zero bound. The $O_e(1)$ singular points in characteristic zero are handled separately by Bézout with a nonzero partial. This proves (10).

## 7. Verification boundary

[Python](check_mixed_pairs.py), [Lean](C3MixedPairs.lean), [execution record](08-verification.txt). Finite checks do not formalize the analytic estimates. See the [independent review](../../review/codex/PR7-independent-review.md).
