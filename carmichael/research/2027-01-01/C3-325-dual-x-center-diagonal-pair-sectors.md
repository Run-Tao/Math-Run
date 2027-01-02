# C3-325: Diagonal-order pair sectors for the dual rational centers

January 1, 2027. Actual arithmetic center pair bounds in the centered double-large-sieve route after the one-variable r stationary transform. They address equal centers, same a, close distinct a, and neighborhoods of very small rational targets. No bound for the full centered variance is claimed.

## Setup

Use the adjacent high dyadic scales \(A=T^{3-\delta}\), \(B=T^3\),
\(K=T^{1+4\delta/3}\), \(\rho=A/B\), \(0\leq\delta\leq1/10\).
Write \(H=B K\rho^2\), \(N=RK\), \(P=N\rho^2\), where \(B\ll R\ll L=B\rho^{-1/3}\). In particular \(H\ll P\), \(H\ll A^2\).
The actual rational centers in the r-stationary transform are
\[
 x=x(a,k,h)=\frac{1+a^2 k}{h}-a\asymp B>0,\quad
 a\asymp A,\ k\asymp K,\ h\asymp H.
\]
All intervals have fixed comparable constants. Put \(D=1+a^2k\).
Let \(\mathcal L=AKH\), the scale of the center list, and let \(\Delta=C/P\) with any fixed \(C>0\). We count ordered pairs of the actual integer parameter triples, with multiplicities; any uniformly bounded weights or restriction to the positive stationary support can only decrease these absolute counts. No coprimality among a,k,h is assumed.

## 1. Exact center coincidences

Reduce a center \(x=p/q\), with \(p,q>0\) coprime. Then \(h=qg\),
\(D=g(p+qa)\), \(g=\gcd(D,h)\). For fixed \(x,g\), the congruence \(a\mid gp-1\) follows from \(D=1+a^2 k\). The dividend is nonzero because \(p\asymp Bq\). It gives divisor-many a, and then h,k are determined. Since \(g\asymp H/q\), the multiplicity \(M_x\) of the equal center satisfies
\[
 M_x\ll_\epsilon X^\epsilon H/q.
\]
Consequently
\[
 \sum_x M_x^2
 \ll_\epsilon X^\epsilon\sum_{a,k,h}\gcd(D,h)
 \ll_\epsilon X^\epsilon\sum_{a,k}
      \sum_{\substack{g\mid D\\g\ll H}}g\,\frac{H}{g}
 \ll_\epsilon X^\epsilon AKH.
\]
This includes all nonprimitive centers.

## 2. The same a

