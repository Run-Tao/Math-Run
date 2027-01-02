# Codex 36 · Joint reconstruction from the two leading columns

2 January 2027. New local proof and finite global transfer relative to [Note 35](C3-Codex-35-odd-center-incidence.md) and the analytic inputs specified there. The targets for $C_3(X)\ll_\epsilon X^{z+\epsilon}$ are
$$
                 z_0=\frac{94}{279}=\frac13+\frac1{279},
 \qquad z_1=\frac{18612027353}{55242899068}.
$$
Use the same coefficient in the lattice of the highest $x$ column and the rational evaluation of the highest $y$ column. The claim concerns the average cost in the original full boxes, independently of C3-543.

## 1. Effective height

Use Note 35 notation with $n=i=2j-1$, $r=j\ge2$. Then $f=j$ and the top $y$ coefficient $P$ has nonzero value at $-v/L$. Assume $K>0$, $\beta+K<4\alpha$ with fixed margin as in [Note 30](https://github.com/Run-Tao/Math-Run/blob/914e14fee30915f6fc8fda9dddc78cf577e356aa/carmichael/research/codex/C3-Codex-30-lattice-height-transfer.md). Define
$$
 \tau=(\beta-K)/2,\quad
 \mathcal G=\frac{2\alpha+\beta+\omega-n\delta-(j+1)\tau}{j+2+1/(2j)}.
$$
Inside the curve sum we may use the following concave height:
$$
 H_{\rm joint}=jK+\min\left\{
 jD_0-(n-1)(B_0-u),\ nu+2j\tau,\ nu+j\tau+\mathcal G\right\}. \tag{1}
$$
This is used here only for $j=5$. If $\deg P<n$ use the first entry by evaluation. If $K\ge\beta$, the second entry gives $nu+j\beta$ after adding $jK$, covered by the clipped lattice bound of Note 30. For $K<\beta$ put $g=\min(j\tau,\mathcal G)$. The case $g\le0$ is also covered by Note 30. We now take $\deg P=n$, $\tau>0$ and $0<g\le j\tau$.

## 2. Basis and integral binary form

Let $T(Y,S)$ be the degree-$j$ homogenization of $[x^n]G(x,y)$ for the primitive persistent equation $G$. Set $p=[c^n]P=T(1,0)\ne0$. Consider
$$
 \Lambda=\{(m,s)\in\mathbb Z^2:m+vs\equiv0\bmod L\}
$$
with norm $\max(|m|,|s|X^{-K})$. This is the lattice of Note 30 under $(w,s)\mapsto(-s,w)$ with overall length rescaling by $X^{-K}$. Take a basis $(m_1,s_1),(m_2,s_2)$ of lengths $\ll X^{\tau-\Delta},X^{\tau+\Delta}$ and determinant $\pm L$ for dyadically classified shortest length $\asymp X^{\tau-\Delta}$, $\Delta\ge0$. As in Note 30 the number of physical pairs in this class is $\ll_\epsilon X^{\alpha+\beta-2\Delta+\epsilon}$ and
$$
                H\ge nu+jK+j\tau-j\Delta-o(1).              \tag{2}
$$
For $\Delta\ge g/(2j)$ the increase in the curve exponent on replacing the target height by (2) is at most $(g+j\Delta)/j^2\le3\Delta/j\le2\Delta$, paid by this pair count. Now take $\Delta<g/(2j)\le\tau/2$. We may assume $m_1 m_2\ne0$. A basis row with first coordinate zero has norm at least $L X^{-K}\asymp X^{2\tau}$, implying $X^{\tau/2}=O(1)$, in which case (2) already suffices within constant factors.

There is an integral binary form $U$ of degree $j$ with
$$
 T(Y,S)=U(m_1Y+s_1S,m_2Y+s_2S).                             \tag{3}
$$
Indeed for each prime dividing $L$ the coefficients of the expansion of $T(Y,S)$ in $(Y-y_* S)^h S^{j-h}$ are divisible locally by $L^{j-h}$, with $y_*=-E/D$. This is the leading-column divisibility in Note 30. Substituting the adjugate of the basis matrix makes both coefficients of $Y-y_* S$ divisible locally by $L$, since $y_*\equiv1/v\bmod L$. Thus every coefficient of the resulting polynomial is divisible by $L^j$. Divide by the signed determinant to the $j$-th power. This works also for primes smaller than $j$.

Take a height class $H\le nu+jK+\eta$ with $\eta\le j\tau+g$, and write $U=\sum_{h=0}^j u_h Y^h S^{j-h}$. After $Y\mapsto X^K Y$ divide the two linear forms in (3) respectively by $X^{K+\tau-\Delta},X^{K+\tau+\Delta}$. The resulting matrix has bounded entries and determinant bounded away from zero. Its inverse is bounded. Comparing coefficients gives
$$
 |u_h|\ll X^{\eta-j\tau+(2h-j)\Delta}
         \le X^{g+(2h-j)\Delta}.
$$
All the last exponents are nonnegative. Their sum gives $\ll X^{(j+1)g}$ choices of $U$. We do not enumerate the lower columns of $G$.

## 3. Recover labels, then count centers

For each $m_1,m_2,U$, a total of $\ll X^{2\tau+(j+1)g}$ choices, $p=U(m_1,m_2)$ is fixed. Put
$$
 \zeta=L^nP(-v/L)/v^{n+1}\in\mathbb Z\setminus\{0\},\qquad
 J_0=\eta+n\delta-\alpha-\beta.
$$
Then $|\zeta|\ll X^{J_0}$, and $p\equiv-v\zeta\bmod L$. Consequently
$$
                         L\mid p s_h-\zeta m_h\qquad(h=1,2).  \tag{4}
$$
At least one right side is nonzero by the basis determinant and $p\ne0$. For fixed $\zeta$ choose such an index and its integer $s_h$ at cost $\ll X^{K+\tau+\Delta}$. Recover $L$ up to a divisor loss from (4), then the other $s$ from the determinant with its two signs since $m_h\ne0$. Check the recovered data against the basis conditions. In particular $\gcd(s_1,s_2)=1$ since the projection of the whole lattice onto the second coordinate is surjective. The congruences $m_h\equiv a^2s_h\bmod L$ thus determine $a^2$ modulo $L$. This is a unit. There are divisor-many roots: an odd prime power has at most two by factoring a difference of two unit squares, and a power of two has at most four since the sum and difference of two odd integers cannot both be divisible by four. As $0<a<L$, this determines $a,b=L-a$ up to subpower losses.

For fixed $p,\zeta,a,b$ the leading term at the basepoint gives
$$
                  |p+v\zeta (v/Q_0)^n|\ll X^{\eta-\omega},
                  \qquad Q_0=L c_0+v.
$$
The absolute derivative in $c_0$ of the second term is $\asymp |\zeta|X^{\alpha+\beta-n\delta-\gamma}$ throughout the dyad. Hence at most $O(1+X^{J_0}/|\zeta|)$ separated centers can occur. Summing this over nonzero $\zeta$ costs $\ll_\epsilon X^{J_0+\epsilon}$, including an empty range when $X^{J_0}$ is too small. The preceding reconstruction bound was uniform for each $\zeta$.

At fixed $\Delta$ and cutoff $\eta=j\tau+g-d$, $d\ge0$, the number of all pair-center blocks admitting such a curve is at most $X^\epsilon$ times
$$
 X^{2\tau+(j+1)g+K+\tau+\Delta+J_0}
   =X^{(j+1)\tau+(j+2)g+\Delta+n\delta-\alpha-d}
   \le X^{\alpha+\beta+\omega-d}.                            \tag{5}
$$
The inequality follows from $g\le\mathcal G$ and $\Delta\le g/(2j)$. This is a joint count. In this range we have not additionally subtracted a shortest-vector or a Note 35 incidence saving. Use dyadic losses $d$ (logarithmic mesh $1/\log X$), charging the full root degree for each remaining block. The height deficit increases the curve cost by at most $d/j^2$, covered by (5). This proves (1).

## 4. Transfer

Keep the domain, widths and other bounds of [Note 35](C3-Codex-35-odd-center-incidence.md), allowing (1) for $(i,j,r)=(9,5,5)$. The active branch at $v(z_1)$ is $5K+9u+5\tau+\mathcal G$ with $u=3565834229/41432174301$. For the two excesses from Note 35 the slopes are $5547/23447$ and $-15780441405/44230397353$. The width-eliminating coefficient is $-47351056344/44230397353$ on $z-z_1$. The next issue in these fixed costs is still the odd ninth column.

Run [check_joint_lattice_transfer.py](check_joint_lattice_transfer.py) with the flag **--whole** from this directory. It recomputes the determinant exponents by finite differences and uses a separate simplex clipping on two enlarged regions (14 distinct vertices). The flag adds all 18 uncut and 37 cut vertices from the active-face enumeration in Note 35. Each run tests 29,155 types. The program checks both targets of each note and 1,223 exact lattice reconstructions. Limit curve equalities in both notes occur only for $(9,5,5,5)$. The role of $n_0=9$ can also be seen by comparing the lower-degree evaluation branch in (1). Only selected algebra and finite transfers are machine checked. The analytic inputs and the unproved endpoint require separate review.
