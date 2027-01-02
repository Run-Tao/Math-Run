# Codex 32 · An exact short-window covariance and positive deletions for C3-543

2 January 2027 · PROVED reductions and restricted bounds within the hypotheses below. OPEN at (8). The $1/3$ endpoint and a global transfer from this projection are open.

Read [C3-533](https://github.com/Run-Tao/Math-Run/blob/08714a4ec4a2ef1066f67656501a6cec4f091403/carmichael/research/2027-01-02/C3-533-actual-off-factorial-self-consistent-bootstrap.md), [540](https://github.com/Run-Tao/Math-Run/blob/08714a4ec4a2ef1066f67656501a6cec4f091403/carmichael/research/2027-01-02/C3-540-fixed-full-anchor-Dc-polynomial-projection.md), [541](https://github.com/Run-Tao/Math-Run/blob/08714a4ec4a2ef1066f67656501a6cec4f091403/carmichael/research/2027-01-02/C3-541-single-physical-factor-k-gap-projection.md), [542](https://github.com/Run-Tao/Math-Run/blob/08714a4ec4a2ef1066f67656501a6cec4f091403/carmichael/research/2027-01-02/C3-542-fixed-physical-second-cross-local-polynomial-trace.md) and [543](https://github.com/Run-Tao/Math-Run/blob/08714a4ec4a2ef1066f67656501a6cec4f091403/carmichael/research/2027-01-02/C3-543-c-local-shifted-reciprocal-centered-square-axes.md) at the synced Dot snapshot. C3-533 and C3-540 use full anchors, C3-542 a completed local trace. Neither full integrality of individual lifts nor random high digits are available in the enlarged count here. This note works on the projection itself.

## 1. Exact fold, retaining the centering

Use $X=Z^{99}$ and lengths $(A,B,C,M,K)=(Z^{13},Z^{15},Z^{17},Z^{18},Z^5)$. All $\ll$ bounds on counts permit $Z^\epsilon$ for every $\epsilon>0$. Use actual dyadic $b,c$ with $(b,c)=1$, $q=bc$, $P=bc^2$, and actual distinct ordered $a_1,a_2\asymp A$ with $(a_1a_2,q)=1$. Put $L=a_1a_2,d=a_2-a_1,H=a_1+a_2$. No mutual coprimality of the two labels is needed. The weights $W,w,v$ are the bounded nonnegative cutoffs of C3-543, with $w,v$ even, smooth, compact and with nonnegative Fourier transforms.

At fixed $c$ define a weak row $r=(b,a_1,a_2,\delta)$ by
$$
 q t=L\delta-d,\qquad \delta\in\mathbb Z,\quad |\delta|\ll M,\quad
 \omega_r=W(a_1)W(a_2)w(\delta/M).
$$
All unit, interval and support conditions are retained. There is at most one lift $\delta$ per $b,c,a_1,a_2$, $t\ne0$, $|t|\ll T=Z^{12}$. Define the residue and weighted mass
$$
 x_r\equiv \bar L(tb+H\delta)+\delta\bar b\pmod c,\quad
 R_c(x)=\sum_{r:x_r=x}\omega_r,\quad N_c=\sum_x R_c(x).
 \tag{1}
$$
This is precisely $u$ modulo $c$ by C3-541 and $d\equiv L\delta\bmod c$. In particular no factor $d$ or $t$ is inverted. Writing $v_{K,c}(x)=\sum_{u\equiv x(c)}v(u/K)$, the requested positive count is $\mathcal P=\sum_{c,x} R_c(x)v_{K,c}(x)$.

For each $\nu\bmod c$ group all $n=b\nu+cj\bmod P$, with $j\bmod q$. The exact weighted sum before the $u$ filter is
$$
 \frac1q\sum_{j\bmod q}D_M(b\nu+cj)
        (|S_P(b\nu+cj)|^2-D_A)
 =\sum_{\substack{r\text{ at }c\\\text{with this } b}}\omega_r e_c(\nu x_r). \tag{2}
$$
Indeed expand the square with negative phase on the first label, and the diagonal disappears identically. The $j$ sum forces the raw congruence. At that point $\delta-\Psi_1+\Psi_2$ is a multiple of $q$ and is $c x_r$ modulo $c^2$ by the exact shift in C3-543. The factor $b\nu/P$ gives (2). This keeps the full $M\nu/c^2$ term. No independent change of the $a$ cutoffs or asymptotic replacement of the diagonal is made.

Put $F_c(\nu)=\sum_x R_c(x)e_c(\nu x)$. Then exactly
$$
 \mathcal P=\sum_c\frac1c\sum_{\nu\bmod c}V_K(\nu) F_c(\nu),\qquad
 V_K(\nu)=\sum_u v(u/K)e_c(-\nu u). \tag{3}
$$
Each label pair supplies at most $M Z^\epsilon$ weak rows by fixing $\delta$ and factoring $L\delta-d\ne0$. Hence $\sum_c N_c\ll Z^{44+\epsilon}$, and the $\nu=0$ term is $\ll Z^{32+\epsilon}$. At fixed $c$, each pair supplies $O(Z^{1+\epsilon})$ rows by $\delta\equiv d\bar L\bmod c$ and the same divisor argument. The $j=0$ axis of C3-543 is positive up to a negligible tail and $\ll Z^{34+\epsilon}$. Its overlap with $\nu=0$ costs $Z^{32+\epsilon}$. Thus an upper bound for $\mathcal P$ at $Z^{34+\epsilon}$ controls (5) there and conversely, with the stated axes. For an absolute-value conclusion use positivity of the total and the two axes to bound the negative side. In the raw notation scale the weight by $Z^{26}MK/P$, bounded above and below on these dyads. A positive bound also handles the literal raw version by first multiplying the exact expansion at each $(b,c)$ by $P/(MK)$ and using the positive physical and axis bounds. One cannot just strip a variable prefactor off an arbitrary signed estimate.

## 2. Two positive deletions and a frequency deletion

Let $D_g,R,U$ denote dyads for $|d|,(a_1,a_2),|t|$ here. There are $\ll A D_g/R$ label pairs in the first two dyads by counting nonzero multiples of each gcd. With $g=(L,d)$ the equation gives $(t,L)=g$. There are $O(U/g)$ nonzero $t$ and $q$ is in one class modulo $L/g$ for each. Since $BC\gg L$, divisor summation gives
$$
 \#\mathrm{rows}\ll Z^\epsilon (A D_g/R)\,U BC/A^2. \tag{4}
$$
Thus $D_g U/R\le Z^{15}$ fits the direct budget. This also works at arbitrary composite labels and both signs. For fixed labels another deletion is $(|\delta|,|d|)\ge J$: choose a divisor of $|d|$ at least $J$ then a nonzero multiple $\delta$, giving $\ll M/J$ up to divisor losses ($\delta=0$ is impossible). At full label density $J=Z^{10}$ suffices.

An independent archimedean deletion handles low-denominator resonances. For $1\le l\le V$ and $\|lH\delta/L\|_{\mathbb R/\mathbb Z}\le\rho\le1/2$, the count per label is
$$
 \ll Z^\epsilon (V M\rho+V^2 K). \tag{5}
$$
For fixed $l$ the nearest integer has $O(lK)$ choices and each allows $O(1+A\rho/l)$ integer $\delta$. Recover $b,c,t$ by divisors. Thus $V\le Z^{3/2}$ and $V\rho\le Z^{-10}$ suffice even with all labels. For example $|H\delta-Lu|\le Z^{16}$ costs at most $Z^{34+\epsilon}$ in the positive projection. These are exclusions in the actual window and make no assertion of generic equidistribution.

Each deleted weak row costs $O(1)$ after the $u$ test, or by the normalized Fourier $\ell^1$ mass in (3). We may keep all rows or delete the union before (3). For $\nu\ne0$ one may also delete the union of $|\nu|\le Z^2$ and $(\nu,c)\ge Z^{10}$, with centered representatives. There are divisor-many choices for a large common divisor, and Poisson gives $V_K(\nu)\ll_J K(1+K|\nu|/c)^{-J}$ on centered representatives. Thus each row pays $O(Z^{-10+\epsilon})$ on this union. Apply this last assertion only after the exact $j$ fold.

## 3. Actual short-window variance with explicit disconnected terms removed

Take $H_0=\lceil (1+\sup_{v(t)\ne0}|t|)K\rceil$, $m=2H_0+1$. Let $I$ be the residues represented by $[-H_0,H_0]$, so $2m<c$. Define
$$
 B_c(y)=m^{-1}\sum_{x\in y+I}R_c(x),\quad
 \mathcal V=\sum_{c,y}|B_c(y)-N_c/c|^2 .
$$
Then
$$
 \mathcal P\ll Z^{32+\epsilon}+\sqrt{C m\,\mathcal V}. \tag{6}
$$
Indeed every $x$ in the support of $v_{K,c}$ occurs in at least $m/2$ windows with $y\in I$. Sum $B_c$ there and apply Cauchy to the exact deviations. The constant part is $O(\sum_c mN_c/c)$. The variance has two exact forms
$$
 \mathcal V=\sum_c\frac1c\sum_{\nu\ne0}
       \left|\frac1m\sum_{h\in I}e_c(\nu h)\right|^2 |F_c(\nu)|^2
 =\sum_c\sum_{r,r'\text{ at }c}\omega_r\omega_{r'}
       \left(\frac{(m-\|x_r-x_{r'}\|_c)_+}{m^2}-\frac1c\right). \tag{7}
$$
Here $\|x\|_c$ is the least absolute integer representative. The first identity is Parseval for the sliding interval. The second counts the exact overlap of two cyclic intervals. The subtraction at this stage is independent of the original label diagonal in (2). The Fourier weight has tails, and the interval overlap formula needs no tail truncation. This is a second moment of an actual smoothed short-window statistic.

In (7) delete the following **union** in absolute value at total cost $O(Z^{46+\epsilon})$. In each case it suffices to give at most $Z^{7+\epsilon}$ partners per original weak row, since $44+7-5=46$.

1. Both labels of the partner within $O(Z^3)$ of the corresponding original labels, in either order. Each label pair at fixed $c$ costs $Z^{1+\epsilon}$. This includes the weak-row diagonal, whose own cost is only $Z^{39+\epsilon}$.
2. With $D_*=d L'-d'L$, all partners with $|D_*|\le Z^6$, or with $c\mid D_*$ and $|D_*|\le c Z^6$. For each fixed value the identity
$$
 (d a'_1-L)(d a'_2+L)=d D_*-L^2
$$
gives divisor-many labels, then $Z^{1+\epsilon}$ weak rows. The right side is nonzero already by size ($|dD_*|\ll Z^{36}$ versus $L^2\asymp Z^{52}$). For swapped orientation use the corresponding sum in place of the difference.
3. Same $b$ and same $\delta$, or same $b$ and opposite $\delta$ after swapping the partner. Now $bc\mid D_*$ and $|D_*|\ll A^3$ leave $O(Z^7)$ values. The product on the right is a unit modulo $q$ since $q\mid D_*$ and $(q,L)=1$, hence it cannot vanish. The lift is already fixed.
4. One partner label within $Z^h$ of a chosen original label and $\|\delta'\pm\delta\|_c\le Z^{6-h}$, for any fixed $0\le h\le6$. Select that label, the residue and then the other label uniquely by inversion modulo $c$ since $A<c$ with a strict margin. There are $O(Z)$ possible lifts and divisor-many factorizations.

Consequently a sufficient open estimate on the complement $\mathcal R$ of that union is
$$
 \sum_c\sum_{(r,r')\in\mathcal R_c}\omega_r\omega_{r'}
 \left(\frac{(m-\|x_r-x_{r'}\|_c)_+}{m^2}-\frac1c\right)
 \ll_\epsilon Z^{46+\epsilon}. \tag{8}
$$
This is a sufficient lemma, potentially stronger than necessary. The exact one-sided discrepancy needed is just $\sum_{c,x}v_{K,c}(x)(R_c(x)-N_c/c)\ll Z^{34+\epsilon}$ by (3), or its nonzero-harmonic version with §2 removed. The background in (7) can be as costly as $Z^{54+\epsilon}$ using $N_c\ll Z^{27+\epsilon}$, so a noncentered estimate would lose up to eight powers there. A uniform bound on a single mode, or a completed absolute moment, does not give (8).

## 4. Full trace check and why the window matters

For fixed $b,c$ let $F_{bc}^*(n)=|S_P(n)|^2-D_A$. Its complete squared norm summed over physical factors has only the following terms:
$$
 \sum_{b,c}\frac1P\sum_{n\bmod P}|F_{bc}^*(n)|^2
  =\sum_{b,c}\sum_{a_1\ne a_2} W(a_1)^2W(a_2)^2 + O_\epsilon(Z^{52+\epsilon}) .
$$
Weights here include the actual unit masks. Orthogonality counts equality of shifted reciprocal gaps. It implies $bc\mid D_*$ and $c^2\mid D_*+c(dH'-d'H)$ by the CRT slope formula. For $D_*\ne0$, four labels determine divisor-many $b,c$. For $D_*=0$ and $dH'-d'H\ne0$ there are divisor-many $c$ and $O(B)$ choices of $b$, but divisor-many partner labels per first pair by §3. If both vanish, $d/L=d'/L'$ and $H/L=H'/L'$, so both inverse coordinates agree over the rationals, giving the displayed term. The main term has upper scale $Z^{58}$. The target for the centered average is $Z^{34}$ with a highly nonuniform window. This trace only diagnoses the distinction.

As a scale counterexample to using full norm data alone, take abstract distinct images $1,\ldots,\lfloor A\rfloor$ modulo $P$ in place of $\Psi$, and unit weights. Their off-diagonal total over the full $n$ period is exactly zero by injectivity. Yet all distinct pairs meet the short test with $u=0,\ |\delta|\le A\ll M$ if the weights cover this interval. The example concerns full orthogonality alone, not the actual inverse map and not a disproof of (8).
