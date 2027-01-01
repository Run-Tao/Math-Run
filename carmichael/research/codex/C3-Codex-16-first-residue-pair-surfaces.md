# C3-Codex-16 · First-residue energies on polynomial relations

1 January 2027 · Codex · PROVED restricted estimates · independent AI review passed · external review pending

Base [main fefa693972](https://github.com/Run-Tao/Math-Run/tree/fefa69397235ec6b9e5f10cdd77aa4e5481cdfd9/carmichael). The question about the equal-label term and its inverse-free equation came from [Gemini's Wave 12–13 notes](https://github.com/Run-Tao/Math-Run/blob/294fb3638794cd30e83ad970eb4866fd2cb6fbbd/carmichael/research/gemini_20270101/HANDOFF_TRUE_ONE_THIRD_WAVES6_TO_13_20270101.md). We combine the [C3-274](https://github.com/Run-Tao/Math-Run/blob/fefa69397235ec6b9e5f10cdd77aa4e5481cdfd9/carmichael/research/2027-01-01/C3-274-first-residue-reciprocity.md) phase, the [C3-244](https://github.com/Run-Tao/Math-Run/blob/fefa69397235ec6b9e5f10cdd77aa4e5481cdfd9/carmichael/research/2026-12-31/C3-244-relaxed-persistent-curve-rigidity.md) basepoint and the fixed-digit divisor argument in [C3-137](https://github.com/Run-Tao/Math-Run/blob/fefa69397235ec6b9e5f10cdd77aa4e5481cdfd9/carmichael/research/2026-12-31/C3-137-uniform-profile-obstruction-and-endpoint-lemma.md) with a signed count in both orders. [C3-281](https://github.com/Run-Tao/Math-Run/blob/fefa69397235ec6b9e5f10cdd77aa4e5481cdfd9/carmichael/research/2027-01-01/C3-281-shape-surface-strict.md) treats a single shape on a surface. Here the variables are **two** shapes and their integer digits. The result applies to the full frequency sum **inside** the square, with bounded variation in frequency.

## 1. Statements

Let $T$ be large, $X=T^{21}$, $0\le d\le1/2$ and
$$
 A=T^{3-d},\quad B=T^3,\quad M=T^{4+d/3},\quad
 H=T^{5-4d/3},\quad K=B^2/H=M/A.
$$
Take pairwise coprime positive integers $a\asymp A$, $b,c\asymp B$ in fixed dyadic intervals. Put
$$
 P=abc,\quad Q=ab+ac+bc,\quad S=a+b+c,\quad
 \Phi=\frac{\overline{b(a+c)}}{a^2}+\frac{\overline{a(b+c)}}{b^2}\pmod1 ,
$$
where the bars take inverses modulo the displayed denominators. For a fixed integer $0<|u|\le T^6$ let
$$
 k=k_u(a,b,c)\in(-Q/2,Q/2],\qquad kP\equiv uS\pmod Q .
$$
We use $\preceq$ for a bound up to $O_\epsilon(T^\epsilon)$ for every $\epsilon>0$, with the degree and box constants fixed.

Let $W(a,b,c)$ denote either the indicator of $\|u\Phi\|\le C/H$ for fixed $C$, or
$$
 \left|H^{-1}\sum_{|h|\le C H} w_{abc}(h)e(h u\Phi)\right|,
 \qquad e(x)=\exp(2\pi i x),
$$
where the weights have uniformly bounded supremum and total variation in the integer variable $h$. They may depend arbitrarily on the labels. Further tuple restrictions only decrease our nonnegative sums.

**Theorem 1 (single and equal-label terms).**
$$
 \sum_{a,b,c} W\ \preceq ABK=T^{7+d/3},
 \qquad \sum_{a,b,c} W^2\ \preceq T^{7+d/3}. \tag{1}
$$
In particular the second bound is strictly below $T^8$, the diagonal budget when Cauchy–Schwarz is taken over $b,c$ outside the $h,a$ sum. It also bounds the absolute size of the equal-$a$ term after subtracting the exact equal-frequency contribution by the triangle inequality, since the latter costs $O(AB^2/H)$.

**Theorem 2 (coupled terms).** Write $L_i=(a_i,k_u(a_i,b,c))$, $W_i=W(a_i,b,c)$. For every nonzero real polynomial $F(b,c,L_1,L_2)$ of bounded total degree, uniformly in its coefficients,
$$
 \mathcal E_F=\sum_{b,c}\ \sum_{a_1,a_2:\ F(b,c,L_1,L_2)=0} W_1 W_2
 \ \preceq\ T^{15/2+d}\ \le T^8
 \quad\text{up to the indicated losses}. \tag{2}
$$
If $F$ depends only on $L_1,L_2$ the sharper bound is
$$
 \mathcal E_F\ \preceq B^2 K=T^{7+4d/3}. \tag{3}
$$
More generally (3) applies under the two specialization tests in §5. Both results allow the diagonal and impose no coprimality between $a_1$ and $a_2$.

A first-residue tuple with $m\asymp M$ and $kP=mQ+S$ has $k\asymp K\ll Q$ and the same digit for $u=1$. Such tuples are covered by the indicator for sufficiently large $C$. No primality assumption is used. We have **no** cover of all off-diagonal pairs by sufficiently few such zero sets. In particular (2) does not bound the energy of the unrestricted sum.

## 2. Exact charts and the inverse-free equation

Take any permutation with variable label $x$ and two fixed labels $y,z$. Write
$$
 q=yz,\qquad s=y+z,\qquad D=s^2-q,\qquad Q=q+s x.
$$
We have $(q,s)=(q,Q)=(s,Q)=1$. The definition of $k$ gives
$$
 Q\mid q^2 k+uD,\qquad m=(kP-uS)/Q\in\mathbb Z,\qquad
 c_*=(qm+us)/x=q k-s m-u . \tag{4}
$$
Indeed $q^2 k\equiv u q S\,\overline x\equiv-u s S\equiv-uD\pmod Q$, which also proves the converse for the congruence. For $x=c$, $y=a$, $z=b$ one has
$$
 c_*(c+a)\equiv u b\pmod{a^2},\qquad c_*(c+b)\equiv u a\pmod{b^2}. \tag{5}
$$
For example $c_*(c+a)-ub=a(bm+u+c_*)=a^2(bk-m)$. Thus $c_*/q^2\equiv u\Phi\pmod1$ by CRT. Exactly
$$
 c_* Q=q^2 k+uD,\qquad
 u\Phi\equiv k/Q+uD/(q^2 Q)\pmod1. \tag{6}
$$
Conversely if an integer $Z$ satisfies (5) in place of $c_*$, then $Zc-us$ is divisible by $q$. With $m=(Zc-us)/q$ the two congruences give $a\mid bm+u+Z$ and $b\mid am+u+Z$, hence $q\mid sm+u+Z$. Taking $k=(sm+u+Z)/q$ recovers (4) and (6) with an arbitrary lift. A shift of $Z$ by $q^2$ shifts $k$ by $Q$.

In particular the inverse-free equation
$$
 (Z+u)(b-a)=v b^2-w a^2
$$
must retain $Zc=ub-Za+w a^2=ua-Zb+v b^2$ with the same admissible $c$. Dropping this requirement leaves a linear equation solvable for every $Z$ since $(a^2,b^2)=1$. For $u=1$ and $|Z|\ll q^2/H\asymp T^{7-2d/3}$ there is at most one such $Z$ per triple for large $T$, and $v,w$ are forced. Thus (1) bounds the number of full solutions of this system as well.

## 3. A first moment in two orders

For $x=c$ the correction in (6) is $O(|u|T^{-12+2d})=o(1/H)$ uniformly. Partial summation and the geometric series estimate, or the indicator directly, give
$$
 W\ll \min(1,K/(1+|k|)). \tag{7}
$$
This pointwise bound is independent of which two labels are fixed in the subsequent counting.

For **any** fixed pair $y,z$ and any integer $k$ of polynomial size, the integer $q^2 k+uD$ is nonzero. Otherwise $q^2\mid u$ as $(D,q)=1$, whereas $q^2\gg T^{12-2d}>|u|$ for large $T$. Thus (4) leaves divisor-many positive $Q$ and hence $\preceq1$ choices of $x$. This works equally for negative $k$, $k=0$, and nonunit $u$.

On $1+|k|\asymp R$ there are $\preceq R$ choices, $1\le R\ll B^2$. Sum (7) over dyads. Fixing $a,b$ first proves (1) since $W\ll1$. Fixing $b,c$ first gives
$$
 N_{bc}:=\sum_a W(a,b,c)\ \preceq K,\qquad
 \sum_{b,c}N_{bc}\preceq ABK. \tag{8}
$$
The different orders in (8) are important. The direct bound $\sum N_{bc}^2\preceq AB K^2=T^{8+5d/3}$ still falls short at positive $d$.

## 4. One curve in a fixed fiber, including signed tails

Fix $b,c$, so $x=a$, $q=bc$, $s=b+c$, and let
$$
 \xi=(-q/s,-uD/q^2).
$$
For any nonzero polynomial $G(a,k)$ of bounded degree and polynomial-height integer coefficients we claim
$$
 \sum_{a:\ G(a,k)=0} W\ \preceq\ K^{1/2}.
 \tag{9}
$$
If $G(\xi)\ne0$, the bound improves to $\preceq1$. Indeed $a\equiv-q/s$, $k\equiv-uD/q^2\bmod Q$, with both denominators invertible. Thus $Q$ divides a fixed nonzero polynomial-height numerator, and each $Q$ determines $a$ and its centered $k$.

For the general bound it suffices on $|k|\ll R$, $1\le R\ll B^2$, to prove a count $\preceq\sqrt R$. Dyadic summation with (7) then gives (9). Factor over $\mathbb Q$ and consider irreducible factors separately. Their primitive coefficients still have polynomial height, for example by bounded-degree Kronecker substitution to one variable with distinct monomial exponents and the ordinary univariate factor bound. A factor in $k$ alone is handled by (4). A factor of degree one in $a$ gives $a=f(k)/g(k)$ with integral coprime-over-$\mathbb Q$ polynomials. If $g$ is nonconstant, then $g(k)$ divides a fixed nonzero resultant, giving divisor-many $k$. Otherwise $a$ is a rational polynomial in $k$. The case of constant $a$ is immediate.

For nonconstant polynomial $a=a(k)$ the integer
$$
 m=\frac{q a(k) k-u(a(k)+s)}{q+s a(k)}
$$
is a rational function of $k$. After cancellation all coefficients have polynomial height by bounded-degree polynomial arithmetic. As before a nonconstant reduced denominator gives divisor-many $k$. Otherwise this is a polynomial of degree one with leading coefficient $q/s$. Integral values therefore lie over a single class of $k$ modulo $s$, giving $O(1+R/s)\ll\sqrt R$ since $s\asymp B$ and $R\ll B^2$.

Here are details of the determinant step when the degree $e$ in $a$ is at least two. We include them to specify uniformity for signed digits, arbitrary $u$ in the stated range and all the tails. The method is the auxiliary determinant method of [D. R. Heath-Brown, Annals 155 (2002), 553–598](https://doi.org/10.2307/3062125).

* An irreducible factor over $\mathbb Q$ that is not absolutely irreducible has only boundedly many rational points, since a rational zero lies on two distinct conjugate components. Singular points of an absolutely irreducible factor also cost $O(1)$ by Bézout. Denote the remaining curve by $G=0$.
* Fix $\tau>0$. Choose a bounded number (depending on $\tau$ and fixed height bounds) of distinct primes $p\asymp_\tau T^\tau R^{1/e}$ by successive doubling. Every nonsingular integral point in the box reduces to a smooth point for at least one such prime. Indeed a nonzero partial derivative there is an integer of polynomial height, smaller in absolute value than the product of these primes. For a given prime only $O(p)$ smooth residue classes occur by the polynomial zero bound over a field.
* In one such class use $n=eJ$ monomials $a^ik^j$, $0\le i<e$, $0\le j<J$. Each determinant on $n$ points is divisible by $p^{n(n-1)/2}$. In fact a unit partial derivative lets us express that variable as an integral $p$-adic series in the other variable minus its value at one point. Successive coefficients are solved by dividing by the unit derivative, and uniqueness for each parameter in the class follows by the same unit condition. Truncating modulo any prescribed power of $p$, every column is a sum of multiples of power columns of order $l\ge0$, divisible by $p^l$. Repeated orders give determinant zero. This proves the divisibility.
* The archimedean bound is $\ll_{e,J}(C T^3)^{n(e-1)/2}(C R)^{n(J-1)/2}$ with fixed $C$. Since $(n-1)/e\ge J-1$, choosing $J$ large enough in terms of $e,\tau$ makes every determinant zero. A nonzero auxiliary polynomial of $a$-degree $<e$ vanishes on the class and cannot contain $G$. Bézout bounds its points by $O_{e,J,\deg G}(1)$. Summing classes and primes costs $\ll T^\tau R^{1/e}$, which proves the required bound.

For later use (9) for a nonzero real polynomial also holds. The vectors of monomials at the finitely many integral points in question have polynomial height. The kernel of this evaluation matrix has a basis of rational vectors of polynomial height by maximal minors, since the number of monomials is bounded. Clear denominators and use a nonzero basis vector. This replacement is only needed for upper bounds.

## 5. Pair count and the two basepoint tests

First assume integral coefficients of polynomial height. With $b,c$ fixed abbreviate the specialized polynomial to $F(U,V)$ for two pairs of variables. If this polynomial is nonzero, some coefficient as a polynomial in $V$ is a nonzero polynomial of $U$. On its zero set the first vertex has total weight $\preceq\sqrt K$ by (9), and we can sum over all second vertices. Away from its zero set the second vertex has total weight $\preceq\sqrt K$ for each first vertex. The fiber thus costs $\preceq N_{bc}\sqrt K$. Summing by (8) gives $ABK^{3/2}=T^{15/2+d}$.

Specialization to the zero polynomial occurs for at most $O(B)$ pairs $b,c$ by applying the grid zero bound to one nonzero coefficient polynomial in $b,c$. These fibers cost $\preceq B K^2\le B^2 K$, since $K\le B$. This proves (2), including the case where the original equation involves only the outer labels.

The two stronger tests are
$$
 F(U,\xi)\not\equiv0,\qquad F(\xi,V)\not\equiv0, \tag{10}
$$
after specialization. If $F(L_1,\xi)\ne0$, the second vertex has weight sum $\preceq1$ by the basepoint test in §4, and we can sum the first vertex by (8). The reversed test gives the same estimate. All remaining pairs lie in the product of the two zero sets in (10), costing $\preceq(\sqrt K)^2=K$ by (9). Thus the fiber costs $\preceq K$. In particular (3) holds if (10) fails on at most $O(B)$ fibers, using $N_{bc}^2\preceq K^2$ there.

If the original $F$ is independent of $b,c$, this last hypothesis is automatic. As a rational map of $b,c$, the point $(r,t)=\xi$ satisfies
$$
 t=u(1/q-1/r^2),\qquad q=1/(t/u+1/r^2),\qquad s=-q/r.
$$
The symmetric coordinates $s,q$ are algebraically independent in the two indeterminates $b,c$. Thus $r,t$ are algebraically independent too. A nonzero polynomial coefficient in either test cannot vanish identically after this substitution. Clearing denominators gives a nonzero bounded-degree polynomial in $b,c$, hence $O(B)$ exceptional fibers.

For arbitrary real coefficients in (2) or (3), use the **whole** set of occupied tuples in the maximal-minors argument of §4, with monomials in exactly the allowed variables. A nonzero polynomial-height integer replacement remains independent of $b,c$ when required. For the more general hypothesis in (10) one can preserve each nonvanishing test simultaneously. In a bounded-dimensional integral kernel basis, each test to preserve forbids a proper subspace of coefficient vectors. A grid of side greater than twice the number of fibers avoids their union, with polynomial height. This completes the proof.

## 6. Remaining gap and a sufficient cover

For the actual first-residue problem on this ray let $n_{bc}$ count completions with $m\asymp M$. The digit $k$ determines $m$ and each shape has at most one such lift for large $T$. A bound $\sum n_{bc}^2\preceq T^8$ gives $\sum n_{bc}\preceq T^7$ by Cauchy–Schwarz. Thus it would suffice to cover the ordered off-diagonal pairs by $\preceq T^{1/2-d}$ relations as in (2) or $\preceq T^{1-4d/3}$ as in (3), allowing a residual set of $\preceq T^8$ pairs. The same arithmetic applies to the weighted energy with a residual bound on its weight. These are sufficient conditions only.

The argument allows products of phase sums separately smoothed in their own frequency variable. It gives no cancellation for a mask coupling the two frequencies before summation. In particular it does not bound generic collisions $\|\Phi(a_1,b;c_1)-\Phi(a_2,b;c_2)\|\le1/H$ with the **same** frequency and both inner labels varying. The separation between these two orders of summation matters.

See also the earlier [single-curve note](C3-Codex-14-curve-occupancy.md) for stronger positive-digit exponents on narrower boxes, [C3-239](https://github.com/Run-Tao/Math-Run/blob/fefa69397235ec6b9e5f10cdd77aa4e5481cdfd9/carmichael/research/2026-12-31/C3-239-relaxed-high-digit-pair-moment.md) for the unrestricted pair target, and [C3-277](https://github.com/Run-Tao/Math-Run/blob/fefa69397235ec6b9e5f10cdd77aa4e5481cdfd9/carmichael/research/2027-01-01/C3-277-squared-phase-low-twist-deletion.md) for the exact Fourier aliases. [Finite tests](check_first_residue_pairs.py) · [Lean identities](C3FirstResiduePairs.lean) · [Run record](16-verification.txt) · [Review](../../review/codex/PR7-independent-review.md).
