# C3-Codex-02. Divisor projections for rational remainders

30 December 2026 · Codex · independent proof and extension for review.

**Status.** PROVED in the elementary sense below. See the [internal independent review](../../review/codex/PR7-independent-review.md). This note gives an alternative proof of [C3-29](https://github.com/Run-Tao/Math-Run/blob/0cf0522ae17872804ff72ac6038a3dc0f1edeea5/carmichael/research/2026-12-30/Dot-C3-29-small-root-difference-remainders.md), including its rational extension. It uses no discriminant root estimates and allows non-coprime multipliers. It also gives a pooled bound for a different approximation problem. No new global exponent is claimed.

## 1. Project an auxiliary congruence to a divisor

Let $a<b<c$ be pairwise coprime positive integers in the dyadic intervals $A,B,C$, with $m\asymp M$, $A\le B\le C$, $ABCM^3\le X$. Use the [manuscript](../../paper/C3-Manuscript-v2.1-58-over-169.tex) notation
$$
h=ak-m\asymp H=AM/B,\quad k\ll K=M/A,\quad s=b+c,\quad Q=bc+as,
\qquad hQ=(1+a^2k)s+a.
$$
Write $\preccurlyeq$ for an upper bound allowing $X^\varepsilon$ for every $\varepsilon>0$. Since $bc\equiv-b^2\bmod s$, the full equation gives
$$s\mid hb^2+a,\qquad hQ\equiv s+a\pmod{a^2}.\tag{1}$$

For each fixed $(a,b)$ allow a list of at most $J$ integer polynomials $P(Y)=\sum_{i=0}^d p_i Y^i$ of bounded degree and polynomial height. The lists may depend on $a,b$. Set
$$\mathcal D_P=b^{2d}P(-a/b^2)=\sum_i p_i(-a)^i b^{2(d-i)}.$$
Consider **only** tests with $\mathcal D_P\ne0$. The count of true tuples satisfying at least one $P(h)\equiv0\bmod s$ obeys
$$
N\preccurlyeq ABJ\left(1+\frac{H}{\max(C,A^2)}\right). \tag{2}
$$
Indeed $s\mid\mathcal D_P$ by (1), so $s$ has divisor-many choices. Now $c$ is fixed. Since $(b,s)=1$ and $(Q,a)=1$, (1) fixes $h$ to at most one class modulo $\operatorname{lcm}(s,a^2)$. This modulus is at least $\max(C,A^2)$. Finally $k$ and $m$ are determined. A list chosen after seeing $s$ or $h$ does not automatically qualify. The zero test $P(Y)=b^2Y+a$ illustrates why the exclusion is necessary.

A sharper version applies when the test comes from an **exact** identity
$$n s=z h+w,\qquad z\ne0.$$
If $(n,z,w)$ is polynomially bounded and prescribed for each $(a,b)$ and $b^2 w-az\ne0$, there is no lift cost at all, since
$$
s\mid b^2 w-az,\qquad h=(ns-w)/z. \tag{3}
$$
Alternatively for given polynomially bounded $(z,w)$ one can pool *all* $n$ by (2), at the single lift cost in that bound. The latter statement also extends to $z=0$ if the divisor is nonzero.

## 2. Recover and sharpen the C3-29 estimate

Fix integer $n\ge1$, $z\ne0$ and $e$ of polynomial size. The condition
$$n(c-b)=hz+e$$
is exactly (3) with $w=2nb+e$. Therefore the number of full tuples for these fixed parameters is
$$
\preccurlyeq AB+K. \tag{4}
$$
For the $AB$ term apply (3) unless $b^2(2nb+e)=az$. In that exception $(a,b)=1$ gives $b^2\mid z$. Since $z$ is a fixed **nonzero** integer, this leaves divisor-many $b$, each determining $a=b^2(2nb+e)/z$. Fixing $a,b,k$ then costs a divisor bound by
$$
Q\left(abk-(a+b)m-1\right)=ka^2b^2+a^2+ab+b^2>0.
$$
This proves (4). The exceptional $K$ term is absent if $|z|<B^2$. In particular $K\le AB(1+H/A^2)$, so (4) recovers the former bound without any coprimality condition on $(n,z)$, any parity distinction, or a discriminant argument.

For polynomially bounded $N_0,R$, if $1\le n\le N_0$ and $|e|\le R$, the number of **nonzero** integer $z$ of either sign for given $n,e$ is $O((nC+R)/H)$ with no additive one. When the right side is too small there are no such integers. Summation gives
$$
\boxed{N_{\rm rem}\preccurlyeq (AB+K)(1+R)
       \left(\frac{C N_0^2}{H}+\frac{R N_0}{H}\right).} \tag{5}
$$
In particular $R\ll C$ allows the first term alone. For $X=T^{169}$ at $(A,B,C,M)=(T^{18},T^{25},T^{27},T^{33})$ this is $T^{44}(1+R)N_0^2$ up to $X^\varepsilon$, as in C3-29. At $X=T^{35}$ and $(A,B,C,M)=(T^4,T^5,T^5,T^7)$, one gains the factor $C/H=T^{-1}$ over the estimate containing $1+C/H$. The resulting bound is $T^8(1+R)N_0^2$ for $R\ll C$. To have $z\ne0$ one indeed needs $N_0\gg T$ on that scale. For example $N_0\asymp T^{3/2}$, $R\asymp T^{2/3}$ meet the $T^{35/3}$ budget.

## 3. Two further sectors

**Large common divisor of h and the root difference.** Write $g=(h,c-b)$. If $g\ge G$ choose $n=h/g$, $z=(c-b)/g$, $e=0$. The nonempty sector has $G\ll\min(H,C)$. Thus (5) gives
$$N_{g\ge G}\preccurlyeq(AB+K)HC/G^2.$$
This meets $T^{35/3}$ for $G\ge T^{25/6}$ in the $T^{35}$ box and is strictly below $T^{58}$ for $G\ge T^{19+\delta}$ with fixed $\delta>0$ in the $T^{169}$ box. It applies to composite $h$ as well.

**Approximation modulo the sum.** For any predetermined integer shift $w=w(a,b,z)$ of polynomial size, consider
$$
|ns-zh-w|\le R,\qquad 1\le |z|\le Z<B^2,\qquad n\in\mathbb Z.
$$
Using (2) with the $O(Z(1+R))$ distinct tests $zY+w+e$, $|e|\le R$, pools every $n$. Indeed $b^2(w+e)=az$ would force $b^2\mid z$. Consequently
$$N\preccurlyeq ABZ(1+R)\left(1+H/\max(C,A^2)\right).$$
For example $w=b$ allows an inhomogeneous shift. At the $T^{169}$ box, $Z(1+R)\le T^{15-\delta}$ gives a strict power saving in this sector. At $T^{35}$, $Z(1+R)\le T^{8/3}$ meets the endpoint. These tests differ from approximating $c-b$, where the offset $2nb$ depends on the denominator. Pooling that offset without charging for its values would be invalid.

## 4. Scope

These are estimates on actual integer-root tuples. They cannot be applied wholesale to the larger nonsquare population in the discriminant energy. The generic region outside these approximations is OPEN. Only elementary integer divisibility, the fixed-parameter identity in manuscript §2, and the standard divisor bound are used. The numerical checks are finite diagnostics.
