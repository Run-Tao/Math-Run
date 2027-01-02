# C3-Codex-26 · Reducing to triples with three small pairwise gcds

2 January 2027 · Codex · PROVED reduction · independent AI review passed · estimate (2) OPEN

We combine the **full-equation** results of [Codex 24](C3-Codex-24-mutual-gcd-period.md) with a fiber argument in the spirit of [C3-242](https://github.com/Run-Tao/Math-Run/blob/022cefdb102ac950a458294280dd401fd432b57d/carmichael/research/2026-12-31/C3-242-m-only-high-mutual-gcd-fiber-pruning.md). The new point in the transfer is to use both a pair estimate and a third moment for triples with a common divisor, depending on the box. The final uniform cap uses the square-sieve envelope from [C3-25 §1](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/research/2026-12-30/Dot-C3-25-combined-transfer-threshold.md). It does not use the conditional hypotheses later in that paper.

## 1. Box reduction

Use the notation and positive full integer equation of Codex 24. Thus $Q=BC$, and $\preceq$ allows $X^\epsilon$ for any $\epsilon>0$. Assume $M<Q$, $Q\le X^{1/3}$. First remove tuples with $(a,b+c)\ge X^{1/39}$ by Codex 24. In each remaining fiber $(b,c)$ take its distinct neighbors $a$. Put
$$
 G_2=\frac{A\sqrt{MQ}}{X^{1/3}},\qquad
 G_3=\max\left(\frac{A^2M^{2/3}}{X^{1/3}},
              \left(\frac{A Q^{1/3} M^{2/3}}{X^{1/3}}\right)^{3/2}\right),
 \qquad G=\max(1,\min(G_2,G_3)).
$$
Let $L(G)$ be the aggregate number of ordered distinct triples of neighbors with **every** pair gcd strictly below $G$. Then
$$
                  N\preceq X^{1/3}+Q^{2/3}L(G)^{1/3}.      \tag{1}
$$
This counts actual integer completions, not the one-congruence relaxation. No upper bound for $L(G)$ is assumed for (1).

For a fiber of size $n$, let $H$ denote the number of ordered distinct neighbor pairs with gcd at least $G$. Fibers of size below 6 cost $O(Q)$. On fibers with $H<n^2/20$, at most $3Hn$ triples fail the gcd test. Of the $n(n-1)(n-2)\ge 5n^3/9$ triples at least a fixed positive proportion are counted in $L(G)$. Hölder gives their contribution to (1).

It remains to count fibers with $H\ge n^2/20$. If $G_2\le G_3$, the pair estimate in Codex 24 §2 and Cauchy give total neighbor mass at most
$$
        \preceq \sqrt{QA^2 M/G^2}\le X^{1/3}.
$$
If $G_3<G_2$, use the following concentration observation. In each such fiber there is a vertex $a_0$ with at least $n/20$ incident neighbors of gcd $\ge G$ with $a_0$. Each such gcd divides $a_0$. Thus some divisor $d\mid a_0$, $d\ge G$, divides at least $r\ge n/(20\tau(a_0))$ of the neighbors. When $r<3$, this fiber costs $\preceq 1$. Otherwise there are at least $r(r-1)(r-2)\gg r^3$ ordered distinct triples all divisible by $d$, each with gcd product at least $G^3$. Only one such class is selected per fiber. This pays at most a divisor loss in recovering $n$ from the cube root of the number of triples. Summing over fibers, applying Hölder and Codex 24 (1) at $P=G^3$ gives
$$
  \preceq Q+Q^{2/3} S_3(G^3)^{1/3}
  \preceq Q+\frac{A^2 M^{2/3}}G+\frac{A Q^{1/3}M^{2/3}}{G^{2/3}}
  \ll X^{1/3}
$$
up to the indicated losses. This proves (1), including $G=1$.

## 2. A uniform cap and the precise outstanding question

Let $x,y,z,w$ be logarithms to base $X$ of $A,B,C,M$. Write
$$
 V_0=x+y+z+3w,\quad B_1=y+w,\quad B_2=x-y+2w,\quad
 U=2x+2w/3,\quad V=x+(y+z+2w)/3,\quad
 R=x/6-y/2+2z/3+3w/2 .
$$
The divisor bounds eliminate $B_1<1/3$ or $B_2<1/3$ and give $y+z\le1/3$ on what remains by $B_1+B_2=x+3w\ge2/3$. When $M\ge Q$ use the elementary lift bound in Codex 24. For $M<Q$, its unrestricted triple bound at $P=1$ handles $\max(U,V)<1/3$. We invoke the pre-existing square-sieve bound on this surviving domain **only** to discard $R<1/3$. The range check is that in C3-25 §1 at target $1/3$. The box lemma (1) is independent of that step.

On the remaining domain $G\le X^{5/99}$. We give the exact dual identities. Let $\gamma=\log_X G$ and suppose it is positive. The following expressions are then bounded above as shown:
$$
 \begin{array}{c|l|r}
  &\text{expression}&\text{upper bound}\\\hline
  O&x-y&0\\
  W&V_0&1\\
  B&-3B_1&-1\\
  P&-6x-3(y+z+w)+6\gamma&-2\\
  S&-6R&-2
 \end{array}
$$
The row $P$ uses $G\le G_2$. Since $G\le G_3$, at least one of the following holds:
$$
  J=-3U+3\gamma\le-1,\qquad K=-3V+2\gamma\le-1.
$$
In the first case $129W+49B+15P+21S+3J=99\gamma\le5$. In the second case $15O+57W+16B+9S+21K=42\gamma\le2$. Both identities follow by direct substitution. The cap is attained for these linear constraints at $(x,y,z,w)=(13,15,17,18)/99$. Equality of constraints does not imply that many arithmetic solutions exist.

Consequently a sufficient remaining estimate on just these boxes is
$$
                       L(G)\preceq X/Q^2 .                \tag{2}
$$
The larger cutoff $X^{5/99}$ in place of $G$ also suffices. In (2) **both** masks matter: each individual $(a_i,b+c)<X^{1/39}$ and all three mutual gcds below the chosen cutoff. Summing (1) over dyadic boxes would then give the endpoint by the standard normalized tuple reduction. This last step is conditional on (2), which is open.

## 3. Scale checks

For $X=T^{21}, A=T^{3-\delta}, B=C=T^3, M=T^{4+\delta/3}$ with $0\le\delta\le1/10$, we may use $G_2=T^{1-5\delta/6}$, compared with $Q/M=T^{2-\delta/3}$ for the pair removal in the relaxed C3-242. The new threshold uses the additional integral constraint on the full sample. At $X=T^{35}$ with scales $(4,5,5,7)$, $G_2=T^{5/6}$ and $G_3=T$. On Gemini's HB and $v_{78}$ benchmarks $G_3\le1$, so (1) recovers the known exponent there. No global exponent change or bound for the remaining low-gcd triples is claimed.

[Exact checks](check_low_gcd_transfer.py) · [Run record](26-verification.txt). No analytic estimates have been formalized.

## Independent review

On 2 January an independent AI reviewer checked the two heavy-fiber cases, the domain of C3-25 §1, the linear certificates and the equality boundary. The reviewer reran the Python checks with exit code 0 and matching output. There is no estimate for (2) in this note.
