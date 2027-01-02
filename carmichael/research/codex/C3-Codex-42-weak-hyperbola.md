# Codex 42 · Automatic hyperbola covers and a fixed-lift bound

2 January 2027. **PROVED restricted estimates.** Construction and proof by the Codex inspirer subagent, independently checked by Codex and a separate reviewer. The fixed-lift estimate below is uniform in the actual physical factors and the residue, including at composite moduli. The full short-window estimate remains open.

## 1. Result

Use [Note 39](C3-Codex-39-weak-conic-rigidity.md) and [C3-543](https://github.com/Run-Tao/Math-Run/blob/08714a4ec4a2ef1066f67656501a6cec4f091403/carmichael/research/2027-01-02/C3-543-c-local-shifted-reciprocal-centered-square-axes.md). Write $\preceq$ for a bound allowing $Z^\epsilon$ for every $\epsilon>0$. Fix coprime actual $b\asymp Z^{15},c\asymp Z^{17}$, put $q=bc$, $P=bc^2$, and take distinct $a_1,a_2\asymp A=Z^{13}$ with $(a_1a_2,q)=1$. Write $L=a_1a_2,\ H=a_1+a_2,\ d=a_2-a_1$. The weak conditions for an integer lift $\delta$ and $x\bmod c$ are
$$
 qt=L\delta-d,\qquad
 x\equiv (tb+H\delta)/L+\delta/b\bmod c,\qquad |\delta|\ll Z^{18}.
$$
There is no use of individual full equations. Let $N_{bc}(\delta,x)$ count these label pairs. Then
$$
 \boxed{N_{bc}(\delta,x)\preceq1,\qquad
       \sum_{x\bmod c} N_{bc}(\delta,x)\preceq Z^{7/2}.}           \tag{1}
$$
The first bound uses an automatically generated polynomial of bidegree at most $(2,2)$ and a second determinant on each irreducible factor. The power $7/2$ and an intermediate $Z^1$ estimate follow from elementary approximations and factorizations in §2.

Choose an inverse $\bar b$ modulo $c$ and put $V=q\bar b,\ U=1-V\bar b$. Thus $V\equiv c\bmod c^2$, $V\equiv0\bmod b$, $V^2\equiv0\bmod P$, and $U$ is a unit modulo $P$. The weak conditions are equivalent to
$$
                  (\delta-Vx)(L+V H)\equiv U d\bmod P.           \tag{2}
$$
Indeed modulo $b$ this is the raw condition, and modulo $c$ it recovers the other raw factor. Subtract $d$ from $\delta L$, substitute $qt$ and divide the $c^2$ condition by $c$ to get the stated residue, using $L\delta\equiv d\bmod c$.

Put $h=(\delta-Vx,P)$, $N=P/h$. If $h\nmid d$ there is no solution. Otherwise $h\le |d|\ll A$. Lift $U/((\delta-Vx)/h)\bmod N$ to an integer $\eta$ coprime to $P$. Such a lift exists by prescribing a unit also at the primes of $P$ absent from $N$. With $X=a_1,Y=a_2$, (2) implies
$$
 f(X,Y)=hXY+\alpha X+\beta Y\equiv0\bmod P,\qquad
 \alpha=hV+\eta,\quad\beta=hV-\eta.                              \tag{3}
$$
Both $\alpha,\beta$ are units since every prime of $P$ divides $V$. The raw content $h_0=(\delta,q)=(d,q)$ divides $h$, and equality need not hold. In fact $L+VH$ is a unit modulo $P$, so $h=(d,P)$ on solutions. For example $b=11,c=14,a_1=1,a_2=5$ have $h=4$ and $h_0=2$ at the corresponding lift and residue.

## 2. Two elementary automatic covers

First fix $x$. When $h\le Z^{12}$, partition each axis of the square of residues modulo $N$ into respectively $\lceil Z^{12}\rceil,\lceil Z^{12}/h\rceil$ intervals. By pigeonholing successive multiples of $(V,\eta)$ choose
$$
 1\le\lambda\ll Z^{24}/h,\qquad R\equiv\lambda V,\quad S\equiv\lambda\eta\bmod N,
 \qquad |R|\ll Z^{37}/h,\quad |S|\ll Z^{37}.
$$
Now $\lambda L+RH-Sd/h=N j$ for an integer $|j|\ll Z$. For each $j$,
$$
      (h\lambda X+hR-S)(h\lambda Y+hR+S)
        = h\lambda Pj+(hR)^2-S^2.
$$
The right side reduces to $-\lambda^2\eta^2\bmod N$ and is nonzero as $\lambda^2<N$ for large $Z$. This gives $\preceq1$ labels per level. For $h>Z^{12}$ there are $O(Z)$ nonzero multiples $d$ of $h$ in range. Apply [Note 39 §2](C3-Codex-39-weak-conic-rigidity.md) for fixed $b,c,d,\delta,x$. This proves the intermediate bound $N_{bc}(\delta,x)\preceq Z$ for all contents.

Next discard the $x$ condition and use $h_0$, $N_0=q/h_0$. For $h_0\le Z^{19/2}$ choose $1\le\lambda\ll Z^{19/2}/h_0$ with $S\equiv\lambda/(\delta/h_0)\bmod N_0$, $|S|\ll Z^{45/2}$, by one-dimensional pigeonholing. Then
$$
 \lambda L-Sd/h_0=N_0 j,\quad |j|\ll Z^{7/2},\qquad
       (h_0\lambda X-S)(h_0\lambda Y+S)=h_0\lambda qj-S^2 .
$$
Again the right side is nonzero modulo $N_0$ since $\lambda^2<N_0$. Hence $\preceq1$ choices per level.

For larger $h_0$ write $d=h_0 e\ne0$, $|e|\ll A/h_0$. The congruence $(\delta/h_0) X(X+d)\equiv e\bmod N_0$ has both $e$ and $\delta/h_0$ units there on every solution. Completing the square gives
$$
        (2X+d)^2\equiv e(\delta/h_0)^{-1}(d\delta+4)\bmod N_0 .
$$
With $F_e=(N_0,d\delta+4)$, this gives $\preceq1+A\sqrt{F_e}/N_0$ choices of $X$. Indeed at $p^a\Vert N_0$ a zero right side requires divisibility by $p^{\lceil a/2\rceil}$. A nonzero right side admitting a square has even valuation $2t<a$. Divide by $p^{2t}$ and use at most four unit square roots modulo $p^{a-2t}$, giving classes of stride $p^{a-t}$ for $2X+d$. The unit-root bound follows by factoring a difference of squares, with at most one lost bit at 2. Passing to $X$ loses at most a factor 2 in the combined stride.

For each $F\mid N_0$ compatibility of $F\mid h_0\delta e+4$ forces $(F,h_0\delta)\mid4$. Thus
$$
 \sum_{0<|e|\ll A/h_0}\sqrt{F_e}
 \preceq \sqrt{N_0}+A/h_0 .
$$
This follows by summing $\sqrt F(1+A/(h_0 F))$ over the divisors. The total is $\preceq A/h_0+A/\sqrt{N_0}+A^2/q\preceq Z^{7/2}$ because $Z^{19/2}<h_0\ll A$. This completes the second assertion of (1).

## 3. A small-box lemma for (3)

We prove a slightly more general statement. Let $A$ grow, $P\gg A^{18/5+\tau}$ for fixed $\tau>0$, $P$ of polynomial size in $A$. Let $0<h\ll A$ and $(\alpha\beta,P)=1$. The number of pairs of units modulo $P$, represented by integers $|X|,|Y|\ll A$ satisfying (3), is $\ll_\epsilon A^\epsilon$.

At each prime of $P$ change the second variable to $W=h+\alpha/Y$. Then $XW\equiv-\beta\bmod P$ in the local sense. For the rectangle $\mathcal V_{s,t}$ spanned by $X^iY^j$, $0\le i\le s,\ 0\le j\le t$, the transformed polynomial is
$$
     \mathcal T_t G=(W-h)^t G(X,\alpha/(W-h)).
$$
This is an invertible local integral basis change since $\alpha$ is a unit. It multiplies evaluations by local units. It respects products when the second degrees are added. In particular $\mathcal T_1 f=\alpha(XW+\beta)$.

Use the nine columns of $\mathcal V_{2,2}$. After this change, group by $i-j$, replacing matched powers $(XW)^k$ by $(XW+\beta)^k$ after factoring the unmatched power of $X$ or $W$. This is triangular, so every nine-row determinant is divisible by
$$
              P^{b(2,2)}=P^5,\qquad
 b(s,t)=\sum_{i=0}^s\sum_{j=0}^t\min(i,j).
$$
Its absolute value is $O(A^{18})$. Thus it vanishes for large $A$. There is a nonzero integral polynomial in this rectangle vanishing on all solutions, including when fewer than nine points occur. Its height is polynomial by minors. Take each primitive irreducible factor $G$ over $\mathbb Q$ separately. The factors have polynomial height by fixed-degree coefficient norm comparison and Gauss's lemma.

Write $i,j$ for the partial degrees of $G$. A fixed coordinate permits at most one other coordinate in our box. In (3) the right side after isolating that coordinate is a unit, forcing its coefficient to be a unit at any solution. If $i=j=1$ and the $XY$ coefficient is nonzero, factoring the affine bilinear equation gives a fixed nonzero product by irreducibility. This gives the required divisor bound. In the remaining cases it suffices to prove a bounded point count.

## 4. The content on the modular hyperbola

Let $C$ be the part supported at primes of $P$ of the content of the integral Laurent polynomial
$$
               (\mathcal T_j G)(X,(Pz-\beta)/X).
$$
At a prime of $P$ use $e$ for the difference of exponents, $-t\le e\le s$, and $m_e=\max(0,-e)$. A local integral basis for the transformed rectangle $\mathcal V_{s,t}$ is
$$
             X^e(XW)^{m_e}(XW+\beta)^k,\qquad
              0\le k\le\min(s-e,t)-m_e .                       \tag{4}
$$
The apparent negative powers cancel. This basis is triangular in matched powers. Under the Laurent substitution the images are $X^e(Pz-\beta)^{m_e}P^k z^k$. Consequently if $g_{e,k}$ are the coefficients of $\mathcal T_j G$ in (4), then
$$
 v_p(C)=\min_{e,k}\{v_p(g_{e,k})+k v_p(P)\}\qquad(p\mid P).
$$
In each $e$ the common factor is primitive with unit constant term. The different $e$ are independent. Primitivity gives $C\mid P^{\min(i,j)}$.

Let $M=C/(C,P)$. We have
$$
        G\equiv f W_1\bmod C,\qquad
        W_1\equiv \xi f\bmod M\quad\text{if }i=j=2,             \tag{5}
$$
where $W_1$ has bidegrees at most $(i-1,j-1)$ and $\xi$ is a scalar. In fact, the $k=0$ terms are divisible by $C$ locally and the $k=1$ terms by $M$. Divide the remaining terms by $XW+\beta$ in the transformed basis. For $(2,2)$ the only $k=2$ term is a scalar times $(XW+\beta)^2$. Undo the transformations using their product rule, absorbing unit factors of $\alpha$. Combine the local assertions by CRT.

Set $B_G=\|G(A X,A Y)\|$ in the maximum coefficient norm. We claim the following bounds for the remaining cases.
$$
 \frac C{B_G}\ll
 \begin{cases}
  1 &(1,1)\text{ with zero mixed coefficient},\\
  P/A^3 &(2,1),(1,2),\\
  P/A^{5/2} &(2,2).
 \end{cases}                                                    \tag{6}
$$
For a line, $W_1$ is constant and the zero mixed coefficient gives $C\mid h[X]G$, so $C\ll B_G$. For $(2,1)$ a nonzero top coefficient gives $B_G\ge A^3$ and $C\le P$. If it vanishes then $C\mid h[X^2]G$ by (5), again sufficient. Exchange $X,Y$ for $(1,2)$.

For $(2,2)$ write
$$
 G=aX^2Y^2+b_1X^2Y+b_2XY^2+d_1X^2+eXY+d_2Y^2+g_1X+g_2Y+l .
$$
Suppose $C$ exceeds a sufficiently large fixed multiple of $P B_G/A^{5/2}$. Then $l=0$ by (5), and $M\ge C/P$ exceeds the same multiple of $B_G/A^{5/2}$. Also $M^2\mid C$. Write $W_1=rXY+sX+tY+w$. The following four integers are divisible by $M^2$.
$$
 \begin{array}{ll}
 b_1^2-4ad_1,&b_2^2-4ad_2,\\
 2ag_1-b_1 e+2d_1 b_2,&2ag_2-b_2 e+2d_2 b_1 .
 \end{array}                                                     \tag{7}
$$
Indeed modulo $C$ the first is $(\alpha r-hs)^2$ and the third is
$$
                   (\alpha r-hs)(h w-\alpha t+\beta s).
$$
Both factors are divisible by $M$ by (5). The other two follow by symmetry. The first row of (7) has size $O(B_G^2/A^6)$ and the second $O(B_G^2/A^5)$. Therefore all four integers vanish.

If $a\ne0$, put
$$
 L_0=XY+(b_1X+b_2Y)/(2a),\qquad E_0=e-b_1 b_2/(2a).
$$
The four identities now give $G=L_0(a L_0+E_0)$, contradicting irreducibility. If $a=0$ then $b_1=b_2=0$, and $d_1\ne0$. Reducing the coefficients of $X^2Y^2,X^2Y,X^2$ in (5) gives $hr\equiv0$, $\alpha r+hs\equiv0$, $d_1\equiv\alpha s\bmod C$. Hence $C\mid h^2 d_1$ and $C\ll B_G$, also a contradiction. This proves (6). No division by $h$ modulo a prime of $P$ was needed.

## 5. The second determinant

Here is the arithmetic and size comparison in detail. It is a rectangular variant of [Note 28 §§2–3](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-28-integral-curve-quotient.md). Use $n=10$, $\mathcal V=\mathcal V_{n,n}$, $\mathcal V'=\mathcal V_{n-i,n-j}$, $N'=\dim\mathcal V'$, $N_*=\dim\mathcal V-N'$. The relations from $G$ in the big rectangle are precisely $G\mathcal V'$ by additivity of partial degrees. At $N_*$ solution points on $G$, let $Z_0$ be the evaluation matrix in the big rectangle and $D_G$ the multiplication matrix from the small rectangle. Then $Z_0D_G=0$. If the evaluation has full row rank, its maximal minors are the complementary maximal minors of $D_G$ times a common nonzero rational scalar $\lambda$ with the usual complementary signs. This follows by taking exterior powers of the image and its annihilator.

**Lower bound.** We claim
$$
      \lambda\in P^{b(n,n)-b(n-i,n-j)}C^{-N'}\mathbb Z .          \tag{8}
$$
Away from $P$, the primitive $G$ has nonzero reduction, so multiplication is injective over the residue field and has a unit maximal minor. At a prime of $P$, perform the reciprocal changes in both spaces. Their determinants and all extra row factors are local units. Then replace (4) in each rectangle by the same columns divided by $P^k$. The corresponding basis matrices $T,T'$ have determinants equal to local units times $P^{-b(n,n)}$ and $P^{-b(n-i,n-j)}$. Evaluations are integral locally because $P\mid XW+\beta$ at actual points in the local ring.

The multiplication matrix in the new bases, divided by $C$, is integral with full column rank modulo the prime. Indeed, the new bases map under the Laurent substitution to
$$
              X^e(Pz-\beta)^{m_e} z^k .
$$
Their reductions are linearly independent since $\beta$ is a unit. Each span is saturated in the local Laurent ring, as one sees by clearing the least power of the prime and reducing a putative nonintegral combination. The transformed multiplier divided by $C$ has integral Laurent coefficients with nonzero reduction by the definition of $C$. Multiplication is injective in the Laurent ring over the residue field. Saturation and the rational inclusion of the product in the big rectangle prove the assertion about the matrix. The new proportionality scalar is $\lambda\det T/(\det T'\, C^{-N'})$ up to a local unit. It is locally integral by the unit minor. This proves (8).

**Upper bound.** Put
$$
      S(s,t)=\sum_{a=0}^s\sum_{b=0}^t(a+b)=(s+1)(t+1)(s+t)/2.
$$
Scale monomials by their weights $A^{a+b}$. The evaluation with columns divided by these weights is uniformly bounded. The multiplication matrix with big rows multiplied and small columns divided by their weights represents multiplication by $G(A X,A Y)$. A maximal minor has size $\gg B_G^{N'}$ by compactness of the coefficient unit sphere and injectivity of multiplication, all degrees being fixed. The complementary-minor identity gives
$$
               |\lambda|\ll A^{S(n,n)-S(n-i,n-j)} B_G^{-N'}.
$$
Thus writing $\Delta b,\Delta S$ for the corresponding differences of the two rectangles, full rank requires
$$
                P^{\Delta b}\ll A^{\Delta S}(C/B_G)^{N'} .      \tag{9}
$$
In (6) write the respective bounds as $P^v A^{-w}$. For $(i,j)=(1,1),(1,2),(2,1),(2,2)$, the four values of
$$
 \frac{18}{5}(\Delta b-vN')-\Delta S+wN'
$$
are $50,23,23,1/2$ respectively, with $\Delta b-vN'>0$. This contradicts (9) for large $A$.

All maximal evaluation minors therefore vanish. If there are fewer than $N_*$ points we are already done. Otherwise the whole set on $G$ admits a rational polynomial relation in the big rectangle outside $G\mathcal V'$. It has no common factor with $G$ over $\mathbb Q$, hence none over the algebraic closure by conjugacy. Bézout gives $O(1)$ points. This completes the small-box lemma. At our scales $49>13\cdot18/5$, so it proves the first assertion of (1).


## 6. Consequences for the actual window

Use the bounded nonnegative weights $\omega_r$ of [Note 32](https://github.com/Run-Tao/Math-Run/blob/914e14fee30915f6fc8fda9dddc78cf577e356aa/carmichael/research/codex/C3-Codex-32-centered-short-window.md) at the same physical dyads. A row is $r=(b,a_1,a_2,\delta)$ at $c$, with residue $x_r$. There are $\preceq Z^{44}$ anchor rows in all, by choosing the labels and $\delta$, then factoring $L\delta-d\ne0$. The signed covariance in Note 32 (7) uses
$$
 K_c(v)=\frac{(m-\|v\|_c)_+}{m^2}-\frac1c,\qquad
 m\asymp Z^5,\quad 2m<c,
$$
where $\|\cdot\|_c$ is the least absolute residue size. Thus $\sum_{v\bmod c}|K_c(v)|\le2$ and $\max_v|K_c(v)|\ll Z^{-5}$. The following two selections, their union and arbitrary subsets of the union satisfy
$$
 \sum_c\sum_r\sum_{\text{selected }r'\text{ at }c}
                \omega_r\omega_{r'}|K_c(x_{r'}-x_r)|
                \preceq Z^{46}.                                \tag{10}
$$

* At each anchor and each $v\bmod c$ specify $\preceq Z^2$ pairs $(b',\delta')$ **in total**. Select all partners at those pairs with $x_{r'}=x_r+v\bmod c$. Each entry costs $\preceq1$ by (1). Sum with the exact $\ell^1$ norm bound to obtain (10).
* At each anchor specify $\preceq Z^{7/2}$ pairs $(b',\delta')$ independent of $v$. Select every partner at those pairs, without a residue test. Each entry costs $\preceq Z^{7/2}$ by (1), so the estimate follows from $44+7/2+7/2-5=46$.

The lists can depend arbitrarily on the physical modulus and the entire anchor. For example the second selection allows $b'=b$ and $|\delta'\pm\delta|\le Z^{7/2}$ with both partner labels free. These choices complement the label-dependent and cross-factor selections of [Note 40](C3-Codex-40-cross-factor-window.md). For the positive short test alone one may prescribe $\preceq Z^2$ pairs $(\delta,x)$ in total per actual $(b,c)$, with total cost $\preceq Z^{34}$ by (1).

The residual covariance remains signed. These estimates do not control the number of occupied lifts in a whole short interval of residues. The [exact checks](check_weak_hyperbola.py) test finite arithmetic identities, nonunit cases, sample determinants and the exponent comparisons. They give no estimate for the unselected rows.