Fix a. If two centers are within \(\Delta\), then
\[
 |a^2(kh'-k'h)+(h'-h)|\ll H^2/P=O(H)=o(A^2).
\]
The integer \(kh'-k'h\) is therefore zero. Write the common reduced ratio \(k/h=p/q\); actual pairs have \(k=gp,h=gq\).
On a dyadic \(g\asymp G\) there are \(O(KH/G^2)\) reduced ratios, each with \(O(G)\) possible multipliers. Multipliers for the same reduced ratio on the fixed comparable boxes have comparable sizes, so including both in neighboring dyadic scales is sufficient. Weighted by \(O(G^2)\) ordered pairs and summing the \(O(\log X)\) scales gives \(O_\epsilon(X^\epsilon KH)\) for each fixed a. The total is \(O_\epsilon(X^\epsilon AKH)\).

## 3. Close but different a

Let \(a'=a-d\) with integer \(1\leq |d|\leq D_0\ll A\), and fix actual \(k,k'\). Put \(D'=1+a'^2 k'\).
If \(|x-x'|\leq\Delta\), then
\[
 h'=f(h)+O(1/B),\qquad f(h)=\frac{D'h}{D-dh}.
 \tag{1}
\]
Indeed \(x+a'=D/h-d\asymp B\), so
\(|h'-D'/(x+a')|\ll D'/(B^2P)\ll1/B\).
On the interval of possible \(h\asymp H\) with \(x\asymp B>0\),
\[
 \frac{f'(h)}{k'/k}
 =\frac{a'^2+1/k'}{a^2+1/k}(1-dh/D)^{-2}.
\]
Using \(h/D=1/(a+x)\),
\[
 \frac{1-d/a}{1-dh/D}-1
    =-\frac{d\,x}{a(a+x)(1-d/(a+x))}.
\]
Its magnitude is comparable to \(|d|/A\) and its sign is \(-d\), since \(x\asymp B\) and \(A\ll B\).
The relative correction \(O((A^2K)^{-1})\) in passing from
\((a'/a)^2\) to \((a'^2+1/k')/(a^2+1/k)\) is negligible compared with \(|d|/A\). Thus the drift
\[
 g(h)=f(h)-(k'/k)h
\]
is strictly monotone, with fixed-sign derivative magnitude comparable to \(|d|/A\) and total range length \(O(|d|H/A)\).

Write \(k'/k=p'/p\) in lowest terms. For each of the at most \(p\leq K\) residues of h modulo p, the linear term \(p'h/p\) has fixed fractional part. By (1) the drift \(g(h)\) must lie within \(O(1/B)\) of one of the corresponding translated integers. At most \(O(1+|d|H/A)\) levels are possible. Each preimage has interval length \(O(A/(B|d|))=O(1)\) by the derivative lower bound, hence contains only \(O(1)\) integers h. Each h allows \(O(1)\) choices of h' by (1). Thus the total for these fixed a,a',k,k' is at most
\[
 O\bigl(K(1+|d|H/A)\bigr).
\]
Sum over a,a',k,k' and \(1\leq |d|\leq D_0\). The number of near pairs is
\[
 O\left(AK^3D_0+K^3HD_0^2\right).
\]
For \(D_0\ll\sqrt A/K\) this is \(O(AKH)\): the second term is immediate, and the first ratio to \(AKH\) is \(K^2D_0/H\ll\sqrt A/(B\rho^2)\ll1\).
A uniform power cutoff is
\[
 D_0\asymp \frac{\sqrt A}{K}=T^{1/2-11\delta/6}.
\]
This proves absolute diagonal-order pair count throughout the small-a-gap sector, without any primal or primitive assumptions. It says nothing about the separated generic \(|a-a'|\) range.

## 4. Near very small rational targets

Let \(p_0/q_0\asymp B>0\) be reduced. A center within \(\Delta\) of it obeys
\[
 z=q_0 D-(q_0a+p_0)h\in\mathbb Z,\qquad |z|\ll q_0 H/P\ll q_0 .
\]
Multiplying by \(q_0\) and reducing modulo \(q_0a+p_0\) yields
\[
 q_0a+p_0\mid p_0^2 k+q_0^2-q_0z.
\]
The right side is nonzero of polynomial height: its \(p_0^2 k\) term is \(\asymp B^2q_0^2K\), much larger than the others. For each k,z it gives divisor-many a, and then h is determined. The mass in this target neighborhood is therefore \(O_\epsilon(X^\epsilon K q_0)\).

For all target fractions with \(q_0\le Q_0\), there are \(O(Bq_0)\) possible numerators of each denominator. Their sum of squared neighborhood masses costs
\[
 O_\epsilon(X^\epsilon B K^2 Q_0^4).
\]
In particular for \(Q_0\ll(B\rho^3)^{1/4}\), this is \(O_\epsilon(X^\epsilon AKH)\). The neighborhoods are disjoint up to fixed bounded overlap on the \(1/P\) bin scale because \(Q_0^2\ll P\). Hence even the uncentered squared bin mass of centers falling near these tiny rational targets is diagonal order. This statement concerns proximity to low-denominator rationals, not just the actual reduced denominator of a center.

## 5. Remaining variance

These four positive pair bounds handle special sectors of the desired x-center centered energy. They do not estimate cross-pairs of distinct separated a,a' at generic rational positions. In that region the uncentered pair count has a non-negligible smooth-density main term (at balance the average bin occupancy is of order K); the required statement is a centered variance, not a smaller uncentered positive count. Subtracting a guessed main term is not justified by this note. No bound on the whole centered x measure or on the generic high-dual signed mean is claimed.

Independent mathematical cross-check: independent review and coordinating review verified equal centers, same-a and close-a pair counts, and small rational neighborhood multiplicity. No full centered x variance is claimed.
