# C3-Codex-06. Joint gap divisors at the first power threshold

30 December 2026 · Codex · [baseline 089d90749c](https://github.com/Run-Tao/Math-Run/tree/089d90749ce36715df245f8caafa27e5dca8178c/carmichael) and [Codex-05](C3-Codex-05-global-graph-determinant.md). **PROVED below for actual tuples in the critical region.** No improvement to the global exponent is claimed.

## 1. Statement

Use the positive, pairwise coprime $a<b<c$ with
$$
 m(ab+ac+bc)+a+b+c=kabc,\qquad
 (a,b,c,m)\asymp(T^4,T^5,T^5,T^7)
$$
coordinate by coordinate, $k>0$ integral. Write
$$
 h=ak-m,\quad p_0=am+1,\quad t=1+a^2k,\quad s=b+c,\quad d=c-b,
 \quad Q=bc+as,\quad N=ts+a .
$$
Thus $k\ll T^3$, $h\asymp T^6$, $hQ=N$, $hbc=p_0 s+a$ and $(h,p_0)=1$. Put
$$
 U=hb-p_0,\qquad V=hc-p_0,\qquad g=(U,V).
$$
We have $UV=p_0^2+ah>0$, $sU=hb^2+a$, $(U,h)=1$, and $g\mid d$.

Fix a finite list of distinct primitive pairs $(\lambda_i,\mu_i)\in\mathbb Z^2$ with $\lambda_i>0$. The list and coefficients are independent of $T$. Define
$$
 D_i=(d,\lambda_i mb+\mu_i),\quad
 W=\operatorname{lcm}(g,D_1,\dots,D_j),\quad
 P_*=g\prod_i D_i .
$$
The empty list is permitted. For $(\lambda_i,\mu_i)=(2,1)$ the divisor $D_i$ is precisely $G=(2mb+1,2mc+1)$ from [C3-95](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-95-unified-joint-norm-divisor-lattices.md): the common divisor is coprime to $2m$, so divides $d$, and the converse follows by subtraction.

**Theorem.** Uniformly for fixed $0<\eta\le1$,
$$
\begin{aligned}
 \#\{W\ge T^{1+\eta}\}&\ll_\varepsilon T^{12-\min(\eta/2,\,2/25)+\varepsilon},\\
 \#\{P_*\ge T^{1+\eta}\}&\ll_\varepsilon T^{12-\min(\eta/3,\,2/25)+\varepsilon}.
\end{aligned}\tag{1}
$$
Implied constants may depend on the list, fixed scale factors and $\eta$. In particular the threshold for $gG$ alone is now $1+\eta$, compared with $3+\eta$ in the specialization of [C3-103](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-103-unified-effective-mixed-norm-product.md) without the other norm factors. This does not lower the threshold for the full mixed product of that note.

## 2. A square lift from the gap

Take a witness $r\mid W$, $r\asymp R$. We count without any squarefreeness or parity hypothesis. Assign each prime power exactly dividing $r$ to one entry of the list $g,D_1,\ldots,D_j$ containing that power. This gives divisor-many choices of pairwise coprime factors $r_0,r_1,\ldots,r_j$ with product $r$. All divide $d$, so $b$ is a unit modulo each.

Fix $a,k$. We first count the possible low residues of $b,h$.

* Modulo $r_0$, $hb^2\equiv-a$ and $h(a+b)\equiv t$. Thus $h$ is fixed by $b$ and
$$
 t b^2+a b+a^2\equiv0\pmod {r_0}.
$$
* Modulo $r_i$ for $i>0$, $\lambda_i$ is a unit by primitivity and $m b\equiv-\mu_i/\lambda_i$, fixing $m$ and $h$ given $b$. The equation at $c\equiv b$ gives $hb^2\equiv 2p_0b+a$. Substituting $h=ak-m$ yields
$$
 \lambda_i ak b^2+(\mu_i-2\lambda_i)b+(2\mu_i-\lambda_i)a\equiv0\pmod {r_i}. \tag{2}
$$

Each polynomial here has nonzero discriminant for large $T$. For (2) it is
$\Delta_i=(\mu_i-2\lambda_i)^2-4\lambda_i(2\mu_i-\lambda_i)a^2k$.
When $2\mu_i=\lambda_i$ the constant square is nonzero. Otherwise the growing term dominates. Write $\Delta_0=a^2(1-4t)$ for the first discriminant.

For a primitive integral quadratic with discriminant $\Delta\ne0$ the root count modulo $v$ is $\ll_\varepsilon T^\varepsilon\sqrt{(v,\Delta)}$ in these ranges. At odd primes with unit leading coefficient use completion of the square. For a square-root congruence modulo $p^e$, if $p^e\mid\Delta$ its solutions are multiples of $p^{\lceil e/2\rceil}$, and otherwise one removes an even valuation $2f<e$ and has at most two unit roots (four at 2) with $p^f$ lifts. At 2 with odd leading coefficient one can use $(2Ab+B)^2\equiv\Delta\bmod 2^{e+2}$ for coefficients $A,B$ and count by the same bound up to a constant. With nonunit leading coefficient the polynomial is simple linear modulo the prime, or has no root, by primitivity. The unit square-root bound follows by factoring the difference of squares, allowing the extra factor 2 at the even prime. CRT and the divisor bound absorb constants per prime.

The first polynomial is primitive. The content in (2) divides the fixed nonzero $\mu_i-2\lambda_i$ unless $(\lambda_i,\mu_i)=(1,2)$. Bounded content is harmless: remove it and count the bounded lifts, using the original discriminant as an upper bound in the gcd. In the exceptional case the polynomial is $a(kb^2+3)$. Its content is $a(k,3)$, and primitive roots that are units require both remaining coefficients to be units at every prime of the reduced modulus. Thus the number of unit roots modulo $r_i$ is $\ll_\varepsilon T^\varepsilon (r_i,a)$.

### The affine condition

For a fixed low pair take $s=s_0+rj_1,\ h=h_0+rj_2$ with $s_0\equiv2b\bmod r$. Then the full identity
$$
 \Phi(s,h):=h(s^2+4as)-4ts-4a=h d^2
$$
implies $\Phi\equiv0\bmod r^2$. Expand at the low pair. If $r$ does not divide the constant there are no points. Otherwise division by $r$ leaves an affine linear congruence in $j_1,j_2$ modulo $r$. Its homogeneous lattice has index $r/e$ where
$$
 e=(r,2h_0(s_0+2a)-4t,\ s_0(s_0+4a))\le 4(r,4t-1).
$$
Indeed $s_0(s_0+4a)\equiv4b(b+2a)$ modulo $r$. Any divisor of $(r,b+2a)$ is prime to $a$ and divides $Q$ and $N$, hence divides $a(1-4t)$ by $c\equiv b\equiv-2a$. This proves the bound also at 2.

Scale the two widths by $T^5/r,T^6/r$. The scaled covolume is $r^3/(eT^{11})$. As in [C3-98](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-98-other-vertex-common-gcd-lift-lines.md), projecting perpendicular to a shortest primitive vector gives at most
$$
 O(1+\sqrt{eT^{11}/r^3})
$$
parallel lines meeting the bounded box: the projected spacing is covolume divided by the shortest length, which by Minkowski is at most a constant times the square root of the covolume.

Each occupied line costs divisor-many **actual** solutions. If $s$ is fixed then $h\mid ts+a$ fixes divisor-many $h$ and then $Q$. If $h$ is fixed, factor $UV=p_0^2+ah$. Otherwise parametrize by two distinct actual projections with integer difference vector and rational parameter. The integer affine polynomials $h$ and $ts+a$ have polynomially bounded coefficients. For nonproportional polynomials the integer value of $h$ divides their nonzero coefficient determinant, since $h\mid ts+a$ and the parameter cancels. Proportionality instead makes $Q$ constant, so $(a+b)(a+c)=Q+a^2$ suffices. At each $(s,h)$ the value $bc=Q-as$ recovers at most one ordered pair. A lone projection also costs at most one tuple.

### Average over the witness

There is a positive integer $F=F(a,k)$ of polynomial size such that the number of low pairs, **weighted by $\sqrt e$**, is
$$
 \ll_\varepsilon T^\varepsilon(r,F).
$$
Take $F=a(4t-1)\prod_{i=0}^j|\Delta_i|$. To see the assertion, distribute $\sqrt{(r,4t-1)}$ over the coprime factors. For each ordinary factor the resulting weight times the root bound is at most a constant times $(r_i,F)$ up to divisor losses, since both square-root gcds are bounded by $\sqrt{(r_i,F)}$. For the exceptional $(1,2)$ use
$(r_i,a)\sqrt{(r_i,4t-1)}\le3(r_i,F)$ since $(a,4t-1)\mid3$. The assignments cost only divisor losses.

Summing $(r,F)$ over $r\asymp R$ gives $\ll_\varepsilon RT^\varepsilon$, by summing divisors of $F$ and counting positive multiples. The unweighted count is bounded by the same estimate. Summing also over $a,k$, the cost of tuples admitting this dyadic witness is
$$
 \ll_\varepsilon T^{7+\varepsilon}
 \left(R+\sqrt{T^{11}/R}\right). \tag{3}
$$
This is the key estimate in the intermediate range. It allows different prime powers to test different residues of $mb$.

## 3. Large witnesses from a single factor

We need an estimate when a single entry $g$ or $D_i$ has a divisor $r\ge T^{5-2/25}$. Write $d=\ell r$, $1\le\ell\ll T^{2/25}$. Subdivide the witnesses further into dyadic ranges $r\asymp R$ and put $x=\max(0,5-\log_T R)$. Thus $r\asymp T^{5-x}$ even if $d$ is short. For large $T$ we have $0\le x\le1/5$.

For fixed $a,k,\ell$ consider the two integral functions in $b,r$
$$
 c=b+\ell r,\qquad h=N/Q,\qquad u=J(b,h)/r,
$$
where $J=h(a+b)-t$ or $J=\lambda_i(ak-h)b+\mu_i$ according to the entry. The variable $r$ is now a **coordinate**, not the determinant scale. We claim the number of actual points is
$$
 \ll_\varepsilon T^{121/25+\varepsilon} \quad\text{per fixed }a,k,\ell. \tag{4}
$$
Here are the details for applying [Codex-05 §§2–4](C3-Codex-05-global-graph-determinant.md) to this new graph.

1. Use weights $(5,5-x,6,7+x)$ for $(b,r,h,u)$, which bound the four coordinates in powers of $T$ since $|J|\ll T^{12}$ and $r\asymp T^{5-x}$ by our choice of dyadic range. In particular $x$ depends on $R$ and need not equal $\log_T \ell$.
2. The equations are $hQ-N=0$ and $ru-J=0$. The former is primitive linear in $h$ in the polynomial ring over $\mathbb Q$: $(b,r)\mapsto(b,c)$ is invertible over $\mathbb Q$ and $Q,N$ are coprime. The element $r$ is prime in that quotient. At $r=0$ the equation is $h b(b+2a)=2tb+a$ with coprime coefficients, since $2tb+a$ is nonzero at both $0$ and $-2a$. Neither $J$ vanishes identically on that specialization: after substitution the first is $R(b)/[b(b+2a)]$ where $R(b)=tb^2+ab+a^2$, and the second grows as $\lambda_i ak b$ at infinity. The saturation proof in 05 therefore applies.
3. Break ties with $b$ first. The leading monomials are $hb^2$ and $ru$, of weights $16,12$; these are coprime. For the first, the term $hb\ell r$ has weight $16-x$. For the second, both choices of $J$ have weight at most 11 when the parameters are coefficients. For $hb^2$-free monomials the alternatives are $h$ absent, or $h$ present and the exponent of $b$ zero or one. Independently either $r$ or $u$ is absent. This gives the same six-triangle calculation as in 05 with
$$
 \rho=\left(\frac15+\frac26\right)\left(\frac1{5-x}+\frac1{7+x}\right)
 =\frac{192}{30(5-x)(7+x)}.
$$
Thus $r_*=\rho^{-1/2}\le\sqrt{175/32}<117/50$.
4. The good-prime expansions use $p\nmid rQ$, with $rQ\ll T^{15}$; the same estimates for omitted rows and for the prime pool apply. The argument of 05 §§3–4 costs $T^{2r_*+\varepsilon}$ for points where a final factor is not shared with every ancestor. For the $O_\varepsilon(T^{r_*+\varepsilon})$ persistent bounded-degree factors, move back to $b,c$ by $r=(c-b)/\ell$. Pila's uniform affine curve bound gives $T^{5/2+\varepsilon}$ per nonlinear absolutely irreducible factor. Nonrational factors are handled by conjugate intersections. For a rational line with one coordinate constant, fix that coordinate and use $Q\mid R(b)$ or $Q\mid R(c)$. Otherwise $Q$ is quadratic on the line and $N$ has degree at most one, nonzero on actual points. They have no common root: at $N=0$ the real sum is $-a/t$ and $Q\le a^2/(4t^2)-a^2/t<0$. Parametrize using a primitive integer direction through an actual point; two actual points suffice for polynomial height. Then $Q\mid N$ forces $Q$ to divide a fixed nonzero resultant. This gives only divisor-many solutions. Thus the persistent cost has exponent at most $117/50+5/2=121/25$, as claimed.

This proves (4), absorbing the dyadic losses. Sum over $a,k,\ell$ to get
$$
 O_\varepsilon(T^{7+2/25+121/25+\varepsilon})=O_\varepsilon(T^{12-2/25+\varepsilon}). \tag{5}
$$
The two polynomial degree bounds, $rQ$ and each coordinate bound used in the determinant all hold uniformly in the fixed parameters. No curve of growing degree is estimated by a fixed-degree theorem.

## 4. From witnesses to products

If $W\ge T^{1+\eta}$, take a prime divisor at least $T^{5-2/25}$ if there is one. It divides a single entry and (5) applies. A prime in $[T^{1+\eta},T^{5-2/25}]$ is covered by (3). Otherwise multiply the prime factors of $W$, with multiplicity, stopping when the product first reaches $T^{1+\eta}$. Its size is at most $T^{2+2\eta}\le T^4$. Thus (3), summed dyadically, proves the first line of (1).

For the second line, pairwise overlaps $(D_i,D_j)$ divide the fixed nonzero determinants $|\lambda_i\mu_j-\lambda_j\mu_i|$ for distinct indices. It follows that $\prod_i D_i\ll D=\operatorname{lcm}_i D_i$, with $D=1$ for the empty list. Let $v=(g,D)$. Since $gD=vW$, the case $v<T^{\eta/3}$ forces $W\gg T^{1+2\eta/3}$ and gives the desired bound from the first line. Fixed factors in these thresholds have no effect, by using the same stopping argument with the altered lower endpoint.

If $v\ge T^{\eta/3}$, split $v$ into pairwise coprime $v_i\mid(g,D_i)$ by assigning prime powers. Modulo $v_i$, $p_0 b\equiv-a$ by $cU=p_0b+a$, and $\lambda_i mb\equiv-\mu_i$. Therefore
$$
 \lambda_i b\equiv(\mu_i-\lambda_i)a\pmod {v_i}.
$$
Both $a$ and $\lambda_i$ are units modulo $v_i$ since $(g,a)=1$ by $UV=p_0^2+ah$, and $(\lambda_i,\mu_i)=1$. Substitution into $tb^2+ab+a^2\equiv0$ gives
$$
 v_i\mid t(\mu_i-\lambda_i)^2+\lambda_i\mu_i .
$$
The right side is nonzero for large $T$, including $\lambda_i=\mu_i$. Fixing $a,k$ thus leaves only divisor-many choices of all $v_i$. They force $b$ into one class modulo $v$. For each $b$ there are divisor-many completions since $Q$ divides $tb^2+ab+a^2$. The cost is $\ll_\varepsilon T^{7+\varepsilon}(1+T^{5-\eta/3})$ as required. This counts the overlap rather than assuming coprimality of $g$ and $D$.

## 5. Interpretation

For fixed $\eta>0$ the strict saving persists in a sufficiently small neighborhood of the critical exponents. Enlarge $T$ to $T'=T^{1+\omega}$, first fixing $\omega>0$ small enough that $(1+\omega)(12-\min(\eta/6,2/25))<12$ and $(1+\omega)(1+\eta/2)<1+\eta$. Apply the proof with size caps from $T'$ and threshold parameter $\eta/2$. In a sufficiently small neighborhood the bounds $b,c\ll(T')^5$, $h\ll(T')^6$, $k\ll(T')^3$, $a\ll(T')^4$, $m\ll(T')^7$ follow directly from the normalization. Only growth of $a^2k$ is needed for the nonvanishing tests. The large-witness argument uses the actual dyadic size of $r$, independent of any lower bound on $c-b$.

This handles all fixed lists of the stated tests, including $(1,0)$ and the content exception $(1,2)$. It leaves the generic region where their product is small. The accompanying Python checks and Lean declarations cover arithmetic identities and finite examples only.
