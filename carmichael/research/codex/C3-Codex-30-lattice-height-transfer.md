# Codex 30 · A two-vector height on the leading column and a whole-box transfer

2 January 2027 · Proof candidate relative to the analytic inputs of Notes 28–29. FINITE-CHECK for the exponent certificate. The endpoint and the C3-543 double nonzero mean remain open.

We obtain the two targets
$$
 z_0=\frac{272}{807}=\frac13+\frac1{269},\qquad
 z_1=\frac{206842485}{613688768}<z_0 .
$$
The claim is $C_3(X)\ll_\epsilon X^{z+\epsilon}$ for each, subject to the same underlying reductions as [Note 29](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-29-global-transfer.md). The strict target has slack in the surface and curve budgets. Improvement over the former limiting certificate at $z_1$ is $1872963456025/11853177012274752$. No numerical estimate on the short-window problem or on Gemini's off-factorial energy is used.

## 1. Leading-column lattice

Use [Note 28](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-28-integral-curve-quotient.md) throughout. Write $(\alpha,\beta,\gamma,\mu)=\log_X(A,B,C,M)$, $K=\mu-\alpha$, $a\asymp A,b\asymp B,(a,b)=1$, $L=a+b,v=ab,D=v^2,E=L^2-v$, $x=c-c_0$, $Q=L(c_0+x)+v$. The persistent absolutely irreducible integral factor $G(x,y)$ has partial degrees $i,j$ and multiplicity $r\ge1$ at $x_*=-c_0-v/L,\ y_*=-E/D$. We only need bounded degrees, $j\ge2$. Write $H$ for its scaled coefficient log-height at radii $X^u,X^K$. All estimates of exponents allow $o(1)$.

