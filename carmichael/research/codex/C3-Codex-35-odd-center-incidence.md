# Codex 35 · Counting the centers that admit an odd column of small height

2 January 2027. Proof candidate relative to the analytic inputs of [Notes 28–29](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-29-global-transfer.md). The finite exponent check is separate from these inputs. The argument below gives
$$
 C_3(X)\ll_\epsilon X^{z+\epsilon},\qquad
 z_{\rm strict}=\frac{281}{834}=\frac13+\frac1{278},\qquad
 z_{\rm lim}=\frac{49560377}{147097888}.
$$
The two targets have the same proof. Neither requires the C3-543 estimate. The endpoint remains open.

**Parallel work.** Dot's [sparse centers](https://github.com/Run-Tao/Math-Run/blob/0b0b37161b6ced7fe91df58c7ec6758b48662e16/carmichael/research/2027-01-02/C3-sparse-odd-center-278-over-825.md) give $O(X^{3e})$ and $278/825$. The subsequent [dyadic refinement](https://github.com/Run-Tao/Math-Run/blob/0b0b37161b6ced7fe91df58c7ec6758b48662e16/carmichael/research/2027-01-02/C3-sparse-odd-center-dyadic-281-over-834.md) gives the $O(X^{2e})$ mechanism under their margins and the same strict exponent $281/834$. The argument below uses the direct remainder (2) to reach $e=\omega/2$, including the small-gap range, and charges each height loss at its own scale. See also Dot's [profile obstruction](https://github.com/Run-Tao/Math-Run/blob/0b0b37161b6ced7fe91df58c7ec6758b48662e16/carmichael/research/2027-01-02/C3-surface-model-floor-2520.md) for the separate issue of the endpoint.

## 1. The incidence estimate

Use the original ordered chart of [Note 28](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-28-integral-curve-quotient.md). The box logs to base $X$ are $\alpha\le\beta\le\gamma,\mu$, and $K=\mu-\alpha$. Fix coprime $a\asymp A,b\asymp B$, let $L=a+b,v=ab,Q=Lc+v,D=v^2,E=L^2-v$, and write $x=c-c_0$. For each pair take integer centers in the $c$ dyad on a grid of spacing $\asymp X^u$, $0<u<\gamma$, using a final truncated block at the edge. Set
$$
 \delta=\gamma-\alpha,\qquad \lambda=\beta-\alpha,\qquad
 \omega=\gamma-u,\qquad B_0=\beta+\gamma,\quad D_0=2(\alpha+\beta).
$$
Take $G$ of bounded bidegree $(i,j)$, integral and primitive, with multiplicity $r\ge2$ at the rational basepoint $(c,y)=(-v/L,-E/D)$. Let $P(c)=[y^j]G(c-c_0,y)$ have odd degree $n=2r-1$ and $P(-v/L)\ne0$. Write $p_n=[c^n]P$ and $H(P)=nu+\eta$ for the log-height of $P(c_0+X^u x)$. All implied constants may depend on the bounded degrees.

**Proposition.** For $0\le e\le\omega/2$, at most $O(X^{2e})$ centers for this fixed pair admit even one such $P$ with
$$
                     \eta\le 2\beta-n\delta+e.                  \tag{1}
$$
The grid and the positive lower bound on $\omega$ are uniform in the transfer. The count is independent of the number of possible defining equations. The proposition concerns centers, not an improvement at every single center.

Recall [Note 34 (1)](https://github.com/Run-Tao/Math-Run/blob/914e14fee30915f6fc8fda9dddc78cf577e356aa/carmichael/research/codex/C3-Codex-34-two-jet-height.md). Since the two highest specialized Taylor columns in the $c$ direction have the requisite roots in $y$ and $(L,D)=(E,D)=1$, the following quantities are integers:
$$
 \zeta=L^nP(-v/L)/v^{n+1}\ne0,\quad
 \xi=L^{n-1}P'(-v/L)/v^{n-1},\quad
 h=(\xi+(n-1)v\zeta-p_n)/L^2 .
$$
For the last assertion reduce the first two expressions modulo $L^2$. One gets $v\zeta\equiv-p_n+Lp_{n-1}/v$ and $\xi\equiv np_n-(n-1)Lp_{n-1}/v$.

Put $t=v/(Lc_0+v)$ and $F_n(t)=n-1-nt+t^n$. The additional information is the following *real* inequality:
$$
 \left|h L^2-v\zeta F_n(t)\right|
              \ll X^{\eta+(n-1)\delta-\omega}.                 \tag{2}
$$
Indeed $y_0=-c_0-v/L$ has size $\asymp X^\gamma$ and $t=-v/(L y_0)$. If $P(c_0+x)=p_n x^n+R(x)$, the left side before taking absolute values equals
$$
 (L/v)^{n-1}\left(R'(y_0)-nR(y_0)/y_0\right)+R(y_0)/y_0^n .
$$
The two remainder bounds are $|R(y_0)|\ll X^{\eta+n\gamma-\omega}$ and $|R'(y_0)|\ll X^{\eta+(n-1)\gamma-\omega}$, by summing the scaled coefficients below the leading one. This proves (2) with the sign for odd $n$.

Since $v/L\ll C$ and $c_0\asymp C$, we have $t\asymp X^{-\delta}$, $0<t\le t_*<1$, with a fixed upper bound. Thus $F_n\asymp1$ and $-F_n'\asymp1$, since $F_n(1)=0$, $F_n'=n(t^{n-1}-1)$ and $n\ge3$. As a function of the center, $F_n(t)$ is strictly increasing with derivative $\asymp X^{-\delta-\gamma}$. Dividing (2) by $L^2$ and using (1) gives
$$
         |h-(v/L^2)\zeta F_n(t)|\ll X^{e-\delta-\omega}.
$$
Here $|h|\ll X^e$ by the value and derivative bounds. The error is $o(X^{-\lambda})$ since $\delta\ge\lambda$ and $e\le\omega/2$. Hence $h\ne0$, and $|\zeta|\asymp X^\lambda |h|$.

For a given nonzero $h$, $\zeta$ lies within $O(X^{e+\lambda-\delta-\omega})$ of $h L^2/(v F_n(t))$. As $c_0$ runs across the entire dyad this last expression varies by $O(|h|X^{\lambda-\delta})$. There are at most $O(1+|h|X^{\lambda-\delta})$ integer choices. For each $(h,\zeta)$ the derivative just computed restricts $c_0$ to an interval of length $O(X^{u+e}/|h|)$. Its grid population is $O(1+X^e/|h|)$. Sum these products over $1\le |h|\ll X^e$ to get
$$
 O\!\left(X^e\log(2X^e)+X^{2e+\lambda-\delta}\right)
 \ll X^{2e}.
$$
This explains both the exact restriction $\gamma\ge\beta$ and the treatment of the nonzero multiple that limited Note 34.

## 2. Applying the count inside the persistent-curve sum

Take $i=2r-1$, $f=j$ where $f$ is the degree in $y$ at the basepoint. The effective height for this case is
$$
 H_O=jK+\min\{rD_0-(i-1)(B_0-u),\ iu+2\beta-i\delta+\omega/2\}.       \tag{3}
$$
A specialized degree below $i$ uses the first bound, valid individually. If the degree is $i$, a height loss $s>0$ below the second bound forces the center into (1) with $e=\omega/2-s$. The old inequality of Note 34 already excludes $s>\omega/2+o(1)$. Equivalently one may truncate at $s=\omega/2$, where the proposition gives $O(1)$ centers. Discretize losses in steps $1/\log X$ rounding down. The number of centers is $\ll X^{\omega-2s}$ instead of $O(X^\omega)$. The number of surviving bounded-degree factors per center is still bounded by the full root degree from the refinement. No factor-count saving is used.

For clarity, the cost from Note 28 for $l=i-r$, $J=D_0+K-B_0$, fixed $p>1$, is $\max(0,P_G)$ where
$$
 P_G=\frac{[(2p-1)l+jp^2]u+(l+j)J-lD_0-(2p-1)[H+(j-r)B_0-jK]}{(l+jp)^2}.
$$
Its sensitivity to a height loss is $(2p-1)/(l+jp)^2\le1/j^2$. Thus the saving $2s$ covers the cost. The [Note 30 lattice height](https://github.com/Run-Tao/Math-Run/blob/914e14fee30915f6fc8fda9dddc78cf577e356aa/carmichael/research/codex/C3-Codex-30-lattice-height-transfer.md) can also be used in a fixed convex combination with (3). First group pairs by their lattice deficit $\Delta$, losing at most $j\Delta$ in lattice height with saving $2\Delta$ in pair count. Then group centers **within each pair** as above. The two savings are available together by the per-pair incidence estimate. We never infer independence from two counts on the same population.

## 3. Exact whole-box transfer

Use the two third-moment branches, both legacy sieve branches, the graph and surface costs, width rule, interpolation and epsilon bookkeeping of [Note 30 §3](https://github.com/Run-Tao/Math-Run/blob/914e14fee30915f6fc8fda9dddc78cf577e356aa/carmichael/research/codex/C3-Codex-30-lattice-height-transfer.md). In particular $R_s=\max(0,h_s+s_su)$ there with $\theta=43/50$ and $W=z-\alpha-\beta-\gamma+u-R_s$. At each vertex take $u=\min(\gamma-10^{-4},(z-\alpha-\beta-\gamma-2h_s)/(2s_s-1))$ minus padding $10^{-6}$ for the strict target or zero at the limiting target. Interpolate widths. The checker requires $W\ge R_s,K-\beta,\max(u,K)/36,P_G$ and $0<u<\gamma$. The new (3) is concave in the interpolated data. Each selected height and chart must work simultaneously at every vertex of the union, which avoids using a pointwise best choice across an edge.

[Exact program](check_odd_center_transfer.py) uses the previous individual heights, including (3) of Note 30, and allows (3) above and its $4:1$ mixture with the lattice height. On $(4,2,2,0)$, where the final flag denotes $f=j$, mix the large equal-degree alternative of Note 28 with that lattice height in the same ratio. Under the alternative where the iterated lower bound applies, test it separately. The checker tests partial degrees below 36, overcounting total degrees, with 29,155 types. Its principal chart is $p=23/12$. The limiting uncut run uses $p=5/3$ for the large equal-degree alternative of $(4,2,2,0)$. Optional C3-411 is verified separately and is unnecessary. Both targets have vertex counts $5,9,5,9$ (18 distinct) without this cut and $5,0,14,15,5,0,13,14$ (37 distinct) with it.

At the limiting corner $v(z)=(1/7-3(z-1/3),1/7,1/7,z-1/7)$ the width is $1357193/15760488$. The tight curve is now $(i,j,r,f,n_0)=(9,5,5,5,9)$ with $H=5K+9u+2\beta-9\delta+\omega/2$. As in Note 34 form the two affine excesses over $z$ for the surface and this curve using $h_s+s_su$. Their width slopes are respectively $a=5547/23447$ and $b=-218823927/622963343$. The combination $aB-bA=(-630419520/622963343)(z-z_{\rm lim})$ rules out a further improvement from width alone for this pair of fixed costs. This is a limitation of the bounds, not a point-count lower bound.
