# Codex 31 · Wider near-label blocks in the genuine noncollinear triple problem

2 January 2027 · Proof candidate on the stated box and, by strict margins, a neighbourhood. Uses [C3-487](https://github.com/Run-Tao/Math-Run/blob/08714a4ec4a2ef1066f67656501a6cec4f091403/carmichael/research/2027-01-02/C3-487-transposed-fixed-row-integral-quotient-fibre.md), [Note 28](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-28-integral-curve-quotient.md), [Note 30 §2](C3-Codex-30-lattice-height-transfer.md) and the [Codex 26 transfer](https://github.com/Run-Tao/Math-Run/blob/44010337bf3b9ddeb041867914746d82f9b17d6b/carmichael/research/codex/C3-Codex-26-low-gcd-transfer.md). The positive enlargement of C3-543 has fewer equations and cannot use the following pointwise graph bound.

## 1. Transposed column at a small argument

Use logs to base $Z$, $X=Z^{99}$, $(\alpha,\beta,\gamma,\mu)=(13,15,17,18)$. Use $q=bc,s=b+c,(b,c)=1$ and genuine individual equations
$$
 (q+sa)R=q^2 k+s^2-q,\qquad R=(qm+s)/a\in\mathbb Z .
$$
Write $Q=q+sa$, $B_0=\beta+\gamma=32$, $D_0=2B_0=64$, $K=\mu-\alpha=5$, $J=B_0+K=37$. Fix $b,c$, localize $x=a-a_0$ to width $Z^u$, $a_0\asymp A$. The basepoint is $(-a_0-q/s,(q-s^2)/q^2)$. Use the partial degrees $i,j$, multiplicity $r$ and $f$ of Note 28 in $x,k$. Its coefficient estimates apply with the substitutions $L=s,v=q,D=q^2,E=s^2-q$. Now the basepoint radius is $Z^\beta$ and $Q\asymp Z^{B_0}$.

Suppose $f=j$, $P=[k^j]G$ of degree $2r$. We claim
$$
 H(P)\ge 2ru+\min\{\gamma,\ 2r(\alpha-u)\}
 \quad\text{if}\quad B_0+u\ge3\alpha . \tag{1}
$$
The gain in the second term doubles the iterated derivative gain of C3-487. Write $H(P)=2ru+\eta$. In the case $\eta<\gamma$ with fixed margin the integer expansion in C3-487 gives $P=Q^r V(a^2/Q)$ with $V\in\mathbb Z[Y]$ of degree $r$ and nonzero leading coefficient. To recall why, the multiplicity gives $q^{2(r-h)}\mid P^{[h]}(x_*)$ in $\mathbb Z[1/s]$ for $h<r$. The integer $s^{2r}P(x_*)/q^{2r}$ equals the leading coefficient modulo $s$, and both have size $O(Z^\eta)$. Subtract that coefficient times $a^{2r}$ and divide by primitive $Q$ to obtain an integral polynomial of degree at most $2r-2$ with the same conditions for $r-1$. In radius $Z^\beta$ the norm after $t$ divisions is $\ll Z^{2(r-t)\beta+\eta+t(\beta-\gamma)}$ by bounded-degree norm comparison and $\|Q\|\asymp Z^{B_0}$. The successive congruences therefore give equality also when the coefficient of the highest allowed degree vanishes. Iteration gives the stated expansion.

Factor out the exact vanishing at zero by $V(w)=w^{r-h}U(w)$, $\deg U=h$, $U(0)$ a nonzero integer. For $0\le x\le Z^u$ we have $w=a^2/Q\asymp Z^{2\alpha-B_0}$ and $w'=a(2q+sa)/Q^2\asymp Z^{\alpha-B_0}$. The image has length $\asymp Z^{\alpha+u-B_0}$. For $h>0$ take $h+1$ equally spaced nodes spanning this interval. In the Lagrange interpolation formula at zero, each basis value is $\ll_h (Z^{2\alpha-B_0}/Z^{\alpha+u-B_0})^h=Z^{h(\alpha-u)}$ up to a constant. Since $|U(0)|\ge1$, the supremum of $|U|$ on the interval is $\gg Z^{h(u-\alpha)}$. The same bound is immediate for $h=0$. Using this **constant-term** estimate gives
$$
 \|P\|\gg Z^{rB_0+(r-h)(2\alpha-B_0)+h(u-\alpha)}
       = Z^{2r\alpha+h(B_0+u-3\alpha)}.
$$
Letting the initial margin decrease proves (1). Factoring out the power before interpolation is essential. For $f<j$ the equal-degree increment remains $\min(\gamma,\alpha-u)$ as in C3-487, using the positive difference $(a_0+q/s)^{2r}-(q/s)^{2r}$. In addition, (3) of Note 30 applies here with the same proof. When $Q$ divides the top column just once, enumerate every possible quotient degree $e<i$ using $\max(eu,(r-1)D_0-e(B_0-u))$.

## 2. Actual point count and two applications

Take $u=111/10$, $\theta=4/5$ on the surface and $p=7/4$ on all curves. Use the transposed refinement and arithmetic quotient of C3-487 §§1–2, the exact formulas for $R_s,P$ of Note 30, and (1). The [rational certificate](check_small_label_triples.py) gives
$$
 R_s=1063/2180,\qquad \max_{i,j<24,\ j\ge2} P\le1849/4000,\qquad
 \max(u,K)/24=37/80.
$$
Here we include excess types with both partial degrees below 24 even when the total is at least 24. The program tests 8,349 cases, using $r$ for the weaker $f<j$ alternatives, and enumerating the degree of the top surviving specialized column. The largest recorded curve budget is for $(6,4,3,3)$ using $H=84$. Degree-one graphs pay $\max(0,K-\gamma)=0$, and fixed-coordinate or nonpersistent-basepoint alternatives have divisor cost. The surface controls the answer. Every interval of the indicated length has
$$
 n_I(b,c)\ll_\epsilon Z^{\sigma+\epsilon},\qquad
 \sigma=1063/1090<1.
$$
Fixed constant multiples cost only finitely many intervals. At $u=56/5$ the same surface alone exceeds the block budget 1. No transfer to far pairs follows by counting all intervals independently.

First, total genuine neighbour mass is $\ll_\epsilon BM Z^\epsilon$ by fixing $a,b,k$ and using $ab+(a+b)c\mid (ab)^2 k+a^2+ab+b^2$. Thus actual ordered near pairs with $|a_i-a_j|\ll Z^u$ cost $\ll Z^{33+\sigma+\epsilon}$, below $Z^{34}$. Actual ordered triples of diameter $\ll Z^u$ cost $\ll Z^{33+2\sigma+\epsilon}$, below $Z^{35}$. This includes all low-gcd and noncollinear restrictions. It does not count all triples with only one close pair.

Second, in Note 26 one can replace its residual moment by the count $L_{\rm sep}$ of genuine noncollinear triples with **every** mutual gcd $<G$, every individual $(a_i,b+c)<X^{1/39}$ and all three distances $>Z^u$. Indeed after the individual and heavy pair-gcd removals in Note 26 work in light-gcd fibres with $n$ neighbours and fewer than $n^2/20$ ordered high-gcd pairs. The near-pair count per fibre is $\ll n Z^{\sigma+\epsilon}$. Fibres with $n\le C_\epsilon Z^{\sigma+\epsilon}$ cost $\ll Q_{\rm phys} Z^{\sigma+\epsilon}$, where $Q_{\rm phys}=BC$. On larger fibres take $C_\epsilon$ large enough that near pairs are fewer than $n^2/20$.

For completeness, set $v_i=(a_i k_i-m_i,a_i m_i+1)$ so $a_i=(q,-s)\cdot v_i$. On the line through a fixed distinct pair let $w$ be its primitive integer direction and $d_w=q w_1-s w_2\ne0$. For every third row on it,
$$
 a_3\mid d_w((v_3)_2-1)-w_2 a_3=q\det(w,v_3)-d_w .
$$
The right side is constant and nonzero since $0<|d_w|\le |a_2-a_1|<q$. Hence divisor-many possible third labels, and actual lifts are unique since $M<q$. This is the collinear deletion of Antigravity R6, also [C3-445 §3](https://github.com/Run-Tao/Math-Run/blob/08714a4ec4a2ef1066f67656501a6cec4f091403/carmichael/research/2027-01-02/C3-445-noncollinear-primitive-content-height.md). Therefore collinearity costs $\ll_\epsilon n^2 Z^\epsilon$ per fibre. On the remaining large fibres a positive proportion of ordered distinct triples survive all three exclusions by the union bound. Hölder gives
$$
 N\ll_\epsilon X^\epsilon
   \left(X^{1/3}+Q_{\rm phys} Z^\sigma+Q_{\rm phys}^{2/3} L_{\rm sep}^{1/3}\right).
$$
So the local sufficient estimate is $L_{\rm sep}\ll Z^{35+\epsilon}$ at the cap, $G=Z^5$. The same reduction with the box-dependent $G$ holds in a neighbourhood with strict block and counting margins, replacing 35 by $99-2(\beta+\gamma)$ and $\sigma$ by the continuous finite maximum. At the exact benchmark $BM=Z^{33}$ already handles individual mass. The point is a stricter triple reduction that persists on the difficult side of this boundary. Elsewhere retain Note 26 unchanged. No global endpoint is claimed.
