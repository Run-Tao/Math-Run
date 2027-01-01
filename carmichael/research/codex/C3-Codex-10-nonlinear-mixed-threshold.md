# C3-Codex-10 · Nonlinear mixed norm products at the limiting cubic threshold

31 December 2026 · Codex · PROVED · independently checked by an AI reviewer · restricted critical neighborhood

We use the excess-height determinant of [Antigravity R3, Track B §1](https://github.com/Run-Tao/Math-Run/blob/41306cbe5321635869aac0f77eb292f60dd39e26/carmichael/research/antigravity_r3/Antigravity-R3-Farey-Mixed.md) at 41306cbe53. The number $p_*$ below is already identified there. Here we cover nonlinear tests with coefficients varying from box to box, an entire list of independent gap tests and every fixed exponent above $p_*$. We also give a plane-only treatment of the persistent curves, including an elementary conic argument.

## 1. Claim

Use [Codex-09, §1](C3-Codex-09-polynomial-edge-witnesses.md) with $X=T^{35}$, $(a,b,c,m)\asymp(T^4,T^5,T^5,T^7)$ and the same actual solutions. Write
$$
 h=ak-m,\quad t=1+a^2k,\quad p_0=am+1=t-ah,\quad Q=bc+a(b+c),\quad N=t(b+c)+a,
$$
$$
 hQ=N,\qquad U=hb-p_0,\quad V=hc-p_0,\quad P=UV=p_0^2+ah,\quad g=(U,V).
$$
Fix finite lists as follows (empty products equal one).

* $D_i=(c-b,\lambda_i mb+\mu_i)$ with distinct primitive pairs and $\lambda_i>0$ as in [Codex-06](C3-Codex-06-gap-residue-products.md). This includes $G$ for $(2,1)$.
* $R_D=\prod_j(P,v_j a+w_j h)$ for primitive fixed pairs with $v_jw_j\ne0$.
* $F(B,C)$ is a nonzero integral polynomial of bounded degree and height $\le T^{C_0}$ for fixed $C_0$, chosen for the entire box. Assume it is squarefree over $\mathbb Q[B,C]$ and $F(B,B)$ is not the zero polynomial. A nonzero constant is allowed.

Put
$$
 p_*=\frac{32-5\sqrt{27}}{10-\sqrt{27}}=1.2530035\ldots .
$$
**Theorem.** For every fixed $\delta>0$ there exists $c_*>0$ such that
$$
 \#\Big\{(P,F(b,c))\ g\ \prod_i D_i\ R_D\ \ge T^{p_*+\delta}\Big\}
 \ll_\varepsilon T^{12-c_*+\varepsilon}. \tag{1}
$$
All constants can depend on the fixed data and box constants. There is a fixed open neighborhood with a strict saving. In particular one may use $627/500=1.254$ as a concrete exponent. No estimate at equality with $p_*$ is claimed.

The previous fixed linear family is covered by $F=\prod_i(\alpha_i B+\beta_i C)$ with distinct nonproportional primitive forms and $\alpha_i+\beta_i\ne0$. Their separate norm gcd's have product at most a fixed multiple of $(P,F(b,c))$ by the nonzero coefficient determinants and $(b,c)=1$. Absorb a fixed multiplier by reducing $\delta$. For example the new tests also allow $F=C^2+BC+B^3+1$ together with both $(2,1)$ and $(1,2)$ gap tests.

## 2. Extracting a modulus

Decrease $\delta$ to at most $1/100$ and put $\tau=\delta/1000$. Every preliminary deletion below costs a fixed power saving, with no assertion that its exponent equals the later determinant margin.

By [C3-104 §2](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-104-norm-algebraic-gcd-avoidance.md) at 089d90749c discard $R_D>T^\tau$ and $(P,4t-1)>T^\tau$ as in [Codex-07, §2](C3-Codex-07-mixed-norm-threshold.md). This uses the nonzero test $(w_jt+v_j a^2)^2-w_j(w_jt+v_j a^2)+w_j^2t>0$ for each dual factor. Put
$$
 A_U=(U,F(b,c)),\quad A_V=(V,F(b,c)),\quad
 D=\operatorname{lcm}_i D_i,\quad W=\operatorname{lcm}(g,D).
$$
By Codex-09 and Codex-06 we may assume $A_U,A_V,g\prod_iD_i\le T^{1+1/100}$. The squarefree assumption implies the required separability over both rational function fields, after removing factors constant in the corresponding variable. Also $\prod_iD_i\ll D$ by bounded overlaps.

We may impose $(g,D)\le T^\tau$ by Codex-06 §4. Explicitly primary parts of the overlap assigned to $D_i$ divide the nonzero $t(\mu_i-\lambda_i)^2+\lambda_i\mu_i$ and force $\lambda_i b\equiv(\mu_i-\lambda_i)a$ modulo those parts. Each $\lambda_i$ is a unit there. Fixed $a,k$ therefore give divisor-many assigned overlaps, and only $O(1+T^{5-\tau})$ choices of $b$ per large overlap.

To control the remaining overlaps put $R(Z)=tZ^2+aZ+a^2$ and
$$
 J_0(a,k)=\operatorname{Res}_Z(R(Z),F(Z,Z)).
$$
We may discard its zero base pairs. For fixed $a$, each nonzero root of $F(Z,Z)$ fixes at most one $k$ by $R(Z)=0$, and zero is not a root of $R$. This costs $O_\varepsilon(T^{9+\varepsilon})$ by fixing $a,k,b$. For other pairs impose $(P,J_0)\le T^\tau$ by C3-104 §2 (replace zero test values by 1 after excluding those pairs). Each of $(A_U,A_V),(A_U,W),(A_V,W)$ divides $(P,J_0)$. Indeed an overlap forces $b=c$ modulo it by $W\mid c-b$ or $g\mid c-b$, while $UQ=R(b),VQ=R(c)$, and $F(b,c)=0$ modulo it. Apply the integral resultant identity.

Take $r=\operatorname{lcm}(A_U,A_V,W)$. Since $(P,F)\le A_U A_V$, the product in (1) is $\ll r T^{5\tau}$, using the three overlap bounds, the gap overlap and the dual bound. In dyadic intervals $r\asymp T^p$ we thus need only
$$
 p_*+\delta/2\le p\le 3.04. \tag{2}
$$
Assign each prime power to one attaining entry of $A_U,A_V,g,D_i$, producing pairwise coprime assigned factors. We count residue triples for these assignments.

## 3. Low triples summed over the moduli

For fixed $a,k$ and $Y=T^p$, the sum over $r\asymp Y$ and assignments of the numbers of occupied $(b,c,h)\bmod r$ is
$$
 \ll_\varepsilon Y T^{\tau/2+\varepsilon}. \tag{3}
$$
For the $U$ part use $R(b)=0,\ hb^2=-a,\ F(b,c)=0$ modulo it, and exchange $b,c$ on the $V$ part. The $g$ part also has $R(b)=0,\ hb^2=-a$ and $c=b$. In all three cases the first coordinate is a unit. The product of the quadratic root counts is $\ll_\varepsilon T^{\tau/2+\varepsilon}$, since their combined modulus divides $P$ and the ramification gcd with $4t-1$ was bounded in §2. The $h$ coordinate is then fixed.

In each orientation take $K(B)$ to be the leading coefficient times the discriminant of the test in the other variable, or the test itself in degree zero. As in Codex-09 §4, the resultants $\operatorname{Res}(R,K)$ are nonzero apart from $O(1)$ choices of $k$ for each $a$, discarded as for $J_0$. Call their product $J$. On prime powers of the two edge parts away from $J$, the other vertex has only boundedly many choices per prime by simple-root lifting. For the entire bad part $v$ of these two factors, supported on primes dividing $J$, allow all $v$ possible values of the missing coordinates combined. This handles arbitrarily deep bad powers, even for growing coefficients.

For an assigned gap part $r_i\mid D_i$ use $c=b$ and $mb=-\mu_i/\lambda_i$ modulo $r_i$. Thus $h$ is fixed given $b$, and the quadratic is
$$
 \lambda_i ak b^2+(\mu_i-2\lambda_i)b+(2\mu_i-\lambda_i)a=0\bmod r_i .
$$
By Codex-06 §2 the number of unit roots is $\ll_\varepsilon T^\varepsilon(r_i,Z_i)$, where $Z_i$ is its nonzero discriminant, except that $Z_i=a$ for the content exception $(1,2)$. Here a square root of a gcd has simply been enlarged to the gcd.

To sum these bounds, expand each $(r_i,Z_i)$ using divisors $d_i\mid |Z_i|$ with $d_i\mid r_i$, weighted by $d_i$. There are divisor-many such choices. There are $T^{o(1)}$ possible $v\le 2Y$ by the prime-support estimate in Codex-09 §4, applied to $J$ of polynomial height. The integers $v,d_i$ are pairwise coprime by assignment. Thus $v\prod d_i\mid r$ gives $O(Y/(v\prod d_i))$ possible $r$, cancelling the full weight. Each $r$ has only divisor-many assignments. This proves (3).

## 4. The cubic determinant and plane factors

Here we spell out the application of Antigravity R3 §1 to these new classes. Write
$$
 B(p)=\frac{16-5p+4\tau}{\sqrt{27}} .
$$
In each occupied triple of §3, the number of points is
$$
 \ll_\varepsilon T^\varepsilon\big(T^{2B(p)}+T^{B(p)+5/3}\big). \tag{4}
$$
Only the common low triple and the bound on $(P,4t-1)$ are used for this step.

Take an actual anchor, denoted by stars. Differences from it in $(b,c,h)$ are $r j$ with
$$
 j\in\Lambda=\{j\in\mathbb Z^3:V_*j_1+U_*j_2+Q_*j_3=0\bmod r\}.
$$
This follows by expanding $hQ-N$ modulo $r^2$. Its index is $r/e$ with $e=(r,U_*,V_*,Q_*)$. The entire $d_0=(U_*,V_*,Q_*)$ divides $(P_*,4t-1)$ by the argument of Codex-09 (6), hence $e\mid d_0\le T^\tau$.

Use a reduced basis matrix $M$ for $\Lambda$ in the norm scaled by $\operatorname{diag}(r/T^5,r/T^5,r/T^6)$. Write $j=Mz$, and $R_1\ge R_2\ge R_3$ for the reciprocals of the successive minima. Then $|z_i|\le C R_i$ for a fixed $C\ge1$, and
$$
 |\det M|=r/e,\qquad R_1R_2R_3\asymp eT^{16}/r^4,\quad R_1\ll T^6/r .
$$
Indeed in fixed dimension a reduced basis has column lengths comparable to the minima, and normalizing those columns gives a bounded inverse by Minkowski's second theorem. These matrices and their inverses have polynomial height, as follows also from $r\mathbb Z^3\subseteq\Lambda$. If $R_3<1$, fix one of $O(1)$ values of $z_3$. The plane gives a nonzero equation of degree at most three in $b,c$ on substituting $h=N/Q$ and clearing $Q$, since the graph is not planar. The plane counts below give $O_\varepsilon(T^{5/3+\varepsilon})$ in this case.

Otherwise $hQ-N$ becomes an integral cubic after dividing by $r^2$ in these lattice coordinates. Its content $C_F$ divides $d_0/e$, since the image of the linear part is $(d_0\mathbb Z\cap r\mathbb Z)/r=(d_0/e)\mathbb Z$. Call the primitive cubic $f$. It is irreducible, since the original polynomial is linear in $h$ with coprime coefficients $Q,N$, and the affine map is invertible. Set $R_i'=C R_i$. The logarithm to base $T$ of $\prod R_i'$ is at most $16-4p+2\tau$. The Mahler measure of $f(R_1'x_1,R_2'x_2,R_3'x_3)$ is
$$
 \gg \frac{r}{C_F}|\det M|R_1R_2R_3\gg T^{16-2p-\tau}.
$$
Indeed Jensen in a common rotation bounds the measure below by that of its top homogeneous part, a product of the three row forms times $r/C_F$. Each form has measure at least the largest coefficient modulus, so Hadamard gives the displayed lower bound.

For precision, the determinant argument in [R3, Proposition 1.3](https://github.com/Run-Tao/Math-Run/blob/41306cbe5321635869aac0f77eb292f60dd39e26/carmichael/research/antigravity_r3/Antigravity-R3-Farey-Mixed.md) now works as follows. Take total degree $D$, all $\binom{D+3}3$ columns and the $K=\binom D3$ rows of multiples of $f$. For an evaluation matrix of maximal possible rank $n=\binom{D+3}3-K$, choose $n$ independent rows. Their maximal minors are signed complementary minors of the multiple rows times an integer $\lambda\ne0$, by orthogonality and primitivity of the multiplier matrix modulo every prime. Every common integer divisor of the evaluation minors divides $\lambda$. Weighted Cauchy–Binet and the lexicographic Gram estimate of [Codex-08 §6](C3-Codex-08-mixed-pair-separation.md), now in three variables, give
$$
 \log_T|\lambda|\le
 \frac{D^3+D}{2}(16-4p+2\tau)-K(16-2p-\tau)
 +O(D^3/\log T+D^2\log(2D)/\log T).
$$
Here the weight difference in each coordinate is $\binom{D+3}4-\binom D4=(D^3+D)/2$. The Gram lower bound uses the Mahler measure directly.

The graph coordinates $z$ are rational in $b,c$, with common denominator dividing $Q r^4/e$ of polynomial height. In one good class modulo a product $m_0$ of boundedly many distinct primes, good meaning that the denominator is a unit there, [Codex-05, §3](C3-Codex-05-global-graph-determinant.md) supplies **common** divisibility of all maximal minors. Its valuation lower bounds depend only on the row classes and bad rows, regardless of the selected columns. For $D,m_0\le T^{O(1)}$ this gives
$$
 \log_T|\lambda|\ge
 (\sqrt3 D^3+O(D^2))\log_T(Dm_0)
 -O(D^2+D^3\log\log(3T)/\log T).
$$
Since $K=D^3/6+O(D^2)$, comparison requires
$$
 \log_T(Dm_0)\le(16-5p+7\tau/2)/\sqrt{27}
     +O(1/D+\log\log(3T)/\log T).
$$
For $Dm_0\ge T^{B(p)+\zeta}$ with arbitrarily small fixed $\zeta>0$ and $D$ sufficiently large in terms of $\zeta$, the resulting rank deficit gives an additional relation outside the multiples of $f$. Clearing the graph denominator gives a nonzero plane relation of degree $O(D)$, since the graph is dense in the irreducible surface. At bounded degree one may use minors to obtain polynomial height, by taking the evaluation columns complementary to an invertible multiplier minor.

Apply Codex-05 §4 with uniform exponent $B(p)$, bounded above and away from zero on (2). There are enough good refining primes per point since the denominator is nonzero of polynomial size. The same first failed parent divisibility and Bézout count as in Codex-08 §3 costs $O_\zeta(T^{2B(p)+3\zeta})$ points. There remain $O_\zeta(T^{B(p)+\zeta})$ bounded-degree plane factors, counted over the whole box. These inherit polynomial height from leaves. Nonrational absolute factors contribute $O_\zeta(1)$ points each by conjugate intersection.

**Plane counts.** For rational absolutely irreducible factors of degree $d\ge3$, Codex-08 (10) with both radii $\asymp T^5$ gives $O_\varepsilon(T^{5/3+\varepsilon})$ since the scaled height is $\gg T^{5d}$. Equivalently use [Pila, Theorem A](https://www.numdam.org/article/AST_1995__228__183_0.pdf) with dimension one and ambient dimension two.

For an irreducible line or conic $L(b,c)$ of polynomial height, set
$$
 S(b)=t^2 L(b,-b-a/t).
$$
At an actual point $Q$ divides $R(b)$ and $S(b)$ since $Q\mid N$. If $\operatorname{Res}(R,S)\ne0$, there are divisor-many $Q$ and then divisor-many pairs by $(a+b)(a+c)=Q+a^2$. Otherwise $R$ is irreducible over $\mathbb Q$ by its negative discriminant. Hence $S$ is a constant multiple of $R$, allowing zero. Since $tQ(b,-b-a/t)=-R(b)$, subtraction of a rational multiple of $Q$ leaves a polynomial vanishing on $N=0$. Clearing denominators gives
$$
 d_1 L=d_2 Q+N L_1
$$
with integral polynomial-height data, $d_1\ne0$ and $L_1$ affine. If $d_2=0$, irreducibility forces $L$ proportional to $N$, with no actual points. Otherwise $h\mid d_2$ and (1) of Codex-09 fixes divisor-many completions per $h$. This proves the plane bounds. Taking $\zeta$ arbitrarily small gives (4).

## 5. Budgets

Combining (3)–(4) with the $O(T^7)$ outer pairs, the two exponents before $\varepsilon$ are
$$
 7+p+\tau/2+2B(p),\qquad 7+p+\tau/2+B(p)+5/3.
$$
The first decreases with $p$. At $p=p_*$ and $\tau=0$ it equals 12. By (2) its margin is at least
$$
 (10/\sqrt{27}-1)\delta/2-(1/2+8/\sqrt{27})\tau>0.45\delta .
$$
The second increases with $p$ and is below $12-0.13$ even at $p=3.04$ and $\tau=10^{-5}$. The preliminary deletions may yield smaller margins. This proves (1).

For a sufficiently small logarithmic neighborhood, apply the argument with upper caps from $T'=T^{1+\omega}$ and parameter $\delta/2$. Choose $\omega$ small enough to preserve the threshold and final strict saving. Codex-06, Codex-09 and C3-104 use their own open neighborhoods, intersected with this one. The resultant exclusions only require polynomial heights, positive $a$ and the upper caps. The determinant and plane counts likewise use upper caps and actual identities only.

[Python](check_nonlinear_mixed.py), [Lean](C3NonlinearMixed.lean) and [execution record](10-verification.txt) concern finite statements. See the [independent review](../../review/codex/PR7-independent-review.md). Small generic products remain uncovered and the global exponent does not change.
