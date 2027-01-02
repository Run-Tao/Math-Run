# Codex 29 · Global transfer using the integral curve determinant

2 January 2027 · Codex · global proof candidate subject to the inputs below · FINITE-CHECK for the transfer · external review pending

The two certified targets are
$$
 z_0=\frac{29}{86}=\frac13+\frac1{258},\qquad
 z_*=\frac{104208155}{309034224}=0.337205872059\ldots.
$$
The first has explicit slack in the determinant budgets. The second is the limit of the **fixed** linear budgets below. For each $z$ the resulting candidate is $C_3(X)\ll_\epsilon X^{z+\epsilon}$ for every $\epsilon>0$. The finite computation concerns the exponent transfer. Independent human review of the analytic proof is outstanding. The $1/3$ endpoint remains open.

The improvement over [PR #11](https://github.com/Run-Tao/Math-Run/pull/11) is from [Note 28](C3-Codex-28-integral-curve-quotient.md). Both transfers run with and without the [C3-411](https://github.com/Run-Tao/Math-Run/blob/8c4bd3f5e199e767fa9ef8100aaa83a9dfa78215/carmichael/research/2027-01-02/C3-411-signed-a-square-sieve-all-gcd.md) cut. They do not require that new sieve. [Note 27](C3-Codex-27-signed-sieve-audit.md) treats its exact range and the separate PR #11 optimization.

## 1. Inputs and coverage

Use [V2.1 §§1–2](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/paper/C3-Manuscript-v2.1-58-over-169.tex) for normalization, divisor bounds and the third moment, and [C3-25 §1](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/research/2026-12-30/Dot-C3-25-combined-transfer-threshold.md) for the legacy square sieve. The precise boxes and proof of coverage are in Note 27 §1. The union over $O=U,V$ and raw/optimized sieve is closed and includes all boundaries. We need no affine-lattice or signed-energy hypothesis. The proof below counts the complete integral box even if we first restrict to the low-gcd residual of [Note 26](https://github.com/Run-Tao/Math-Run/blob/44010337bf3b9ddeb041867914746d82f9b17d6b/carmichael/research/codex/C3-Codex-26-low-gcd-transfer.md).

## 2. The graph and surface budget

Use Note 28 notation. In each $a,b$ fiber split $c$ into intervals of width $X^u$ with an integer center in the dyad. There are $\ll X^{\alpha+\beta+\gamma-u}$ choices in total. Take
$$
 \theta=43/50,\quad c_x=(\theta^2+\theta+1/3)/2,\quad
 c_f=c_x+\theta/2+1/6,\quad
 h=\frac{(\theta/2+1/3)J-(\theta/2+1/6)D_0}{c_f},\quad s=c_x/c_f.
$$
Put $R_s=\max(0,h+su)$ for the surface exponent, distinct from the integer $R$ and the old sieve. The surface input is [C3-135 §§1–4](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/research/2026-12-31/C3-135-integral-coordinate-factorial-determinant.md) with slope one. We detail its role to specify exactly what is used.

Take $0\le m\le n$, $0\le h'\le d+m$, $d=\lfloor\theta n\rfloor$ in the integral $x,R$ basis. In an $(x,R)$ residue class modulo $M_0$ coprime to $D$, a full evaluation determinant has the factor $D^{b(d,n)}$ by the first basis change in Note 28 §2. Independently replace consecutive $x$-powers by monic falling factorials with base the residue and step $M_0$. For each fixed $h'$ the admissible $m$ start at $m_0=\max(0,h'-d)$. Keep the factor $R^{m_0}$ and make the corresponding falling factorial replacement on the remaining powers. Both triangular changes have determinant one. The factor from each column is $h'!(m-m_0)! M_0^{h'+m-m_0}$. Discard primes dividing $D$ from the factorials to multiply these two divisors. The lost log is $O(n^3\sum_{q\mid D,\ q\ {\rm prime}}\log q/(q-1))=O(n^3\log\log X)$ by the standard Chebyshev bound and splitting at $(\log X)^2$. Stirling gives leading log $c_f n^3\log(n M_0)$ up to $O(n^3\log\log X+n^2\log(n M_0))$. The upper log from column sizes after removing $D^{b(d,n)}$ has main term
$$
 [c_xu+(\theta/2+1/3)J-(\theta/2+1/6)D_0]n^3\log X
$$
with error $O(n^2\log X+n^2\log n)$. Thus for arbitrarily small fixed $\xi>0$ and large enough fixed minimum degree, $n M_0\ge X^{R_s+\xi}$ forces a nonzero auxiliary relation. Substituting $R=(Dy+E)/Q$ and clearing $Q^n$ gives a nonzero polynomial of degree $O(n)$ in $x,y$ by birationality.

For explicit refinement take a fixed large integer $I$, let $\sigma=(R_s+\xi)/I\le\xi$ uniformly, and take products $M_d$ of the first $d$ of $I$ distinct primes of size $X^\sigma$ avoiding $D$. Such primes exist uniformly since $\sigma\ge\xi/I$. Start at $M_0=1$, using $n_d=\max(n_{\min},\lceil X^{R_s+\xi}/M_d\rceil)$ in each occupied class. At the last level $n_I=O(1)$. Here $M_d$ denotes a running modulus and $d$ is a level index. The last polynomial can have polynomial height by bounded-size minors, hence so do its rational primitive factors by bounded-degree norm comparison. Trace a factor at each point from the leaf towards the root. At its first absence from a parent, the intersection costs at most $O(n_{d-1}n_d)$ **per child class**, summed over all absent factors by Bézout. There are at most $M_d^2$ classes, giving $O(X^{2R_s+3\xi})$ per level. Surviving factors occur among $O(X^{R_s+\xi})$ root factors, have bounded degree from the leaf, and each non-rational absolute factor contributes $O(1)$ rational points by intersection with a distinct conjugate. This is the [C3-121 §3](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/research/2026-12-31/C3-121-recentered-generic-critical-prism.md) argument in the integral chart.

If every remaining curve costs $\ll X^{P_c+\epsilon}$ with $P_c\ge0$, the resulting box exponent up to arbitrarily small losses is
$$
          \alpha+\beta+\gamma-u+R_s+\max(R_s,P_c).       \tag{1}
$$

## 3. All curve types

A fixed $y$ gives divisor-many choices from $Q\mid Dy+E>0$. At a fixed $x$, $t=ak-m$ satisfies $t Q\equiv b+c+a\bmod a^2(b+c)$, and $(Q,a^2(b+c))=1$. Since $\mu<\alpha+\beta+\gamma$, the $t$ range is shorter than that modulus. It determines $y$ by the full equation. If $G(P_*)\ne0$, substitute $x=(Q-Q_0)/L$ and $y=(QR-E)/D$ and clear denominators. Every actual $Q$ divides the nonzero constant term of polynomial height. This gives the same divisor bound.

For $j=1$ use [C3-134 §1](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/research/2026-12-31/C3-134-no-lattice-158-over-465.md). In detail, a nonconstant denominator evaluated at an integral point divides a fixed nonzero resultant. For $G=P(x)+d_0 y$ with $\deg P=n\ge1$, the rational basepoint implies $D\mid d_0$ and $L\mid\operatorname{lc}P$. For each $q^e\Vert d_0$ the eligible $x$ occupy at most $n$ classes modulo $q^{\lceil e/n\rceil}$, since interpolation on $n+1$ different classes would make every coefficient divisible by $q$ against primitivity. Combined stride is at least $|d_0|^{1/n}$, with subpower-many classes. Factoring $P$ over $\mathbb C$ confines $x$ to $n$ intervals of length $O((|d_0|X^K/|\operatorname{lc}P|)^{1/n})$. This gives a cost of $\max(0,(K-\beta)/n)\le\max(0,K-\beta)$. The checker includes this term even on the boxes with $K>\beta$.

Total degree at least 22 costs $\max(u,K)/22$ by Note 28 §3. All remaining partial degrees satisfy $1\le i\le21,\ 2\le j\le21$. We overcount by ignoring the total degree here. For each $1\le r\le\min(i,j)$ take both possibilities $f=j$ and $r\le f<j$ (the latter only if $r<j$). This gives 6,370 types. Insert $p=43/25$ in Note 28 (1). For each type use one of its three height bounds (4) **simultaneously at all vertices**, lowering $f$ to $r$ in the second case. If none suffices use the subdivision by $n_0$ in Note 28 §4. For the large alternative the increment is $\beta-2r(\gamma-\alpha)$, except at $(i,j,r)=(4,2,2)$ where we use $4/5$ times this expression. Both are affine lower bounds on its positive part, even when negative. The small alternative uses $(\gamma-u)$ if $f<j$ and $r(\gamma-u)$ if $f=j$. Test both alternatives to handle the minimum. This avoids interpolation of a pointwise best among incompatible bounds.

## 4. Exact transfer and optimality within this budget

At each vertex set
$$
 u=\min\!\left(\gamma-10^{-4},\frac{z-\alpha-\beta-\gamma-2h}{2s-1}\right)-\eta,
 \qquad W_*=z-\alpha-\beta-\gamma+u-R_s .
$$
Use $\eta=10^{-5}$ for $z_0$, zero for $z_*$. The checker requires $0<u<\gamma$, $W_*\ge\max(R_s,K-\beta)$, $22W_*\ge\max(u,K)$ and every selected Note 28 bound $\le W_*$. The signed numerator in that note can be negative since $W_*\ge0$. All inequalities are affine or convex after moving the right sides left. Interpolate **widths** by the same convex combination as the vertex coordinates, without re-evaluating the width recipe. This proves (1) on every box. Equality is allowed because $\xi$ and all determinant and divisor losses can be made arbitrarily small in terms of the requested $\epsilon$. In particular the limit does not require a zero-error determinant estimate.

[Exact Python program](check_integral_transfer.py) · [reproduction record](29-verification.txt). Counts in $UF,UR,VF,VR$ order, splitting each into $S\le T$ then $S\ge T$ for C3-411:

| target | original | with signed sieve | distinct after cut |
|---|---|---|---|
| $29/86$ | 5, 9, 5, 9 | 5, 0, 15, 16, 5, 0, 12, 13 | 37 |
| $104208155/309034224$ | 5, 9, 5, 9 | 5, 0, 15, 16, 5, 0, 14, 15 | 39 |

At $z_0$ the surface, large-degree and individual curve margins all exceed $10^{-6}$. The tightest curve has $(i,j,r)=(6,3,3)$ at $(79/602,1/7,1/7,117/602)$. At $z_*$ the same type meets the surface budget exactly on
$$
 v(z)=(1/7-3(z-1/3),1/7,1/7,z-1/7),\qquad
 u_*=142394675/1622429676.
$$
Here the active height is $H=3K+6u+\beta-6(\gamma-\alpha)$. To see the obstruction, use the signed $h+su$ in the two affine costs (1) with respectively $R_s$ and the indicated curve cap inside the maximum. Subtract $z$ and call the resulting forms $A(z,u),B(z,u)$. Their width slopes are $a=5547/23447>0$ and $b=-9713131/27104732<0$. The positive combination $aB-bA$ eliminates $u$ and equals $(-6438213/6776183)(z-z_*)$. Both forms vanish at $(z_*,u_*)$. For arbitrarily slightly smaller targets the old equalities $B_1=F=R=z$ still hold at $v(z)$, both moment branches are live and the new sieve is strictly too large. Small perturbations can make the legacy equalities strict by increasing the parameter of $v$ slightly. Thus the stated affine costs cannot give a better uniform exponent by varying $u$ alone. This is a limitation of this certificate, with its fixed parameters and type bounds. It supplies no lower bound for the actual number of points.

## 5. The remaining endpoint problem

Even eliminating this one curve type would not by itself prove $1/3$. [C3-137](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/research/2026-12-31/C3-137-uniform-profile-obstruction-and-endpoint-lemma.md) explains a separate obstruction in the nonpersistent cost near balance. For a precise full-integer target, apply Note 26 only on boxes left by the bounds at $1/3$. Its $Q_{\rm fib}=BC$ is unrelated to the polynomial $Q$. After the individual and mutual gcd exclusions, a sufficient remaining estimate is
$$
 L(G)\ll_\epsilon X^{1+\epsilon}/(BC)^2 .
$$
The collinear sector can be excluded using [Antigravity R6, Track A](https://github.com/Run-Tao/Math-Run/tree/64dfb8e8b2ff996e3c87df9ea4eee92a087f2c29/carmichael/research/antigravity_r6/track_a). No blanket estimate for the remaining noncollinear triples follows from the first-moment bound (1).
