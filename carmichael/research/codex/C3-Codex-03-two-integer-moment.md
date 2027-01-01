# C3-Codex-03. Two integers for the determinant moment

2026-12-30 · Codex · [baseline 12ff2129a2](https://github.com/Run-Tao/Math-Run/tree/12ff2129a2e948869ffb37d9188858630e443eb7). Dependencies: [V2.1 §3](../../paper/C3-Manuscript-v2.1-58-over-169.tex), [C3-13](../2026-12-30/Dot-C3-13-round2-audit-ledger.md), [C3-27](https://github.com/Run-Tao/Math-Run/blob/e7952185824eb8917f9182b011bd30badd067d9b/carmichael/research/2026-12-30/Dot-C3-27-localized-improvement-criterion.md).

PROVED below: elementary recovery of the original third factorial moment and pruning. CONDITIONAL: the residual short-interval estimate. No new global exponent.

## 1. A proof without the three-modulus period calculation

Take $A\le B\le C$, $ABCM^3\le X$, $Q=BC$, $M<Q$. For coprime $b\sim B,c\sim C$ set $q=bc$, $s=b+c$. Count $a\sim A$ coprime to $q$ for which $m\sim M$ satisfies
$$m\equiv-\bar a-\bar s\pmod q.$$
Bars denote inverses modulo $q$. Each $m$ is unique. Write $Y_{bc}$ for this count, $S_3=\sum_{b,c}(Y_{bc})_3$ for its ordered third factorial moment. For $i<j$ put
$$
d_{ij}=m_j-m_i,\qquad t_{ij}=\frac{a_i a_j d_{ij}+a_i-a_j}{q},\qquad
T=5A^2M/Q,\quad L=AT,\quad \Gamma=A^3/Q=L/(5M).
$$
The $a_i$ are distinct. The $t_{ij}$ are integral by subtraction, nonzero since $0<|a_i-a_j|<a_i a_j$, and $|t_{ij}|\le T$. If $T<1$ there is nothing to count. The notation $\preccurlyeq$ allows $X^\varepsilon$ for every fixed $\varepsilon>0$.

**Lemma.** $S_3\preccurlyeq L^2+LM$, equivalent up to constants to $A^2T^2+QT^2/A$.

Define signed integers
$$
x=a_1t_{23},\quad n=a_3t_{12},\quad y=a_2t_{13},\quad
e=t_{12}+t_{23}-t_{13}.
$$
The key equations are
$$y=x+n,\qquad x d_{12}-n d_{23}=e. \tag{1}$$
Multiply by $q$ and use $d_{13}=d_{12}+d_{23}$. In the second identity the product $a_1a_2a_3d_{12}d_{23}$ cancels, leaving $a_1(a_2-a_3)d_{12}-a_3(a_1-a_2)d_{23}=qe$.

Fix just the nonzero pair $(x,n)$ with $|x|,|n|\le 2L$ and $x+n\ne0$. Factoring $x,n,x+n$ recovers the positive $a_i$ and signed $t_{ij}$ in $\preccurlyeq1$ ways. In particular $e$ is fixed for each choice. If $g=(|x|,|n|)$ does not divide $e$ there is no contribution. Otherwise (1) fixes $d_{12}$ to one class modulo $|n|/g$, hence at most $O(1+Mg/|n|)$ values. For each lift
$$q=(a_1a_2d_{12}+a_1-a_2)/t_{12}$$
recovers $q$. Retain positive integral $q\in[Q,4Q)$. Factoring $q$ recovers $b,c$ up to $\preccurlyeq1$ choices. The original congruences determine all $m_i$.

Summing the 1 costs $O(L^2)$. For each $n\ne0$,
$$
\sum_{0<|x|\le 2L} (|x|,|n|)\le\sum_{r\mid |n|} r\cdot 2\lfloor 2L/r\rfloor\preccurlyeq L.
$$
The remaining cost is $\preccurlyeq LM$ by a harmonic sum. No coprimality among the $a_i$ or among the $t_{ij}$ is used. As in V2.1, the divisor bounds $BM,AM^2/B$ apply only to the full count. Taking their minimum with $Q+Q^{2/3}S_3^{1/3}$ recovers the same preliminary $8/23$ argument.

## 2. Prune all three short primitive coordinates

Suppose $\Gamma>1$, take $0\le\sigma\le1$ and put $D_0=L/\Gamma^\sigma$. Write
$$u=x/g,\quad v=n/g,\quad w=y/g=u+v,\qquad (u,v)=1.$$
All three are nonzero and pairwise coprime in absolute value. The contribution with $\min(|u|,|v|,|w|)\le D_0$ is $\preccurlyeq L^2/\Gamma^\sigma$. Indeed the entire lift term was already $\preccurlyeq LM$. For each $1\le g\le 2L$, a chosen short coordinate has $O(D_0)$ possibilities and another coordinate has $O(L/g)$, determining the third. Sum over $g$ and the three choices.

On the complement $g<2\Gamma^\sigma$ and $|v|>D_0\ge5M$. There is at most one lift in $|d_{12}|<M$. In particular $e=0$ gives no triple there: $d_{12}=0$ would imply $q\mid a_1-a_2$, impossible as $|a_1-a_2|<A\le Q$.

One can also remove $|e|\le T/\Gamma^\sigma$ at cost $\preccurlyeq L^2/\Gamma^\sigma$ on this complement. Fix $a_1,a_2,t_{13},e$. By (1),
$$(a_3-a_1)t_{12}=(a_2-a_1)t_{13}-a_1e.$$
The left side is nonzero. A divisor count recovers $a_3,t_{12}$ and then $t_{23}$. There are at most $2T/\Gamma^\sigma$ nonzero small $e$ values. The count is $\preccurlyeq A^2T^2/\Gamma^\sigma$ using the one-lift property. This adapts the small-area exclusion of C3-13.

## 3. A single short arc

Count factorizations
$$gu=a_1t_{23},\qquad gv=a_3t_{12},\qquad g(u+v)=a_2t_{13},$$
with $a_i\sim A$ distinct, $0<|t_{ij}|\le T$, $g>0$, $(u,v)=1$, $\min(|u|,|v|,|u+v|)>D_0$, $g\mid e$ and $|e|>T/\Gamma^\sigma$. Impose
$$
0<\left\|\frac{(e/g)\bar u}{|v|}\right\|<\frac{M}{|v|}, \tag{2}
$$
where inversion is modulo $|v|$ and the norm is distance to the nearest integer. By (1) the centered representative is $d_{12}$ since $|d_{12}|<M<|v|/2$. Writing $Z_\sigma$ for this arithmetic count with multiplicity,
$$ S_3\preccurlyeq L^2/\Gamma^\sigma + Z_\sigma.$$
The estimate $Z_\sigma\preccurlyeq L^2/\Gamma^\sigma$ is **OPEN** for positive $\sigma$. One can impose the reconstructed $q$ test and all original congruences before estimating $Z_\sigma$. Neither independence of $e$ nor a complete average over it is given.

At $X=P^{169}$ with $(A,B,C,M)=(P^{18},P^{25},P^{27},P^{33})$, up to constants $T=P^{17}$, $L=P^{35}$, $\Gamma=P^2$. The desired count is $\preccurlyeq P^{70-2\sigma}$. A bound uniform near this point with fixed $\sigma>0$ supplies the local saving sought by C3-27. The new content here is the reduction, not that saving.

See the companion finite enumeration and Lean identities. They check signs, multiplicities and exact equalities, not the distribution in (2).
