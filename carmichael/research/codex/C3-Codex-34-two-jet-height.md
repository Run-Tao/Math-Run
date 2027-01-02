# Codex 34 · A second congruence at odd degree

2 January 2027 · Whole-box proof candidate using [Note 30](C3-Codex-30-lattice-height-transfer.md) and its stated analytic inputs. FINITE-CHECK for the transfer. The strict target is $277/822=1/3+1/274$. The limiting target for the indicated fixed costs is
$$
                    z_2=\frac{4000870140}{11872675367}
                       =0.336981347196638\ldots .
$$
The assertion is $C_3(X)\ll_\epsilon X^{z_2+\epsilon}$. The $1/3$ endpoint and the C3-543 short window remain open.

## 1. A value and a derivative

Use exactly the original ordered chart of [Note 28 §4](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-28-integral-curve-quotient.md), with $L=a+b$, $v=ab$, $D=v^2$, $E=L^2-v$, $Q=Lc+v$, $c=c_0+x$. For a bounded-degree primitive persistent factor of multiplicity $r\ge2$, take $f=j$ and write its highest coefficient in $y$ as $P(c)$, now in the absolute $c$ coordinate. Assume $\deg P=n=2r-1$ and $P(-v/L)\ne0$. Let $p_i=[c^i]P$ and
$$
 \zeta=\frac{L^n P(-v/L)}{v^{n+1}},\qquad
 \xi=\frac{L^{n-1} P'(-v/L)}{v^{n-1}}.
$$
Both are integers, with $\zeta\ne0$. Indeed the specialized polynomial and its first $c$ derivative have roots at $-E/D$ of order at least $r$ and $r-1$, respectively, or the derivative vanishes identically. By primitivity of the linear form $DY+E$ over $\mathbb Z[1/L]$, the leading coefficients are divisible there by $D^r$ and $D^{r-1}$. A zero leading derivative coefficient is harmless. The displayed powers of $L$ clear the denominators of these two coefficients and $(L,v)=1$.

Reducing modulo $L^2$ with $v$ a unit, odd parity gives
$$
 v\zeta\equiv -p_n+Lp_{n-1}/v,\qquad
 \xi\equiv n p_n-(n-1)Lp_{n-1}/v .
$$
Eliminating the penultimate coefficient proves the exact integer congruence
$$
              \xi+(n-1)v\zeta-p_n\equiv0\pmod{L^2}. \tag{1}
$$

**Height lemma.** In the $x$ radius $X^u$,
$$
                 H(P)\ \ge\ nu+2\beta-n(\gamma-\alpha)-o(1). \tag{2}
$$
Indeed write $H(P)=nu+\eta$ and $\Delta_c=\gamma-\alpha$. Evaluating in the centered variable at $x_*=-c_0-v/L$ gives
$$
 |p_n|\ll X^\eta,\quad
 |v\zeta|\ll X^{\eta+n\Delta_c},\quad
 |\xi|\ll X^{\eta+(n-1)\Delta_c}.
$$
For the derivative use $|P'(-v/L)|\ll X^{\eta+(n-1)\gamma}$, obtained term by term as $u\le\gamma$. If $\eta<2\beta-n\Delta_c$ by a fixed margin, all terms in (1) are $o(L^2)$. So the congruence is an equality over $\mathbb Z$. But both $|\xi|$ and $|p_n|$ are $o(v)$ because $2\beta-\Delta_c\le\alpha+\beta$. This contradicts $|\zeta|\ge1$ and $n>1$. The argument allows equality $\beta=\gamma$ and all composite moduli. The old value-only estimate gave the increment $\alpha+\beta-n\Delta_c$, so the gain is $\beta-\alpha$. The proof would fail for $n=1$ or for $f<j$ without controlling the leading derivative at the specialized degree.

## 2. Repeating every region

Keep the surface chart $\theta=43/50$, curve chart $p=49/25$ or $3/2$, large-degree threshold 30, width interpolation and all other choices from Note 30. For $i=2r-1,j=r=3,4$ the new simultaneous height is
$$
 H_J=jK+\min\{rD_0-(i-1)(B_0-u),\ iu+2\beta-i(\gamma-\alpha)\}.
$$
The first alternative covers every degree at most $i-1$ by the original evaluation lemma. The second is (2). Use $H_J$ for $(7,4,4)$ and allow also $(4H_J+H_L)/5$ for $(5,3,3)$, paying the pair deficit as in Note 30 §2. Each expression is concave so the same convexity check remains valid.

[Exact checker](check_two_jet_transfer.py) imports only the domain, width and data utilities from [the previous checker](check_lattice_transfer.py). It tests 900 explicit value and derivative examples, all 16,646 types on each of four runs, 18 distinct uncut and 39 distinct cut vertices for each target. The strict run uses width padding $10^{-6}$ and has all tested margins above $10^{-7}$. At the limit with zero padding, the corner and width are
$$
 v(z_2)=\frac{(1566161428,1696096481,1696096481,2304773659)}{11872675367},
 \qquad u_2=\frac{146650350}{1696096481}.
$$
The $(7,4,4)$ cost with $H=4K+7u+2\beta-7(\gamma-\alpha)$ and the surface are tight. In Note 30 §3 notation the width slopes are unchanged, and $aB-bA=(-1696096481/1721971127)(z-z_2)$. Thus changing only the width at this corner cannot improve the indicated affine costs. This is not an optimality statement outside those costs.

The next arithmetic question is to force a further restriction when $|\zeta|$ can reach order $L^2/v$ and the left side of (1) can be a nonzero multiple of $L^2$. At the limiting corner $\beta=\gamma$, the upper scale for $|\xi|$ is already $X^{\alpha+\beta}$, so discarding that term is not justified. The separate surface obstruction to the endpoint persists.
