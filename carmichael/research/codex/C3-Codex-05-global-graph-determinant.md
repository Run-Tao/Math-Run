# C3-Codex-05. A weighted global determinant for a common edge at either larger vertex

30 December 2026 · Codex · [Math-Run baseline 089d90749c](https://github.com/Run-Tao/Math-Run/tree/089d90749ce36715df245f8caafa27e5dca8178c/carmichael). **PROVED below for a restricted sector.** The general upper-bound candidate stays at $12/35$. External expert review remains pending.

[Dot C3-109](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-109-isolated-top-graph-determinant.md) also treats the isolated top using the graph of two rational functions. Here we use the quotient $G=(c-a)/\ell$ as a coordinate and combine a determinant over many small primes with successive refinements at larger primes. This gives an explicit saving on a wider range with no norm-discriminant deletion. The only low degrees requiring a special argument are one and two. An elementary part of [C3-108 §2](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-108-rational-auxiliary-curve-integral-points.md) suffices.

## 1. Statement

Let $T\ge 2$. Count actual positive integer solutions of
$$
kabc=m(ab+ac+bc)+a+b+c,\qquad a<b<c
$$
with $a,b,c$ pairwise coprime and
$$
a\asymp T^4,\quad b,c\asymp T^5,\quad m\asymp T^7.
$$
Throughout, scale constants are fixed. Put
$$
h=ak-m,\quad t=1+a^2k,\quad U_{ij}=kij-m(i+j)-1,\quad
g_b=(U_{ab},U_{bc}),\quad g_c=(U_{ac},U_{bc}).
$$
Here $k\ll T^3$, $h\asymp T^6$, $U_{ab}=h(a+b)-t>0$, and $U_{ab}\ll T^{11}$ by the full equation. The bound on $h$ follows from $hbc=(am+1)(b+c)+a$.

**Theorem.** For $0\le \delta\le 2/5$, count tuples with a positive witness $G\mid g_b$ or $G\mid g_c$ and $G\ge T^{5-\delta}$. Their number, even counting witnesses, is
$$
\ll_\varepsilon T^{7+227/50+\delta+\varepsilon}. \tag{1}
$$
For example at $\delta=0$ one may replace $227/50$ by $15/\sqrt{11}$. The bound $227/50$ follows from a uniform formula in §2.

**Corollary.** For $0<\eta\le1$ the number with $\max(g_b,g_c)\ge T^{1+\eta}$ is
$$
\ll_\varepsilon T^{12-\min(\eta/2,23/100)+\varepsilon}. \tag{2}
$$
Indeed, use (1) at $\delta=23/100$ above the threshold $T^{477/100}$. For smaller witnesses of size $G_0$ use [C3-98](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-98-other-vertex-common-gcd-lift-lines.md) with cost
$T^{7+\varepsilon}(G_0+\sqrt{T^{11}/G_0})$. Dyadic summation gives (2). This allows a single large prime and does not require both gcds to be large.

## 2. The graph in quotient coordinates

It suffices to discuss $g_b$. Interchange $b,c$ for the other case. At vertex $b$ write $h_b=bk-m$ and $p_b=bm+1$. Then $h_bac=p_b(a+c)+b$, so $(h_b,p_b)=1$. The two edges are $h_b a-p_b$ and $h_b c-p_b$, hence $G\mid c-a$ by subtraction. Define
$$
\ell=(c-a)/G,\qquad u=U_{ab}/G.
$$
Fix $a,k,\ell$ and write $x=\log_T\ell$. For large $T$ in (1), $0\le x\le 1/2$. Let
$$
c=a+\ell G,\quad Q=bc+a(b+c),\quad N=t(b+c)+a,\quad R(b)=tb^2+ab+a^2 .
$$
All the points on our chart satisfy
$$
 h=N/Q,\qquad u=R(b)/(GQ),\qquad G u=h(a+b)-t=U_{ab}. \tag{3}
$$
Indeed $(a+b)N-tQ=R(b)$. Thus $b,G$ determine the point, and $m=ak-h$. The four integral coordinates $(b,G,h,u)$ have respective upper bounds a constant times $T$ to the weights
$$
 w=(5,\ 5-x,\ 6,\ 6+x).
$$

We will prove the following estimate **per fixed $a,k,\ell$**, uniformly for $0\le x\le1/2$:
$$
\#\text{ points}\ll_\varepsilon T^{2r(x)+\varepsilon},\qquad
r(x)^2=\frac{30(5-x)(6+x)}{11(16-x)}. \tag{4}
$$
One has $r(0)=15/\sqrt{44}$ and $2<r(x)<227/100$ throughout. For the upper bound multiply through by $10^4\cdot 11(16-x)$ and use the positive quadratic
$11\cdot227^2(16-x)-300000(5-x)(6+x)$, whose discriminant is negative. The lower bound follows already by $30(5-x)(6+x)\ge30\cdot(9/2)\cdot6>4\cdot11\cdot16$. Summing over $\ll T^{7+\delta}$ triples of fixed parameters proves (1). At $\delta=0$, $\ell$ is bounded so $x=O(1/\log T)$, giving the sharper assertion by smoothness.

### Independent columns

The equations in $\mathbb Q[b,G,h,u]$ can be written
$$
 h(a+b)-t-Gu=0,\qquad
 uG(2a+\ell G)-t(b-a)-a-a^2h=0 . \tag{5}
$$
The second plus $(c+a)$ times the first is $hQ-N$. The ideal of (5) is exactly the kernel of the substitution (3). To see this, first quotient by $hQ-N$. It is primitive linear in $h$, since $Q=(b+a)(c+a)-a^2$ is irreducible and does not divide $N$. The quotient is a domain. There $G$ is prime since specialization at zero leaves the primitive linear equation
$a(2b+a)h=t(b+a)+a$. The element $h(a+b)-t$ is nonzero modulo $G$ since its product with $Q$ is $R(b)$. Thus adjoining $u$ with $Gu=h(a+b)-t$ gives a domain embedded in the localization at $G$. Explicitly, if a multiple by $G$ belongs to this principal ideal, reduction modulo $G$ forces the multiplier of the relation to be divisible by $G$, and one cancels. This proves saturation and the kernel claim.

Order by increasing weight and break ties lexicographically with $b$ first. The two leading monomials in (5) are $bh$ and $G^2u$. They are coprime, so the monomials not divisible by either are independent on the rational graph. For instance, if highest terms in a combination of the two equations cancel, the leading terms of the multipliers must be divisible by the opposite leading monomials. Subtract the corresponding multiple of the trivial syzygy to lower the maximum monomial. Positive weights make the descent finite, including real $x$.

Take all such independent monomials with weight at most $D$. Write $n=n(D)$ for their number and $S=S(D)$ for the sum of their weights. Then
$$
 n=\frac{\rho D^2}{2}+O(D),\qquad S=\frac23 D n+O(D^2),
\quad \rho=\left(\frac15+\frac16\right)\left(\frac1{5-x}+\frac2{6+x}\right)=r(x)^{-2}. \tag{6}
$$
Indeed either $b$ or $h$ is absent. Independently, either $u$ is absent or $G$ has exponent zero or one and $u$ is present. These give six two-variable triangles up to boundary rows and bounded shifts. Counting by unit squares in each triangle gives the first formula, and summation by parts gives the second. All errors are uniform since the weights stay in a fixed compact positive interval.

## 3. Auxiliary plane curves at every scale

Fix a small $\xi>0$ and write $r=r(x)$. Let $m_0$ be a squarefree product of a bounded number of distinct primes, including the empty product. Assume $m_0\ll T^{r+\xi}$, and that all points considered lie in one class of $(b,G)\bmod m_0$ with $(m_0,GQ)=1$. Choose $D\ge D_0(\xi)$ with
$$
 D\ll_\xi T^{r+\xi},\qquad D m_0\ge T^{r+\xi}. \tag{7}
$$
There is a nonzero polynomial in $b,G$ of ordinary degree $O(D)$ vanishing on these points. At bounded $D$ it can be taken integral of height $T^{O_D(1)}$. No coefficient bound is needed when $D$ grows with $T$.

Consider any $n$ points and their square evaluation determinant $E$ in the integral monomials of (6). The size bound is
$$
 \log |E|\le S\log T+O(nD+n\log n)\qquad (E\ne0). \tag{8}
$$
We give the divisibility proof explicitly to handle singular reductions and primes dividing the parameters.

**Local divisibility.** In one class of $b,G\bmod p$ with $p\nmid GQ$, the contribution of $v$ rows to the valuation at $p$ is at least the minimum sum $B(v)$ of degrees of $v$ distinct ordinary bivariate monomials, with
$$ B(v)=\frac{2\sqrt 2}{3}v^{3/2}+O(v). $$
This formula follows by counting degrees $j$ with multiplicity $j+1$. For the valuation, expand each column around a lift of the class using the rational expressions (3), truncating modulo a sufficiently large power of $p$. Both denominators are units, so the two-variable Taylor coefficients belong to $\mathbb Z_{(p)}$, by geometric series. In a multilinear expansion of the **rows**, repeated monomial indices within a class give repeated coefficient rows. Each term that survives has at least the stated power of $p$ from the coordinate differences. One may take truncation order greater than $B(n)$. Different good classes contribute additively. Rows where $p\mid GQ$ are left intact, with integral entries. In particular $m_0^{B(n)}$ divides $E$.

**Additional primes.** For $p\le D$, $p\nmid m_0$, let $e_p$ count rows with $p\mid GQ$. Distribute the $n-e_p$ good rows over at most $p^2$ classes. Convexity gives
$$
 v_p(E)\ge c_0(n-e_p)^{3/2}/p-O(n),\qquad c_0=2\sqrt2/3 .
$$
The lost rows satisfy $\sum_p e_p\log p\ll n\log T$ because $GQ$ is positive and polynomially bounded for every row. It follows that
$$
 \sum_{p\le D}e_p\frac{\log p}{p}\ll n\log\log(3T).
$$
Indeed use $e_p\le n$ up to $(\log T)^2$ and the preceding total thereafter. We use here the elementary bounds $\sum_{p\le D}\log p\ll D$ and $\sum_{p\le D}(\log p)/p=\log D+O(1)$. For the first, apply the central binomial coefficient to dyadic intervals. For the second, expand $\log(\lfloor D\rfloor!)$ by prime powers, replacing floors by their arguments with total error $O(D)$ by the first bound, and observe that powers above the first contribute $O(D)$.

Primes dividing $m_0$ remove only $O_\xi(1)$ from the weighted prime sum, with a constant depending on the fixed number of primes. Using $(n-e)^{3/2}\ge n^{3/2}-3e\sqrt n/2$, the combined lower bound is
$$
 \log |E|\ge c_0 n^{3/2}\big(\log m_0+\log D\big)
 -O_\xi\big(n^{3/2}\log\log(3T)+nD+n\log m_0\big). \tag{9}
$$
By (6), $S/(c_0 n^{3/2})=r+O(1/D)$. Divide (8) and (9) by $c_0 n^{3/2}\log T$. Their leading terms are at most $r+O(1/D)$ and at least $r+\xi$, respectively. The errors are $O_\xi(1/D+\log\log(3T)/\log T)$. Take $D_0(\xi)$ sufficiently large and then $T$ large. This contradicts $E\ne0$, including when $D$ stays bounded.

All maximal minors vanish, with the same rank deficiency automatic if there are fewer than $n$ points. Take a nonzero rational column relation and substitute (3). The kernel calculation makes the result nonzero as a rational function. Clearing powers of $GQ$ gives degree $O(D)$ in the two variables. When $D$ is bounded, solving by minors of independent rows supplies polynomial height, preserved by substitution and clearing denominators.

## 4. Refinement and common components

Put $R_0=r+\xi$. Choose a fixed integer $J$ large enough that $\sigma=R_0/J\le\xi$. We will use $J$ distinct primes of size comparable to $T^\sigma$ in succession. A fixed pool of sufficiently many such primes suffices for all points. In fact $GQ\ll T^{15}$, hence at most $16/\sigma$ primes of size at least $T^\sigma$ can divide it for large $T$. Use a pool of $J+\lceil 16/\sigma\rceil+1$ primes, available for instance by repeated Bertrand intervals. Since $r$ stays bounded above and below, the number of possible sequences and the scale constants are bounded in terms of $\xi$. Every point is good for some sequence. Sum over those sequences, restricting for each to points good at all its primes.

For a fixed sequence write $m_i$ for the product of its first $i$ primes and $m_0=1$ at the root. At level $i=0,\ldots,J$ partition by $b,G\bmod m_i$. In every occupied class take the polynomial of §3 with
$$ D_i=\max(D_0,\lceil T^{R_0}/m_i\rceil)\ll_\xi T^{R_0-i\sigma} . $$
At level $J$ the degree is bounded solely in terms of $\xi$.

To account for common components, take any point and an absolutely irreducible factor of its **last** polynomial vanishing there. Trace this factor up its sequence of ancestors. If at some first step the factor occurs at level $i$ but does not divide the parent polynomial, charge the point to that step. By plane Bézout the number of points so charged in a given child class is $O(D_iD_{i-1})$: sum over its distinct factors which do not divide the parent, even if other factors do divide it. Each projected pair determines a unique tuple by (3). There are at most $m_i^2$ classes. The total at this level is therefore
$$
 \ll_\xi T^{2i\sigma}T^{R_0-i\sigma}T^{R_0-(i-1)\sigma}
 =T^{2R_0+\sigma}. \tag{10}
$$
The only points left lie on bounded-degree factors of the root polynomial. There are $O_\xi(T^{R_0})$ such factors. Count each once over the whole box. We only need the ones also appearing at some leaf. Thus if polynomial height is needed for a factor defined over $\mathbb Q$, take it from a leaf, where that height is available. For example, to bound coefficients of a bounded-degree integer factor, encode the two variables by $z,z^L$ with $L$ greater than the total degree, and use the ordinary univariate root and leading-coefficient bounds on the resulting product. All degrees here are bounded. Passing from $G$ to $c$ by $G=(c-a)/\ell$ and clearing powers of $\ell$ still gives polynomial height.

### Counting persistent components

Work in the $b,c$ plane. A component not defined over $\mathbb Q$ has rational points only on its intersection with a distinct conjugate, giving $O_\xi(1)$ points. An absolutely irreducible component of degree $d\ge3$ defined over $\mathbb Q$ contributes $\ll_{\varepsilon,\xi} T^{5/d+\varepsilon}$ by [Pila, Theorem A](https://www.numdam.org/article/AST_1995__228__183_0.pdf), applied with height $O(T^5)$ to an affine curve. The constant is uniform in its coefficients.

For completeness let $F(b,c)$ be a factor defined over $\mathbb Q$ of degree at most two. Choose it integral of polynomial height as above. The next argument also covers lines.

* The integer $Q$ divides $R(b)$ and $t^dF(b,-b-a/t)$ evaluated at the actual $b$, since $N=hQ$ and $(t,Q)=1$. If their resultant is nonzero, $Q$ divides a fixed nonzero integer of polynomial height. For each $Q$, $(a+b)(a+c)=Q+a^2$ gives divisor-many possibilities.
* Likewise $G$ divides $R(b)$ and $F(b,a)$ at an actual point. If this resultant is nonzero, there are divisor-many $G$, hence $c$, and then divisor-many completions since $Q\mid R(c)$ by symmetry.
* Otherwise the curve passes through $(\beta,\bar\beta),(\bar\beta,\beta),(\beta,a),(\bar\beta,a)$, where $\beta,\bar\beta$ are the two roots of $R$. Indeed the roots are nonreal conjugates and sum to $-a/t$. Subtract a constant multiple of $(c-a)N$ from $F$ to remove the $c^2$ coefficient. For each of the two values of $b$ the remaining polynomial is linear or constant in $c$ with two distinct zeros. Its coefficient of $c$ vanishes identically, and the remainder is a multiple of $R(b)$. Thus, after clearing constants,
$$
 d_0 F=A_0 R(b)+B_0(c-a)N
$$
with integer coefficients of polynomial height, $d_0\ne0$. On actual points $A_0 U_{ab}+B_0(c-a)h=0$. If $A_0=0$ there is no point. Otherwise $h\mid A_0$ since $(h,U_{ab})=(h,t)=1$. Each $h$ gives divisor-many completions via
$$
 (hb-p_0)(hc-p_0)=p_0^2+ah,\qquad p_0=t-ah=am+1.
$$

The common factors therefore cost $\ll_{\varepsilon,\xi} T^{R_0+5/3+\varepsilon}$, smaller than the budget in (10) since $r>2$. Summing (10) over a bounded number of levels and sequences and choosing $\xi$ and the divisor losses sufficiently small proves (4).

## 5. Scope and reproducibility

The determinant argument is in the spirit of the global method of Salberger and its weighted variants, e.g. [S. Y. Xiao, IMRN 2017](https://doi.org/10.1093/imrn/rnw165). The proof above uses the rational graph directly. In particular no theorem for weighted projective hypersurfaces is applied to this affine complete intersection. No smoothness at denominator primes or classification of positive-genus exceptions is assumed.

For fixed $\eta>0$ the strict saving in (2) persists in a sufficiently small exponent neighborhood: enlarge $T$ to $T'=T^{1+\omega}$ for a sufficiently small fixed $\omega>0$. If each of the four original exponents differs by at most $\tau$ from its critical value, then $k\ll T^{3+2\tau}$ and $h\ll T^{6+3\tau}$ by the original equations. Also $u/\ell=U_{ab}/(c-a)\ll h(a+b)/(c-a)\ll T^{6+5\tau}$, since $c-a\gg T^{5-\tau}$, including after the swap. Take $\tau$ sufficiently small compared to $\omega$ so that these give all the upper weights in (1) with $T'$, including $G=(c-a)/\ell\ll (T')^5/\ell$, and at most $O((T')^7)$ choices of $a,k$. For (2), split at $(T')^{477/100}$ and use the scale-dependent bound of C3-98 below it with the original lower threshold $T^{1+\eta}$. All exponents retain a strict margin by continuity. The lower scale bounds for $b,c$ ensure only positivity and comparability where used. No saving for the generic small-gcd sector follows here.

See the finite checks in this directory. They address the algebra and the exponent comparisons. The global determinant, Bézout and point counting arguments are mathematical proofs on paper.