There is a related degree-uniform projective rarity method in [Dot C3-446](https://github.com/Run-Tao/Math-Run/blob/08714a4ec4a2ef1066f67656501a6cec4f091403/carmichael/research/2027-01-02/C3-446-linear-degree-projective-mahler-height.md) and [C3-456](https://github.com/Run-Tao/Math-Run/blob/08714a4ec4a2ef1066f67656501a6cec4f091403/carmichael/research/2027-01-02/C3-456-unconditional-dual-height-and-root-rigidity.md). Here one lattice, independent of the center and the curve, gives a basis bound with an explicit cost for every successive-minimum range. We pay that cost *inside* the persistent-curve sum. We give the elementary argument in full.

Put $T(y)=[x^i]G$, possibly of degree lower than $j$, but nonzero. For $h<r$ the Taylor coefficient in $(y-y_*)^h$ of $G$ is divisible by $Q^{r-h}$ as a polynomial in $x$ over $\mathbb Q$. At a prime dividing $L$ its coefficients are integral there since $D$ is a unit. So is the quotient, by primitivity of $Q$ locally (its constant is a unit). Taking the coefficient of $x^i$ shows
$$
 T^{[h]}(y_*)\in L^{r-h}\mathbb Z_{(p)}\qquad(p\mid L,\ 0\le h<r).
$$
Here brackets mean Taylor coefficients. Since $y_*\equiv 1/v\bmod L$, every vector of
$$
 \Lambda=\{(w,s)\in\mathbb Z^2: v w\equiv s\bmod L\}
$$
satisfies $L^r\mid T^\mathrm{hom}(w,s)$, where homogenization is to degree $j$. Expand using $(w-y_*s)^h s^{j-h}$ to see this even for $s=0$ or a nonunit.

**Lemma 1 (averaged height).** Put $k=\min(K,\beta)$, $\rho=(\beta+k)/2$ and assume $K>0,\ \rho-k<2\alpha$ with fixed margin. There are logarithmically many classes of physical pairs $(a,b)$ with respective parameters $\Delta\ge0$. In each,
$$
 \#\{(a,b)\}\ll_\epsilon X^{\alpha+\beta-2\Delta+\epsilon},
 \qquad
 H\ \ge\ iu+r\beta-\tfrac j2(\beta-k)-j\Delta-o(1). \tag{1}
$$
The second assertion holds simultaneously for every allowed center and factor.

Indeed measure vectors by $\max(|w|,X^k|s|)$. The scaled lattice has covolume $L X^k\asymp X^{2\rho}$. Its shortest nonzero length is $\ll X^\rho$ by pigeonholing $vw-s\bmod L$ in a rectangle of side lengths constant multiples of $X^\rho,X^{\rho-k}$. Group the shortest length dyadically as $\asymp X^{\rho-\Delta}$, combining the top constant range with $\Delta=0$. A shortest vector is primitive in the lattice, hence extends to a basis (Bézout in basis coordinates). Subtracting a multiple of it from the second vector gives projection at most half its Euclidean length and perpendicular component equal to covolume divided by its length, in the scaled coordinates. Both vectors have measured length $\ll X^{\rho+\Delta}$. Among the first plus $0,\ldots,j$ times the second, some vector gives nonzero homogeneous value by the degree bound and independence. For this vector
$$
 X^{r\beta}\ll |T^\mathrm{hom}(w,s)|
 \ll X^{H-iu-jk+j(\rho+\Delta)},
$$
since the coefficient of $y^h$ costs at most $X^{H-iu-hK}$. This proves the height assertion. Clipping at $\beta$ is essential when $K>\beta$.

For the count, a shortest vector with $s=0$ has $|w|\ge L$ and can occur only in the top constant range. A vector with $w=0$ requires $L\mid s$ and cannot be shortest for the stated positive scales. Otherwise the shortest vector gives
$$
 L\mid a^2 w+s,\qquad a^2 w+s\ne0
$$
since $|s|\ll X^{\rho-k}=o(a^2)$. For fixed $a,w,s$ there are divisor-many $L$, then $b=L-a$. The two nonzero coordinates cost at most $O(X^{2\rho-k-2\Delta})$, with an empty range if the bound on one coordinate is too small for a nonzero integer. This proves (1). In particular a shortest vector need not be primitive in $\mathbb Z^2$.

## 2. Cost of the deficit and an extra top-coefficient bound

Set $B_0=\beta+\gamma$, $D_0=2\alpha+2\beta$, $J=D_0+K-B_0$ and $l=i-r$. For each fixed rational $p>1$, [Note 28 (1)](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-28-integral-curve-quotient.md) bounds the curve cost by $\max(0,P)$ with
$$
 P=\frac{[(2p-1)l+jp^2]u+(l+j)J-lD_0-(2p-1)[H+(j-r)B_0-jK]}{(l+jp)^2}.
$$
In the global transfer one may use the **effective** height
$$
 H_L=iu+r\beta-j(\beta-k)/2. \tag{2}
$$
For a class in (1) using $H_L$ in place of the valid individual height adds at most $j(2p-1)\Delta/(l+jp)^2$ to the required budget. This coefficient is at most $1/j$ since $2p-1\le p^2$. The pair saving $2\Delta$ covers it, also after taking positive parts. This remains valid for any fixed convex mixture of (2) with an individual lower bound. This does **not** assert a uniform height (2) on each curve.

An additional individual estimate handles degree drop. Write $G=\sum P_h(x)y^h$, $f=\deg_y G(x_*,y)$. For $f<j$ one has $Q\mid P_j$. If $r\ge2$ then
$$
 H\ge jK+\min\{2B_0,\ B_0+2(r-1)u,\ B_0+(r-1)D_0-(2r-3)(B_0-u)\}. \tag{3}
$$
If $Q^2\mid P_j$, use multiplicativity of fixed-degree scaled coefficient norms up to constants and integrality. Otherwise $P_j=Q T_1$ with integral $T_1$ and $T_1(x_*)\ne0$. The coefficient of $x-x_*$ in $G$ has a root of order at least $r-1$ at $y_*$. Its top coefficient $L T_1(x_*)$ is divisible by $D^{r-1}$ in $\mathbb Z[1/L]$ by Gauss's lemma since $(E,D)=1$. Thus $D^{r-1}\mid L^e T_1(x_*)$ for $e=\deg T_1$. If $e\ge2r-2$ use the leading coefficient, else evaluation costs at most $(2r-3)(B_0-u)$ in log height. This gives (3).

## 3. Whole-box certificate

The domain and the analytic reductions are [Note 27 §1](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-27-signed-sieve-audit.md) and [Note 29 §§1–3](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-29-global-transfer.md), including the normalization from the paper, the elementary and third-moment alternatives, the old square sieve, the surface refinement, graph estimates, exceptional components and degree estimates. They are inputs, not consequences of finite code. More explicitly, it suffices to cover ordered nonnegative $(\alpha,\beta,\gamma,\mu)$ (ordering only the first three), with
$$
 \alpha+\beta+\gamma+3\mu\le1,\quad
 \beta+\mu,\ \alpha-\beta+2\mu\ge z,\quad
 \max(2\alpha+2\mu/3,\alpha+(\beta+\gamma+2\mu)/3)\ge z.
$$
Write $F=\mu+\gamma,\ Y=(\alpha-3\beta+5\mu)/2$. Split into $z\le F\le Y$ or $Y\le F,\ 2F+Y\ge3z$. Optional C3-411 adds
$2\mu+5(\alpha-\beta)/4+\max(0,\gamma-\alpha-\mu+\beta)\ge z$ with both signs of the maximum treated separately. The uncut computation suffices.

For $\theta=43/50$ let $c_x=(\theta^2+\theta+1/3)/2,\ c_f=c_x+\theta/2+1/6$,
$h=((\theta/2+1/3)J-(\theta/2+1/6)D_0)/c_f,\ s=c_x/c_f$.
At each vertex use
$$
 u=\min\{\gamma-10^{-4},(z-\alpha-\beta-\gamma-2h)/(2s-1)\}-\eta,
 \quad R_s=\max(0,h+su),\quad W=z-\alpha-\beta-\gamma+u-R_s,
$$
where $\eta=10^{-6}$ at $z_0$, zero at $z_1$. Interpolate $u$ with the vertex coordinates. The surface costs at most $2R_s$ per interval on the log scale for the nonpersistent part. For persistent factors the cost is $R_s$ plus the curve bound. Indeed each pair uses $O(X^{\gamma-u})$ intervals with $O(X^{R_s+\epsilon})$ surviving factors per interval. Count the intervals on each pair class of (1), paying the curve deficit as in §2, and sum over the logarithmically many classes. Hence it suffices that
$$
 0<u<\gamma,\qquad W\ge\max\{R_s,K-\beta,u/30,K/30,P\}
$$
for each applicable curve formula, where degree at least 30 uses the ordinary degree bound. The polynomial graph branch costs $\max(0,K-\beta)$ as in Note 29.

For $1\le i<30,2\le j<30,1\le r\le\min(i,j)$ treat $f=j$ and, when possible, $r\le f<j$, using $r$ for $f$ in the latter bounds. The choices include $iu,jK+\mathbf1_{f<j}B_0,fK+rD_0-i(B_0-u)$, (2), and (3) when applicable. For $(5,3,3)$ allow $4/5$ of the third plus $1/5$ of (2). For unresolved types split the degree $n_0=\deg P_f$ using [Note 28 §4](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-28-integral-curve-quotient.md). The only refinements needed have $i=2r,f=j$. For $n_0<2r$ take $jK+rD_0-(2r-1)(B_0-u)$. For $n_0=2r$ separately test $jK+2ru$ plus each of $\beta-2r(\gamma-\alpha)$ and $r(\gamma-u)$, which covers the minimum. The program chooses $p=49/25$ or $3/2$ and a **single** lower bound per type and subcase on the entire union. Each bound is affine or concave, so vertex tests suffice by convexity of the costs. There is no interpolation of a best choice varying from vertex to vertex.

[Exact program](check_lattice_transfer.py) tests 16,646 types per run for both targets. In $UF,UR,VF,VR$ order, both have vertex counts $5,9,5,9$ (18 distinct), or $5,0,15,16,5,0,14,15$ (39 distinct) after the optional cut and sign split. The check includes $\beta+K<4\alpha$, sufficient for Lemma 1. At $z_0$ the tested surface, large-degree and curve slacks exceed $10^{-7}$. At $z_1$, $v(z)=(1/7-3(z-1/3),1/7,1/7,z-1/7)$ and $u=13324625/153422192$ give equality for the surface and $(i,j,r)=(7,4,4)$, using $H=4K+4D_0-7(B_0-u)$. At the former triple obstruction $(6,3,3)$ the effective height is now at least $6u+3K+3(\beta-K)/2$ on this line where $K<\beta$.

For the two active affine expressions $A=\alpha+\beta+\gamma-u+2(h+su)-z$ and $B=\alpha+\beta+\gamma-u+h+su+P-z$ at $v(z)$ with $p=49/25$, the width slopes are $a=5547/23447$ and $b=-603275062/1721971127$. The combination $aB-bA=(-1665726656/1721971127)(z-z_1)$ rules out a further gain by width alone for these **fixed** costs. It gives no lower bound on the number of points. A useful next case is $n_0=7,r=4$, where evaluation at $Q=0$ already beats (2). Another route must address the nonpersistent term for the endpoint.
